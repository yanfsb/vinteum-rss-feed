import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from scripts.generate_opml import generate_opml, load_blogs


class GenerateOpmlTests(unittest.TestCase):
    def test_loads_registry_and_generates_opml_outlines(self):
        with tempfile.TemporaryDirectory() as directory:
            registry = Path(directory) / "blogs.txt"
            registry.write_text(
                "# list\nAlice|https://alice.example/|https://alice.example/feed.xml\n",
                encoding="utf-8",
            )
            root = ET.fromstring(generate_opml(load_blogs(registry)))

        outline = root.find("./body/outline/outline")
        self.assertEqual(root.attrib["version"], "2.0")
        self.assertIsNotNone(outline)
        assert outline is not None
        self.assertEqual(outline.attrib["text"], "Alice")
        self.assertEqual(outline.attrib["xmlUrl"], "https://alice.example/feed.xml")
        self.assertEqual(outline.attrib["htmlUrl"], "https://alice.example/")

    def test_rejects_malformed_entries(self):
        with tempfile.TemporaryDirectory() as directory:
            registry = Path(directory) / "blogs.txt"
            registry.write_text("Alice|not-a-url|https://alice.example/feed.xml\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, r"HTTP\(S\)"):
                load_blogs(registry)

    def test_rejects_duplicate_feed_urls(self):
        with tempfile.TemporaryDirectory() as directory:
            registry = Path(directory) / "blogs.txt"
            registry.write_text(
                "Alice|https://alice.example/|https://feeds.example/a\n"
                "Bob|https://bob.example/|https://feeds.example/a\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "duplicate feed URL"):
                load_blogs(registry)


if __name__ == "__main__":
    unittest.main()
