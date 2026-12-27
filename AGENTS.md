# OOBB phone-holder publishing

- Edit the four active models and assembly steps in `working_oomp_populate.py`. Keep fit dimensions in `working_scad_holder_basic.py` and preserve the full OOMP IDs.
- Run `python working.py --slice` for the release build. It populates the records, exports production CAD, builds and slices the editable 3MFs, renders the assembly guides and publishes the READMEs. Use `--filter iphone_6_phone_model` for the iPhone 6 alone.
- Keep one five-piece layout per model. The combined files and print summary live in `output/main/`. Put each design's 3MF and `plates.yaml` beside its STL. The **Parts** section shows the download, printer setup, plate and piece count. Keep source hashes, slicer evidence and the combined MakerWorld draft in YAML.
- Write the model's full illustrated sequence in its part README. Link the assembly viewer to GitHub Pages. The viewer opens on the cover, the printed parts and hardware share page 3, and the workshop sheet sits before the back cover. Keep each guide and its review assets in the part's `assembly/` folder.
- Copy `3dpr.stl` to the matching navigation leaf alongside `oomp_id.txt` and verify it against the production file. Run `python -m unittest discover -s tests` to check the build entry points and geometry contracts.

[Build and editing guide](presentation/README.md) · [Shared print workflow](https://github.com/oomlout/oomlout_oobb_version_5/blob/main/presentation/PRINT_PROJECTS.md)

<!-- workshop:start -->
## OOBB documentation and scenes

Start at [README_AI.md](README_AI.md) and open the matching full ID under `parts/`. Read its inputs before editing. Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy. Keep physical piece numbers stable. Use named lists, explicit append calls and editable kwargs defaults. Run populate, working_oomp and the affected working stages through the project build.

Check camera relief, screen edge, cable access and free movement of each button. Retain the order of the two volume inserts.

Use teal as the primary OOBB plate colour, black second and sunflower yellow third. Never use white for OOBB plates. Show OOBB mounting plates and adapters at real hole centres. Use wood screws with matching cosmetic adapters and caps on wall-mounted tool holders. Check bolt heads, nuts and the full path of moving parts for interference.

Keep real workshop photos first. Show the actual assembly in use in Blender and identify illustrative props. Use sourced OOMP hex bolts for M6, countersunk M3 screws in countersinks and M3 socket caps on flat seats. Keep general plates mechanical. Record model origins and check scale, seating and clearance.

Edit [working_ai.yaml](working_ai.yaml) for prose, links and optional full-ID overrides. Keep geometry in the design records. For shared layout changes edit the [OOBB base templates](https://github.com/oomlout/oomlout_oobb_version_5/tree/main/presentation/workshop/templates) and sync the local copies. Keep project-specific notes outside generated sections.

Install `showcase/requirements.txt`. Refresh with `python working_showcase.py` or add `--render` after a scene edit. Run `python working_showcase.py --check` and test the changed ID's Python example. Publish individual files.
<!-- workshop:end -->
