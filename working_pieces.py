"""Match the five print-layout solids to their CAD groups and individual files."""
import copy
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import oobb
import trimesh
import yaml

from phone_catalogue import ROOT, write_file
import working_printed_pieces as printed
from working_populate import ROLES, definition


def digest(path):
    content = path.read_bytes()
    if path.suffix in (".py", ".yaml", ".html", ".svg", ".txt", ".scad", ".j2", ".json"):
        content = content.replace(b"\r\n", b"\n")
    return hashlib.sha256(content).hexdigest()


def ordered_solids(**kwargs):
    folder = kwargs["folder"]
    thing = kwargs["thing"]
    keys = ["rear", "front"]
    keys.extend(button["name"] for button in thing["phone_holder"]["phone"]["buttons"])
    if tuple(keys) != ROLES:
        raise ValueError(f"Unexpected button order in {folder}")
    meshes = trimesh.load_mesh(folder / "3dpr.stl").split(only_watertight=False, repair=False)
    if len(meshes) != len(keys) or any(not m.is_volume or abs(m.bounds[0, 2]) > .001 for m in meshes):
        raise ValueError(f"{folder} must contain five closed pieces on the bed")
    groups = sorted(meshes, key=lambda m:m.bounds.mean(axis=0)[0])
    ordered = sorted(groups[:2], key=lambda m:m.bounds.mean(axis=0)[1])
    ordered.extend(sorted(groups[2:], key=lambda m:m.bounds.mean(axis=0)[1]))
    if max(m.bounds[1,0] for m in ordered[:2]) >= min(m.bounds[0,0] for m in ordered[2:]):
        raise ValueError(f"Button column overlaps the shell footprints in {folder}")
    return ordered


def publish(**kwargs):
    folder = kwargs["folder"]
    part = kwargs["part"]
    raw = kwargs["raw"]
    record = definition(identity=folder.name)
    source = yaml.safe_load((ROOT/"parts_source"/folder.name/"working.yaml").read_bytes())
    specs = record["printed_pieces"]
    if specs != source["printed_pieces"] or specs != part["printed_pieces"]:
        raise ValueError(f"Repopulate {folder.name} before publishing the prints")
    thing = yaml.load((folder/"thing.yaml").read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))["thing"]
    rows = printed.describe(folder, specs)
    solids = ordered_solids(folder=folder, thing=thing)
    transforms = thing["components"][0]["objects"]
    for row, mesh, transform in zip(rows, solids, transforms, strict=True):
        role = row["role"]
        leaf = folder / row["folder"]
        leaf.mkdir(exist_ok=True)
        centre = mesh.bounds.mean(axis=0)
        shift = np.array([-centre[0], -centre[1], 0.0]).round(4)
        mesh.apply_translation(shift)
        write_file(leaf/"3dpr.stl", mesh.export(file_type="stl"))
        group = copy.deepcopy(transform)
        group["pos"] = (np.array(group["pos"])+shift).tolist()
        with TemporaryDirectory(dir=ROOT/"build") as stage:
            file = Path(stage)/"3dpr.scad"
            oobb.opsc_make_object(str(file), [group], mode="3dpr", save_type="none")
            write_file(leaf/file.name, file.read_bytes())
        write_file(leaf/"3dpr.png", (raw/f"part_{role}.png").read_bytes())
        row.update(plate=1, layout_offset_mm=(-shift).tolist(), stl_sha256=digest(leaf/"3dpr.stl"),
                   scad_sha256=digest(leaf/"3dpr.scad"), preview_sha256=digest(leaf/"3dpr.png"),
                   usage=f"Use one for the {part['display_name']} holder. The complete plate already includes it.")
        write_file(leaf/"piece.yaml", yaml.safe_dump(row, sort_keys=False, allow_unicode=True))
    return printed.write_exports(folder, rows)


def source_hashes(folder):
    paths = ["working_populate.py", "working_oomp_populate.py", "working_oomp.py", "working_scad.py",
             "working_scad_holder_basic.py", "working_3mf.py", "phone_assembly.py", "phone_cad.py",
             "phone_catalogue.py", "working_printed_pieces.py", "working_pieces.py", "oomp_labels.py",
             "bip_39_wordlist.txt", f"config/part_details/{folder.name}/working.yaml",
             f"parts_source/{folder.name}/working.yaml"]
    for pattern in ("presentation/*.py", "presentation/*.html", "source_file/assembly/*"):
        paths.extend(p.relative_to(ROOT).as_posix() for p in sorted(ROOT.glob(pattern)) if p.is_file())
    for name in ("3dpr.stl","3dpr.scad","assembled.scad","working.yaml","thing.yaml","pieces.json","working.3mf"):
        paths.append(f"parts/{folder.name}/{name}")
    return {name:digest(ROOT/name) for name in paths}
