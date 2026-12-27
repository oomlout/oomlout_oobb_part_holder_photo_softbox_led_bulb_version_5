"""Render the generated print meshes and lay out the two contact sheets."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont


def get_views(**kwargs):
    details = kwargs["details"]
    sheet = details.get("sheet_thickness", 0.5)
    depth = details.get("depth", 72)
    clamp = details.get("clamp_diameter", 47)
    lip = details.get("lip_depth", 2)
    views = []
    views.append(dict(name="bulb_side", title="Removable bulb clamp", caption="Two horn joining screws also fasten the clamp tabs.", pose=0, eye=[1.1, -1.65, 1.1], show="assembled"))
    views.append(dict(name="diffuser_side", title="Diffuser side", caption="Four M3 bolts and washers secure the sheet to the front flange.", pose=115, eye=[0.95, 1.5, 0.85], show="assembled"))
    views.append(dict(name="profile", title="Side profile", caption=f"The assembled body is {depth:g} mm deep, including the sheet.", pose=0, eye=[1, -0.18, 0.12], show="assembled"))
    views.append(dict(name="open_face", title="Open face", caption="Removing the sheet exposes the light opening and perimeter holes.", pose=147, eye=[0.5, 1.1, 1.65], show="open"))
    views.append(dict(name="exploded", title="Exploded assembly", caption="Two jaws, two horn halves and the bolted diffuser.", pose=12, eye=[0.70, -1.85, 0.86], show="exploded"))
    views.append(dict(name="horn_inside", title="Inside the horn", caption="Each narrow rail has a flat seat for a clamp tab.", pose=23, eye=[1.7, -0.75, 0.93], show="left"))
    views.append(dict(name="diffuser_sheet", title="Diffuser sheet", caption=f"The {sheet:g} mm sheet carries the same perimeter holes as the horn.", pose=0, eye=[0.5, -1.5, 1.45], show="sheet"))
    views.append(dict(name="bulb_seat", title="Flat-printed jaws", caption=f"The groove seats the {lip:g} mm bulb lip. The tabs share the horn screws.", pose=0, eye=[0.62, -1.65, 1.42], show="seat"))
    return views


def sheet_font(**kwargs):
    size = kwargs.get("size", 24)
    bold = kwargs.get("bold", False)
    for font in (("segoeuib.ttf", "DejaVuSans-Bold.ttf") if bold else ("segoeui.ttf", "DejaVuSans.ttf")):
        try:
            return ImageFont.truetype(font, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def contact_sheet(**kwargs):
    folder = kwargs["folder"]
    views = kwargs["views"]
    title = kwargs["title"]
    details = kwargs["details"]
    filename = kwargs["filename"]
    tile_width = kwargs.get("tile_width", 840)
    tile_height = tile_width * 2 // 3
    margin, gutter = 52, 32
    header, row = 140, tile_height + 118
    paper, ink, muted = "#ffffff", "#18343b", "#405b61"
    width = 2 * margin + 2 * tile_width + gutter
    page = Image.new("RGB", (width, header + 2 * row + 8), paper)
    draw = ImageDraw.Draw(page)
    bulb = details["bulb_type"].upper().replace("_VERSION_", "  /  VERSION ")
    draw.text((margin, 26), "OOBB    /    LED BULB SOFTBOX", fill=muted, font=sheet_font(size=22, bold=True))
    draw.text((margin, 59), title, fill=ink, font=sheet_font(size=52, bold=True))
    draw.text((width-margin, 65), bulb, anchor="ra", fill=ink, font=sheet_font(size=23, bold=True))
    size = f'{details["width"]} × {details["height"]} OOBB    /    {details["depth"]} mm deep'
    draw.text((width-margin, 99), size, anchor="ra", fill=muted, font=sheet_font(size=21))
    for index, view in enumerate(views):
        x = margin + (index % 2) * (tile_width + gutter)
        y = header + (index // 2) * row
        with Image.open(folder / (view["name"] + ".png")) as render:
            page.paste(render.resize((tile_width, tile_height), Image.Resampling.LANCZOS), (x, y))
        draw.text((x, y + tile_height + 10), view["title"], fill=ink, font=sheet_font(size=31, bold=True))
        draw.text((x, y + tile_height + 55), view["caption"], fill=muted, font=sheet_font(size=22))
    draw.text((margin,page.height-28), "AI-generated CAD images and instructions. Errors possible.", fill=muted, font=sheet_font(size=16))
    page.save(folder / filename, dpi=(150, 150))


def main(**kwargs):
    folder = Path(kwargs["folder"]).resolve()
    thing = kwargs["thing"]
    details = thing["oobb_details"]
    views = get_views(details=details)
    executable = kwargs.get("blender") or shutil.which("blender")
    if not executable:
        raise RuntimeError("Add Blender to PATH to regenerate the studio renders")
    destination = folder / "renders"
    destination.mkdir(exist_ok=True)
    # Cache only a complete, byte-checked studio set generated from this CAD.
    outputs = [v["name"] + ".png" for v in views] + ["assembly_contact_sheet.png", "parts_contact_sheet.png"]
    inputs = [Path(__file__), Path(__file__).with_name("working_render_scene.py")]
    inputs.extend(folder / (name + ".stl") for name in thing["print_pieces"])
    key = hashlib.sha256(json.dumps([views, details, thing["assembly_poses"], thing["clamp_hardware"],
                                     thing["face_hardware"]], sort_keys=True).encode())
    for path in inputs:
        key.update(path.read_bytes())
    stamp = Path("build") / folder.name / "studio.json"
    stamp.parent.mkdir(parents=True, exist_ok=True)
    def signature():
        return dict(source=key.hexdigest(), images={
            name: hashlib.sha256((destination / name).read_bytes()).hexdigest()
            for name in outputs if (destination / name).is_file()})
    if stamp.is_file() and signature() == json.loads(stamp.read_bytes()) and len(signature()["images"]) == len(outputs):
        print("Verified cached studio images")
        return
    with TemporaryDirectory(dir=destination) as stage:
        stage = Path(stage)
        job = dict(part_folder=str(folder), output=str(stage), details=details, views=views,
                   assembly_poses=thing["assembly_poses"], clamp_hardware=thing["clamp_hardware"], face_hardware=thing["face_hardware"])
        recipe = stage / "views.json"
        recipe.write_text(json.dumps(job), encoding="utf-8")
        scene = Path(__file__).with_name("working_render_scene.py")
        subprocess.run([executable, "--background", "--factory-startup", "--python-exit-code", "1",
                        "--python", str(scene), "--", str(recipe)], check=True)
        for view in views:
            path = stage / (view["name"] + ".png")
            with Image.open(path) as source:
                frame = source.convert("RGB")
            draw = ImageDraw.Draw(frame)
            draw.rectangle((0,frame.height-29,frame.width,frame.height),fill="#eef1f1")
            draw.text((14,frame.height-24),"AI-generated CAD images and instructions. Errors possible.",fill="#33484a",font=sheet_font(size=15))
            frame.save(path)
        contact_sheet(folder=stage, details=details, views=views[:4], title="Assembly views", filename="assembly_contact_sheet.png")
        contact_sheet(folder=stage, details=details, views=views[4:], title="Parts and fit", filename="parts_contact_sheet.png")
        for png in stage.glob("*.png"):
            png.replace(destination / png.name)
    stamp.write_text(json.dumps(signature()), encoding="utf-8")


if __name__ == "__main__":
    import yaml
    from working_catalogue import records
    for folder, part in records():
        thing = yaml.safe_load((folder/"thing.yaml").read_bytes())["thing"]
        main(folder=folder, thing=thing)
