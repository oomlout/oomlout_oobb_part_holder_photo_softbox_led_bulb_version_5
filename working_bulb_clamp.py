"""Flat-printed bulb clamp with two tabs that share the horn seam screws."""
import math


def clamp_jaw(**kwargs):
    clearance = kwargs["clearance_radius"]
    clamp = kwargs["clamp_radius"]
    radius = kwargs["outer_jaw_radius"]
    collar_depth = kwargs["collar_depth"]
    depth = kwargs["jaw_depth"]
    shared_y = kwargs["shared_y"]
    inner_x = kwargs["tab_inner_x"]
    edge = kwargs["tab_edge"]
    half_grip = kwargs.get("half_grip", 6)
    rear_land = kwargs.get("rear_land", 3)
    bulb_depth = kwargs["lip_depth"] + kwargs.get("lip_axial_play", 0.2)
    gap = kwargs.get("jaw_gap", 0)
    overlap = kwargs.get("overlap", 0.05)
    shoulder_land = kwargs.get("shoulder_land", 0.25)
    neck = kwargs["outer_neck_radius"]
    span = 2*(radius + shared_y + edge)
    pieces = []
    pieces.append(dict(type="positive", shape="cylinder", r=radius, h=collar_depth))

    # The broad annular face and both ears share the build plane at z=0.
    root_x = 0.72 * radius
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
        ear_start = radius-2.6
        ear_end = shared_y+edge
        pieces.append(dict(type="positive", shape="cube", size=[half_grip,ear_end-ear_start,collar_depth],
                           pos=[-half_grip,ear_start if side > 0 else -ear_end,0]))

    pieces.append(dict(type="negative", shape="cylinder", r=clamp, h=collar_depth+2*overlap, pos=[0,0,-overlap]))
    pieces.append(dict(type="negative", shape="cylinder", r=clearance, h=bulb_depth, pos=[0,0,rear_land]))
    # A narrow stop retains the rim. The rest of the return grows one layer at a time.
    pieces.append(dict(type="negative", shape="cylinder", r1=clearance-shoulder_land, r2=clamp,
                       h=clearance-clamp-shoulder_land, pos=[0,0,rear_land+bulb_depth]))
    sphere_z = rear_land - math.sqrt(clearance**2 - clamp**2)
    pieces.append(dict(type="negative", shape="sphere", r=clearance, pos=[0,0,sphere_z]))
    pieces.append(dict(type="negative", shape="cube", size=[span,2*span,depth+2*overlap],
                       pos=[-gap/2,-span,-overlap]))
    return pieces
