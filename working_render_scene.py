"""Blender background worker. Studio poses use the coordinate system of the STLs."""
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Matrix, Vector
import numpy as np


def material(**kwargs):
    name = kwargs["name"]
    color = kwargs["color"]
    roughness = kwargs.get("roughness", 0.4)
    metallic = kwargs.get("metallic", 0)
    transmission = kwargs.get("transmission", 0)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*color, 1)
    shader.inputs["Metallic"].default_value = metallic
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Transmission Weight"].default_value = transmission
    return mat


def turned_mesh(**kwargs):
    """Make revolved hardware. Six-sided stations form the socket and nut flats."""
    name = kwargs["name"]
    profile = kwargs["profile"]
    mat = kwargs["mat"]
    close = kwargs.get("close", False)
    segments = 48
    vertices, faces = [], []
    for radius, z, sides in profile:
        for point in range(segments):
            angle = point * math.tau / segments
            r = radius
            if sides == 6:
                r *= math.cos(math.pi / 6) / math.cos(angle % (math.pi / 3) - math.pi / 6)
            vertices.append((r * math.cos(angle), r * math.sin(angle), z))
    for ring in range(len(profile) if close else len(profile) - 1):
        next_ring = (ring + 1) % len(profile)
        for point in range(segments):
            other = (point + 1) % segments
            faces.append((ring*segments+point, ring*segments+other, next_ring*segments+other, next_ring*segments+point))
    if not close:
        faces.append(tuple(reversed(range(segments))))
        faces.append(tuple(range((len(profile)-1)*segments, len(profile)*segments)))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.materials.append(mat)
    mesh.update()
    return mesh


def hardware(**kwargs):
    group = kwargs["group"]
    origin = Vector(kwargs["origin"])
    axis = Vector(kwargs["axis"])
    grip = kwargs["grip"]
    length = kwargs["length"]
    mat = kwargs["mat"]
    washer = kwargs.get("washer", False)
    bearing = 0.5 if washer else 0
    stack = []
    stack.append(dict(name="M3 socket screw", offset=bearing, close=False, profile=[
        (1.25,-length,0), (1.5,-length+0.25,0), (1.5,0,0), (2.6,0,0), (2.75,0.15,0),
        (2.75,2.8,0), (2.55,3,0), (1.44,3,6), (1.44,1.45,6)]))
    stack.append(dict(name="M3 nut", offset=-grip-2.4, close=True, profile=[
        (2.85,0,6), (3.175,0.28,6), (3.175,2.12,6), (2.85,2.4,6), (1.56,2.4,0), (1.56,0,0)]))
    if washer:
        stack.append(dict(name="M3 washer", offset=0, close=True, profile=[
            (2.95,0,0), (3.1,0.1,0), (3.1,0.4,0), (2.95,0.5,0), (1.6,0.5,0), (1.6,0,0)]))
    result = []
    for item in stack:
        mesh = turned_mesh(**item, mat=mat)
        obj = bpy.data.objects.new(item["name"], mesh)
        bpy.context.collection.objects.link(obj)
        obj.rotation_euler = axis.to_track_quat("Z", "Y").to_euler()
        obj.location = origin + axis * item["offset"]
        form = {"M3 socket screw":"screw", "M3 nut":"nut", "M3 washer":"washer"}[item["name"]]
        obj["bom"] = f"screw{length}" if form == "screw" else form
        obj["role"] = group + "." + form
        direction = -axis if form == "nut" else axis
        if group == "mount_bolts" and form == "nut":
            direction = Vector((1 if origin.x > 0 else -1, 0, 0))
        obj["insertion"] = list(direction)
        result.append((obj, group))
    return result


def load_model(**kwargs):
    job = kwargs["job"]
    details = job["details"]
    sheet = details.get("sheet_thickness", 0.5)
    flange_depth = details.get("flange_depth", 3)
    folder = Path(job["part_folder"])
    shell = material(name="OOBB teal", color=(0, 0.4397, 0.4735), roughness=0.4)
    jaws = material(name="Black PLA", color=(0.009, 0.009, 0.009), roughness=0.40)
    diffuser = material(name="Frosted diffuser", color=(0.84, 0.88, 0.86), roughness=0.52, transmission=0.18)
    steel = material(name="Satin stainless", color=(0.5, 0.55, 0.58), roughness=0.29, metallic=0.92)
    objects = []
    for name, pose in job["assembly_poses"].items():
        bpy.ops.wm.stl_import(filepath=str(folder / f"{name}.stl"))
        obj = bpy.context.selected_objects[0]
        surface = jaws if name.startswith("clamp_") else shell
        obj.data.materials.append(diffuser if name == "diffuser" else surface)
        for polygon in obj.data.polygons:
            polygon.use_smooth = True
        obj.data.set_sharp_from_angle(angle=math.radians(22))
        obj.location = pose["pos"]
        obj.rotation_euler = [math.radians(angle) for angle in pose["rot"]]
        obj["bom"] = "jaw" if name.startswith("clamp_") else name
        objects.append((obj, name))
    if job.get("book"):
        # Show only the measured rim and adjacent neck of the owner-supplied bulb.
        r = details["clearance_diameter"]/2
        neck = details["clamp_diameter"]/2
        lip = details["lip_depth"]
        z = details["depth"] - details.get("rear_land", 3) - details.get("lip_axial_play", 0.2)/2
        mesh = turned_mesh(name="Bulb fit reference", mat=diffuser,
                           profile=[(r,-lip,0),(r,0,0),(neck,0,0),(neck,7,0)])
        obj = bpy.data.objects.new("MR16 rim reference", mesh)
        bpy.context.collection.objects.link(obj)
        obj.location.z = z
        obj["bom"] = "bulb"
        objects.append((obj, "bulb"))
    for fastener in job["clamp_hardware"]:
        objects.extend(hardware(**fastener, mat=steel))
    # The README specifies the M3 half-pitch stations adjacent to the corners.
    xmax = (details["width"]-1)*7.5 - 7.5
    ymax = (details["height"]-1)*7.5
    for x in (-xmax, xmax):
        for y in (-ymax, ymax):
            objects.extend(hardware(group="face_bolts", origin=(x, y, 0), axis=(0, 0, -1),
                                    grip=sheet+flange_depth, length=8, mat=steel, washer=True))
    return objects


def studio(**kwargs):
    resolution = kwargs.get("resolution", (1440, 960))
    samples = kwargs.get("samples", 24)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.cycles.seed = 13
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for backend in ("OPTIX", "CUDA", "HIP", "METAL"):
        try:
            prefs.compute_device_type = backend
            prefs.refresh_devices()
            if any(device.type == backend for device in prefs.devices):
                for device in prefs.devices:
                    device.use = device.type == backend
                scene.cycles.device = "GPU"
                break
        except (TypeError, RuntimeError):
            continue
    scene.render.resolution_x, scene.render.resolution_y = resolution
    scene.render.resolution_percentage = 100
    scene.render.image_settings.color_mode = "RGB"
    scene.world.color = (0.45, 0.45, 0.45)
    scene.world.use_nodes = True
    background = scene.world.node_tree.nodes.get("Background")
    background.inputs["Color"].default_value = (0.78, 0.83, 0.88, 1)
    background.inputs["Strength"].default_value = 0.42
    bpy.ops.mesh.primitive_plane_add(size=200)
    bpy.context.object.data.materials.append(material(name="Studio floor", color=(0.58, 0.64, 0.65), roughness=0.85))
    bpy.ops.object.camera_add()
    scene.camera = bpy.context.object
    scene.camera.data.type = "ORTHO"
    return scene


def light(**kwargs):
    position = kwargs["position"]
    target = kwargs["target"]
    energy = kwargs["energy"]
    size = kwargs["size"]
    color = kwargs.get("color", (1, 1, 1))
    bpy.ops.object.light_add(type="AREA", location=position)
    lamp = bpy.context.object
    lamp.rotation_euler = (target-lamp.location).to_track_quat("-Z", "Y").to_euler()
    lamp.data.energy = energy
    lamp.data.shape = "DISK"
    lamp.data.size = size
    lamp.data.color = color
    return lamp


def render_view(**kwargs):
    scene = kwargs["scene"]
    job = kwargs["job"]
    view = kwargs["view"]
    models = kwargs["models"]
    mm = 0.01
    show = view["show"]
    opening = job["details"]["width"] * 15
    rotation = Matrix.Rotation(math.radians(view["pose"]), 4, "X")
    eye = Vector(view["eye"]).normalized()
    groups = {
        "assembled": ("horn_left", "horn_right", "clamp_left", "clamp_right", "diffuser",
                      "jaw_bolts", "horn_bolts", "mount_bolts", "face_bolts"),
        "open": ("horn_left", "horn_right", "clamp_left", "clamp_right", "jaw_bolts", "horn_bolts", "mount_bolts"),
        "exploded": ("horn_left", "horn_right", "clamp_left", "clamp_right", "diffuser"),
        "left": ("horn_left",), "sheet": ("diffuser",), "seat": ("clamp_left", "clamp_right"),
    }
    clouds, shown = [], []
    for obj, group, rest, vertices in models:
        role = obj.get("role", group)
        if show == "book":
            selected = view.get("groups", [])
            obj.hide_render = group not in selected and role not in selected
            if "single" in view:
                obj.hide_render = obj["bom"] != view["single"] or bool(shown)
        else:
            obj.hide_render = group not in groups[show]
        if obj.hide_render:
            continue
        offset = Vector((0, 0, 0))
        placement = rest
        if show == "book":
            offset = Vector(view.get("lift", {}).get(group, [0,0,0]))
            if role in view.get("add", []) or group in view.get("add", []):
                offset += Vector(obj.get("insertion", [0,0,0])) * view.get("travel", 0)
        if show == "exploded":
            offset.x = {"horn_left": -0.15, "horn_right": 0.15, "clamp_left": -0.28, "clamp_right": 0.28, "diffuser": 0}[group] * opening
            if group.startswith("clamp_"):
                offset.z = 0.27 * opening
            if group == "diffuser":
                offset.z = -0.32 * opening
        elif show == "seat":
            # The STL already stands on its flat outer edge in print coordinates.
            placement = Matrix.Identity(4)
            offset.x = (-0.13 if group == "clamp_left" else 0.13) * opening
            offset.y = (-0.12 if group == "clamp_left" else 0.12) * opening
        matrix = Matrix.Scale(mm, 4) @ rotation @ Matrix.Translation(offset) @ placement
        obj.matrix_world = matrix
        clouds.append(vertices @ np.array(matrix.to_3x3()).T + np.array(matrix.translation))
        shown.append(obj)
    if "expected" in view:
        from collections import Counter
        actual = Counter(obj["bom"] for obj in shown)
        if actual != Counter(view["expected"]):
            raise ValueError(f"Inventory mismatch in {view['name']}: {actual}")
    points = np.concatenate(clouds)
    floor = points[:, 2].min()
    for obj in shown:
        obj.location.z -= floor
    points[:, 2] -= floor
    camera = scene.camera
    floor_shader = bpy.data.materials["Studio floor"].node_tree.nodes.get("Principled BSDF")
    floor_color = (0.10, 0.16, 0.18) if show == "sheet" else (0.58, 0.64, 0.65)
    floor_shader.inputs["Base Color"].default_value = (*floor_color, 1)
    orientation = (-eye).to_track_quat("-Z", "Y")
    right = orientation @ Vector((1, 0, 0))
    up = orientation @ Vector((0, 1, 0))
    projected = points @ np.array([right, up, eye]).T
    low, high = projected.min(axis=0), projected.max(axis=0)
    center = (low+high)/2
    target = right*float(center[0]) + up*float(center[1]) + eye*float(center[2])
    aspect = scene.render.resolution_x / scene.render.resolution_y
    scale = 1.22 * max(high[0]-low[0], (high[1]-low[1])*aspect)
    camera.data.ortho_scale = scale
    camera.location = target + 6*eye
    camera.rotation_euler = orientation.to_euler()
    key = target + 2*eye - 2.5*right + Vector((0, 0, 3.7))
    fill = target + 1.5*eye + 2.7*right + Vector((0, 0, 1.7))
    rim = target - 2.6*eye + Vector((0, 0, 3.5))
    lights = [light(position=key, target=target, energy=360, size=2.8, color=(1, 0.94, 0.86)),
              light(position=fill, target=target, energy=145, size=2.6, color=(0.84, 0.93, 1)),
              light(position=rim, target=target, energy=320, size=2.3)]
    scene.render.filepath = str(Path(job["output"]) / (view["name"] + ".png"))
    if job.get("scene_path") and view["name"] == "book_cover":
        bpy.ops.wm.save_as_mainfile(filepath=job["scene_path"], compress=True)
    bpy.ops.render.render(write_still=True)
    for lamp in lights:
        bpy.data.objects.remove(lamp, do_unlink=True)


def main(**kwargs):
    job = kwargs["job"]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version = 0
    bpy.context.scene.world = bpy.data.worlds.new("Studio")
    scene = studio(**job.get("studio", {}))
    if job.get("book"):
        scene.render.film_transparent = True
        scene.render.image_settings.color_mode = "RGBA"
        bpy.data.objects["Plane"].hide_render = True
    objects = load_model(job=job)
    bpy.context.view_layer.update()
    models = []
    for obj, group in objects:
        vertices = np.empty(len(obj.data.vertices)*3, dtype=np.float32)
        obj.data.vertices.foreach_get("co", vertices)
        models.append((obj, group, obj.matrix_world.copy(), vertices.reshape(-1, 3)))
    for view in job["views"]:
        render_view(view=view, job=job, models=models, scene=scene)


if __name__ == "__main__":
    job_path = Path(sys.argv[sys.argv.index("--")+1])
    main(job=json.loads(job_path.read_text(encoding="utf-8")))
