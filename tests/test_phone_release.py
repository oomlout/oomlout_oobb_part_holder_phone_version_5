"""Check clean and filtered population without changing the checkout."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import yaml

import phone_catalogue
import working_oomp
import working_oomp_populate
import working_populate
import working_verify

ROOT = phone_catalogue.ROOT


class PhoneReleaseTests(unittest.TestCase):
    def rebuild(self, destination, selected):
        with patch.object(phone_catalogue, "ROOT", destination), \
                patch.object(working_oomp_populate, "ROOT", destination), \
                patch.object(working_oomp, "ROOT", destination):
            import shutil
            shutil.copytree(ROOT/"source_file/template_jinja", destination/"source_file/template_jinja")
            working_populate.main(filter=selected)
            working_oomp.main(filter=selected)

    def test_catalogue(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            self.rebuild(root, "")
            definitions = {p.parent.name for p in working_populate.DIRECTORY.glob("*/working.yaml")}
            for stage in ("parts_source", "parts"):
                self.assertEqual({p.name for p in (root/stage).iterdir()},definitions)
                for identity in definitions:
                    file = Path(stage)/identity/"working.yaml"
                    self.assertEqual(yaml.safe_load((root/file).read_bytes()),yaml.safe_load((ROOT/file).read_bytes()))

    def test_original_six_excludes_later_models(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            self.rebuild(root, "iphone_6_phone_model")
            for stage in ("parts_source", "parts"):
                path, = (root/stage).glob("*/working.yaml")
                self.assertEqual(yaml.safe_load(path.read_bytes())["display_name"], "iPhone 6")

    def test_refuse_swapped_buttons(self):
        with TemporaryDirectory() as temp:
            identity = next(working_populate.DIRECTORY.glob("*/working.yaml")).parent.name
            record = working_populate.definition(identity=identity)
            record["printed_pieces"][2]["role"] = "volume_down"
            path = Path(temp)/identity/"working.yaml"
            path.parent.mkdir()
            path.write_text(yaml.safe_dump(record),encoding="utf-8")
            with self.assertRaisesRegex(ValueError,"print order"):
                working_populate.definition(identity=identity, definition_dir=Path(temp))

    def test_released_kits(self):
        working_verify.main()
