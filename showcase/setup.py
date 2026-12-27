"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_holder_photo_softbox_led_bulb_7_width_7_height_72_mm_depth_mr16_version_1"


ASSETS = ROOT / "showcase/models"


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
    installed(PART/"assembly/softbox.blend",100,Matrix.Translation((0,0,75)))
    bench(364,0,pad=False)
    # The flanged light rests on two 3 x 5 ledges. The outside edge of each
    # ledge is bolted to a cross-drilled 90 degree OOBB beam.
    for side in (-1,1):
        mesh(ASSETS/"ledge.stl","yellow",(side*60,0,74))
        mesh(ASSETS/"angle.stl","teal",(side*75,0,60),(0,0,90))
        mesh(ASSETS/"side.stl","dark",(side*82,0,52),(90,0,side*90))
        for y in (-15,15):
            hardware("bolt30",(side*88,y,67),(0,side*90,0))
            hardware("nut6",(side*68,y,67),(0,-side*90,0))
            hardware("bolt25",(side*45,y,83.5))
            hardware("spacer10",(side*45,y,64),shade="white")
            hardware("nut6",(side*45,y,58.8))
        for y in (-30,30):
            hardware("bolt30",(side*75,y,80))
            hardware("nut6",(side*75,y,54.8))
    disc("MR16 reference body","nickel",(0,0,168),22,24,bevel=3)
    cable("Lamp lead","black",[(0,0,180),(-7,4,200),(-65,32,170),(-105,36,82),(-119,49,8),(-152,70,2),(-295,82,2)],1.7)
    box("Photo subject","blue",(0,0,18),(54,39,36),2)
    box("Band","white",(0,0,25),(55,40,9),1)
    box("Lens","dark",(0,-23,21),(28,9,26),3)
    disc("Lens barrel","black",(0,-30,21),12,10,(90,0,0),bevel=1)
    disc("Lens glass","glass",(0,-36,21),9,3,(90,0,0),bevel=.6)
    camera(404,(0,0,96),(.72,-1.86,.84))
