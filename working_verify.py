"""Verify published print files, camera fit, 3MF contents, assembly steps and local links."""
import argparse
import csv
import json
import re
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import fitz
import numpy as np
import trimesh
import yaml

from phone_cad import export_scad
from phone_catalogue import ROOT, records
from working_pieces import digest, ordered_solids
from working_populate import definition, ROLES


def metadata(node):
    return {m.get("key"): m.get("value") for m in node.findall("metadata") if m.get("key")}


def plates(folder, *, require_slice):
    data = yaml.safe_load((folder / "plates.yaml").read_bytes())
    reports = {r["file"]:r for r in data.get("slice_validation", [])}
    selection = {}
    for volume in data["files"]:
        archive = folder / volume["file"]
        assert digest(archive) == volume["sha256"]
        with ZipFile(archive) as z:
            xml = ET.fromstring(z.read("Metadata/model_settings.config"))
        objects = {o.get("id"):metadata(o) for o in xml.findall("object")}
        for row, node in zip(volume["plates"], xml.findall("plate"), strict=True):
            assert metadata(node)["plater_name"] == row["name"]
            assert int(metadata(node)["plater_id"]) == row["plate"]
            entries = []
            for child in node.findall("model_instance"):
                obj = objects[metadata(child)["object_id"]]
                entries.append(dict(name=obj["name"], filament=int(obj["extruder"])))
            assert entries == row["objects"] and len(entries) == row["printed_pieces"] == 5
            assert [o["name"] for o in entries] == ["Rear shell","Front shell","Volume Up","Volume Down","Power"]
            assert row["source_stls"] == [f"parts/{row['part_id']}/3dpr.stl"]
            assert row["source_sha256"] == [digest(ROOT/row["source_stls"][0])]
            assert row["part_id"] not in selection
            selection[row["part_id"]] = row["source_sha256"]
        if require_slice or reports:
            report = reports[volume["file"]]
            assert report["sha256"] == volume["sha256"]
            for row, result in zip(volume["plates"], report["plates"], strict=True):
                assert row["plate"] == result["plate"] and result["objects"] == 5
                assert result["filament_slots"] == [1] and not result["warnings"] and result["gcode_bytes"] > 0
    assert len(selection) == data["total_plates"]
    return selection


def check_prints(folder, part, *, compile_scad):
    specs = definition(identity=folder.name)["printed_pieces"]
    assert specs == part["printed_pieces"]
    thing = yaml.load((folder/"thing.yaml").read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))["thing"]
    meshes = ordered_solids(folder=folder,thing=thing)
    prints = json.loads((folder/"pieces.json").read_bytes())
    assert {p.name for p in folder.glob("part_*") if p.is_dir()} == {p["folder"] for p in prints}
    for spec, row, mesh in zip(specs, prints, meshes, strict=True):
        leaf = folder / f"part_{spec['index']}"
        assert all(row[k] == v for k,v in spec.items())
        assert row == yaml.safe_load((leaf/"piece.yaml").read_bytes())
        assert row["parent"] == folder.name and row["folder"] == leaf.name
        assert digest(leaf/"3dpr.scad") == row["scad_sha256"]
        assert digest(leaf/"3dpr.stl") == row["stl_sha256"]
        assert digest(leaf/"3dpr.png") == row["preview_sha256"]
        assert row["links"]["a"].endswith(f"/{part['md5_6_alpha']}_{spec['index']}")
        piece = trimesh.load_mesh(leaf/"3dpr.stl")
        assert piece.is_volume and piece.body_count == 1 and abs(piece.bounds[0,2]) < .001
        assert np.allclose(mesh.triangles, piece.triangles+row["layout_offset_mm"], atol=.00002, rtol=0)
        if compile_scad:
            with TemporaryDirectory() as tmp:
                source = Path(tmp)/"3dpr.scad"
                shutil.copyfile(leaf/source.name, source)
                export_scad(source=source, destination=source.with_suffix(".stl"))
                independent = trimesh.load_mesh(source.with_suffix(".stl"))
                assert independent.is_volume and independent.body_count == 1
                assert np.allclose(piece.bounds, independent.bounds, atol=.001)
                assert np.isclose(piece.volume, independent.volume, rtol=.0001)
        print("Checked", part["display_name"], spec["role"], flush=True)
    return prints


def check_guide(folder, prints):
    guide = folder / "assembly"
    data = json.loads((guide/"assembly_manifest.json").read_bytes())
    validation = json.loads((guide/"validation.json").read_bytes())
    for name, sha in data["source_hashes"].items():
        assert digest(ROOT/name) == sha, name
    assert data["printed_piece_count"] == 5 and data["physical_item_count"] == 14
    assert data["seated_handset_overlap_mm3"] == dict.fromkeys(ROLES, 0)
    assert digest(folder/"3dpr.stl") == data["print_layout_sha256"]
    assert data["book"]["viewer_start"] == "page-01"
    for ext in ("html", "pdf"):
        assert digest(guide/f"assembly_instructions.{ext}") == validation[f"{ext}_sha256"]
    with fitz.open(guide/"assembly_instructions.pdf") as book:
        assert len(book) == 8
        assert "Parts" in book[2].get_text() and "Build notes" in book[-2].get_text()
        links = [{link.get("uri") for link in page.get_links()} for page in book]
    with (guide/"parts.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 8 and sum(int(r["quantity"]) for r in rows) == 14
    assert links[2] == {r["identity_source"] for r in rows}
    for row in rows:
        key, step = row["key"], int(row["step"])
        assert data["steps"][step-1]["loose_parts"][key] == int(row["quantity"])
        assert row["identity_source"] in links[3+(step-1)//4]
        assert row["identity_source"].endswith("/"+row["id"])
        if key in ROLES:
            piece = prints[int(row["index"])-1]
            assert row["id"] == folder.name+"/"+piece["folder"]
            assert key == piece["role"] and step == piece["step"]


def main(**kwargs):
    compile_scad = kwargs.get("scad", False)
    require_slice = kwargs.get("require_slice", False)
    selected = {}
    for folder, part in records():
        leaf = ROOT.joinpath("navigation_oobb", *(part[f"taxonomy_{n}"] for n in range(1,7)))
        assert (leaf/"oomp_id.txt").read_text().strip() == folder.name
        assert digest(leaf/"3dpr.stl") == digest(folder/"3dpr.stl")
        project = plates(folder, require_slice=require_slice)
        assert list(project) == [folder.name]
        selected.update(project)
        check_guide(folder, check_prints(folder, part, compile_scad=compile_scad))
    assert selected == plates(ROOT/"output/main", require_slice=require_slice)
    docs = [ROOT/"README.md", ROOT/"README_AI.md", ROOT/"presentation/README.md", ROOT/"output/main/README.md"]
    docs.extend((ROOT/"parts").rglob("*.md"))
    docs.extend((ROOT/"navigation_oobb").rglob("README.md"))
    count = 0
    for doc in docs:
        for link in re.findall(r'(?:\]\(|(?:src|href)=")([^)"]+)', doc.read_text(encoding="utf-8")):
            if not link.startswith(("http:", "https:")):
                assert (doc.parent / unquote(link.split("#")[0])).exists(), (doc,link)
                count += 1
    print("Checked",len(selected),"models and",count,"local links")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scad",action="store_true")
    parser.add_argument("--require-slice",action="store_true")
    main(**vars(parser.parse_args()))
