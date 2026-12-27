"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1"


def arrange(**kwargs):
    from mathutils import Matrix
    def installed(file, factor, transform=Matrix.Identity(4), subset=None):
        with bpy.data.libraries.load(str(file),link=False) as (src,dst):
            dst.scenes = [subset or src.scenes[0]]
        origin=dst.scenes[0]
        bpy.context.window.scene=origin
        bpy.context.view_layer.update()
        poses = [(item,item.matrix_world.copy()) for item in origin.objects]
        bpy.context.window.scene=scene
        for item,pose in poses:
            if item.type!="MESH" or item.hide_render or "floor" in item.name.lower():
                continue
            clone=item.copy()
            clone.parent=None
            scene.collection.objects.link(clone)
            clone.matrix_world=transform @ Matrix.Scale(factor,4) @ pose
        bpy.data.scenes.remove(origin)
    installed(PART/"assembly/softbox.blend",100,Matrix.Translation((0,0,80)))
    bench(386,-6,pad=False)
    box("Stand foot","dark",(-83,12,1),(53,95,14),4)
    disc("Lamp stand","black",(-83,12,98),5,185,bevel=.6)
    box("Cross arm","dark",(-42,12,185),(96,13,11),2)
    disc("Lamp body","nickel",(0,0,173),22,25,bevel=3)
    cable("Lamp lead","black",[(0,0,185),(-12,4,196),(-58,7,190),(-96,27,157),(-114,55,38),(-133,70,2),(-161,75,-2),(-295,82,-2)],1.7)
    box("Photo subject","blue",(0,0,12),(54,39,36),2)
    box("Band","white",(0,0,19),(55,40,9),1)
    box("Lens","dark",(0,-23,15),(28,9,26),3)
    disc("Lens barrel","black",(0,-30,15),12,10,(90,0,0),bevel=1)
    disc("Lens glass","glass",(0,-36,15),9,3,(90,0,0),bevel=.6)
    camera(415,(-14,0,95),(.73,-1.7,.47))
