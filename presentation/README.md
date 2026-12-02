# Regenerating the MR16 softbox

The production geometry and assembly steps come from [populate](../working_oomp_populate.py). Its OOBB width and height use a 15 mm grid. Depth, clamp fit and all axial dimensions use millimetres. The bulb style identifies the fit in the catalogue. Five STL instances make one kit.

## Build

Use Python 3.12, OpenSCAD with binary STL and PNG export, and Blender with Cycles and the STL importer. Add both executables to PATH. Make the shared [OOBB CAD library](https://github.com/oomlout/oomlout_oobb_version_5) and [OOMP metadata library](https://github.com/oomlout/oomlout_oomp_version_5) importable. For example, with both checkouts next to this repository in PowerShell:

```powershell
$env:PYTHONPATH = (Resolve-Path ../oomlout_oobb_version_5).Path + ";" + (Resolve-Path ../oomlout_oomp_version_5).Path + ";" + $env:PYTHONPATH
python -m pip install -r requirements.txt
python action_make_all.py
python -m unittest discover -s tests
```

Populate writes the active specifications under `parts_source/`. The OOMP stage materializes the part records. OpenSCAD exports the separate printable pieces and arranged plate. Blender uses the exported STLs and their assembly poses for the studio views, contact sheets, inventory images and cumulative assembly steps. A dimensioned section intersects the jaw and horn meshes. The bulb illustration uses the specified rim and neck.

## Printer projects

The P1S project has separate editable objects for the two horn halves, two identical side-printable jaws and translucent diffuser. Use black for the jaws, teal for the horn and translucent filament for the diffuser. Slicing is automatic during make-all when Bambu Studio is available. Set `BAMBU_STUDIO_EXE` if it is installed outside the default Windows location or PATH. Running `python working_3mf.py --slice` explicitly rebuilds and verifies the combined and per-design files. Their neighbouring `plates.yaml` files record archive hashes, source mesh hashes, selected filaments, object counts, G-code sizes and slicer warnings.

## Book, images and hosting

Run `python working_renders.py` to rebuild the studio images. Run `python working_assembly.py` for the A4 PDF, offline reader, page and panel PNGs, CSV inventory, editable Blender scene and validation report. Run `python working_readmes.py` to refresh the section drawing, thumbnails, Markdown, taxonomy and hosted copies after those files exist. The page and panel layout and logo come from the [OOBB publishing workflow](https://github.com/oomlout/oomlout_oobb_version_5/tree/main/presentation). Hardware counts include the face fasteners and clamp screws. On 2 December 2026 all four OOMP short-code pages named the matching hardware. Their downstream oomlout.com destinations returned HTTP 404. The part README and page 2 of the guide link directly to the four verified GitHub catalogue records.

GitHub Pages serves `docs/` from `main`. Each guide embeds its pages and link targets, opens at steps 1–4, and works offline after download. The MakerWorld data under `output/project_summary/` is a local listing draft.

AI-generated CAD images and instructions. Errors possible. The print files and virtual fits were checked digitally. Physical assembly, light diffusion and operating temperatures have yet to be tested.

