"""Side-printed bulb clamp with two tabs that share the horn seam screws."""
import math


def clamp_jaw(**kwargs):
    clearance = kwargs["clearance_radius"]
    clamp = kwargs["clamp_radius"]
    radius = kwargs["outer_jaw_radius"]
    flat = kwargs["print_flat_x"]
    collar_depth = kwargs["collar_depth"]
    depth = kwargs["jaw_depth"]
    shared_y = kwargs["shared_y"]
    shared_z = kwargs["shared_z"]
    inner_x = kwargs["tab_inner_x"]
    edge = kwargs["tab_edge"]
    half_grip = kwargs.get("half_grip", 6)
    rear_land = kwargs.get("rear_land", 3)
    bulb_depth = kwargs["lip_depth"] + kwargs.get("lip_axial_play", 0.2)
    gap = kwargs.get("jaw_gap", 0.3)
    overlap = kwargs.get("overlap", 0.05)
    bolt_radius = kwargs.get("bolt_radius", 1.7)
    tool_radius = kwargs.get("tool_radius", 4.5)
    bed_angle = kwargs.get("jaw_print_angle", 45)
    neck = kwargs["outer_neck_radius"]
    span = 2*(radius + shared_y + edge)
    pieces = []
    pieces.append(dict(type="positive", shape="cylinder", r=radius, h=collar_depth))

    # In print coordinates, layers grow from the flat back toward the split.
    # Ramp from the collar to each screw pad so the tabs grow out of the body.
    root_x = 0.76 * flat
    mid_x = (root_x + half_grip)/2
    root_y = math.sqrt((radius-2.6)**2 - root_x**2)
    mid_y = math.sqrt((neck+1.4)**2 - mid_x**2)
    stations = [(root_x, root_y, 3.4, collar_depth),
                (mid_x, mid_y, 5.6, (collar_depth+depth)/2),
                (half_grip, shared_y-edge, 2*edge, depth),
                (inner_x, shared_y-edge, 2*edge, depth)]
    for side in (-1, 1):
        for start, end in zip(stations, stations[1:]):
            profiles = []
            for x, ordinate, width, reach in (start, end):
                y = ordinate if side > 0 else -ordinate-width
                profiles.append(dict(type="positive", shape="cube", pos=[-x-overlap,y,0],
                                     size=[overlap,width,reach]))
            pieces.append(dict(type="hull", objects=profiles))
        # Keep a flat seat and straight tool access from the outside of each pad.
        pieces.append(dict(type="negative", shape="cylinder", r=tool_radius, h=radius-half_grip+overlap,
                           pos=[-radius-overlap,side*shared_y,shared_z], rot=[0,90,0]))
        pieces.append(dict(type="negative", shape="cylinder", r=bolt_radius, h=radius+overlap,
                           pos=[-radius,side*shared_y,shared_z], rot=[0,90,0]))

    pieces.append(dict(type="negative", shape="cylinder", r=clamp, h=collar_depth+2*overlap, pos=[0,0,-overlap]))
    pieces.append(dict(type="negative", shape="cylinder", r=clearance, h=bulb_depth, pos=[0,0,rear_land]))
    sphere_z = rear_land - math.sqrt(clearance**2 - clamp**2)
    pieces.append(dict(type="negative", shape="sphere", r=clearance, pos=[0,0,sphere_z]))
    pieces.append(dict(type="negative", shape="cube", size=[span,2*span,depth+2*overlap],
                       pos=[-gap/2,-span,-overlap]))
    flat_cutter = []
    flat_cutter.append(dict(type="positive", shape="cube", size=[span,2*span,depth+2*overlap],
                            pos=[-span-flat,-span,-overlap]))
    pieces.append(dict(type="rotation", typetype="negative", objects=flat_cutter, rot=[0,0,-bed_angle]))
    return pieces
