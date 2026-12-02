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


def mounting_plate(**kwargs):
    """The diffuser and the front flange use the same plate and perimeter grid."""
    width = kwargs.get("width", 7)
    height = kwargs.get("height", 7)
    thickness = kwargs.get("thickness", 3)
    z = kwargs.get("z", 0)

    plate = oobb.get_default_thing(type="softbox_face_plate")
    oobb.append_full(plate, type="positive", shape="oobb_plate",
                     width=width, height=height, depth=thickness)
    oobb.append_full(plate, type="negative", shape="oobb_holes", holes="perimeter",
                     width=width, height=height, both_holes=True)
    return dict(type="rotation", objects=plate["components"], pos=[0, 0, z])


def horn_half(**kwargs):
    width = kwargs["width"]
    height = kwargs["height"]
    depth = kwargs["depth"]
    clamp = kwargs["clamp_radius"]
    neck = kwargs["outer_neck_radius"]
    throat_z = kwargs["throat_z"]
    frame_z = kwargs["frame_z"]
    ring_start = kwargs["ring_start"]
    ring_radius = kwargs["ring_radius"]
    ring_depth = kwargs.get("horn_ring_depth", 2.4)
    wall = kwargs.get("wall", 2.4)
    flange_depth = kwargs.get("flange_depth", 3)
    overlap = kwargs.get("overlap", 0.05)

    pieces = []
    pieces.append(dict(type="positive", shape="cylinder", r=ring_radius, h=ring_depth, pos=[0,0,ring_start]))
    pieces.append(dict(type="positive", shape="cylinder", r=neck, h=throat_z-ring_start, pos=[0,0,ring_start]))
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
    for z, ordinate in kwargs["rail_bolts"]:
        pieces.append(dict(type="negative", shape="cylinder", r=kwargs.get("bolt_radius",1.7),
                           h=2*(kwargs["half_grip"]+overlap), rot=[0,90,0],
                           pos=[-kwargs["half_grip"]-overlap,ordinate,z]))
    pieces.append(horn_loft(**dict(kwargs, neck_radius=neck, margin=wall)))
    pieces.append(mounting_plate(**dict(kwargs, thickness=flange_depth, z=frame_z)))
    pieces.append(dict(type="negative", shape="cylinder", r=clamp, h=throat_z - ring_start + 2*overlap,
                       pos=[0, 0, ring_start - overlap]))
    pieces.append(horn_loft(**dict(kwargs, neck_radius=clamp, kind="negative")))
    pieces.append(face_profile(**dict(kwargs, kind="negative", z=frame_z, thickness=flange_depth + overlap)))
    span = max(width * oobb.gv("osp"), height * oobb.gv("osp"), 2*ring_radius) + 2*wall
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
    web = kwargs.get("groove_web", 1.6)
    front_land = kwargs.get("front_land", 2.2)
    axial_play = kwargs.get("lip_axial_play", 0.2)
    jaw_gap = kwargs.get("jaw_gap", 0.3)
    ring_depth = kwargs.get("horn_ring_depth", 2.4)
    ring_reach = kwargs.get("horn_ring_projection", 1.8)
    ring_play = kwargs.get("ring_axial_play", 0.4)
    radial_play = kwargs.get("ring_radial_play", 0.25)
    flat_depth = kwargs.get("print_flat_depth", 1)
    half_grip = kwargs.get("half_grip", 6)
    rail_extension = kwargs.get("rail_extension", 8)
    gap = kwargs.get("print_gap", 8)
    pitch = oobb.gv("osp")
    grid_clearance = oobb.gv("osp_minus")

    if min(width, height) < 3 or int(width) != width or int(height) != height:
        raise ValueError("The mounting grid must have at least three whole OOBB units on each axis")
    if not 0 < clamp < clearance or min(lip, wall, sheet, flange_depth, rear_land, front_land) <= 0:
        raise ValueError("Check the bulb profile, jaw lands, wall, sheet and flange dimensions")
    if min(jaw_gap, axial_play, ring_play, radial_play) < 0 or min(web,ring_depth,ring_reach,flat_depth) <= 0:
        raise ValueError("Check the two-groove clamp dimensions")
    if radial_play >= ring_reach or flat_depth >= wall:
        raise ValueError("Leave a retaining shoulder around the horn and material behind the print flat")
    ring_groove_z = rear_land + lip + axial_play + web
    ring_groove_depth = ring_depth + ring_play
    ring_start = ring_groove_z + ring_play/2
    jaw_depth = ring_groove_z + ring_groove_depth + front_land
    face_width = (width-2)*pitch - grid_clearance
    face_height = (height-2)*pitch - grid_clearance
    sheet_z = depth - sheet
    frame_z = sheet_z - flange_depth
    outer_neck = clearance + wall
    ring_radius = outer_neck + ring_reach
    jaw_radius = ring_radius + radial_play + wall
    flat = jaw_radius-flat_depth
    cross_y = jaw_radius+1.5
    # Preserve the first horn's round-to-square loft stations and face opening.
    rail_start = jaw_depth+0.4
    throat_z = max(2*lip + math.sqrt(clearance**2-clamp**2), rail_start+0.6)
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
    options = dict(kwargs)
    options.update(width=width,height=height,depth=depth,lip_depth=lip,clamp_radius=clamp,clearance_radius=clearance,
                   outer_neck_radius=outer_neck,throat_z=throat_z,frame_z=frame_z,face_width=face_width,face_height=face_height,
                   ring_start=ring_start,ring_radius=ring_radius,ring_groove_depth=ring_groove_depth,ring_groove_z=ring_groove_z,
                   outer_jaw_radius=jaw_radius,print_flat_x=flat,jaw_depth=jaw_depth,cross_y=cross_y,
                   half_grip=half_grip,rail_stations=rail_stations,rail_bolts=rail_bolts)
    half = horn_half(**options)
    jaw = bulb_clamp.clamp_jaw(**options)
    print_pieces = {}
    poses = {}
    layout = {}
    # Both jaws are the same part. With the outer flat down the lip recess
    # opens upwards and the circular bulb axis is parallel to the print bed.
    jaw_print = dict(type="rotation", objects=jaw, rot=[0, -90, 0], pos=[jaw_depth/2, 0, flat])
    flange_width = width*pitch - grid_clearance
    flange_height = height*pitch - grid_clearance
    envelope_w = max(flange_width, 2*flat)
    envelope_h = max(flange_height, 2*(cross_y+4.5), face_height+2*(wall+rail_extension))
    first_jaw_x = envelope_w/2 + 1.5*gap + jaw_depth/2
    for side, label, angle in ((-1, "left", 0), (1, "right", 180)):
        horn_name = "horn_" + label
        jaw_name = "clamp_" + label
        print_pieces[horn_name] = []
        print_pieces[horn_name].append(dict(type="rotation", objects=half, pos=[0, 0, sheet_z], rot=[180, 0, angle]))
        poses[horn_name] = dict(pos=[0, 0, sheet], rot=[0, 0, 0])
        layout[horn_name] = [side*gap/2, 0, 0]
        print_pieces[jaw_name] = []
        print_pieces[jaw_name].append(jaw_print)
        poses[jaw_name] = dict(pos=[side*flat, 0, depth-jaw_depth/2], rot=[180, -90, angle])
        layout[jaw_name] = [first_jaw_x + (0 if side == -1 else jaw_depth + gap), 0, 0]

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
    for side in (-1,1):
        hardware.append(dict(group="jaw_bolts", origin=[side*half_grip,-side*cross_y,depth-jaw_depth/2],
                             axis=[side,0,0], grip=2*half_grip, length=16))
    for z,y in rail_bolts:
        side = 1 if y > 0 else -1
        hardware.append(dict(group="horn_bolts", origin=[side*half_grip,y,depth-z],
                             axis=[side,0,0], grip=2*half_grip, length=16))
    thing["clamp_hardware"] = hardware
