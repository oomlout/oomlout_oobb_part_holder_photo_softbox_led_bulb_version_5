"""Show the bulb rim and the stack of printed parts at a shared seam screw."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Polygon, Rectangle
import numpy as np
import trimesh


def main(**kwargs):
    folder = kwargs["folder"]
    part = kwargs["part"]
    poses = kwargs["poses"]
    hardware = kwargs["hardware"]
    rear_land = part.get("rear_land", 3)
    axial_play = part.get("lip_axial_play", 0.2)
    depth = part["depth"]
    rim_radius = part["clearance_diameter"]/2
    neck_radius = part["clamp_diameter"]/2
    rim_top = depth-rear_land-axial_play/2
    bolt = next(item for item in hardware if item["group"] == "shared_bolts" and item["axis"][0] > 0)
    head_x, bolt_y, bolt_z = bolt["origin"]
    nut_x = head_x-bolt["nut_bearing"]
    head_x -= bolt["head_inset"]
    teal, charcoal, amber, steel = "#008e96", "#39434c", "#e5ac51", "#c5cbd0"

    figure, (seat, joint) = plt.subplots(1, 2, figsize=(10,4.5), layout="constrained")
    for name in ("horn_left", "horn_right", "clamp_left", "clamp_right"):
        mesh = trimesh.load_mesh(folder/(name+".stl"))
        pose = poses[name]
        matrix = trimesh.transformations.euler_matrix(*np.radians(pose["rot"]))
        matrix[:3,3] = pose["pos"]
        mesh.apply_transform(matrix)
        colour = teal if name.startswith("horn") else charcoal
        for axis, y in ((seat,0.001), (joint,bolt_y)):
            profile = mesh.section(plane_normal=[0,1,0], plane_origin=[0,y,0])
            for loop in profile.discrete:
                axis.add_patch(Polygon(loop[:,[0,2]], facecolor=colour, edgecolor="#1d2a2e", linewidth=0.65))
    lip = part["lip_depth"]
    bulb = [(0,rim_top-lip),(rim_radius,rim_top-lip),(rim_radius,rim_top),
            (neck_radius,rim_top),(neck_radius,rim_top+6),(0,rim_top+6)]
    seat.add_patch(Polygon(bulb, facecolor=amber, edgecolor="#725525", linewidth=0.7))
    seat.set_xlim(neck_radius-5, rim_radius+10)
    seat.set_ylim(depth-15, depth+2.5)
    seat.set_title("Bulb rim in the jaw groove")
    screw_profile = [(head_x-bolt["length"],bolt_z-1.5), (head_x-1.65,bolt_z-1.5),
                     (head_x-0.15,bolt_z-3), (head_x,bolt_z-3), (head_x,bolt_z+3),
                     (head_x-0.15,bolt_z+3), (head_x-1.65,bolt_z+1.5), (head_x-bolt["length"],bolt_z+1.5)]
    joint.add_patch(Polygon(screw_profile, facecolor=steel,edgecolor="#525d65",linewidth=0.8))
    joint.add_patch(Rectangle((nut_x-2.4,bolt_z-2.75),2.4,5.5,facecolor=steel,edgecolor="#525d65",linewidth=0.8))
    joint.set_xlim(head_x-bolt["length"]-1.5,head_x+5)
    joint.set_ylim(bolt_z-7,bolt_z+8)
    joint.set_title("One screw through both tabs and rails")
    seat.set_xlabel("Radius from bulb axis (mm)")
    joint.set_xlabel("Distance from horn seam (mm)")
    for axis in (seat,joint):
        axis.set_aspect("equal")
        axis.spines[["top","right"]].set_visible(False)
    seat.set_ylabel("Height above diffuser (mm)")
    figure.legend(handles=[Patch(color=amber,label="Bulb rim"),Patch(color=charcoal,label="Clamp jaw"),
                           Patch(color=teal,label="Horn"),Patch(color=steel,label="M3 screw and nut")],
                  loc="outside lower center", ncol=4, frameon=False)
    figure.supxlabel("AI-generated CAD sections. The bulb rim and screw are shown schematically.", fontsize=8, color="#48585b")
    figure.savefig(folder/"renders/clamp_section.png",dpi=165)
    plt.close(figure)
