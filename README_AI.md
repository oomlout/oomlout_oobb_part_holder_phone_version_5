# Rebuild the phone holders

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/README.md) · [Part notes](parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/README_AI.md) · [Edit inputs](config/part_details/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/working.yaml) · [Resolved record](parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/working.yaml) · [Populated record](parts_source/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/working.yaml)

Full ID `oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth`

Input | Value
---|---
`model.phone_model` | `phone_ios_iphone_11`
`model.phone_id` | `phone_ios_iphone_11_64_gb_white_color_apple_a2221`
`model.width` | `11`
`model.height` | `7`
`model.depth` | `12`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = [
    '3dpr.scad',
    'part_1/3dpr.scad',
    'part_2/3dpr.scad',
    'part_3/3dpr.scad',
    'part_4/3dpr.scad',
    'part_5/3dpr.scad',
]
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

After editing the definition, run this in the project Python environment. A selected build can also refresh shared outputs.

~~~python
from action_make_all import main
main(filter='oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth')
~~~

**Check the result** — Check camera relief, screen edge, cable access and free movement of each button. Retain the order of the two volume inserts. Measure the phone without its case. This example uses an 11 × 7 grid and a 12 mm assembled frame.

[Layout SCAD](parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/3dpr.scad) · [Layout STL](parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/3dpr.stl) · [Printer project](parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/working.3mf) · [Plate assignments](parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/plates.yaml) · [Assembly PDF](parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/assembly/assembly_instructions.pdf) · [First of 5 indexed pieces](parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

Run from the repository root with the [build dependencies](presentation/README.md). The source catalogue uses one [record per full ID](config/part_details/). Keep the four active IDs and assembly actions in [working_oomp_populate.py](working_oomp_populate.py) and edit the handset measurements in [working_scad_holder_basic.py](working_scad_holder_basic.py).

- Run `python working.py --slice` for the release. This runs working_populate, working_oomp, OpenSCAD, 3MF packaging and slicing, Blender, individual print publication, assembly books and navigation.
- Use `python working.py --filter iphone_6_phone_model` for the iPhone 6 alone. Run the full build before publishing the combined collection.
- Run `python -m unittest discover -s tests` and `python working_verify.py --scad`. For browser checks install Playwright and Chromium, then run `python action_check_viewers.py`. After deployment run `python action_check_viewers.py --live`.

## Print and fit checks

Keep the five numbers stable. P1 is the rear shell, P2 the front bezel, P3 volume up, P4 volume down and P5 power. Individual files are centred on the bed. Each piece record stores its offset in the complete print layout. Blender regenerates a set when an input mesh, scene, renderer or cached image changes.

Check the assembly manifest for intersections with the handset envelope. The iPhone 11 camera relief and omitted grid position are intentional. A zero-volume intersection does not establish physical button travel or case fit. Use a bare phone for the bench test.
