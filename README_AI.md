# MR16 softbox regeneration

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/README.md) · [Part notes](parts/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/README_AI.md) · [Edit inputs](config/part_details/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/working.yaml) · [Resolved record](parts/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/working.yaml) · [Populated record](parts_source/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/working.yaml)

Full ID `oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1`

Input | Value
---|---
`width` | `7`
`height` | `7`
`depth` | `72`
`bulb_type` | `mr16_version_1`
`clearance_diameter` | `51`
`clamp_diameter` | `47`
`lip_depth` | `2`
`sheet_thickness` | `0.5`
`tab_thickness` | `3`
`tab_pocket_clearance` | `0.25`
`neck_end_clearance` | `0.3`
`rail_nut_recess` | `1.6`
`shoulder_land` | `0.25`
`jaw_gap` | `0`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1"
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

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy. See [the build entry point](action_make_all.py) for downstream stages. The project publisher also updates related records.

**Check the result** — Compare the two horn halves, clamp diameter and diffuser thickness against the input. Check the mounting and heat exposure separately. Measure the lamp rim and lip before making the clamp. Check the clearance between the light source, printed material and sheet.

[Layout SCAD](parts/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/3dpr.scad) · [Layout STL](parts/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/3dpr.stl) · [Printer project](parts/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/working.3mf) · [Plate assignments](parts/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/plates.yaml) · [Assembly PDF](parts/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/assembly/assembly_instructions.pdf) · [First of 5 indexed pieces](parts/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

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
