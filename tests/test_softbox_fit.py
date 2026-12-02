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

        flange = section(mesh=left, z=0.25).union(section(mesh=right, z=0.25))
        diffuser = section(mesh=sheet, z=0.25)
        self.assertEqual(len(diffuser.interiors), 40)
        aperture = max((Polygon(ring) for ring in flange.interiors), key=lambda p: p.area)
        self.assertEqual(aperture.bounds, (-22, -37, 22, 37))
        self.assertLess(diffuser.symmetric_difference(flange.union(aperture)).area, 1e-5)

        for name, mesh in meshes.items():
            self.assertAlmostEqual(mesh.bounds[0, 2], 0)
            if name.startswith("clamp_"):
                self.assertAlmostEqual(mesh.extents[2], 3 + 1.5 + 0.2 + 7 + 4 + 4, places=5)
                footprint = section(mesh=mesh, z=0.01)
                self.assertGreater(footprint.area, 700)
                self.assertEqual(footprint.geom_type, "Polygon")
                for y in (-34, 34):
                    self.assertTrue(footprint.covers(Point(-0.01,y)))
            pose = thing["assembly_poses"][name]
            transform = trimesh.transformations.euler_matrix(*np.radians(pose["rot"]))
            transform[:3, 3] = pose["pos"]
            mesh.apply_transform(transform)
        jaws = (meshes["clamp_left"], meshes["clamp_right"])
        self.assertLess(jaws[0].bounds[0,2], left.bounds[1,2])
        self.assertAlmostEqual(jaws[0].bounds[1, 2], 60, places=5)
        self.assertAlmostEqual(jaws[1].bounds[0, 0] - jaws[0].bounds[1, 0], 0, places=5)
        ray = LineString([(0, 0), (40, 0)])
        # Both shoulders retain the lip. The fit allowance applies only to its axial pocket.
        for from_rear, radius in ((2.99, 22.5), (3.01, 24.5), (4.69, 24.5), (4.71, 24.24), (5.45, 23.5), (6.5, 22.5)):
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

        for fastener in thing["clamp_hardware"]:
            x, y, z = fastener["origin"]
            sign = fastener["axis"][0]
            # Follow the head, bore, solid bearing shoulder and hex socket along this screw.
            for depth, radius in ((0.02,3.58), (1,2.65), (2.3,1.8), (5,1.8), (7,1.8),
                                  (9.7,1.8), (11.5,3.0)):
                sample = x - sign*depth
                tab = fastener["group"] == "shared_bolts" and abs(sample) > 3
                name = ("clamp_" if tab else "horn_") + ("right" if sample > 0 else "left")
                profile = meshes[name].section(plane_origin=[sample,0,0], plane_normal=[1,0,0])
                material = GeometryCollection()
                for loop in profile.discrete:
                    material = material.symmetric_difference(Polygon(loop[:,1:3]))
                centre = Point(y,z)
                self.assertAlmostEqual(material.distance(centre),radius,delta=0.025)
                if depth == 11.5:
                    # Gauge a 5.5 mm across-flats nut with a vertex along the build axis.
                    for angle in np.linspace(0,2*np.pi,6,endpoint=False):
                        self.assertFalse(material.covers(Point(y+3.175*np.sin(angle),z+3.175*np.cos(angle))))
                    self.assertTrue(material.covers(Point(y+3.15,z)))

        self.assertEqual(len(thing["face_hardware"]),4)
        for screw in thing["face_hardware"]:
            x,y,height = screw["origin"]
            self.assertEqual(height,3.5)
            horn = left if x < 0 else right
            for z,radius in ((0.25,1.8),(0.6,1.8),(2.5,2.65),(3.48,3.58)):
                surface = sheet if z < 0.5 else horn
                self.assertAlmostEqual(section(mesh=surface,z=z).distance(Point(x,y)),radius,delta=0.025)
            self.assertTrue(section(mesh=sheet,z=0.25).covers(Point(x+2.9,y)))
        # The sleeve ends above a plain circular throat, with no horn-side undercut.
        for from_rear in (7.4,8.0,10.0,12.0):
            outer = section(mesh=right,z=60-from_rear).intersection(ray).bounds[2]
            self.assertAlmostEqual(outer,24.5+2.4,delta=0.035)
