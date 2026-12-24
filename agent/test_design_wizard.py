import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "scripts"))
import design_wizard as dw


class WizardTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name).resolve()

    def build(self, out, brand="متجري", **kw):
        return dw.apply_customizations("07-ecommerce-cta", out, {"brand_name": brand}, **kw)

    def test_arabic_names_stay_distinct(self):
        self.assertNotEqual(dw.slugify("متجري"), dw.slugify("مقهى الشام"))
        self.assertEqual(dw.slugify("My Shop!"), "my-shop")
        self.assertEqual(dw.slugify("../.."), "my-website")

    def test_keeps_user_files(self):
        out = self.tmp / "keep"
        out.mkdir()
        (out / "notes.txt").write_text("important")
        for force in (False, True):
            with self.assertRaises(SystemExit):
                self.build(out, force=force)
        self.assertEqual((out / "notes.txt").read_text(), "important")

    def test_force_replaces_generated_site(self):
        out = self.tmp / "site"
        self.build(out)
        with self.assertRaises(SystemExit):
            self.build(out)
        self.build(out, force=True)

    def test_missing_image_keeps_old_site(self):
        out = self.tmp / "site"
        self.build(out)
        with self.assertRaises(SystemExit):
            self.build(out, force=True, hero_image=self.tmp / "absent.png")
        self.assertTrue((out / "index.html").is_file())

    def test_protected_paths(self):
        # Checks the guard alone, so a regression cannot delete real folders.
        for out in (dw.REPO_ROOT, Path.home().resolve(), dw.TEMPLATES_DIR / "07-ecommerce-cta"):
            with self.assertRaises(SystemExit):
                dw.check_output_dir(out, force=True)

    def test_title_keeps_suffix_and_escapes(self):
        out, _ = self.build(self.tmp / "t", brand="A <b> & B")
        page = (out / "index.html").read_text(encoding="utf-8")
        title = page.split("<title>")[1].split("</title>")[0]
        self.assertIn("A &lt;b&gt; &amp; B", title)
        self.assertIn("Template", title)

    def test_every_template_builds(self):
        for slug in dw.ALL_TEMPLATES:
            dw.apply_customizations(slug, self.tmp / slug, {"brand_name": "X", "direction": "rtl"})


if __name__ == "__main__":
    unittest.main()
