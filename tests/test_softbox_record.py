"""Guard the editable catalogue and the two occurrences of the same jaw."""
from pathlib import Path
import tempfile
import unittest

import yaml
from working_oomp_populate import build_oomp_id, get_softboxes
from working_populate import definition


class RecordTests(unittest.TestCase):
    def test_each_print_has_a_unique_number_and_one_first_use(self):
        for part in get_softboxes():
            recipe = part["publication"]
            prints = [item for item in recipe["inventory"] if item.get("files")]
            self.assertEqual([item["index"] for item in prints], list(range(1, 6)))
            for item in prints:
                uses = [i for i, step in enumerate(recipe["steps"], 1) if item["key"] in step["loose_parts"]]
                self.assertEqual(uses, [item["step"]])
            self.assertEqual(recipe["steps"][2]["loose_parts"]["clamp_left"], 1)
            self.assertEqual(recipe["steps"][2]["loose_parts"]["clamp_right"], 1)

    def test_reject_unmatched_taxonomy_and_invalid_lip(self):
        identity = build_oomp_id(get_softboxes()[0])
        record = definition(identity=identity)
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / identity
            folder.mkdir()
            for key, value in (("depth", record["depth"]+1), ("lip_depth", 0), ("jaw_gap", -1)):
                with self.subTest(key=key):
                    (folder/"working.yaml").write_text(yaml.safe_dump(dict(record, **{key:value})))
                    with self.assertRaises(ValueError):
                        definition(root=tmp, identity=identity)
