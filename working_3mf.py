"""Build and optionally slice the editable five-piece P1S printer projects."""
import argparse
import json
from pathlib import Path
import shutil
import sys
from zipfile import ZipFile

import trimesh
import yaml
from working_catalogue import ROOT, records

sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_projects import publish_print_projects, slice_print_projects
from project_summary import SummaryPlate


def printer_template(**kwargs):
    source = ROOT / "source_file/print_profiles/default.3mf"
    dest = source.with_name("softbox.3mf")
    with ZipFile(source) as original, ZipFile(dest.with_suffix(".tmp"), "w") as output:
        for member in original.infolist():
            content = original.read(member)
            if member.filename == "Metadata/project_settings.config":
                settings = json.loads(content)
                settings["filament_colour"][2] = "#F4F3EC"
                settings["enable_support"] = "0"
                settings["wipe_tower_x"] = ["201"]
                settings["wipe_tower_y"] = ["179"]
                content = json.dumps(settings, ensure_ascii=False, indent=4).encode()
            output.writestr(member, content)
    dest.with_suffix(".tmp").replace(dest)
    return dest


def main(**kwargs):
    selected = kwargs.get("filter", "")
    slice_profiles = kwargs.get("slice_profiles", False)
    plates = []
    template = printer_template()
    for folder, part in records(filter=selected):
        thing = yaml.safe_load((folder / "thing.yaml").read_bytes())["thing"]
        pieces, sources, slots = [], [], []
        for item in part["publication"]["inventory"]:
            files = item.get("files", [])
            if not files:
                continue
            if len(files) != item["quantity"]:
                raise ValueError("Printable inventory mismatch: " + item["name"])
            for number, name in enumerate(files, 1):
                source = folder / (name + ".stl")
                mesh = trimesh.load_mesh(source)
                mesh.apply_translation(thing["print_layout"][name])
                pieces.append((item["name"] if len(files) == 1 else f'{item["name"]} {number}', mesh))
                sources.append(source.relative_to(ROOT).as_posix())
                slots.append(3 if name == "diffuser" else 1 if name.startswith("clamp_") else 2)
        plates.append(SummaryPlate(folder.name, f'MR16 {part["width"]}x{part["height"]} softbox', pieces, sources,
                      "Print the horns flange-down, the jaws on their flat bulb-end faces and the sheet flat. Load translucent PLA in slot 3.",
                      filaments=slots, keep_layout=True))
    indexes = publish_print_projects(plates=plates, repo_root=ROOT, title="MR16 LED bulb softbox",
                                     template=template, full_catalogue=not selected)
    if slice_profiles:
        slice_print_projects(indexes)
    for index in indexes:
        if index.parent.name.endswith("_main"):
            part_id = index.parent.name.removesuffix("_main")
            shutil.copyfile(index.parent/"working.3mf", ROOT/"parts"/part_id/"working.3mf")
    if not selected:
        summary = ROOT/"output/project_summary"
        summary.mkdir(exist_ok=True)
        for filename in ("working.3mf", "plates.yaml"):
            shutil.copyfile(ROOT/"output/main"/filename, summary/filename)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", dest="slice_profiles", action="store_true")
    main(**vars(parser.parse_args()))
