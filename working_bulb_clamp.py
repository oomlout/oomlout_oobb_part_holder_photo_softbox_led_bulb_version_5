"""Two side-printed circular jaws retain the bulb lip and the horn ring."""
import math


def seam_bolts(**kwargs):
    """One half carries one recessed head and one anti-rotation nut channel."""
    half_width = kwargs["outer_jaw_radius"]
    y = kwargs["cross_y"]
    z = kwargs["bolt_z"]
    half_grip = kwargs.get("half_grip", 6)
    bore_radius = kwargs.get("bolt_radius", 1.7)
    head_radius = kwargs.get("head_access_radius", 3.25)
    nut_flats = kwargs.get("nut_flats", 5.8)
    overlap = kwargs.get("overlap", 0.05)
    start = -half_width - overlap
    cut_depth = half_width - half_grip + overlap
    nut_radius = nut_flats / math.sqrt(3)
    points = [(nut_radius * math.cos(i * math.pi / 3),
               nut_radius * math.sin(i * math.pi / 3)) for i in range(6)]
    cutters = []
    for ordinate in (-y, y):
        cutters.append(dict(type="negative", shape="cylinder", r=bore_radius, h=half_width + 2*overlap,
                            pos=[start, ordinate, z], rot=[0, 90, 0]))
    cutters.append(dict(type="negative", shape="cylinder", r=head_radius, h=cut_depth,
                        pos=[start, -y, z], rot=[0, 90, 0]))
    cutters.append(dict(type="negative", shape="polygon", points=points, h=cut_depth,
                        pos=[start, y, z], rot=[0, 90, 0]))
    return cutters


def clamp_jaw(**kwargs):
    clearance = kwargs["clearance_radius"]
    clamp = kwargs["clamp_radius"]
    ring = kwargs["ring_radius"]
    neck = kwargs["outer_neck_radius"]
    radius = kwargs["outer_jaw_radius"]
    flat = kwargs["print_flat_x"]
    ring_z = kwargs["ring_groove_z"]
    ring_depth = kwargs["ring_groove_depth"]
    thickness = kwargs["jaw_depth"]
    cross_y = kwargs["cross_y"]
    rear_land = kwargs.get("rear_land", 3)
    bulb_depth = kwargs["lip_depth"] + kwargs.get("lip_axial_play", 0.2)
    radial_play = kwargs.get("ring_radial_play", 0.25)
    half_grip = kwargs.get("half_grip", 6)
    gap = kwargs.get("jaw_gap", 0.3)
    overlap = kwargs.get("overlap", 0.05)
    ear_edge = kwargs.get("ear_edge", 4.5)
    span = 2*(radius+ear_edge+cross_y)
    pieces = []
    pieces.append(dict(type="positive", shape="cylinder", r=radius, h=thickness))
    # Each pair of small ears carries a transverse M3 fastener at the split.
    for side in (-1, 1):
        y = radius-3 if side == 1 else -cross_y-ear_edge
        pieces.append(dict(type="positive", shape="cube", size=[half_grip, cross_y+ear_edge-radius+3, thickness],
                           pos=[-half_grip, y, 0]))
    pieces.append(dict(type="negative", shape="cylinder", r=clamp, h=thickness+2*overlap, pos=[0,0,-overlap]))
    pieces.append(dict(type="negative", shape="cylinder", r=clearance, h=bulb_depth, pos=[0,0,rear_land]))
    sphere_z = rear_land - math.sqrt(clearance**2 - clamp**2)
    pieces.append(dict(type="negative", shape="sphere", r=clearance, pos=[0,0,sphere_z]))
    pieces.append(dict(type="negative", shape="cylinder", r=ring+radial_play, h=ring_depth, pos=[0,0,ring_z]))
    pieces.append(dict(type="negative", shape="cylinder", r=neck+radial_play, h=thickness-ring_z+overlap,
                       pos=[0,0,ring_z]))
    pieces.extend(seam_bolts(**dict(kwargs, bolt_z=thickness/2)))
    pieces.append(dict(type="negative", shape="cube", size=[span,2*span,thickness+2*overlap],
                       pos=[-gap/2,-span,-overlap]))
    # A shallow chord provides a stable bed contact while retaining the circular silhouette.
    pieces.append(dict(type="negative", shape="cube", size=[span,2*span,thickness+2*overlap],
                       pos=[-span-flat,-span,-overlap]))
    return pieces
