# Regenerating the MR16 softbox

[Populate](../working_oomp_populate.py) declares the kit, hardware and assembly steps. Edit dimensions in the [fit record](../config/part_details/oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1/working.yaml). Its OOBB width and height use a 15 mm grid. Depth, clamp fit and all axial dimensions use millimetres. The bulb style identifies the fit in the catalogue. Five STL instances make one kit.

## Build

Use Python 3.12, OpenSCAD with binary STL and PNG export, and Blender with Cycles and the STL importer. Add both executables to PATH. Make the shared [OOBB CAD library](https://github.com/oomlout/oomlout_oobb_version_5) and [OOMP metadata library](https://github.com/oomlout/oomlout_oomp_version_5) importable. For example, with both checkouts next to this repository in PowerShell, run the following commands.

```powershell
$env:PYTHONPATH = (Resolve-Path ../oomlout_oobb_version_5).Path + ";" + (Resolve-Path ../oomlout_oomp_version_5).Path + ";" + $env:PYTHONPATH
python -m pip install -r requirements.txt
python -m playwright install chromium
python action_make_all.py --no-native
python working_verify.py --scad
python action_check_viewers.py
python -m unittest discover -s tests
```

Use `--slice` with Bambu Studio to require slicing, then add `--require-slice` to the verifier. The softbox uses the OpenSCAD backend. Each print has a separate folder with its own STL, SCAD, image and record. Pieces 1 and 2 are the horn halves, 3 and 4 are identical jaws in opposite poses, and 5 is the diffuser. The two jaws use separate codes so that the parts list and slicer agree.

Populate writes the active specifications under `parts_source/`. The OOMP stage materializes the part records. OpenSCAD exports the separate printable pieces and arranged plate. Blender uses the exported STLs and their assembly poses for the studio views, contact sheets, inventory images and cumulative assembly steps. A dimensioned section intersects the jaw and horn meshes. The bulb illustration uses the specified rim and neck.

## Printer projects

The P1S project has separate editable objects for the two horn halves, two identical jaws with flat bulb-end faces and translucent diffuser. Use black for the jaws, teal for the horn and translucent filament for the diffuser. Slicing is automatic during make-all when Bambu Studio is available. Set `BAMBU_STUDIO_EXE` if it is installed outside the default Windows location or PATH. Running `python working_3mf.py --slice` explicitly rebuilds and verifies the combined and per-design files. The combined files live in `output/main/`. Each design has its own files in `parts/<part-id>/`. Their neighbouring `plates.yaml` files record archive hashes, source mesh hashes, selected filaments, object counts, G-code sizes and slicer warnings.

## Book, images and hosting

Run `python working_renders.py` to rebuild the studio images. Run `python working_assembly.py` for the A4 PDF, offline reader, page and panel PNGs, CSV inventory, editable Blender scene and validation report. Run `python working_readmes.py` to refresh the section drawing, thumbnails, Markdown, taxonomy and hosted copies after those files exist. The page and panel layout and logo come from the [OOBB publishing workflow](https://github.com/oomlout/oomlout_oobb_version_5/tree/main/presentation). Hardware counts include the face fasteners and clamp screws. The part README and page 2 of the guide link directly to the four verified GitHub catalogue records.

GitHub Pages serves `docs/` from `main`. Each guide embeds the PDF, CSV, pages and link targets, opens on the cover, and works offline after download. The older MakerWorld data under `output/project_summary/` is retained as a reference.

AI-generated CAD images and instructions. Errors possible. The print files and virtual fits were checked digitally. Physical assembly, light diffusion and operating temperatures have yet to be tested.

