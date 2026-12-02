"""Draw an axial section through the exported meshes at the split collar."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import numpy as np
import trimesh


def main(**kwargs):
    folder = kwargs["folder"]
    part = kwargs["part"]
    poses = kwargs["poses"]
    depth = part["depth"]
    rear_land = part.get("rear_land", 3)
    lip = part["lip_depth"]
    axial = part.get("lip_axial_play", 0.2)
    r = part["clearance_diameter"]/2
    neck = part["clamp_diameter"]/2
    rim_top = depth - rear_land - axial/2
    colours = dict(horn_right="#008e96", clamp_right="#39434c", bulb="#e5ac51")
    figure, ax = plt.subplots(figsize=(9,5.1), layout="constrained")
    for name in ("horn_right","clamp_right"):
        mesh = trimesh.load_mesh(folder/(name+".stl"))
        pose = poses[name]
        matrix = trimesh.transformations.euler_matrix(*np.radians(pose["rot"]))
        matrix[:3,3] = pose["pos"]
        mesh.apply_transform(matrix)
        profile = mesh.section(plane_normal=[0,1,0],plane_origin=[0,0.001,0])
        for loop in profile.discrete:
            ax.add_patch(Polygon(loop[:,[0,2]], facecolor=colours[name], edgecolor="#17292d", linewidth=0.7))
    silhouette = [(0,rim_top-lip),(r,rim_top-lip),(r,rim_top),(neck,rim_top),(neck,rim_top+5),(0,rim_top+5)]
    ax.add_patch(Polygon(silhouette, facecolor=colours["bulb"], edgecolor="#725525", linewidth=0.8))
    ring_z = depth-rear_land-lip-axial-part.get("groove_web",1.6)-part.get("ring_axial_play",0.4)/2
    center = ring_z - part["horn_ring_depth"]/2
    limits = [neck-4, r+14]
    ax.set_xlim(*limits)
    ax.set_ylim(center-8, rim_top+4.6)
    ax.set_aspect("equal")
    ax.annotate("Bulb rim", (r-.6,rim_top-lip/2), (limits[0]+.1,rim_top+2.4), fontsize=11,
                arrowprops=dict(arrowstyle="-",color="#513e22"),color="#513e22")
    wall = part.get("wall",2.4)
    ax.annotate("Horn ring", (r+wall+part["horn_ring_projection"]-.4,center), (limits[0]+.15,center-4.6),
                fontsize=11, arrowprops=dict(arrowstyle="-",color="#075a5d"),color="#075a5d")
    ax.annotate("Split jaw", (r+wall+part["horn_ring_projection"]+.85,center+3), (r+7.3,center+4.5),
                fontsize=11, arrowprops=dict(arrowstyle="-",color="#39434c"),color="#39434c")
    ax.set_xlabel("Distance from bulb axis (mm)")
    ax.set_ylabel("Height above diffuser (mm)")
    ax.spines[["top","right"]].set_visible(False)
    ax.set_title("How the two grooves retain the bulb and horn",loc="left",fontsize=15,pad=12)
    figure.supxlabel("Section through one jaw  ·  Bulb shown by its specified rim and neck  ·  AI-generated CAD illustration",
                     fontsize=8,color="#48585b")
    figure.savefig(folder/"renders"/"clamp_section.png", dpi=165)
    plt.close(figure)

