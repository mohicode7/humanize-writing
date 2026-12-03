import tempfile
import unittest
from pathlib import Path

from scripts.validate import validate


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "agents").mkdir()
        (self.root / "SKILL.md").write_text(
            "---\nname: sample-skill\ndescription: Edit supplied prose.\n---\n# Sample\n",
            encoding="utf-8",
        )
        (self.root / "agents/openai.yaml").write_text(
            'interface:\n  display_name: "Sample skill"\n'
            '  short_description: "Edit prose while preserving its facts"\n'
            '  default_prompt: "Use $sample-skill to edit this text."\n',
            encoding="utf-8",
        )
        for filename in ("LICENSE", "NOTICE"):
            (self.root / filename).write_text("Fixture notice.\n", encoding="utf-8")

    def test_valid_skill_and_external_link(self):
        (self.root / "README.md").write_text(
            "[skill](SKILL.md) and [source](https://example.com/not-fetched)\n",
            encoding="utf-8",
        )
        self.assertEqual(validate(self.root), [])

    def test_missing_local_resource_is_rejected(self):
        (self.root / "README.md").write_text("[missing](references/absent.md)\n", encoding="utf-8")
        self.assertTrue(any("Broken local link" in item for item in validate(self.root)))

    def test_link_outside_distribution_is_rejected(self):
        (self.root / "README.md").write_text("[outside](../private.txt)\n", encoding="utf-8")
        self.assertTrue(any("escapes the skill directory" in item for item in validate(self.root)))

    def test_invalid_yaml_is_rejected(self):
        (self.root / "SKILL.md").write_text("---\nname: [unclosed\n---\n", encoding="utf-8")
        self.assertTrue(any("Invalid YAML" in item for item in validate(self.root)))

    def test_wrong_invocation_name_is_rejected(self):
        metadata = self.root / "agents/openai.yaml"
        metadata.write_text(metadata.read_text(encoding="utf-8").replace("$sample-skill", "$other"), encoding="utf-8")
        self.assertTrue(any("declared skill name" in item for item in validate(self.root)))

    def test_missing_license_is_rejected(self):
        (self.root / "LICENSE").unlink()
        self.assertIn("Missing required file: LICENSE", validate(self.root))


if __name__ == "__main__":
    unittest.main()
