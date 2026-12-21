import unittest

from build import homepage_link, index_page


class HomepageLinkTests(unittest.TestCase):
    def test_homepage_link_is_optional(self):
        self.assertEqual(homepage_link(None), "")
        self.assertEqual(homepage_link({}), "")

    def test_homepage_link_escapes_the_url(self):
        link = homepage_link({"homepage": "https://example.com/?a=1&b=2"})
        self.assertIn('href="https://example.com/?a=1&amp;b=2"', link)
        self.assertIn("公式サイト ↗", link)

    def test_index_payload_includes_homepage(self):
        page = index_page([], {"owner__repo": {
            "repo": "owner/repo",
            "homepage": "https://example.com/",
        }}, {})
        self.assertIn('"homepage": "https://example.com/"', page)


if __name__ == "__main__":
    unittest.main()
