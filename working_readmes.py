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
    lines = [f"# {label}", "", NOTICE, "", "## Summary", "", recipe["description"], "", AI, "",
             picture(folder/"3dpr_presentation.png",thumbs/"assembly.png","CAD view of the round MR16 softbox with split collar"), "",
             "## Details", "", f"Full OOMP ID {code}{folder.name}{code}", "",
             f"[Part folder]({link(folder)}/) Â· [Taxonomy leaf]({link(leaf)}/) Â· [Complete metadata]({link(folder/'working.yaml')})", "",
             "| Feature | Dimension |", "| --- | --- |",
             f'| Flange | {part["width"]} Ã— {part["height"]} OOBB on 15 mm centres ({part["width"]*15-1} Ã— {part["height"]*15-1} mm) |',
             f'| Light opening | {(part["width"]-2)*15-1} Ã— {(part["height"]-2)*15-1} mm |',
             f'| Overall depth / diffuser | {part["depth"]} mm / {part["sheet_thickness"]} mm |',
             f'| Bulb groove | Ã˜{part["clearance_diameter"]} mm pocket, Ã˜{part["clamp_diameter"]} mm shoulders, {part["lip_depth"]} mm bulb lip |',
             f'| Clamp tabs | {part["tab_thickness"]} mm thick at the screw seats |',
             "| Clamp attachment | Two shared M3 Ã— 16 mm countersunk screws through the bulb-end rail holes |",
             "| Jaw print orientation | Place the flat bulb-end face on the bed with the tabs pointing up. |",
             f'| Bulb groove allowance / nominal jaw split | {part["lip_axial_play"]} mm axially / {part["jaw_gap"]} mm |', "",
             picture(folder/"renders/clamp_section.png",thumbs/"clamp_section.png","Sections through the bulb seat and shared joining screw"), "",
             f"[Assembly contact sheet]({link(folder/'renders/assembly_contact_sheet.png')}) Â· [Parts and fit contact sheet]({link(folder/'renders/parts_contact_sheet.png')}) Â· [Individual renders]({link(folder/'renders')}/)", "",
             "<details><summary>Full part metadata</summary>", "", code*3+"yaml", (folder/"working.yaml").read_text(encoding="utf-8").strip(), code*3,"","</details>","",
             "## Parts", "", "Quantities are for one complete softbox.", "", "| Item | Qty | File or catalogue record |", "| --- | ---: | --- |"]
    for item in inventory.values():
        if item.get("files"):
            source = " Â· ".join(f"[{name}.stl]({link(folder/(name+'.stl'))})" for name in item["files"])
        elif item.get("catalogue"):
            source = f"[OOMP record]({item['identity_source']}) Â· {item['md5_6_alpha']}"
        else:
            source = "Supply a bulb matching the rim dimensions above."
        lines.append(f'| {item["name"]} | {item["quantity"]} | {source} |')
    design = folder
    lines.extend(["", f"[Combined print STL]({link(folder/'3dpr.stl')}) Â· [OpenSCAD]({link(folder/'3dpr.scad')}) Â· [Assembled CAD]({link(folder/'assembly.scad')}) Â· [Kit 3MF]({link(folder/'working.3mf')})",
                  "", f"[Design printer project]({link(design/'working.3mf')}) Â· [Plate settings and slice report]({link(design/'plates.yaml')}) Â· [Parts CSV]({link(book/'parts.csv')})",
                  "", render_part_print_summary(folder, page, ROOT), "", "## Assembly", "", f"[Open the assembly guide]({PAGES}{folder.name}/) Â· [Download PDF]({link(book/'assembly_instructions.pdf')}?raw=1) Â· [Download offline HTML]({link(book/'assembly_instructions.html')}?raw=1)",
                  "", "The seam screws seat in countersinks. Each opposite tab or rail has a shallow hex pocket that holds its nut while you tighten the screw. The diffuser screws seat in the horn flange and the washers spread the load on the sheet.",
                  "", "Print the horns flange-down, the jaws on their flat bulb-end faces and the translucent diffuser flat. The supplied P1S plate has supports turned off. Check the bulb rim against the stated dimensions. Physical fit and thermal performance have yet to be tested.", ""])
    for number, step in enumerate(recipe["steps"],1):
        key = f"step_{number:02d}.png"
        lines.extend([f'{number}. **{step["title"]}.** {step["action"]}', "",
                      "   "+picture(book/"cards"/key,thumbs/key,"CAD assembly step "+str(number)), ""])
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
        details = f'{part["width"]} Ã— {part["height"]} OOBB, {part["depth"]} mm deep. Split circular clamp secured through the horn joining holes.'
        version_rows.append(f'| [![CAD of {title}]({ref}/thumbnails/assembly.png)]({ref}/) | {tag}. {details} | [Design files]({ref}/) | [Read online]({reader}) | [Download PDF]({pdf}) |')
        guide_rows.append(f'| [{tag}]({ref}/) | [Open illustrated guide]({reader}) | [Download A4 booklet]({pdf}) |')
        pages.append(f'<li><a href="{folder.name}/">{html.escape(title)} Â· {html.escape(details)}</a></li>')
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
    active = entries[0][1]["publication"]
    readme = ["# MR16 LED bulb softbox", "", active["description"], "",
              active["credit"]+" The flange and hole pattern use the [OOBB system](https://github.com/oomlout/oomlout_oobb_version_5) by [oomlout](https://github.com/oomlout).",
              "", AI, "", NOTICE, "", "## Versions", "", "| CAD view | Version and fit | Part folder | HTML guide | Printable PDF |",
              "| --- | --- | --- | --- | --- |", *version_rows, "",
              "## 3D Print", "", "Print one complete five-piece kit. The plate contains two horn halves, two flat-printing jaws and one flat diffuser. Load translucent material for the sheet.",
              "", "[Combined printer project](output/main/) Â· [Download P1S 3MF](output/main/working.3mf?raw=1) Â· [Plate inventory and slice validation](output/main/plates.yaml)",
              "", "Each design also has its own printer files under "+chr(96)+"parts/<part-id>/"+chr(96)+". The part folder links the individual STLs, clamp section and render contact sheets.",
              "", "## Regeneration", "", "Edit the dimensions, hardware or steps in [populate](working_oomp_populate.py) and run "+chr(96)+"python action_make_all.py"+chr(96)+" from the project root. [Build setup](presentation/) Â· [OOBB navigation](navigation_oobb/)",
              "", "## Assembly", "", "The guide shows the hardware, the shared clamp screws and the bolted diffuser. Physical fit and thermal performance remain untested.",
              "", "| Design | Hosted guide | PDF |", "| --- | --- | --- |", *guide_rows, ""]
    (ROOT/"README.md").write_text("\n".join(readme), encoding="utf-8")
    (ROOT/"presentation/catalogue.json").write_text(json.dumps(catalogue,indent=2)+"\n",encoding="utf-8")
    (ROOT/"docs/.nojekyll").touch()
    (ROOT/"docs/index.html").write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>OOBB softbox guides</title><main><h1>OOBB softbox assembly guides</h1><ul>'+"".join(pages)+'</ul></main></html>',encoding="utf-8")


if __name__ == "__main__":
    main()

