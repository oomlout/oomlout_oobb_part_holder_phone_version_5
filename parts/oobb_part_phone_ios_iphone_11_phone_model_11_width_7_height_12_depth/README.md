<!-- oobb-presentation:start -->
# iPhone 11 holder

<!-- workshop:start -->
[Open assembly guide](https://oomlout.github.io/oomlout_oobb_part_holder_phone_version_5/parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Print project](working.3mf) · [Print layout](3dpr.stl)

**Before you print** — Measure the phone without its case. This example uses an 11 × 7 grid and a 12 mm assembled frame.

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

AI-generated CAD images and instructions. Errors possible.

## Summary

This five-piece holder fits around a bare iPhone 11. The rear shell has a camera opening and captive nut pockets. The front bezel retains the phone and the three sliding button inserts.

[Open viewer](https://oomlout.github.io/oomlout_oobb_part_holder_phone_version_5/parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/assembly/assembly_instructions.html) · [Offline HTML](https://raw.githubusercontent.com/oomlout/oomlout_oobb_part_holder_phone_version_5/main/parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/assembly/assembly_instructions.html) · [A4 booklet](assembly/assembly_instructions.pdf) · [Parts CSV](assembly/parts.csv)

![Assembled and exploded iPhone 11 holder](3dpr_presentation.png)

## Details

| OOBB grid | Assembled depth | Full OOMP ID |
| --- | --- | --- |
| 11 × 7 | 12 mm | `oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth` |

The rear camera opening clears the modelled camera envelope. One adjacent M3 grid position at X 75, Y −37.5 mm is omitted on both halves to retain material around the opening. The four shell fasteners keep their original positions.

[OOMP metadata](working.yaml) · [Browse models](../../navigation_oobb/oobb/part/) · [Rebuild notes](README_AI.md)

## Parts

Print one five-piece layout at 100%. Use four M3 × 12 mm countersunk screws and four M3 hex nuts. [Production STL](3dpr.stl) · [Assembly inventory](assembly/parts.csv)

For a replacement, choose one piece below. Keep the inserts in order from the bottom of the right column to the top.

| Print | Component | Files | Step |
| --- | --- | --- | ---: |
| P1 | [Rear shell](part_1/) | [STL](part_1/3dpr.stl) · [OpenSCAD](part_1/3dpr.scad) | 1 |
| P2 | [Front bezel](part_2/) | [STL](part_2/3dpr.stl) · [OpenSCAD](part_2/3dpr.scad) | 4 |
| P3 | [Volume up insert](part_3/) | [STL](part_3/3dpr.stl) · [OpenSCAD](part_3/3dpr.scad) | 2 |
| P4 | [Volume down insert](part_4/) | [STL](part_4/3dpr.stl) · [OpenSCAD](part_4/3dpr.scad) | 2 |
| P5 | [Power insert](part_5/) | [STL](part_5/3dpr.stl) · [OpenSCAD](part_5/3dpr.scad) | 2 |

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | iPhone 11 | 5 | Both shells and three button inserts. |

[Plate details (YAML)](plates.yaml)

## Assembly

[Open assembly viewer](https://oomlout.github.io/oomlout_oobb_part_holder_phone_version_5/parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/assembly/assembly_instructions.html) · [A4 booklet](assembly/assembly_instructions.pdf)

Keep the two volume inserts in their print order. The power insert is the third in the column. Physical fit has yet to be tested.

**1. Seat the nuts**

Press four M3 nuts into the hexagonal pockets on the underside of the rear shell. Support the nuts as you turn the shell pocket-side up.

[Rear shell](https://github.com/oomlout/oomlout_oobb_part_holder_phone_version_5/tree/main/parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/part_1) · [M3 hex nut](https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/hardware_nut_m3)

[![Seat the nuts](assembly/cards/step_01.png)](assembly/cards/step_01.png)

**2. Place the inserts**

Lay the two volume inserts and the opposing power insert into their side channels. Match each retaining flange to its recess and check that the stems slide.

[Volume up insert](https://github.com/oomlout/oomlout_oobb_part_holder_phone_version_5/tree/main/parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/part_3) · [Volume down insert](https://github.com/oomlout/oomlout_oobb_part_holder_phone_version_5/tree/main/parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/part_4) · [Power insert](https://github.com/oomlout/oomlout_oobb_part_holder_phone_version_5/tree/main/parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/part_5)

[![Place the inserts](assembly/cards/step_02.png)](assembly/cards/step_02.png)

**3. Fit the phone**

Lower the bare iPhone 11 screen-up into the rear shell. Align the camera with the rear opening and the Lightning port with the end cutout.

[iPhone 11](https://github.com/oomlout/oomp_phone_version_5/tree/main/parts/phone_ios_iphone_11_64_gb_white_color_apple_a2221)

[![Fit the phone](assembly/cards/step_03.png)](assembly/cards/step_03.png)

**4. Close the holder**

Lower the front bezel over the screen. Align the four countersinks with the rear nuts and keep the button flanges in their channels.

[Front bezel](https://github.com/oomlout/oomlout_oobb_part_holder_phone_version_5/tree/main/parts/oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth/part_2)

[![Close the holder](assembly/cards/step_04.png)](assembly/cards/step_04.png)

**5. Join the shells**

Start all four M3 × 12 mm countersunk screws from the front. Tighten evenly until the halves meet, then check that each button moves freely and the charging plug clears the end wall.

[M3 × 12 countersunk hex screw](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_countersunk_hex_head_black_m3_diameter_12_mm_length)

[![Join the shells](assembly/cards/step_05.png)](assembly/cards/step_05.png)
<!-- oobb-presentation:end -->
