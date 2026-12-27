# Rebuild the phone holders

Run from the repository root with the [build dependencies](presentation/README.md). The source catalogue uses one [record per full ID](config/part_details/). Keep the four active IDs and assembly actions in [working_oomp_populate.py](working_oomp_populate.py) and edit the handset measurements in [working_scad_holder_basic.py](working_scad_holder_basic.py).

- Run `python working.py --slice` for the release. This runs working_populate, working_oomp, OpenSCAD, 3MF packaging and slicing, Blender, individual print publication, assembly books and navigation.
- Use `python working.py --filter iphone_6_phone_model` for the iPhone 6 alone. Run the full build before publishing the combined collection.
- Run `python -m unittest discover -s tests` and `python working_verify.py --scad`. For browser checks install Playwright and Chromium, then run `python action_check_viewers.py`. After deployment run `python action_check_viewers.py --live`.

## Print and fit checks

Keep the five numbers stable. P1 is the rear shell, P2 the front bezel, P3 volume up, P4 volume down and P5 power. Individual files are centred on the bed. Each piece record stores its offset in the complete print layout. Blender regenerates a set when an input mesh, scene, renderer or cached image changes.

Check the assembly manifest for intersections with the handset envelope. The iPhone 11 camera relief and omitted grid position are intentional. A zero-volume intersection does not establish physical button travel or case fit. Use a bare phone for the bench test.
