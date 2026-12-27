"""Generate the project index, part READMEs, navigation and GitHub Pages copies."""
from collections import defaultdict
import hashlib
import html
import json
from pathlib import Path
import shutil
import sys

from PIL import Image
import yaml
from working_catalogue import GITHUB, PAGES, ROOT, records
from working_navigation import relative, sync_stl
import working_fit_section

sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_project_readmes import render_part_print_summary

AI = "This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design."
NOTICE = "AI-generated CAD images and instructions. Errors possible."


def thumb(**kwargs):
    source = kwargs["source"]
    target = kwargs["target"]
    target.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as image:
        image.thumbnail((480,480),Image.Resampling.LANCZOS)
        image.save(target)


def guide_links(page, folder):
    book = folder / "assembly"
    return (f"[Read online]({PAGES}{folder.name}/) · "
            f"[PDF]({relative(page, book/'assembly_instructions.pdf')}?raw=1) · "
            f"[Offline HTML]({relative(page, book/'assembly_instructions.html')}?raw=1) · "
            f"[Parts CSV]({relative(page, book/'parts.csv')})")


def build_notes(page, folder):
    config = relative(page, ROOT/"config/part_details"/folder.name/"working.yaml")
    setup = relative(page, ROOT/"presentation/README.md")
    lines = ["# MR16 softbox regeneration", "", f"Edit the [fit record]({config}) in millimetres. Width and height count 15 mm grid units. "
             "A change to width, height, depth or bulb type needs a matching folder ID and entry in working_oomp_populate.get_softboxes.",
             "", "The publication function declares the inventory, slots and steps. Populate writes parts_source, working_oomp creates the full ID folder and working_scad builds the CAD. "
             "The publication stage builds the printer projects, numbered piece folders, book and catalogue. Edit the source records and rerun the pipeline.",
             "", f"From the repository root with [dependencies installed]({setup}) and Bambu Studio available, run", "",
             "~~~powershell", "python action_make_all.py --no-native --slice", "python working_verify.py --scad --require-slice",
             "python -m unittest discover -s tests", "python action_check_viewers.py", "~~~", "",
             "The two jaws use the same mesh in opposite poses. Keep both entries. The bulb drawing represents the measured rim. "
             "Mesh checks and slicing do not establish physical fit, diffusion or thermal performance. The MakerWorld project summary is archival.", "",
             guide_links(page, folder), ""]
    (page/"README_AI.md").write_text("\n".join(lines), encoding="utf-8")


def part_readme(**kwargs):
    page = kwargs["page"]
    folder = kwargs["folder"]
    leaf = kwargs["leaf"]
    part = kwargs["part"]
    inventory = kwargs["inventory"]
    book = folder/"assembly"
    recipe = part["publication"]
    def link(target):
        return relative(page,target)
    def picture(image, small, alt):
        return f"[![{alt}]({link(small)})]({link(image)})"
    label = recipe["title"]
    thumbs = folder/"thumbnails"
    code = chr(96)
    lines = [f"# {label}", "", NOTICE, "", "## Summary", "", recipe["description"], "", guide_links(page, folder), "", AI, "",
             picture(folder/"3dpr_presentation.png",thumbs/"assembly.png","CAD view of the round MR16 softbox with split collar"), "",
             "## Details", "", f"Full OOMP ID {code}{folder.name}{code}", "",
             f"[Part folder]({link(folder)}/) · [Taxonomy leaf]({link(leaf)}/) · [Complete metadata]({link(folder/'working.yaml')})", "",
             "| Feature | Dimension |", "| --- | --- |",
             f'| Flange | {part["width"]} × {part["height"]} OOBB on 15 mm centres ({part["width"]*15-1} × {part["height"]*15-1} mm) |',
             f'| Light opening | {(part["width"]-2)*15-1} × {(part["height"]-2)*15-1} mm |',
             f'| Overall depth / diffuser | {part["depth"]} mm / {part["sheet_thickness"]} mm |',
             f'| Bulb groove | Ø{part["clearance_diameter"]} mm pocket, Ø{part["clamp_diameter"]} mm shoulders, {part["lip_depth"]} mm bulb lip |',
             f'| Clamp tabs | {part["tab_thickness"]} mm thick at the screw seats |',
             "| Clamp attachment | Two shared M3 × 16 mm countersunk screws through the bulb-end rail holes |",
             "| Jaw print orientation | Place the flat bulb-end face on the bed with the tabs pointing up. |",
             f'| Bulb groove allowance / nominal jaw split | {part["lip_axial_play"]} mm axially / {part["jaw_gap"]} mm |', "",
             picture(folder/"renders/clamp_section.png",thumbs/"clamp_section.png","Sections through the bulb seat and shared joining screw"), "",
             f"[Assembly contact sheet]({link(folder/'renders/assembly_contact_sheet.png')}) · [Parts and fit contact sheet]({link(folder/'renders/parts_contact_sheet.png')}) · [Individual renders]({link(folder/'renders')}/)", "",
             "<details><summary>Full part metadata</summary>", "", code*3+"yaml", (folder/"working.yaml").read_text(encoding="utf-8").strip(), code*3,"","</details>","",
             "## Parts", "", "Print both jaws. They have the same shape and fit opposite sides of the bulb.", "",
             "| Preview | Printed piece | Plate / slot | Material | Files |", "| --- | --- | --- | --- | --- |"]
    for item in inventory.values():
        if not item.get("files"):
            continue
        piece = folder / f"part_{item['index']}"
        image = f'<img src="{link(piece/"3dpr.png")}" width="95" alt="{item["name"]}">'
        lines.append(f'| [{image}]({link(piece)}/) | {item["name"]} [{item["md5_6_alpha"]}]({link(piece)}/) | '
                     f'{item["plate"]} / {item["filament"]} | {item["material"]} | '
                     f'[STL]({link(piece/"3dpr.stl")}) · [OpenSCAD]({link(piece/"3dpr.scad")}) |')
    lines.extend(["", "| Additional item | Qty | Record |", "| --- | ---: | --- |"])
    for item in inventory.values():
        if not item.get("files"):
            lines.append(f'| {item["name"]} | {item["quantity"]} | [{item["md5_6_alpha"]}]({item["identity_source"]}) |')
    design = folder
    lines.extend(["", f"[Combined print STL]({link(folder/'3dpr.stl')}) · [OpenSCAD]({link(folder/'3dpr.scad')}) · [Assembled CAD]({link(folder/'assembly.scad')}) · [Kit 3MF]({link(folder/'working.3mf')})",
                  "", f"[Design printer project]({link(design/'working.3mf')}) · [Plate settings and slice report]({link(design/'plates.yaml')}) · [Parts CSV]({link(book/'parts.csv')})",
                  "", render_part_print_summary(folder, page, ROOT), "", "## Assembly", "", f"[Open the assembly guide]({PAGES}{folder.name}/) · [Download PDF]({link(book/'assembly_instructions.pdf')}?raw=1) · [Download offline HTML]({link(book/'assembly_instructions.html')}?raw=1)",
                  "", "The seam screws seat in countersinks. Each opposite tab or rail has a shallow hex pocket that holds its nut while you tighten the screw. The diffuser screws seat in the horn flange and the washers spread the load on the sheet.",
                  "", "Print the horns flange-down, the jaws on their flat bulb-end faces and the translucent diffuser flat. The supplied P1S plate has supports turned off. Check the bulb rim against the stated dimensions. Physical fit and thermal performance have yet to be tested.", ""])
    for number, step in enumerate(recipe["steps"],1):
        key = f"step_{number:02d}.png"
        needed = " · ".join(f'{qty} × [{inventory[key]["name"]}]({inventory[key]["identity_source"]})'
                            for key, qty in step["loose_parts"].items())
        lines.extend([f'{number}. **{step["title"]}.** {step["action"]}', "",
                      "   "+needed, "", "   "+picture(book/"cards"/key,thumbs/key,"CAD assembly step "+str(number)), ""])
    (page/"README.md").write_text("\n".join(lines), encoding="utf-8")


def main(**kwargs):
    entries = list(records())
    catalogue = []
    version_rows = []
    guide_rows = []
    nav = defaultdict(set)
    pages = []
    for folder, part in entries:
        book = folder/"assembly"
        publication = part["publication"]
        manifest = json.loads((book/"assembly_manifest.json").read_bytes())
        leaf = sync_stl(folder=folder, part=part)
        if (folder/"3dpr.stl").read_bytes() != (leaf/"3dpr.stl").read_bytes():
            raise ValueError("Navigation print differs from canonical STL")
        thing = yaml.safe_load((folder/"thing.yaml").read_bytes())["thing"]
        working_fit_section.main(folder=folder, part=part, poses=thing["assembly_poses"], hardware=thing["clamp_hardware"])
        thumbnails = folder/"thumbnails"
        shutil.copyfile(folder/"renders/bulb_side.png",folder/"3dpr_presentation.png")
        thumb(source=folder/"3dpr_presentation.png",target=thumbnails/"assembly.png")
        thumb(source=folder/"renders/clamp_section.png",target=thumbnails/"clamp_section.png")
        for image in sorted((book/"cards").glob("step_*.png")):
            thumb(source=image,target=thumbnails/image.name)
        for directory in (folder, leaf):
            part_readme(folder=folder,page=directory,leaf=leaf,part=part,inventory=manifest["parts"])
        build_notes(folder, folder)
        parent = leaf
        while parent != ROOT/"navigation_oobb":
            nav[parent.parent].add(parent)
            parent = parent.parent
        dest = ROOT/"docs"/folder.name
        dest.mkdir(exist_ok=True,parents=True)
        shutil.copyfile(book/"assembly_instructions.html",dest/"index.html")
        ref = folder.relative_to(ROOT).as_posix()
        title = publication["title"]
        tag = part["bulb_type"].replace("_"," ").upper()
        pdf = f"{GITHUB}/raw/refs/heads/main/{ref}/assembly/assembly_instructions.pdf"
        reader = PAGES+folder.name+"/"
        details = f'{part["width"]} × {part["height"]} OOBB, {part["depth"]} mm deep. Split circular clamp secured through the horn joining holes.'
        version_rows.append(f'| [![CAD of {title}]({ref}/thumbnails/assembly.png)]({ref}/) | {tag}. {details} | [Design files]({ref}/) | [Read online]({reader}) | [Download PDF]({pdf}) |')
        guide_rows.append(f'| [{tag}]({ref}/) | [Open illustrated guide]({reader}) | [Download A4 booklet]({pdf}) |')
        pages.append(f'<li><a href="{folder.name}/">{html.escape(title)} · {html.escape(details)}</a></li>')
        catalogue.append(dict(id=folder.name,title=title,part=ref,viewer=reader,pdf=pdf,
                              navigation=leaf.relative_to(ROOT).as_posix(),sha256=hashlib.sha256((folder/"3dpr.stl").read_bytes()).hexdigest()))
    for directory, children in nav.items():
        lines = [f"# {directory.name.replace('_',' ')}", ""]
        for child in sorted(children):
            target = child
            if (child/"oomp_id.txt").is_file():
                target = ROOT/"parts"/(child/"oomp_id.txt").read_text().strip()
            lines.append(f"- [{child.name.replace('_',' ')}]({relative(directory,target)}/)")
        (directory/"README.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    build_notes(ROOT, entries[0][0])
    active = entries[0][1]["publication"]
    readme = ["# MR16 LED bulb softbox", "", active["description"], "", guide_links(ROOT, entries[0][0]), "",
              active["credit"]+" The flange and hole pattern use the [OOBB system](https://github.com/oomlout/oomlout_oobb_version_5) by [oomlout](https://github.com/oomlout).",
              "", AI, "", NOTICE, "", "## Versions", "", "| CAD view | Version and fit | Part folder | HTML guide | Printable PDF |",
              "| --- | --- | --- | --- | --- |", *version_rows, "",
              "## 3D Print", "", "Print one complete five-piece kit. The plate contains two horn halves, two flat-printing jaws and one flat diffuser. Load translucent material for the sheet.",
              "", "[Combined printer project](output/main/) · [Download P1S 3MF](output/main/working.3mf?raw=1) · [Plate inventory and slice validation](output/main/plates.yaml)",
              "", "Each design also has its own printer files under "+chr(96)+"parts/<part-id>/"+chr(96)+". The part folder links the individual STLs, clamp section and render contact sheets.",
              "", "## Regeneration", "", "Edit [fit dimensions](config/part_details/) or change the hardware and steps in [populate](working_oomp_populate.py) and run "+chr(96)+"python action_make_all.py"+chr(96)+" from the project root. [Build setup](presentation/) · [Regeneration notes](README_AI.md) · [OOBB navigation](navigation_oobb/)",
              "", "## Assembly", "", "The guide shows the hardware, the shared clamp screws and the bolted diffuser. Physical fit and thermal performance remain untested.",
              "", "| Design | Hosted guide | PDF |", "| --- | --- | --- |", *guide_rows, ""]
    (ROOT/"README.md").write_text("\n".join(readme), encoding="utf-8")
    (ROOT/"presentation/catalogue.json").write_text(json.dumps(catalogue,indent=2)+"\n",encoding="utf-8")
    (ROOT/"docs/.nojekyll").touch()
    (ROOT/"docs/index.html").write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>OOBB softbox guides</title><main><h1>OOBB softbox assembly guides</h1><ul>'+"".join(pages)+'</ul></main></html>',encoding="utf-8")


if __name__ == "__main__":
    main()

