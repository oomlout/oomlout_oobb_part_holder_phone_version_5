<!-- oobb-presentation:start -->
# Rebuild the iPhone 11 holder

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/working.yaml) · [Project workflow](../../README_AI.md)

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

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [Assembly PDF](assembly/assembly_instructions.pdf) · [First of 5 indexed pieces](part_1/)
<!-- workshop:end -->

[Model definition](../../config/part_details/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/working.yaml) · [Example handset](https://github.com/oomlout/oomp_phone_version_5/tree/main/parts/phone_ios_iphone_11_64_gb_white_color_apple_a2221)

Compare the [five numbered prints](pieces.json) with the [plate index](plates.yaml). Check the [assembly manifest](assembly/assembly_manifest.json) for seated handset overlap and first use of each insert.

See the [release procedure](../../README_AI.md).
<!-- oobb-presentation:end -->
