"""Give each printed instance a stable identity, even for duplicate jaw geometry."""
import hashlib
import json
import shutil

import yaml

from working_catalogue import ROOT, GITHUB
from working_printed_pieces import book_part, describe, write_exports

ROLES = ("horn_left", "horn_right", "clamp_left", "clamp_right", "diffuser")


def digest(path):
    content = path.read_bytes()
    if path.suffix in (".py", ".svg", ".yaml", ".json", ".scad", ".html", ".txt"):
        content = content.replace(b"\r\n", b"\n")
    return hashlib.sha256(content).hexdigest()


def source_hashes(folder):
    paths = []
    for pattern in ("working*.py", "action_make_all.py", "scad_help.py", "bip_39_wordlist.txt",
                    "oomp_labels.py", "presentation/*.py", "presentation/*.html",
                    "presentation/scripts/lib/assembly*.py", "source_file/assembly/*",
                    "source_file/print_profiles/softbox.3mf", "components/print_profiles/*.py",
                    f"config/part_details/{folder.name}/working.yaml", f"parts_source/{folder.name}/working.yaml"):
        paths.extend(p for p in sorted(ROOT.glob(pattern)) if p.is_file())
    paths.extend(folder / name for name in ("working.yaml", "thing.yaml", "3dpr.stl",
                                            "3dpr.scad", "pieces.json", "working.3mf"))
    for role in ROLES:
        paths.extend(folder / f"{role}.{ext}" for ext in ("scad", "stl"))
    return {p.relative_to(ROOT).as_posix(): digest(p) for p in paths}


def publish(**kwargs):
    folder = kwargs["folder"]
    part = kwargs["part"]
    raw = kwargs["raw"]
    inventory = kwargs["inventory"]
    steps = kwargs["steps"]
    specs = []
    for role in ROLES:
        item = inventory[role]
        first, = [step["number"] for step in steps if role in step["loose_parts"]]
        if item["files"] != [role] or item["step"] != first or item["quantity"] != 1:
            raise ValueError(f"Check printable inventory and first use of {role}")
        specs.append(dict(role=role, index=item["index"], step=first, name=item["name"]))
    rows = describe(folder, specs)
    for row in rows:
        key = row["role"]
        item = inventory[key]
        leaf = folder / row["folder"]
        leaf.mkdir(exist_ok=True)
        for ext in ("scad", "stl", "png"):
            source = raw / f"part_{key}.png" if ext == "png" else folder / f"{key}.{ext}"
            shutil.copyfile(source, leaf / f"3dpr.{ext}")
            row[ext + "_sha256"] = digest(source)
        if key.startswith("clamp_"):
            usage = "Print one of each jaw. They share the same shape and face opposite directions in the assembly. Place the flat bulb end down."
        elif key == "diffuser":
            usage = f"Print the {part['sheet_thickness']:g} mm sheet flat using translucent filament."
        else:
            usage = "Print with the wide flange against the build plate."
        row.update(plate=1, filament=item["filament"], material=item["material"],
                   usage=f"{usage} Use slot {item['filament']} for {item['material']}.")
        (leaf / "piece.yaml").write_text(yaml.safe_dump(row, sort_keys=False), encoding="utf-8")
        item.update(book_part(row, GITHUB), plate=1, md5=part["md5"], bip_url=row["links"]["bip"],
                    md5_url=row["links"]["md5"], oomp_url=row["links"]["oomp"])
    write_exports(folder, rows)
