"""Build the illustrated assembly book from the printable meshes and populate BOM."""
import argparse
from collections import Counter
import csv
import hashlib
import json
import os
import shutil
import subprocess

import yaml
import working_pieces
from oomp_labels import printed_codes, digest_for
from working_catalogue import ROOT, REPO, GITHUB, PAGES, records
from presentation import assembly_booklet, assembly_viewer


def build(**kwargs):
    folder = kwargs["folder"]
    part = kwargs["part"]
    blender = kwargs.get("blender") or os.environ.get("BLENDER_EXE") or shutil.which("blender")
    output = ROOT / "build" / folder.name / "assembly"
    raw = output / "render/raw"
    assembly = folder / "assembly"
    raw.mkdir(parents=True, exist_ok=True)
    assembly.mkdir(exist_ok=True)
    thing = yaml.safe_load((folder / "thing.yaml").read_bytes())["thing"]
    recipe = part["publication"]
    hardware = json.loads((ROOT / "source_file/assembly/hardware.json").read_bytes())
    inventory = {}
    printed = []
    views = []
    eye = [1.1, -1.65, 1.1]
    for spec in recipe["inventory"]:
        item = dict(spec)
        key = item["key"]
        if item.get("files"):
            printed.append(key)
        else:
            if item.get("catalogue"):
                record = hardware[item["id"]]
                if record["catalogue"] != item["catalogue"] or record["md5"] != digest_for(item["id"]):
                    raise ValueError(f"Check the OOMP record for {key}")
                item["identity_source"] = f"https://github.com/oomlout/{item['catalogue']}/tree/main/parts/{item['id']}"
            else:
                reference = assembly / item["id"]
                reference.mkdir(exist_ok=True)
                (reference / "README.md").write_text(
                    f"# MR16 bulb reference\n\nThe illustration shows the rim and neck only. "
                    f"The jaws have a {part['clearance_diameter']:g} mm pocket and {part['clamp_diameter']:g} mm shoulders "
                    f"for a {part['lip_depth']:g} mm lip. This project-local reference identifies the fit. "
                    "Supply a bulb separately. Physical fit and thermal performance are untested.\n", encoding="utf-8")
                record = item
                item["identity_source"] = f"{GITHUB}/tree/main/parts/{folder.name}/assembly/{item['id']}"
            item["md5"] = digest_for(item["id"])
            code, phrase = printed_codes(record)
            item.update(md5_6_alpha=code, short_label="oom.lt/a/"+code,
                        short_url="https://oom.lt/a/"+code, bip_url="https://oom.lt/bip/"+phrase)
        inventory[key] = item
        views.append(dict(name="part_"+key, single=key, show="book", pose=0, eye=eye, expected={key:1}))
    groups = []
    counts = Counter()
    steps = []
    for number, spec in enumerate(recipe["steps"], 1):
        step = dict(spec, number=number, key=f"step_{number:02d}")
        steps.append(step)
        groups.extend(step["add"])
        counts.update(step["loose_parts"])
        views.append(dict(name=step["key"], show="book", groups=list(groups), expected=dict(counts),
                          add=step["add"], lift=step.get("lift", {}), travel=step.get("travel", 0),
                          eye=step.get("eye", eye), pose=step.get("pose", 0)))
    quantities = {k: v["quantity"] for k, v in inventory.items()}
    if counts != Counter(quantities):
        raise ValueError("Assembly step quantities differ from populate inventory")
    views.append(dict(name="book_cover", show="book", groups=groups, expected=quantities, pose=0, eye=eye))
    scene_file = assembly / "softbox.blend"
    job = dict(book=True, part_folder=str(folder), output=str(raw), details=thing["oobb_details"], views=views,
               assembly_poses=thing["assembly_poses"], clamp_hardware=thing["clamp_hardware"], face_hardware=thing["face_hardware"],
               scene_path=str(scene_file), studio=dict(resolution=[1120,800], samples=16))
    # Recompose the booklet without ray tracing again when CAD, views and renderer are identical.
    renderer = ROOT / "working_render_scene.py"
    key_hash = hashlib.sha256(json.dumps(job, sort_keys=True).encode() + renderer.read_bytes())
    for name in thing["print_pieces"]:
        key_hash.update((folder/(name+".stl")).read_bytes())
    stamp = output / "render.sha256"
    paths = [scene_file] + [raw / (v["name"] + ".png") for v in views]
    def signature():
        return dict(key=key_hash.hexdigest(), images={p.name:working_pieces.digest(p) for p in paths})
    if (not stamp.is_file() or not all(p.is_file() for p in paths)
            or stamp.read_text() != json.dumps(signature())):
        if not blender:
            raise RuntimeError("Set BLENDER_EXE or add Blender to PATH")
        job_path = output / "scene.json"
        job_path.write_text(json.dumps(job), encoding="utf-8")
        with (output/"blender.log").open("w") as log:
            result = subprocess.run([blender, "--background", "--factory-startup", "--python-exit-code", "1",
                                     "--python", str(renderer), "--", str(job_path)], stdout=log, stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(f"See {output / 'blender.log'}")
        stamp.write_text(json.dumps(signature()))
    working_pieces.publish(folder=folder, part=part, raw=raw, inventory=inventory, steps=steps)
    for key, item in inventory.items():
        item["steps"] = [s["number"] for s in steps if key in s["loose_parts"]]
        item["step"] = item["steps"][0]
    style = dict(page_mm=[297,210], columns=2, rows=2, margin_mm=6, gutter_mm=4, border="000000",
                 border_radius_mm=3, border_width_pt=3, component_border_width_pt=1.1, thumbnail_height_mm=8.5,
                 quantity_shift_mm=1, font_body_pt=7, font_code_pt=6.4, font_url_prefix_pt=4.8, quantity_pt=5.8)
    catalogue_links = [
        f'<a href="{item["identity_source"]}"><u>{item["name"]}</u></a>'
        for item in inventory.values() if item.get("catalogue")
    ]
    book = dict(cover_title=recipe["title"], cover_subtitle=f'{part["width"]} × {part["height"]} OOBB grid / {part["depth"]} mm deep',
                project_name=REPO, project_url=GITHUB, parts_title="Parts",
                viewer_url=f"{PAGES}{folder.name}/", holder_url=f"{GITHUB}/tree/main/parts/{folder.name}",
                logo_svg="source_file/assembly/oomlout-LOGO-unshaded-vector.svg",
                logo_symbol_subpaths=3, details_title="Print and assembly",
                details=["Print the horn halves flange-down, the two jaws flat on their bulb-end faces and the translucent sheet flat.",
                         *[step["action"] for step in steps],
                         "The bulb illustration shows its measured rim. Physical print, fit and thermal performance remain untested.",
                         "Hardware catalogue records: " + " · ".join(catalogue_links),
                         "AI-generated CAD images and instructions. Errors possible."],
                summary_title="Printed pieces", hardware_title="Bulb and hardware", summary_view="book_cover",
                signature_pages=4, summary_step=True, viewer_layout="a4-landscape-four-step")
    data = dict(source_hashes=working_pieces.source_hashes(folder), configuration_title=recipe["title"], style=style, book=book, parts=inventory, steps=steps,
                printed_keys=printed, physical_item_count=sum(quantities.values()),
                print_layout_sha256=hashlib.sha256((folder/"3dpr.stl").read_bytes()).hexdigest())
    assembly_booklet.publish(output=output, data=data)
    assembly_booklet.review_outputs(output=output, data=data)
    with (output/"parts.csv").open("w", encoding="utf-8", newline="") as handle:
        fields = ["key","name","quantity","id","md5","md5_6_alpha","short_url","identity_source",
                  "index","plate","filament","material","step","steps","bip_url","md5_url","oomp_url"]
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        for item in inventory.values():
            writer.writerow(dict(item, steps=" ".join(str(i) for i in item["steps"])))
    assembly_viewer.publish(output=output, data=data)
    for name in ("assembly_instructions.pdf", "assembly_instructions.html", "assembly_manifest.json", "contact_sheet.png", "validation.json", "parts.csv"):
        shutil.copyfile(output/name, assembly/name)
    for directory in ("pages", "cards"):
        target = assembly/directory
        shutil.copytree(output/directory, target, dirs_exist_ok=True)
        pattern = "step_*.png" if directory == "cards" else "page_*.png"
        for previous in target.glob(pattern):
            if not (output/directory/previous.name).exists():
                previous.unlink()


def main(**kwargs):
    selected = kwargs.get("filter", "")
    for folder, part in records(filter=selected):
        build(folder=folder, part=part, blender=kwargs.get("blender"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    main(**vars(parser.parse_args()))

