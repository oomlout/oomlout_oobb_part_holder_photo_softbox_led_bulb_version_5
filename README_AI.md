# MR16 softbox regeneration

Edit the [fit record](config/part_details/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/working.yaml) in millimetres. Width and height count 15 mm grid units. A change to width, height, depth or bulb type needs a matching folder ID and entry in working_oomp_populate.get_softboxes.

The publication function declares the inventory, slots and steps. Populate writes parts_source, working_oomp creates the full ID folder and working_scad builds the CAD. The publication stage builds the printer projects, numbered piece folders, book and catalogue. Edit the source records and rerun the pipeline.

From the repository root with [dependencies installed](presentation/README.md) and Bambu Studio available, run

~~~powershell
python action_make_all.py --no-native --slice
python working_verify.py --scad --require-slice
python -m unittest discover -s tests
python action_check_viewers.py
~~~

The two jaws use the same mesh in opposite poses. Keep both entries. The bulb drawing represents the measured rim. Mesh checks and slicing do not establish physical fit, diffusion or thermal performance. The MakerWorld project summary is archival.

[Read online](https://oomlout.github.io/oomlout_oobb_part_holder_photo_softbox_led_bulb_version_5/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/) · [PDF](parts/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/assembly/assembly_instructions.pdf?raw=1) · [Offline HTML](parts/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/assembly/assembly_instructions.html?raw=1) · [Parts CSV](parts/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/assembly/parts.csv)
