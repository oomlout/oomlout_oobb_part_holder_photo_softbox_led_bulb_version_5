from pathlib import Path
from working_populate import definition

from oomp_populate_helper import build_oomp_id, write_extras

from webserver.config_app import TAXONOMY_FIELD_COUNT, taxonomy_key
from webserver.services.source_writer import load_manual_options
from webserver.services.taxonomy_builder import slugify


def manual_part(option, index):
    part = dict(option)
    keys = [taxonomy_key(level) for level in range(1, TAXONOMY_FIELD_COUNT + 1)]
    # Taxonomy segments become folder names in write_extras.
    for key in keys:
        if part.get(key):
            part[key] = slugify(part[key])

    if not any(part.get(key) for key in keys):
        if part.get("type_name") == "hole_cover":
            segments = ["oobb", "part", "hole_cover"]
            for field in ("diameter", "depth", "hole_top_diameter"):
                if part.get(field) is not None:
                    segments.append(f"{slugify(part[field])}_mm_{field}")
        else:
            segments = ["manual", f"entry_{index}"]
        part.update(zip(keys, segments))

    if part.get("type_name") == "hole_cover":
        part.setdefault("oobb_type", "hole_cover")
    return part


def publication(**kwargs):
    title = kwargs.get("title", "MR16 LED bulb softbox")
    inventory = []
    inventory.append(dict(key="horn_left", name="Left horn half", quantity=1, files=["horn_left"], index=1, step=1, filament=2, material="Teal PLA"))
    inventory.append(dict(key="horn_right", name="Right horn half", quantity=1, files=["horn_right"], index=2, step=1, filament=2, material="Teal PLA"))
    inventory.append(dict(key="clamp_left", name="Clamp jaw 1", quantity=1, files=["clamp_left"], index=3, step=3, filament=1, material="Black PLA"))
    inventory.append(dict(key="clamp_right", name="Clamp jaw 2", quantity=1, files=["clamp_right"], index=4, step=3, filament=1, material="Black PLA"))
    inventory.append(dict(key="diffuser", name="Diffuser sheet", quantity=1, files=["diffuser"], index=5, step=4, filament=3, material="Translucent PLA"))
    inventory.append(dict(key="screw16", name="M3 × 16 countersunk hex screw", quantity=4, id="hardware_screw_countersunk_hex_head_black_m3_diameter_16_mm_length", catalogue="oomp_hardware_screw_version_5"))
    inventory.append(dict(key="screw8", name="M3 × 8 countersunk hex screw", quantity=4, id="hardware_screw_countersunk_hex_head_black_m3_diameter_8_mm_length", catalogue="oomp_hardware_screw_version_5"))
    inventory.append(dict(key="nut", name="M3 hex nut", quantity=8, id="hardware_nut_m3", catalogue="oomlout_oomp_version_1_messy"))
    inventory.append(dict(key="washer", name="M3 flat washer", quantity=4, id="hardware_washer_m3", catalogue="oomlout_oomp_version_1_messy"))
    inventory.append(dict(key="bulb", name="MR16 LED bulb", quantity=1, id="light_bulb_led_mr16_version_1", catalogue=None))
    steps = []
    steps.append(dict(title="Join the horn at the wide end",
                      action="Bring the horn halves together. Seat two M3 hex nuts in the shallow pockets and fit two M3 × 16 mm countersunk screws in the seam holes nearest the diffuser. Leave the two holes nearest the bulb open.",
                      add=["horn_left","horn_right","horn_bolts"], loose_parts=dict(horn_left=1,horn_right=1,screw16=2,nut=2),
                      lift={"horn_right":[7,0,0]}, travel=8))
    steps.append(dict(title="Position the bulb",
                      action="Centre the bulb over the round throat with its light-emitting face toward the diffuser. Hold it there while you fit the jaws.",
                      add=["bulb"], loose_parts=dict(bulb=1), lift={"bulb":[0,0,5]}))
    steps.append(dict(title="Fasten the jaws through the horn",
                      action="Bring a jaw around each side of the bulb lip and seat its tabs on the rail flats. At each of the two open holes, pass one M3 × 16 mm screw through a jaw tab, both horn halves and the opposite tab. Seat the nut in the opposite pocket and tighten the two screws evenly.",
                      add=["clamp_left","clamp_right","shared_bolts"], loose_parts=dict(clamp_left=1,clamp_right=1,screw16=2,nut=2),
                      lift={"clamp_left":[-8,0,0],"clamp_right":[8,0,0]}, travel=14))
    steps.append(dict(title="Bolt on the diffuser", action="Insert four M3 × 8 mm countersunk screws from the horn side at the half-pitch holes nearest the corners. Slide the sheet over the screws, then fit a flat washer and nut against the outside of the sheet.",
                      add=["diffuser","face_bolts"], loose_parts=dict(diffuser=1,screw8=4,washer=4,nut=4),
                      lift={"diffuser":[0,0,-6]}, travel=9, pose=125, eye=[0.75,1.4,0.9]))
    return dict(title=title, description="A printable photographic softbox that clamps onto the lip of an MR16 LED bulb and carries a bolt-on translucent diffuser.",
                credit="The split bulb clamp and bolt-on diffuser follow Martin McDoozle’s design brief.",
                inventory=inventory, steps=steps)


def softbox(**kwargs):
    width = kwargs.get("width", 7)            # OOBB units at the mounting flange
    height = kwargs.get("height", 7)
    depth = kwargs.get("depth", 72)           # assembled depth, mm
    bulb_type = kwargs.get("bulb_type", "mr16_version_1")
    clearance_diameter = kwargs.get("clearance_diameter", 51)
    clamp_diameter = kwargs.get("clamp_diameter", 47)
    lip_depth = kwargs.get("lip_depth", 2)
    sheet_thickness = kwargs.get("sheet_thickness", 0.5)
    tab_thickness = kwargs.get("tab_thickness", 3)
    tab_pocket_clearance = kwargs.get("tab_pocket_clearance", 0.25)
    neck_end_clearance = kwargs.get("neck_end_clearance", 0.3)
    rail_nut_recess = kwargs.get("rail_nut_recess", 1.6)
    shoulder_land = kwargs.get("shoulder_land", 0.25)
    jaw_gap = kwargs.get("jaw_gap", 0)
    lip_axial_play = kwargs.get("lip_axial_play", 0.2)

    part = dict(kwargs)
    part.update(width=width, height=height, depth=depth, bulb_type=bulb_type)
    part.update(clearance_diameter=clearance_diameter, clamp_diameter=clamp_diameter,
                lip_depth=lip_depth, sheet_thickness=sheet_thickness)
    part.update(tab_thickness=tab_thickness, tab_pocket_clearance=tab_pocket_clearance,
                neck_end_clearance=neck_end_clearance, jaw_gap=jaw_gap, lip_axial_play=lip_axial_play)
    part.update(rail_nut_recess=rail_nut_recess, shoulder_land=shoulder_land)
    part["oobb_type"] = "softbox"
    part["publication"] = publication(**kwargs)
    part["taxonomy_1"] = "oobb"
    part["taxonomy_2"] = "part"
    part["taxonomy_3"] = "holder_photo_softbox_led_bulb"
    part["taxonomy_4"] = f"{width}_width"
    part["taxonomy_5"] = f"{height}_height"
    part["taxonomy_6"] = f"{depth}_mm_depth"
    part["taxonomy_7"] = bulb_type
    return part


def get_softboxes(**kwargs):
    ddict_parts = []
    ddict_parts.append(softbox(**definition(identity="oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1")))
    return ddict_parts


def main(**kwargs):
    manual_path = kwargs.get("manual_path", Path("working_manual.yaml"))
    parts = get_softboxes(**kwargs)

    for index, option in enumerate(load_manual_options(manual_path), start=1):
        parts.append(manual_part(option, index))

    for part in parts:
        if part.get("oobb_type"):
            details = {"run_scad": True, "run_solidcraft": False}
            details.update({key: value for key, value in part.items() if key not in ("oobb_details", "publication")})
            details.update(part.get("oobb_details", {}))
            part["oobb_details"] = details

    import working_oomp_populate_extra_detail
    working_oomp_populate_extra_detail.main(extras=parts)
    write_extras(parts)


if __name__ == "__main__":
    main()
