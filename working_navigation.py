"""Publish the catalogue, illustrated part READMEs and taxonomy STL copies."""
import json
import os
from pathlib import Path
import re
import sys
import yaml

from phone_catalogue import ROOT, records, viewer_url, write_file

sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_project_readmes import render_part_print_summary

NAV = ROOT / "navigation_oobb/oobb/part"


def write_readme(**kwargs):
    path = kwargs["path"]
    content = kwargs["content"]
    start = "<!-- oobb-presentation:start -->"
    end = "<!-- oobb-presentation:end -->"
    block = start + "\n" + content.strip() + "\n" + end
    existing = path.read_text(encoding="utf-8") if path.is_file() else ""
    if start in existing or end in existing:
        if existing.count(start) != 1 or existing.count(end) != 1 or existing.index(start) >= existing.index(end):
            raise ValueError(f"Check the generated README markers in {path}")
        before, _, rest = existing.partition(start)
        _, _, after = rest.partition(end)
        write_file(path, before + block + after)
    else:
        write_file(path, block + "\n" + ("\n" + existing if existing else ""))


def relative(target, origin):
    link = Path(os.path.relpath(target, origin)).as_posix()
    return link + "/" if target.is_dir() else link


def write_part_page(**kwargs):
    folder = kwargs["folder"]
    part = kwargs["part"]
    title = part["display_name"] + " holder"
    design_note = part.get("design_note", "")
    print_summary = render_part_print_summary(folder, folder, ROOT)
    manifest = json.loads((folder / "assembly/assembly_manifest.json").read_bytes())
    instructions = []
    for step in manifest["steps"]:
        instructions.append(f"**{step['number']}. {step['title']}**\n\n{step['action']}")
        card = f"assembly/cards/{step['key']}.png"
        if (folder / card).is_file():
            instructions.append(f"[![{step['title']}]({card})]({card})")
    sequence = "\n\n".join(instructions)
    text = f"""# {title}

AI-generated CAD images and instructions. Errors possible.

## Summary

A two-piece OOBB holder for the bare {part['display_name']}. The rear shell has a camera opening and captive nut pockets. The front bezel retains the phone and the three sliding button inserts.

![Assembled and exploded {title}](3dpr_presentation.png)

## Details

| OOBB grid | Assembled depth | Full OOMP ID |
| --- | --- | --- |
| {part['width']} × {part['height']} | {part['depth']} mm | `{part['id']}` |

{design_note}

[OOMP metadata](working.yaml) · [Browse models]({relative(NAV, folder)})

## Parts

Print one five-piece layout at 100%. Use four M3 × 12 mm countersunk screws and four M3 hex nuts. [Production STL](3dpr.stl) · [Assembly inventory](assembly/parts.csv)

{print_summary}

## Assembly

[Open assembly viewer]({viewer_url(folder)}) · [A4 booklet](assembly/assembly_instructions.pdf)

Keep the two volume inserts in their print order. The power insert is the third in the column. Physical fit has yet to be tested.

{sequence}
"""
    write_readme(path=folder / "README.md", content=text)


def main(**kwargs):
    # Index only finished packages, including previously built models after a filtered build.
    parts = []
    branches = {}
    for source, _ in records(stage="parts_source"):
        folder = ROOT / "parts" / source.name
        if (folder / "assembly/assembly_instructions.pdf").is_file():
            part = yaml.safe_load((folder / "working.yaml").read_text(encoding="utf-8"))
            parts.append((folder, part))
    if not parts:
        raise ValueError("Build at least one holder assembly before generating navigation")
    parts.sort(key=lambda entry: [int(v) if v.isdigit() else v for v in re.split(r"(\d+)", entry[1]["display_name"])])
    for folder, part in parts:
        node = ROOT / "navigation_oobb"
        for number in range(1, 7):
            segment = part[f"taxonomy_{number}"]
            child = node / segment
            branches.setdefault(node, {})[segment] = child
            node = child
        write_file(node / "oomp_id.txt", folder.name + "\n")
        source = (folder / "3dpr.stl").read_bytes()
        leaf_stl = node / "3dpr.stl"
        write_file(leaf_stl, source)
        if leaf_stl.read_bytes() != source:
            raise ValueError(f"Navigation STL differs from the production STL for {folder.name}")
        write_readme(path=node / "README.md", content=(
            f"# {part['display_name']} holder\n\n"
            f"[Part and assembly guide]({relative(folder, node)}) · [Print layout STL](3dpr.stl)\n\n"
            f"OOMP ID `{folder.name}`"
        ))
        write_part_page(folder=folder, part=part)
    for node, children in branches.items():
        links = []
        for segment, child in children.items():
            child.mkdir(parents=True, exist_ok=True)
            links.append(f"- [{segment.replace('_', ' ')}]({relative(child, node)})")
        write_file(node / "README.md", "# Phone holder navigation\n\n" + "\n".join(links) + "\n")
    model_links = [f"- [{part['display_name']} · {part['width']} × {part['height']} grid]({relative(folder, NAV)})" for folder, part in parts]
    write_file(NAV / "README.md", "# Choose a phone holder\n\n" + "\n".join(model_links) + "\n")
    example, record = next((entry for entry in parts if entry[1]["phone_model"] == "phone_ios_iphone_11"), parts[0])
    example_url = relative(example, ROOT)
    rows = []
    for folder, part in parts:
        url = relative(folder, ROOT)
        name = part["display_name"]
        thumbnail = "studio_thumbnail.png" if (folder / "studio_thumbnail.png").is_file() else "3dpr_presentation.png"
        rows.append(f"| [![{name} holder]({url}{thumbnail})]({url}) | [{name}]({url}) · {part['width']} × {part['height']} grid | "
                    f"[Open viewer]({viewer_url(folder)}) | [PDF]({url}assembly/assembly_instructions.pdf) |")
    versions = "\n".join(rows)
    print_section = ""
    if (ROOT / "output/main/README.md").is_file():
        print_section = """## 3D Print

Choose a model and plate in the [print summary](output/main/README.md) or browse the [combined Bambu Studio files](output/main/). Each design has its own editable 3MF under **Parts** in its README.

"""
    text = f"""# OOBB phone holders

Printable holders for bare iPhones on the 15 mm OOBB grid. The shells leave the display, camera and charging port accessible and carry separate inserts for the volume and power controls. These are the original OneDrive holder designs, regenerated with Oomlout's OOBB v5 library. [OOBB v5](https://github.com/oomlout/oomlout_oobb_version_5)

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

AI-generated CAD images and instructions. Errors possible.

[![Assembled and exploded {record['display_name']} holder]({example_url}3dpr_presentation.png)]({example_url})

## Details

[Browse the {len(parts)} phone holders by model](navigation_oobb/oobb/part/). Width and height count 15 mm grid intervals. The assembled depth is in millimetres. Run `python working.py` to rebuild the catalogue, print files and instructions. [Build and editing guide](presentation/README.md)

## Parts

Each print layout contains a rear shell, a front bezel and three button inserts. Each assembly uses four M3 × 12 mm countersunk screws and four M3 hex nuts. The phone and mounting support are supplied separately.

{print_section}## Assembly

Choose the guide for your exact phone model. The two 10 × 6 holders have different button and camera geometry.

| Holder | Phone and grid | Assembly viewer | Booklet |
| --- | --- | --- | --- |
{versions}
"""
    write_readme(path=ROOT / "README.md", content=text)


if __name__ == "__main__":
    main()
