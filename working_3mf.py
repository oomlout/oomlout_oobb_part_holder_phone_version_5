"""Build the combined and per-design editable P1S projects."""
import argparse
from pathlib import Path
import sys

import trimesh
import yaml

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_projects import publish_print_projects, slice_print_projects
from project_summary import SummaryPlate

from phone_catalogue import records

TITLE = "OOBB phone holders"


def build_plates(**kwargs):
    kwargs.setdefault("filter", "")
    for folder, record in records(filter=kwargs["filter"]):
        source = folder / "3dpr.stl"
        thing = yaml.safe_load((folder / "thing.yaml").read_bytes())["thing"]
        buttons = thing["phone_holder"]["phone"]["buttons"]
        bodies = trimesh.load_mesh(source).split(only_watertight=False, repair=False)
        names = ["Rear shell", "Front shell"]
        names.extend(button["name"].replace("_", " ").title() for button in buttons)
        groups = sorted(bodies, key=lambda mesh: mesh.bounds.mean(axis=0)[0])
        ordered = sorted(groups[:2], key=lambda mesh: mesh.bounds.mean(axis=0)[1])
        ordered.extend(sorted(groups[2:], key=lambda mesh: mesh.bounds.mean(axis=0)[1]))
        yield SummaryPlate(
            folder.name, record["display_name"], list(zip(names, ordered, strict=True)),
            [source.relative_to(ROOT).as_posix()],
            "Both shells and three button inserts.",
            keep_layout=True,
        )


def main(**kwargs):
    kwargs.setdefault("filter", "")
    kwargs.setdefault("slice_profiles", False)
    kwargs.setdefault("publish_readme", True)
    plates = list(build_plates(filter=kwargs["filter"]))
    indexes = publish_print_projects(
        plates=plates, repo_root=ROOT, title=TITLE,
        template=ROOT / "source_file/print_profiles/default.3mf",
        full_catalogue=not kwargs["filter"],
    )
    if kwargs["slice_profiles"]:
        slice_print_projects(indexes)
    if kwargs["publish_readme"]:
        from working_navigation import main as publish_navigation

        publish_navigation()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    main(**vars(parser.parse_args()))
