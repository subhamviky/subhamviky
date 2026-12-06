import unittest
from pathlib import Path
import build


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.md = build.MD.read_text(encoding="utf-8")
        self.claims = build.load_claims()

    def test_source_is_consistent(self):
        self.assertEqual(build.problems(self.md, self.claims), [])

    def test_stale_table_is_detected(self):
        stale = self.md.replace("First principles to transfer", "Changed")
        self.assertTrue(any("stale" in p for p in build.problems(stale, self.claims)))

    def test_forbidden_text_is_detected(self):
        leaked = self.md + "\nWorkflows with $350M+ volume at SAP.\n"
        found = build.problems(build.synced(leaked, self.claims), self.claims)
        self.assertTrue(any("'SAP'" in p for p in found))

    def test_unknown_label_and_host_are_detected(self):
        bad = {**self.claims, "claim": [{**self.claims["claim"][0], "label": "made-up",
               "evidence": [{"text": "x", "url": "https://example.com/a"}]}]}
        found = build.problems(build.synced(self.md, bad), bad)
        self.assertTrue(any("unknown label" in p for p in found))
        self.assertTrue(any("allowed hosts" in p for p in found))

    def test_every_claim_has_a_visible_label_on_the_site(self):
        out = build.cards(self.claims)
        self.assertEqual(out.count('class="badge'), len(self.claims["claim"]))

    def test_site_builds_without_scripts_needed_to_read(self):
        build.build_site(self.md, self.claims)
        page = (build.OUT / "index.html").read_text(encoding="utf-8")
        for ch in build.parse(self.md)[1]:
            if ch["slug"] not in ("summary", "evidence-map"):
                self.assertIn(f'id="{ch["slug"]}"', page)
        self.assertNotIn("{{", page)


if __name__ == "__main__":
    unittest.main()
