"""Measure the bolted sheet and removable clamp on freshly rendered parts."""
import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path


def section(**kwargs):
    from shapely.geometry import GeometryCollection, Polygon

    mesh = kwargs["mesh"]
    z = kwargs["z"]
    loops = mesh.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1]).discrete
    material = GeometryCollection()
    for loop in loops:
        material = material.symmetric_difference(Polygon(loop[:, :2]))
    return material


@unittest.skipUnless(shutil.which("openscad") and all(importlib.util.find_spec(module)
                     for module in ("oobb", "trimesh", "shapely")), "Requires the CAD and mesh tools")
class SoftboxFitTests(unittest.TestCase):
    def test_printed_sheet_bolts_to_both_halves(self):
        import trimesh
        import numpy as np
        from shapely.geometry import LineString, Point, Polygon
        import scad_help
        import working_softbox

        thing = {"components": []}
        working_softbox.get_softbox(thing, width=5, height=7, depth=60,
                                    clearance_diameter=49, clamp_diameter=45, lip_depth=1.5)
        meshes = {}
        with tempfile.TemporaryDirectory() as folder:
            scad_help.write_print_output(folder=folder, name="3dpr", components=thing["components"])
            layout = trimesh.load_mesh(Path(folder) / "3dpr.stl")
            self.assertEqual(len(layout.split()), 5)
            for name, components in thing["print_pieces"].items():
                scad_help.write_print_output(folder=folder, name=name, components=components)
                meshes[name] = trimesh.load_mesh(Path(folder) / f"{name}.stl")
                self.assertTrue(meshes[name].is_volume)
                self.assertEqual(len(meshes[name].split()), 1)

        left = meshes["horn_left"]
        right = meshes["horn_right"]
        sheet = meshes["diffuser"]
        self.assertEqual(tuple(sheet.extents), (74, 104, 0.5))
        self.assertEqual(set(meshes), {"horn_left", "horn_right", "clamp_left", "clamp_right", "diffuser"})

        flange = section(mesh=left, z=1.5).union(section(mesh=right, z=1.5))
        diffuser = section(mesh=sheet, z=0.25)
        self.assertEqual(len(diffuser.interiors), 40)
        aperture = max((Polygon(ring) for ring in flange.interiors), key=lambda p: p.area)
        self.assertEqual(aperture.bounds, (-22, -37, 22, 37))
        self.assertLess(diffuser.symmetric_difference(flange.union(aperture)).area, 1e-5)

        for name, mesh in meshes.items():
            self.assertAlmostEqual(mesh.bounds[0, 2], 0)
            if name.startswith("clamp_"):
                self.assertAlmostEqual(mesh.extents[0], 3 + 1.5 + 0.2 + 1.6 + 2.8 + 2.2, places=5)
                self.assertGreater(mesh.extents[2], 30)
                self.assertGreater(section(mesh=mesh, z=0.05).area, 130)
            pose = thing["assembly_poses"][name]
            transform = trimesh.transformations.euler_matrix(*np.radians(pose["rot"]))
            transform[:3, 3] = pose["pos"]
            mesh.apply_transform(transform)
        jaws = (meshes["clamp_left"], meshes["clamp_right"])
        self.assertLess(jaws[0].bounds[0,2], left.bounds[1,2])
        self.assertAlmostEqual(jaws[0].bounds[1, 2], 60, places=5)
        self.assertAlmostEqual(jaws[1].bounds[0, 0] - jaws[0].bounds[1, 0], 0.3, places=5)
        ray = LineString([(0, 0), (40, 0)])
        # Both shoulders retain the lip. The fit allowance applies only to its axial pocket.
        for from_rear, radius in ((2.99, 22.5), (3.01, 24.5), (4.69, 24.5), (4.71, 22.5)):
            cross_section = section(mesh=jaws[1], z=60-from_rear)
            self.assertAlmostEqual(cross_section.intersection(ray).bounds[0], radius, delta=0.035)
        # The second pocket captures a real flange on the horn. A translated flange must hit each shoulder.
        from shapely.affinity import translate
        groove_z = 3+1.5+0.2+1.6
        ring_z = 60-groove_z-0.2-1.2
        ring = section(mesh=right, z=ring_z)
        jaw = section(mesh=jaws[1], z=ring_z)
        self.assertAlmostEqual(ring.intersection(ray).bounds[2], 24.5+2.4+1.8, delta=0.035)
        self.assertAlmostEqual(jaw.intersection(ray).bounds[0] - ring.intersection(ray).bounds[2], 0.25, delta=0.035)
        for z in (60-groove_z+0.1,60-groove_z-2.8-0.1):
            self.assertGreater(ring.intersection(section(mesh=jaws[1],z=z)).area, 100)
        for distance in (0,0.3,1,3,10,35):
            self.assertLess(translate(jaw,xoff=distance).intersection(ring).area, 1e-7)
        self.assertEqual([item["group"] for item in thing["clamp_hardware"]].count("jaw_bolts"),2)
        self.assertEqual([item["group"] for item in thing["clamp_hardware"]].count("horn_bolts"),4)
