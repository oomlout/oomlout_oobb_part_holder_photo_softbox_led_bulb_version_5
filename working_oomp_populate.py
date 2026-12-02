from pathlib import Path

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
    inventory.append(dict(key="horn_left", name="Left horn half", quantity=1, files=["horn_left"]))
    inventory.append(dict(key="horn_right", name="Right horn half", quantity=1, files=["horn_right"]))
    inventory.append(dict(key="jaw", name="Clamp jaw", quantity=2, files=["clamp_left", "clamp_right"]))
    inventory.append(dict(key="diffuser", name="Diffuser sheet", quantity=1, files=["diffuser"]))
    inventory.append(dict(key="screw16", name="M3 × 16 socket screw", quantity=4, id="hardware_screw_socket_cap_hex_head_black_m3_diameter_16_mm_length", catalogue="oomp_hardware_screw_version_5"))
    inventory.append(dict(key="screw8", name="M3 × 8 socket screw", quantity=4, id="hardware_screw_socket_cap_hex_head_black_m3_diameter_8_mm_length", catalogue="oomp_hardware_screw_version_5"))
    inventory.append(dict(key="nut", name="M3 hex nut", quantity=8, id="hardware_nut_m3", catalogue="oomlout_oomp_version_1_messy"))
    inventory.append(dict(key="washer", name="M3 flat washer", quantity=4, id="hardware_washer_m3", catalogue="oomlout_oomp_version_1_messy"))
    inventory.append(dict(key="bulb", name="MR16 LED bulb", quantity=1, id="light_bulb_led_mr16_version_1", catalogue=None))
    steps = []
    steps.append(dict(title="Join the horn at the wide end",
                      action="Bring the horn halves together. Fit two M3 × 16 mm screws and nuts in the seam holes nearest the diffuser. Leave the two holes nearest the bulb open.",
                      add=["horn_left","horn_right","horn_bolts"], loose_parts=dict(horn_left=1,horn_right=1,screw16=2,nut=2),
                      lift={"horn_right":[7,0,0]}, travel=8))
    steps.append(dict(title="Position the bulb",
                      action="Centre the bulb over the round throat with its light-emitting face toward the diffuser. Hold it there while you fit the jaws.",
                      add=["bulb"], loose_parts=dict(bulb=1), lift={"bulb":[0,0,5]}))
    steps.append(dict(title="Fasten the jaws through the horn",
                      action="Bring a jaw around each side of the bulb lip and seat its tabs on the rail flats. At each of the two open holes, pass one M3 × 16 mm screw through a jaw tab, both horn halves and the opposite tab. Fit a nut and tighten evenly.",
                      add=["clamp_left","clamp_right","shared_bolts"], loose_parts=dict(jaw=2,screw16=2,nut=2),
                      lift={"clamp_left":[-8,0,0],"clamp_right":[8,0,0]}, travel=14))
    steps.append(dict(title="Bolt on the diffuser", action="Lay the sheet on the flange. Use the four M3 half-pitch stations nearest the corners. Fit M3 × 8 mm screws with washers against the sheet and nuts behind the flange.",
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
    jaw_print_angle = kwargs.get("jaw_print_angle", 45)
    print_flat_depth = kwargs.get("print_flat_depth", 2.1)
    jaw_gap = kwargs.get("jaw_gap", 0.3)
    lip_axial_play = kwargs.get("lip_axial_play", 0.2)

    part = dict(kwargs)
    part.update(width=width, height=height, depth=depth, bulb_type=bulb_type)
    part.update(clearance_diameter=clearance_diameter, clamp_diameter=clamp_diameter,
                lip_depth=lip_depth, sheet_thickness=sheet_thickness)
    part.update(tab_thickness=tab_thickness, tab_pocket_clearance=tab_pocket_clearance,
                neck_end_clearance=neck_end_clearance, jaw_gap=jaw_gap, lip_axial_play=lip_axial_play)
    part.update(jaw_print_angle=jaw_print_angle, print_flat_depth=print_flat_depth)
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
    parts = []
    parts.append(softbox(width=7, height=7, depth=72, bulb_type="mr16_version_1", clearance_diameter=51, clamp_diameter=47, lip_depth=2))
    return parts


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
