# Build and edit the OOBB phone holders

From the project directory, run `python working.py --slice` to rebuild all four holders and validate the 3MFs in Bambu Studio. Use `python working.py --filter iphone_6_phone_model` for the iPhone 6 alone. A filter matches a substring of the full part ID. The suffix distinguishes the 6 from the 6s and 6s Plus.

## Build environment

Use Python 3.11 or later. Make the [OOBB v5](https://github.com/oomlout/oomlout_oobb_version_5) and [OOMP v5](https://github.com/oomlout/oomlout_oomp_version_5) libraries importable, with their dependencies installed. The phone build additionally uses PyYAML, Jinja2, NumPy, trimesh, manifold3d, SciPy, Pillow, ReportLab, svglib and PyMuPDF. Put an OpenSCAD executable with the Manifold backend on PATH. Put Blender on PATH, set `BLENDER_EXE`, or use a standard Windows Blender Foundation installation.

Install the print-writer dependencies with `python -m pip install -r components/print_profiles/requirements.txt`. Set `BAMBU_STUDIO_EXE` when Bambu Studio is installed outside its usual location.

## Editable inputs

- The [active model list](../working_oomp_populate.py) loads [four full-ID records](../config/part_details/). Edit model details and numbered pieces there. Preserve an existing ID when changing assembly instructions or fit parameters. Taxonomy dimensions form part of the ID.
- Edit the labelled dimensions in [PHONE_MODELS](../working_scad_holder_basic.py). Length, width, thickness and control locations are in millimetres. Positive X points toward the top of the phone, positive Z toward the screen. Each profile includes the original source notes and the approximations used for its rounded edges.
- The holder recipe fixes the shell's outside corner radius at the original 5 mm and uses the same radius when checking mounting-hole clearance.
- Edit hardware quantities, step wording, illustration offsets and page style in `define_assembly` in the populate file. After changing the stock screw size or shell depth, update the hardware record and illustration mesh to match. The original designs use M3 × 12 mm screws.
- Store a part-specific metadata override in `parts/<id>/working_manual.yaml`. For geometry overrides, provide the full `oobb_details` mapping or edit the populate recipe.

## Rebuild by stage

```powershell
python working_populate.py
python working_oomp.py
python working_scad.py
python working_action.py
```

Populate writes `parts_source/<id>/working.yaml`. OOMP reads that record, resolves the ID and writes the canonical metadata and SVG label. The SCAD stage reads the canonical record and draws the two shells and three loose inserts. It produces the print layout, the assembled SCAD, the STL, the layout PNG and the component tree. To regenerate just the metadata and SCAD sources, run `python action_make_scad_no_stl.py`.

The final stage makes one editable plate per phone model from the five printed solids. The shells and button inserts retain the production orientation and the single-filament preset. The combined files and readable print summary live in `output/main/`. Each `parts/<id>/` contains its own `working.3mf` and `plates.yaml`. The part README shows the download, printer setup and plate choice. The YAML keeps source hashes, filament assignments and slice results. Run `python working_3mf.py --slice` to refresh the print projects and their READMEs from existing production STLs. [Print summary](../output/main/README.md)

The assembly build reverses the print transforms, places the dimensional handset and hardware, and renders the steps in Blender. Each part carries the PDF, self-contained HTML, parts list, illustrated steps and validation results. The GitHub Pages viewer opens on the cover. Printed pieces and hardware share page 3, the instructions use four panels per page, and Build notes precedes the back cover. Print the PDF as A4 landscape or apply booklet imposition for a folded copy. Render intermediates live in the ignored `build/` directory.

Navigation keeps the original taxonomy paths and a byte-identical production STL beside each leaf's OOMP ID. Run `python -m unittest discover -s tests` to check the build entry points and geometry contracts.

The [numbered piece publisher](../working_pieces.py) extracts each solid from the print layout and generates its standalone OpenSCAD from the matching component group. See the [release checks](../README_AI.md) for independent compilation and browser tests.

## Illustration sources

The handset envelope uses a local copy of the OOMP phone project's `phone_body.scad.j2` template with this holder's phone profile. The generic illustrated handset identifies the model and control positions. Storage capacity and finish of the example OOMP handset do not determine holder fit. The fastener illustration meshes come from the [OOBB wave-drive assembly](https://github.com/oomlout/oomlout_oobb_part_motor_gearbox_wave_drive_version_5). The booklet layout and viewer follow the [OOBB assembly guide](https://github.com/oomlout/oomlout_oobb_version_5/blob/main/ASSEMBLY_INSTRUCTIONS_GUIDE.md).

The build checks that each print layout contains five closed solids, measures the seated handset's overlap with each solid using manifold3d, checks that every inventory item enters the assembly once and verifies the A4 page grid. The assembly manifest records the overlap volumes in cubic millimetres. Physical fit and printed button travel still need a hardware check.

The iPhone 11 rear camera opening includes a local relief for its rounded camera envelope. It resolves an interference present in the OneDrive layout. The other three holders retain their original print geometry.
