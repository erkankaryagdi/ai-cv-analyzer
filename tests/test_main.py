import unittest

from main import home, bolumleri_bul


class AnalyzerTests(unittest.TestCase):
    def test_health_message(self):
        self.assertIn("message", home())

    def test_project_section(self):
        sections = bolumleri_bul("Projeler\nExample Project\nStajlar")
        self.assertEqual(sections["projeler"], "Example Project")

    def test_empty_text(self):
        self.assertEqual(bolumleri_bul(""), {})


if __name__ == "__main__":
    unittest.main()
