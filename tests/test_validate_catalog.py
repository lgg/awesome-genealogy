import unittest

from scripts.validate_catalog import SECTIONS, canonical_url, validate


def catalog():
    return "## Contents\n\n## Resource Labels\n\n" + "\n\n".join(
        f"## {section}\n\n- [Item {i}](https://example.com/{i}) - "
        + ("Description." if section == SECTIONS[-1] else "\x60Free\x60 — Description.")
        for i, section in enumerate(SECTIONS)
    )


class CatalogTests(unittest.TestCase):
    def test_valid_catalog(self):
        self.assertEqual(validate(catalog()), ([], len(SECTIONS)))

    def test_duplicate_name_across_sections(self):
        errors, _ = validate(catalog().replace("[Item 1]", "[ITEM 0]"))
        self.assertTrue(any("duplicate name" in error for error in errors))

    def test_duplicate_url(self):
        errors, _ = validate(catalog().replace("https://example.com/1)", "https://example.com/0/)"))
        self.assertTrue(any("duplicate URL" in error for error in errors))

    def test_github_normalization(self):
        self.assertEqual(canonical_url("http://www.github.com/Owner/Repo.git/"),
                         canonical_url("https://github.com/owner/repo"))
        self.assertNotEqual(canonical_url("https://github.com/owner/repo/tree/main/docs"),
                            canonical_url("https://github.com/owner/repo"))
        self.assertNotEqual(canonical_url("https://example.com/docs#one"),
                            canonical_url("https://example.com/docs#two"))

    def test_paid_label_rejected(self):
        errors, _ = validate(catalog().replace("\x60Free\x60", "\x60Paid\x60", 1))
        self.assertTrue(any("expected Free or Freemium" in error for error in errors))

    def test_open_source_with_freemium(self):
        self.assertEqual(validate(catalog().replace("\x60Free\x60", "\x60Open Source\x60 \x60Freemium\x60", 1))[0], [])

    def test_empty_section(self):
        errors, _ = validate(catalog().replace("- [Item 0](https://example.com/0) - \x60Free\x60 — Description.", ""))
        self.assertTrue(any("empty catalog section" in error for error in errors))

    def test_malformed_entry(self):
        errors, _ = validate(catalog().replace("- [Item 0]", "- Item 0"))
        self.assertTrue(any("expected a catalog entry" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
