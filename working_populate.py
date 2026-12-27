"""Load the full-ID phone definitions and check the five print positions."""
from pathlib import Path
import yaml

DIRECTORY = Path(__file__).resolve().parent / "config/part_details"
ROLES = ("rear", "front", "volume_up", "volume_down", "power")


def definition(**kwargs):
    directory = Path(kwargs.get("definition_dir", DIRECTORY))
    identity = kwargs["identity"]
    path = directory / identity / "working.yaml"
    record = yaml.safe_load(path.read_bytes())
    model = record["model"]
    expected = (f"oobb_part_{model['phone_model']}_phone_model_{model['width']}_width_"
                f"{model['height']}_height_{model['depth']}_depth")
    if expected != identity or record["id"] != identity:
        raise ValueError(f"Model taxonomy differs from {path}")
    for number, (spec, role) in enumerate(zip(record["printed_pieces"], ROLES, strict=True), 1):
        if spec["role"] != role or spec["index"] != number or not spec["name"].strip():
            raise ValueError(f"Check print order at {path} piece {number}")
    return record


def main(**kwargs):
    from working_oomp_populate import main as populate
    return populate(**kwargs)


if __name__ == "__main__":
    from phone_catalogue import cli_options
    main(**cli_options())
