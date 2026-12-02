"""OOBB recipe for a split, bulb-mounted softbox. All Z dimensions are in mm."""

import math

import oobb
import working_bulb_clamp as bulb_clamp


def face_profile(**kwargs):
    width = kwargs["face_width"]
    height = kwargs["face_height"]
    radius = kwargs.get("corner_radius", 3)
    margin = kwargs.get("margin", 0)
    z = kwargs.get("z", 0)
    thickness = kwargs.get("thickness", 0.05)
    kind = kwargs.get("kind", "positive")

    return dict(type=kind, shape="rounded_rectangle", r=radius + margin,
                size=[width + 2 * margin, height + 2 * margin, thickness],
                pos=[0, 0, z])


def horn_loft(**kwargs):
    radius = kwargs["neck_radius"]
    start = kwargs["throat_z"]
    end = kwargs["frame_z"]
    margin = kwargs.get("margin", 0)
    kind = kwargs.get("kind", "positive")
    overlap = kwargs.get("overlap", 0.05)

    profiles = []
    profiles.append(dict(type="positive", shape="cylinder", r=radius, h=overlap, pos=[0, 0, start - overlap]))
    profiles.append(face_profile(**dict(kwargs, z=end, margin=margin, kind="positive", thickness=overlap)))
    return dict(type="hull", typetype=kind, objects=profiles)


def countersunk(**kwargs):
    head = kwargs["pos"]
    rotation = kwargs["rot"]
    depth = kwargs["depth"]
    cutter = oobb.get_default_thing(type="softbox_fastener")
    oobb.append_full(cutter, type="negative", shape="oobb_screw_countersunk", radius_name="m3",
                     pos=head, rot=rotation, depth=depth, zz="top", nut_include=True,
                     clearance=["top", "bottom"], overhang=True)
    return cutter["components"]


def rail_cutters(**kwargs):
    half_grip = kwargs.get("half_grip", 6)
    nut_recess = kwargs.get("rail_nut_recess", 1.6)
    bolts = kwargs["rail_bolts"]
    depth = 2*half_grip - nut_recess + oobb.gv("nut_depth_m3", "3dpr")
    cuts = []
    for z, y in bolts:
        side = -1 if y > 0 else 1
        cuts.extend(countersunk(pos=[side*half_grip, y, z], rot=[0, side*90, 0], depth=depth))
    return cuts


def mounting_plate(**kwargs):
    """The diffuser and the front flange use the same plate and perimeter grid."""
    width = kwargs.get("width", 7)
    height = kwargs.get("height", 7)
    thickness = kwargs.get("thickness", 3)
    z = kwargs.get("z", 0)

    face_hardware = kwargs["face_hardware"]
    is_flange = kwargs.get("is_flange", False)

    plate = oobb.get_default_thing(type="softbox_face_plate")
    oobb.append_full(plate, type="positive", shape="oobb_plate",
                     width=width, height=height, depth=thickness)
    oobb.append_full(plate, type="negative", shape="oobb_holes", holes="perimeter",
                     width=width, height=height, both_holes=True)
    for screw in face_hardware:
        x, y, height = screw["origin"]
        head = [x, y, 0 if is_flange else height]
        rotation = [180 if is_flange else 0, 0, 0]
        plate["components"].extend(countersunk(pos=head, rot=rotation, depth=screw["cutter_depth"]))
    return dict(type="rotation", objects=plate["components"], pos=[0, 0, z])


def horn_half(**kwargs):
    width = kwargs["width"]
    height = kwargs["height"]
    depth = kwargs["depth"]
    clamp = kwargs["clamp_radius"]
    neck = kwargs["outer_neck_radius"]
    throat_z = kwargs["throat_z"]
    frame_z = kwargs["frame_z"]
    neck_start = kwargs["neck_start"]
    shared_z = kwargs["shared_z"]
    shared_y = kwargs["shared_y"]
    tab_edge = kwargs["tab_edge"]
    tab_inner_x = kwargs["tab_inner_x"]
    tab_clearance = kwargs["tab_pocket_clearance"]
    wall = kwargs.get("wall", 2.4)
    flange_depth = kwargs.get("flange_depth", 3)
    overlap = kwargs.get("overlap", 0.05)

    pieces = []
    pieces.append(dict(type="positive", shape="cylinder", r=neck, h=throat_z-neck_start, pos=[0,0,neck_start]))
    # The original pair of seam rails follows the trumpet and tapers away below the face.
    for side in (-1, 1):
        for (z0, ext0), (z1, ext1) in zip(kwargs["rail_stations"], kwargs["rail_stations"][1:]):
            profiles = []
            for z, extension in ((z0, ext0), (z1-overlap, ext1)):
                radius = neck + (kwargs["face_height"]/2 + wall - neck)*max(0, (z-throat_z)/(frame_z-throat_z))
                y = radius-wall if side==1 else -radius-extension
                profiles.append(dict(type="positive", shape="cube", pos=[-kwargs["half_grip"],y,z],
                                     size=[2*kwargs["half_grip"],extension+wall,overlap]))
            pieces.append(dict(type="hull", objects=profiles))
    # Each cheek replaces the outside 3 mm of a rail at the bulb-end screw.
    # The relief opens toward the bulb, so the horn prints flange-down.
    relief_width = neck + kwargs["half_grip"]
    edge_y = shared_y - tab_edge - tab_clearance
    relief_depth = shared_z + tab_edge + tab_clearance - neck_start
    for side in (-1, 1):
        y = edge_y if side == 1 else -edge_y - relief_width
        pieces.append(dict(type="negative", shape="cube", pos=[-tab_inner_x-relief_width, y, neck_start-overlap],
                           size=[relief_width, relief_width, relief_depth+overlap]))
    pieces.extend(rail_cutters(**kwargs))
    pieces.append(horn_loft(**dict(kwargs, neck_radius=neck, margin=wall)))
    pieces.append(mounting_plate(**dict(kwargs, thickness=flange_depth, z=frame_z, is_flange=True)))
    pieces.append(dict(type="negative", shape="cylinder", r=clamp, h=throat_z - neck_start + 2*overlap,
                       pos=[0, 0, neck_start - overlap]))
    pieces.append(horn_loft(**dict(kwargs, neck_radius=clamp, kind="negative")))
    pieces.append(face_profile(**dict(kwargs, kind="negative", z=frame_z, thickness=flange_depth + overlap)))
    span = max(width * oobb.gv("osp"), height * oobb.gv("osp"), 2*neck) + 2*wall
    pieces.append(dict(type="negative", shape="cube", size=[span, 2*span, depth + 2*overlap], pos=[0, -span, -overlap]))
    return pieces


def get_softbox(thing, **kwargs):
    width = kwargs.get("width", 7)
    height = kwargs.get("height", 7)
    depth = kwargs.get("depth", 72)
    clearance = kwargs.get("clearance_diameter", 51) / 2
    clamp = kwargs.get("clamp_diameter", 47) / 2
    lip = kwargs.get("lip_depth", 2)
    sheet = kwargs.get("sheet_thickness", 0.5)
    wall = kwargs.get("wall", 2.4)
    flange_depth = kwargs.get("flange_depth", 3)
    rear_land = kwargs.get("rear_land", 3)
    front_land = kwargs.get("front_land", 2.2)
    axial_play = kwargs.get("lip_axial_play", 0.2)
    jaw_gap = kwargs.get("jaw_gap", 0)
    jaw_wall = kwargs.get("jaw_wall", 6.8)
    tab_thickness = kwargs.get("tab_thickness", 3)
    tab_edge = kwargs.get("tab_edge", 4)
    tab_clearance = kwargs.get("tab_pocket_clearance", 0.25)
    end_clearance = kwargs.get("neck_end_clearance", 0.3)
    rail_start = kwargs.get("rail_start_z", rear_land + lip + axial_play + 7)
    shoulder_land = kwargs.get("shoulder_land", 0.25)
    nut_recess = kwargs.get("rail_nut_recess", 1.6)
    washer_depth = kwargs.get("washer_depth", 0.5)
    head_inset = kwargs.get("head_inset", 0.47)  # Seated depth of the illustrated 6 mm diameter head.
    half_grip = kwargs.get("half_grip", 6)
    rail_extension = kwargs.get("rail_extension", 8)
    gap = kwargs.get("print_gap", 8)
    pitch = oobb.gv("osp")
    grid_clearance = oobb.gv("osp_minus")

    if min(width, height) < 3 or int(width) != width or int(height) != height:
        raise ValueError("The mounting grid must have at least three whole OOBB units on each axis")
    if not 0 < clamp < clearance or min(lip, wall, sheet, flange_depth, rear_land, front_land) <= 0:
        raise ValueError("Check the bulb profile, jaw lands, wall, sheet and flange dimensions")
    if min(jaw_gap, axial_play, tab_clearance, end_clearance) < 0 or jaw_wall <= 0:
        raise ValueError("Check the bulb clearance and jaw wall thickness")
    if not 0 < shoulder_land < clearance-clamp or front_land < clearance-clamp-shoulder_land:
        raise ValueError("Leave room above the bulb lip for the 45 degree return")
    if not 0 < nut_recess < tab_thickness < half_grip or tab_edge <= oobb.gv("screw_countersunk_radius_m3", "3dpr"):
        raise ValueError("Leave material for the clamp tabs and the shared rail holes")
    collar_depth = rear_land + lip + axial_play + front_land
    neck_start = collar_depth + end_clearance
    face_width = (width-2)*pitch - grid_clearance
    face_height = (height-2)*pitch - grid_clearance
    sheet_z = depth - sheet
    frame_z = sheet_z - flange_depth
    outer_neck = clearance + wall
    jaw_radius = clearance + jaw_wall
    # These datums also locate the bulb-end joining screws in the original horn.
    throat_z = max(2*lip + math.sqrt(clearance**2-clamp**2), rail_start+0.6)
    if neck_start >= throat_z:
        raise ValueError("Leave room for the straight circular neck below the bulb seat")
    taper_end = frame_z - kwargs.get("nut_clearance", 6)
    taper_start = taper_end-rail_extension
    lower = rail_start+4
    upper = taper_start-4
    if upper <= lower+4:
        raise ValueError("Increase the depth to leave room for the two seam bolt stations")
    rail_stations = [(rail_start,rail_extension),(throat_z,rail_extension),
                     (taper_start,rail_extension),(taper_end,0)]
    rail_bolts = []
    for z in (lower,upper):
        offset = outer_neck + (face_height/2 + wall - outer_neck)*max(0,(z-throat_z)/(frame_z-throat_z))
        for side in (-1,1):
            rail_bolts.append((z,side*(offset+rail_extension/2)))
    shared_y = abs(rail_bolts[0][1])
    jaw_depth = lower + tab_edge
    # Seat the face screw in the horn. The washer and external nut bear on the thin sheet.
    face_hardware = []
    x_station = (width-2)*pitch/2
    y_station = (height-1)*pitch/2
    face_grip = sheet + flange_depth
    for x in (-x_station, x_station):
        for y in (-y_station, y_station):
            face_hardware.append(dict(group="face_bolts", origin=[x,y,face_grip], axis=[0,0,1],
                                      grip=face_grip, length=8, washer=True, washer_depth=washer_depth, head_inset=head_inset,
                                      nut_bearing=face_grip+washer_depth,
                                      cutter_depth=face_grip+washer_depth+oobb.gv("nut_depth_m3","3dpr")))
    options = dict(kwargs)
    options.update(width=width,height=height,depth=depth,lip_depth=lip,clamp_radius=clamp,clearance_radius=clearance,
                   outer_neck_radius=outer_neck,throat_z=throat_z,frame_z=frame_z,face_width=face_width,face_height=face_height,
                   neck_start=neck_start, outer_jaw_radius=jaw_radius, jaw_depth=jaw_depth, face_hardware=face_hardware,
                   collar_depth=collar_depth, shared_y=shared_y, shared_z=lower, tab_edge=tab_edge,
                   tab_inner_x=half_grip-tab_thickness, tab_pocket_clearance=tab_clearance,
                   half_grip=half_grip, rail_stations=rail_stations, rail_bolts=rail_bolts)
    half = horn_half(**options)
    jaw = bulb_clamp.clamp_jaw(**options)
    jaw.extend(rail_cutters(**dict(options, rail_bolts=[bolt for bolt in rail_bolts if bolt[0] == lower])))
    # Trim the ribs against the actual flared shell, including the radial assembly clearance.
    jaw.append(dict(type="negative", shape="cylinder", r=outer_neck+tab_clearance,
                    h=throat_z-neck_start+tab_clearance, pos=[0,0,neck_start-tab_clearance]))
    jaw.append(horn_loft(**dict(options, neck_radius=outer_neck+tab_clearance,
                                margin=wall+tab_clearance, kind="negative")))
    print_pieces = {}
    poses = {}
    layout = {}
    jaw_print = dict(type="rotation", objects=jaw, rot=[0,0,0], pos=[0,0,0])
    flange_width = width*pitch - grid_clearance
    flange_height = height*pitch - grid_clearance
    envelope_w = max(flange_width, 2*jaw_radius)
    envelope_h = max(flange_height, 2*(shared_y+tab_edge), face_height+2*(wall+rail_extension))
    first_jaw_x = envelope_w/2 + 1.5*gap + jaw_radius
    for side, label, angle in ((-1, "left", 0), (1, "right", 180)):
        horn_name = "horn_" + label
        jaw_name = "clamp_" + label
        print_pieces[horn_name] = []
        print_pieces[horn_name].append(dict(type="rotation", objects=half, pos=[0, 0, sheet_z], rot=[180, 0, angle]))
        poses[horn_name] = dict(pos=[0, 0, sheet], rot=[0, 0, 0])
        layout[horn_name] = [side*gap/2, 0, 0]
        print_pieces[jaw_name] = []
        print_pieces[jaw_name].append(jaw_print)
        poses[jaw_name] = dict(pos=[0,0,depth], rot=[180,0,angle])
        layout[jaw_name] = [first_jaw_x + (0 if side == -1 else jaw_radius + gap), 0, 0]

    print_pieces["diffuser"] = []
    print_pieces["diffuser"].append(mounting_plate(**dict(options, thickness=sheet)))
    poses["diffuser"] = dict(pos=[0, 0, 0], rot=[0, 0, 0])
    layout["diffuser"] = [0, (envelope_h+flange_height)/2 + gap, 0]
    thing["print_layout"] = layout
    thing["print_pieces"] = print_pieces
    thing["assembly_poses"] = poses
    thing["assembly"] = []
    for name, components in print_pieces.items():
        thing["assembly"].append(dict(type="rotation", objects=components, **poses[name]))
        thing["components"].append(dict(type="rotation", objects=components, rot=[0, 0, 0], pos=layout[name]))

    # Render the joining hardware using exactly the same datums as the cutters.
    hardware = []
    for z, y in rail_bolts:
        side = 1 if y > 0 else -1
        group = "shared_bolts" if z == lower else "horn_bolts"
        hardware.append(dict(group=group, origin=[side*half_grip,y,depth-z],
                             axis=[side,0,0], grip=2*half_grip, length=16, head_inset=head_inset, nut_bearing=2*half_grip-nut_recess))
    thing["clamp_hardware"] = hardware
    thing["face_hardware"] = face_hardware
