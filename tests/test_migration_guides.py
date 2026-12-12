from pathlib import Path
import re
import unittest


class MigrationGuideTests(unittest.TestCase):
    def test_provider_references_link_to_the_matching_guide(self):
        references = Path(__file__).resolve().parents[1] / "skills/polymorfa-migrate/references"
        for reference in references.glob("*.md"):
            with self.subTest(provider=reference.stem):
                guides = re.findall(r"https://docs\.polymorfa\.com/migrate/([a-z0-9-]+)", reference.read_text())
                self.assertEqual(set(guides), {reference.stem})
