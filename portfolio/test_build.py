import unittest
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
        leaked = self.md + "\nWorkflows with 350M+ volume.\n"
        found = build.problems(build.synced(leaked, self.claims), self.claims)
        self.assertTrue(any("'350M'" in p for p in found))

    def test_readme_anchors_resolve(self):
        self.assertEqual(build.readme_problems(), [])

    def test_every_reading_path_has_a_linkable_id(self):
        build.build_site(self.md, self.claims)
        page = (build.OUT / "index.html").read_text(encoding="utf-8")
        names = {p["name"] for p in self.claims["path"]}
        self.assertTrue({"2 minutes", "10 minutes", "Leadership brief", "Everything"} <= names)
        for p in self.claims["path"]:
            self.assertIn(f'id="path-{build.slug(p["name"])}"', page)

    def test_role_cards_link_to_generated_chapters(self):
        build.build_site(self.md, self.claims)
        page = (build.OUT / "index.html").read_text(encoding="utf-8")
        role_nav = page.split('<nav class="role-paths" aria-label="Explore by role">', 1)[1].split("</nav>", 1)[0]
        for role, chapter_id in (
            ("Customer-Facing Applied AI / FDE / Specialist SA", "customer-solutions-and-applied-ai-architecture"),
            ("Agentic AI Platform / Staff-Principal Engineering", "shared-platform-and-agentic-ai-architecture"),
            ("Commerce, Billing &amp; Payments Platform Architecture", "commerce-billing-and-payments-platform-architecture"),
        ):
            self.assertIn(f'<a href="#{chapter_id}">{role}', role_nav)
            self.assertEqual(page.count(f'id="{chapter_id}"'), 1)
            self.assertTrue(any(chapter_id in path["chapters"] for path in self.claims["path"]))

    def test_stale_pdf_is_detected(self):
        changed = self.md + "\nAn added sentence.\n"
        build.MD.write_text(changed, encoding="utf-8")
        try:
            found = build.problems(build.synced(changed, self.claims), self.claims)
        finally:
            build.MD.write_text(self.md, encoding="utf-8")
        self.assertTrue(any("PDF is older" in p for p in found))

    def test_unknown_label_and_host_are_detected(self):
        bad = {**self.claims, "claim": [{**self.claims["claim"][0], "label": "made-up",
               "evidence": [{"text": "x", "url": "https://example.com/a"}]}]}
        found = build.problems(build.synced(self.md, bad), bad)
        self.assertTrue(any("unknown label" in p for p in found))
        self.assertTrue(any("allowed hosts" in p for p in found))

    def test_every_claim_has_a_visible_label_on_the_site(self):
        out = build.cards(self.claims)
        self.assertEqual(out.count('class="badge'), len(self.claims["claim"]))
        for label, description in self.claims["labels"].items():
            name, _, tooltip = description.partition(": ")
            count = sum(claim["label"] == label for claim in self.claims["claim"])
            self.assertEqual(out.count(f'class="badge {label}" title="{tooltip}">{name}</span>'), count)

    def test_site_builds_without_scripts_needed_to_read(self):
        build.build_site(self.md, self.claims)
        page = (build.OUT / "index.html").read_text(encoding="utf-8")
        for ch in build.parse(self.md)[1]:
            if ch["slug"] not in ("summary", "evidence-map"):
                self.assertIn(f'id="{ch["slug"]}"', page)
        self.assertNotIn("{{", page)


if __name__ == "__main__":
    unittest.main()
