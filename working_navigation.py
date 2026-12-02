"""Keep a single printable STL at each OOBB taxonomy leaf."""
import os
from pathlib import Path
import shutil

from working_catalogue import ROOT


def leaf_path(**kwargs):
    part = kwargs["part"]
    return ROOT.joinpath("navigation_oobb", *(part[f"taxonomy_{i}"] for i in range(1,16) if part.get(f"taxonomy_{i}")))


def sync_stl(**kwargs):
    folder = Path(kwargs["folder"])
    part = kwargs["part"]
    leaf = leaf_path(part=part)
    leaf.mkdir(parents=True, exist_ok=True)
    (leaf/"oomp_id.txt").write_text(folder.name+"\n", encoding="utf-8")
    if (folder/"3dpr.stl").is_file():
        shutil.copyfile(folder/"3dpr.stl", leaf/"3dpr.stl")
    return leaf


def relative(folder, target):
    return Path(os.path.relpath(target, folder)).as_posix()

