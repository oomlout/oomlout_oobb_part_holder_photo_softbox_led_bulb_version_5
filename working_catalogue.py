"""Find active softboxes in populate order and read their materialized data."""
from pathlib import Path

import yaml
from working_oomp_populate import build_oomp_id, get_softboxes

ROOT = Path(__file__).resolve().parent
REPO = "oomlout_oobb_part_holder_photo_softbox_led_bulb_version_5"
GITHUB = "https://github.com/oomlout/" + REPO
PAGES = f"https://oomlout.github.io/{REPO}/"


def records(**kwargs):
    selected = kwargs.get("filter", "")
    for option in get_softboxes():
        part_id = build_oomp_id(option)
        if selected and selected not in part_id:
            continue
        folder = ROOT / "parts" / part_id
        part = yaml.safe_load((folder / "working.yaml").read_bytes())
        if part["id"] != part_id or any(part.get(key) != value for key, value in option.items()):
            raise ValueError(f"Stale metadata for {part_id}. Rerun action_make_all.py.")
        yield folder, part
