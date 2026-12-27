"""Edit holder sizes, assembly inventory and loading order here."""
import copy
from contextlib import chdir

from oomp_populate_helper import build_oomp_id, write_extras

import working_oomp_populate_extra_detail
from phone_catalogue import ROOT, cli_options


def get_options(**kwargs):
    from working_populate import definition, DIRECTORY
    directory = kwargs.get("definition_dir", DIRECTORY)
    active = []
    active.append("oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth")
    active.append("oobb_part_phone_ios_iphone_6_phone_model_10_width_6_height_12_depth")
    active.append("oobb_part_phone_ios_iphone_6_s_phone_model_10_width_6_height_12_depth")
    active.append("oobb_part_phone_ios_iphone_6_s_plus_phone_model_12_width_7_height_12_depth")
    options = []
    for identity in active:
        record = definition(identity=identity, definition_dir=directory)
        options.append(dict(record["model"], printed_pieces=record["printed_pieces"]))
    return options


def define_assembly(**kwargs):
    phone_name = kwargs["display_name"]
    phone_id = kwargs["phone_id"]
    inventory = {
        "rear": {
            "name": "Rear shell",
            "quantity": 1,
        },
        "front": {
            "name": "Front bezel",
            "quantity": 1,
        },
        "volume_up": {
            "name": "Volume up insert",
            "quantity": 1,
        },
        "volume_down": {
            "name": "Volume down insert",
            "quantity": 1,
        },
        "power": {
            "name": "Power insert",
            "quantity": 1,
        },
        "phone": {
            "name": phone_name,
            "id": phone_id,
            "quantity": 1,
            "catalogue": "oomp_phone_version_5",
        },
        "nut": {
            "name": "M3 hex nut",
            "id": "hardware_nut_m3",
            "quantity": 4,
            "catalogue": "oomlout_oomp_version_1_messy",
        },
        "screw": {
            "name": "M3 × 12 countersunk hex screw",
            "id": "hardware_screw_countersunk_hex_head_black_m3_diameter_12_mm_length",
            "quantity": 4,
            "catalogue": "oomp_hardware_screw_version_5",
        },
    }
    steps = []
    steps.append({
        "title": "Seat the nuts",
        "action": "Press four M3 nuts into the hexagonal pockets on the underside of the rear shell. Support the nuts as you turn the shell pocket-side up.",
        "add": ["rear", "nut"],
        "lift_mm": {
            "nut": -14,
        },
        "eye": [0.35, -0.85, -0.85],
    })
    steps.append({
        "title": "Place the inserts",
        "action": "Lay the two volume inserts and the opposing power insert into their side channels. Match each retaining flange to its recess and check that the stems slide.",
        "add": ["volume_up", "volume_down", "power"],
        "lift_mm": {
            "volume_up": 12,
            "volume_down": 12,
            "power": 12,
        },
    })
    steps.append({
        "title": "Fit the phone",
        "action": f"Lower the bare {phone_name} screen-up into the rear shell. Align the camera with the rear opening and the Lightning port with the end cutout.",
        "add": ["phone"],
        "lift_mm": {
            "phone": 25,
        },
    })
    steps.append({
        "title": "Close the holder",
        "action": "Lower the front bezel over the screen. Align the four countersinks with the rear nuts and keep the button flanges in their channels.",
        "add": ["front"],
        "lift_mm": {
            "front": 28,
        },
    })
    steps.append({
        "title": "Join the shells",
        "action": "Start all four M3 × 12 mm countersunk screws from the front. Tighten evenly until the halves meet, then check that each button moves freely and the charging plug clears the end wall.",
        "add": ["screw"],
        "lift_mm": {
            "screw": 19,
        },
    })
    style = {
        "page_mm": [297, 210],
        "columns": 2,
        "rows": 2,
        "margin_mm": 6,
        "gutter_mm": 4,
        "border": "000000",
        "border_radius_mm": 3,
        "border_width_pt": 3,
        "component_border_width_pt": 1.1,
        "thumbnail_height_mm": 8.5,
        "quantity_shift_mm": 1,
        "font_body_pt": 7,
        "font_code_pt": 6.4,
        "font_url_prefix_pt": 4.8,
        "quantity_pt": 5.8,
    }
    return {
        "inventory": inventory,
        "steps": steps,
        "style": style,
    }


def main(**kwargs):
    selected = kwargs.get("filter", "")
    options = kwargs["options"] if "options" in kwargs else get_options(**kwargs)
    extras = []
    for option in options:
        part = copy.deepcopy(option)
        part["taxonomy_1"] = "oobb"
        part["taxonomy_2"] = "part"
        part["taxonomy_3"] = f"{part['phone_model']}_phone_model"
        part["taxonomy_4"] = f"{part['width']}_width"
        part["taxonomy_5"] = f"{part['height']}_height"
        part["taxonomy_6"] = f"{part['depth']}_depth"
        if selected not in build_oomp_id(part):
            continue
        part["oobb_type"] = "holder_basic"
        part["prepare_print"] = True
        part["oobb_details"] = {
            "oobb_type": part["oobb_type"],
            "oobb_name": "holder_basic",
            "run_scad": True,
            "run_solidcraft": False,
            "phone_model": part["phone_model"],
            "width": part["width"],
            "height": part["height"],
            "depth": part["depth"],
            "prepare_print": part["prepare_print"],
        }
        part["oobb_details"].update(copy.deepcopy(option.get("oobb_details", {})))
        part["assembly_details"] = define_assembly(**part)
        recipe = part["assembly_details"]
        for spec in part["printed_pieces"]:
            role = spec["role"]
            step, = [i for i, action in enumerate(recipe["steps"], 1) if role in action["add"]]
            if step != spec["step"] or recipe["inventory"][role]["quantity"] != 1:
                raise ValueError(f"Check first use of {role} in {part['phone_model']}")
            recipe["inventory"][role]["name"] = spec["name"]
        extras.append(part)
    if not extras:
        raise ValueError(f"No phone holder matches {selected!r}")
    working_oomp_populate_extra_detail.main(extras=extras)
    with chdir(ROOT):
        write_extras(extras)


if __name__ == "__main__":
    main(**cli_options())
