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
    def test_diffuser_pattern_and_shared_clamp_screws(self):
        import trimesh
        import numpy as np
        from shapely.geometry import GeometryCollection, LineString, Point, Polygon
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
                self.assertAlmostEqual(mesh.extents[0], 3 + 1.5 + 0.2 + 7 + 4 + 4, places=5)
                self.assertGreater(mesh.extents[2], 30)
                self.assertGreater(section(mesh=mesh, z=0.05).area, 100)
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
        # Each original bulb-end hole passes continuously through tab, rail, rail, tab.
        shared = [item for item in thing["clamp_hardware"] if item["group"] == "shared_bolts"]
        self.assertEqual(len(shared), 2)
        self.assertEqual(len(thing["clamp_hardware"]), 4)
        for fastener in shared:
            x, y, z = fastener["origin"]
            self.assertAlmostEqual(z,44.3)
            self.assertAlmostEqual(abs(y),31.757398,places=5)
            self.assertEqual((fastener["grip"],fastener["length"]), (12,16))
            for side, label in ((-1, "left"), (1, "right")):
                for name, sample_x in (("clamp_",4.5), ("horn_",1.5)):
                    profile = meshes[name+label].section(plane_origin=[side*sample_x,0,0], plane_normal=[1,0,0])
                    material = GeometryCollection()
                    for loop in profile.discrete:
                        material = material.symmetric_difference(Polygon(loop[:,1:3]))
                    centre = Point(y,z)
                    self.assertAlmostEqual(material.distance(centre),1.7,delta=0.01)
                    self.assertTrue(material.covers(Point(y,z+2.7)))
                    self.assertTrue(material.covers(Point(y,z-2.7)))
        # The sleeve ends above a plain circular throat, with no horn-side undercut.
        for from_rear in (7.4,8.0,10.0,12.0):
            outer = section(mesh=right,z=60-from_rear).intersection(ray).bounds[2]
            self.assertAlmostEqual(outer,24.5+2.4,delta=0.035)
