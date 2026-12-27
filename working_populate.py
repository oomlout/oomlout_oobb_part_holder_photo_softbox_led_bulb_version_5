"""Read the geometry record for a declared softbox."""
from pathlib import Path
from math import isfinite

import yaml

ROOT = Path(__file__).resolve().parent


def definition(**kwargs):
    identity = kwargs["identity"]
    root = Path(kwargs.get("root", ROOT / "config/part_details"))
    data = yaml.safe_load((root / identity / "working.yaml").read_bytes())
    required = {"width", "height", "depth", "bulb_type", "clearance_diameter", "clamp_diameter",
                "lip_depth", "sheet_thickness", "tab_thickness", "tab_pocket_clearance",
                "neck_end_clearance", "rail_nut_recess", "shoulder_land", "jaw_gap", "lip_axial_play"}
    if set(data) != required:
        raise ValueError(f"Check dimension names for {identity} {set(data) ^ required}")
    for key in required - {"bulb_type"}:
        value = data[key]
        if type(value) not in (int, float) or not isfinite(value) or value < 0:
            raise ValueError(f"Invalid dimension {key}")
    expected = (f"oobb_part_holder_photo_softbox_led_bulb_{data['width']}_width_"
                f"{data['height']}_height_{data['depth']}_mm_depth_{data['bulb_type']}")
    if identity != expected:
        raise ValueError(f"Taxonomy mismatch. Expected {expected}")
    if not (0 < data["clamp_diameter"] < data["clearance_diameter"] and
            0 < data["sheet_thickness"] < data["depth"] and data["lip_depth"] > 0):
        raise ValueError("Check the bulb seat and sheet dimensions")
    return data


if __name__ == "__main__":
    from working_oomp_populate import main
    main()
