# OOBB phone-holder publishing

- Edit the four active models and assembly steps in `working_oomp_populate.py`. Keep fit dimensions in `working_scad_holder_basic.py` and preserve the full OOMP IDs.
- Run `python working.py --slice` for the release build. It populates the records, exports production CAD, builds and slices the editable 3MFs, renders the assembly guides and publishes the READMEs. Use `--filter iphone_6_phone_model` for the iPhone 6 alone.
- Keep one five-piece layout per model. The combined files and print summary live in `output/main/`. Put each design's 3MF and `plates.yaml` beside its STL. The **Parts** section shows the download, printer setup, plate and piece count. Keep source hashes, slicer evidence and the combined MakerWorld draft in YAML.
- Write the model's full illustrated sequence in its part README. Link the assembly viewer to GitHub Pages. The viewer opens on the cover, the printed parts and hardware share page 3, and the workshop sheet sits before the back cover. Keep each guide and its review assets in the part's `assembly/` folder.
- Copy `3dpr.stl` to the matching navigation leaf alongside `oomp_id.txt` and verify it against the production file. Run `python -m unittest discover -s tests` to check the build entry points and geometry contracts.

[Build and editing guide](presentation/README.md) · [Shared print workflow](https://github.com/oomlout/oomlout_oobb_version_5/blob/main/presentation/PRINT_PROJECTS.md)
