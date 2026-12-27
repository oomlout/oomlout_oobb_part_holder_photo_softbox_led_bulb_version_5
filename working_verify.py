"""Check the softbox meshes, indexed pieces, projects and guide links."""
import argparse
import csv
import itertools
import json
import re
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import fitz
import numpy as np
import trimesh
import yaml

import subprocess
from working_catalogue import ROOT, records
from working_pieces import ROLES, digest, source_hashes
from working_populate import definition
from working_navigation import leaf_path


def metadata(node):
    return {m.get("key"): m.get("value") for m in node.findall("metadata") if m.get("key")}


def plates(folder, *, require_slice):
    data = yaml.safe_load((folder / "plates.yaml").read_bytes())
    reports = {r["file"]:r for r in data.get("slice_validation", [])}
    selection = {}
    for volume in data["files"]:
        archive = folder / volume["file"]
        assert digest(archive) == volume["sha256"]
        with ZipFile(archive) as z:
            xml = ET.fromstring(z.read("Metadata/model_settings.config"))
            settings = json.loads(z.read("Metadata/project_settings.config"))
            assert float(settings["layer_height"]) == .2 and settings["enable_support"] == "0"
            assert settings["filament_colour"][:3] == ["#000000", "#00B1B7", "#F4F3EC"]
            assert settings["filament_type"][:3] == ["PLA"]*3
        objects = {o.get("id"):metadata(o) for o in xml.findall("object")}
        for row, node in zip(volume["plates"], xml.findall("plate"), strict=True):
            assert metadata(node)["plater_name"] == row["name"]
            assert int(metadata(node)["plater_id"]) == row["plate"]
            entries = []
            for child in node.findall("model_instance"):
                obj = objects[metadata(child)["object_id"]]
                entries.append(dict(name=obj["name"], filament=int(obj["extruder"])))
            assert entries == row["objects"] and len(entries) == row["printed_pieces"] == 5
            assert [o["name"] for o in entries] == ["Left horn half", "Right horn half", "Clamp jaw 1", "Clamp jaw 2", "Diffuser sheet"]
            assert [o["filament"] for o in entries] == [2, 2, 1, 1, 3]
            assert row["source_stls"] == [f"parts/{row['part_id']}/{role}.stl" for role in ROLES]
            assert row["source_sha256"] == [digest(ROOT/name) for name in row["source_stls"]]
            assert row["part_id"] not in selection
            selection[row["part_id"]] = row["source_sha256"]
        if require_slice or reports:
            report = reports[volume["file"]]
            assert report["sha256"] == volume["sha256"]
            for row, result in zip(volume["plates"], report["plates"], strict=True):
                assert row["plate"] == result["plate"] and result["objects"] == 5
                assert result["filament_slots"] == [1, 2, 3] and not result["warnings"] and result["gcode_bytes"] > 0
    assert len(selection) == data["total_plates"]
    return selection


def check_prints(folder, part, *, compile_scad):
    spec = definition(identity=folder.name)
    assert all(value == part[key] for key, value in spec.items())
    pieces = json.loads((folder / "pieces.json").read_bytes())
    assert [p["role"] for p in pieces] == list(ROLES)
    assert [p["step"] for p in pieces] == [1, 1, 3, 3, 4]
    assert [p["filament"] for p in pieces] == [2, 2, 1, 1, 3]
    assert pieces[2]["stl_sha256"] == pieces[3]["stl_sha256"]
    thing = yaml.safe_load((folder / "thing.yaml").read_bytes())["thing"]
    layout = list(trimesh.load_mesh(folder / "3dpr.stl").split())
    assert len(layout) == len(pieces)
    assembled = {}
    for index, piece in enumerate(pieces, 1):
        role = piece["role"]
        assert index == piece["index"]
        leaf = folder / f"part_{index}"
        assert piece == yaml.safe_load((leaf / "piece.yaml").read_bytes())
        for ext in ("scad", "stl", "png"):
            assert digest(leaf / f"3dpr.{ext}") == piece[ext + "_sha256"]
            if ext != "png":
                assert digest(leaf / f"3dpr.{ext}") == digest(folder / f"{role}.{ext}")
        mesh = trimesh.load_mesh(leaf / "3dpr.stl")
        assert mesh.is_volume and mesh.body_count == 1 and np.isclose(mesh.bounds[0,2], 0)
        match, = [m for m in layout if np.allclose(m.bounds, mesh.bounds + thing["print_layout"][role], atol=.001)]
        layout.remove(match)
        assert match.is_volume and np.isclose(mesh.volume, match.volume, atol=.001)
        if role == "diffuser":
            assert np.allclose(mesh.extents, [part["width"]*15-1, part["height"]*15-1, part["sheet_thickness"]])
        if compile_scad:
            with TemporaryDirectory() as tmp:
                path = Path(tmp) / "3dpr.scad"
                shutil.copyfile(leaf / path.name, path)
                stl = path.with_suffix(".stl")
                subprocess.run(["openscad", "--export-format", "binstl", "-o", str(stl), str(path)], check=True)
                test = trimesh.load_mesh(stl)
                assert test.is_volume and np.allclose(mesh.bounds, test.bounds)
                assert np.isclose(mesh.volume, test.volume, atol=.001)
        pose = thing["assembly_poses"][role]
        transform = trimesh.transformations.euler_matrix(*np.radians(pose["rot"]))
        transform[:3, 3] = pose["pos"]
        assembled[role] = mesh.apply_transform(transform)
    assert np.isclose(max(m.bounds[1,2] for m in assembled.values()), spec["depth"])
    for a, b in itertools.combinations(ROLES, 2):
        common = assembled[a].intersection(assembled[b], engine="manifold")
        assert not len(common.faces) or min(common.extents) < 1e-5, (a, b)
    return pieces


def check_guide(folder, prints):
    guide = folder / "assembly"
    data = json.loads((guide/"assembly_manifest.json").read_bytes())
    validation = json.loads((guide/"validation.json").read_bytes())
    for name, sha in data["source_hashes"].items():
        assert digest(ROOT/name) == sha, name
    assert data["source_hashes"] == source_hashes(folder)
    assert len(data["steps"]) == 4
    assert data["print_layout_sha256"] == digest(folder/"3dpr.stl")
    assert data["book"]["viewer_start"] == "page-01"
    for ext in ("html", "pdf"):
        assert digest(guide/f"assembly_instructions.{ext}") == validation[f"{ext}_sha256"]
    with fitz.open(guide/"assembly_instructions.pdf") as book:
        assert len(book) == 8
        assert "Parts" in book[2].get_text() and "Build notes" in book[5].get_text()
        assert "Sketches" in book[6].get_text()
        assert validation["page_roles"] == ["cover", "details", "parts", "instructions",
                                             "summary", "spacer", "spacer", "back"]
        links = [{link.get("uri") for link in page.get_links()} for page in book]
    with (guide/"parts.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == len(data["parts"]) == 10
    assert sum(int(r["quantity"]) for r in rows) == data["physical_item_count"] == 26
    assert len({r["md5_6_alpha"] for r in rows}) == len(rows)
    assert links[2] == {r["identity_source"] for r in rows}
    assert links[1] == {r["identity_source"] for r in rows if not r["index"] and r["key"] != "bulb"}
    assert digest(ROOT/"docs"/folder.name/"index.html") == digest(guide/"assembly_instructions.html")
    for row in rows:
        key, step = row["key"], int(row["step"])
        used = [s["number"] for s in data["steps"] if key in s["loose_parts"]]
        assert used == list(map(int, row["steps"].split())) and used[0] == step
        assert sum(s["loose_parts"].get(key, 0) for s in data["steps"]) == int(row["quantity"])
        assert row["identity_source"].endswith("/"+row["id"])
        assert row["md5_6_alpha"] == data["parts"][key]["md5_6_alpha"]
        for number in used:
            assert row["identity_source"] in links[3+(number-1)//4]
        if row["index"]:
            piece = prints[int(row["index"])-1]
            assert row["id"] == folder.name+"/"+piece["folder"]
            assert key == piece["role"] and step == piece["step"]
            assert int(row["filament"]) == piece["filament"]


def main(**kwargs):
    compile_scad = kwargs.get("scad", False)
    require_slice = kwargs.get("require_slice", False)
    selected = {}
    for folder, part in records():
        leaf = leaf_path(part=part)
        assert folder.name in (leaf/"README.md").read_text(encoding="utf8")
        assert digest(leaf/"3dpr.stl") == digest(folder/"3dpr.stl")
        project = plates(folder, require_slice=require_slice)
        assert list(project) == [folder.name]
        selected.update(project)
        check_guide(folder, check_prints(folder, part, compile_scad=compile_scad))
    assert selected == plates(ROOT/"output/main", require_slice=require_slice)
    docs = [ROOT/"README.md", ROOT/"README_AI.md", ROOT/"output/main/README.md"]
    docs.extend((ROOT/"parts").rglob("*.md"))
    docs.extend((ROOT/"navigation_oobb").rglob("README.md"))
    count = 0
    for doc in docs:
        for link in re.findall(r'(?:\]\(|(?:src|href)=")([^)"]+)', doc.read_text(encoding="utf-8")):
            if not link.startswith(("http:", "https:")):
                assert (doc.parent / unquote(link.split("#")[0].split("?")[0])).exists(), (doc,link)
                count += 1
    print("Checked",len(selected),"models and",count,"local links")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scad",action="store_true")
    parser.add_argument("--require-slice",action="store_true")
    main(**vars(parser.parse_args()))
