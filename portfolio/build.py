#!/usr/bin/env python3
"""Builds the portfolio outputs from two sources: ENGINEERING_PORTFOLIO.md (prose) and claims.toml (the evidence map).

    python portfolio/build.py --sync     write the evidence-map table into the markdown
    python portfolio/build.py --check    fail if the table is stale, a link or label is invalid, or forbidden text is present
    python portfolio/build.py --site     check, then write the static site to portfolio/_site
    python portfolio/build.py --pdf      render the PDF with a headless Chromium (needs playwright; optional)
    python portfolio/build.py --online   also request every external link (needs network)

Standard library only (Python 3.11+). The page needs no JavaScript to read; scripts only filter and expand.
"""
import hashlib
import html
import json
import os
import re
import sys
import tomllib
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
MD = HERE / "ENGINEERING_PORTFOLIO.md"
README = HERE.parent / "README.md"
CLAIMS = HERE / "claims.toml"
OUT = HERE / "_site"
PDF = HERE / "Subham_Gupta_Engineering_Portfolio.pdf"
PDF_STAMP = HERE / "pdf.sha256"
BEGIN, END = "<!-- claims:begin -->", "<!-- claims:end -->"
SITE_URL = "https://subhamviky.github.io/subhamviky/"
ALLOWED = ("https://github.com/subhamviky/", "https://subhamviky.github.io/", "#",
           "https://enterprise-agentic-showcase-cvbpnzmp8t3d5r8s8eoz7j.streamlit.app/")
# Text that must never reach the public document: employer-confidential figures and names, and private career content.
FORBIDDEN = ["350M", "10,000", "300+", "Amazon", "sponsorship", "visa", "L6", "o2c-platform-hub",
             "Hyderabad", "Private |"]


def slug(text: str) -> str:
    return re.sub(r"\s+", "-", re.sub(r"[^a-z0-9\s-]", "", text.lower())).strip("-")


def source_hash() -> str:
    """Fingerprint of everything the PDF is rendered from."""
    h = hashlib.sha256()
    for f in (MD, CLAIMS, HERE / "template.html"):
        h.update(f.read_bytes())
    return h.hexdigest()


def github_slug(heading: str) -> str:
    """GitHub's heading anchor: lowercase, drop symbols and emoji, each space becomes a hyphen."""
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", heading.strip().lower()))


def readme_problems() -> list[str]:
    """In-page links in the profile README must point at a real heading, and details tags must balance."""
    if not README.exists():
        return []
    text = README.read_text(encoding="utf-8")
    fenced = re.sub(r"```.*?```", "", text, flags=re.S)
    anchors = {github_slug(h) for h in re.findall(r"^#{1,6} (.+)$", fenced, flags=re.M)}
    out = [f"README link #{a} matches no heading" for a in re.findall(r"\]\(#([^)\s]+)\)", fenced) if a not in anchors]
    if text.count("<details>") != text.count("</details>"):
        out.append("README has unbalanced <details> tags")
    return out


def load_claims() -> dict:
    with CLAIMS.open("rb") as f:
        return tomllib.load(f)


def table(claims: dict) -> str:
    rows = ["| Strength | Decision I made | What exists | Evidence |", "|---|---|---|---|"]
    for c in claims["claim"]:
        links = " · ".join(f"[{e['text']}]({e['url']})" for e in c["evidence"])
        label = claims["labels"].get(c["label"], c["label"]).split(":")[0]
        rows.append(f"| **{c['strength']}** | {c['decision']} | {c['output']} | *{label}*: {links} |")
    return "\n".join(rows)


def synced(md: str, claims: dict) -> str:
    head, rest = md.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{BEGIN}\n{table(claims)}\n{END}{tail}"


def problems(md: str, claims: dict) -> list[str]:
    out = []
    if synced(md, claims) != md:
        out.append("the evidence-map table is stale; run: python portfolio/build.py --sync")
    for c in claims["claim"]:
        for k in ("strength", "decision", "output", "label", "lens", "evidence"):
            if not c.get(k):
                out.append(f"claim '{c.get('strength')}': {k} is missing")
        if c.get("label") not in claims["labels"]:
            out.append(f"claim '{c.get('strength')}': unknown label {c.get('label')}")
        for lens in c.get("lens", []):
            if lens not in claims["lenses"]:
                out.append(f"claim '{c.get('strength')}': unknown lens {lens}")
        for e in c.get("evidence", []):
            if not e["url"].startswith(ALLOWED):
                out.append(f"claim '{c.get('strength')}': link outside the allowed hosts: {e['url']}")
    if not PDF.exists() or not PDF_STAMP.exists() or PDF_STAMP.read_text().strip() != source_hash():
        out.append("the PDF is older than its sources; run: python portfolio/build.py --pdf")
    slugs = {ch["slug"] for ch in parse(md)[1]}
    for p in claims["path"]:
        for s in p["chapters"]:
            if s != "all" and s not in slugs:
                out.append(f"path '{p['name']}': no chapter '{s}'")
    for c in claims["claim"]:
        for e in c["evidence"]:
            if e["url"].startswith("#") and e["url"][1:] not in slugs:
                out.append(f"claim '{c['strength']}': anchor {e['url']} matches no chapter")
    for anchor in re.findall(r"\]\(#([^)\s]+)\)", md):
        if anchor not in slugs:
            out.append(f"markdown link #{anchor} matches no chapter")
    for url in re.findall(r"\]\((https?://[^)\s]+)\)", md):
        if not url.startswith(ALLOWED):
            out.append(f"markdown link outside the allowed hosts: {url}")
    out += readme_problems()
    for word in FORBIDDEN:
        if re.search(rf"(?<![A-Za-z]){re.escape(word)}(?![A-Za-z])", md):
            out.append(f"forbidden text in the public document: {word!r}")
    return out


def inline(text: str) -> str:
    t = html.escape(text, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*\s][^*]*)\*(?![\w*])", r"<em>\1</em>", t)
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)


def render(lines: list[str]) -> str:
    """Paragraphs, ### headings, bullet lists and tables: the subset the document uses."""
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip() or ln.startswith("<!--"):
            i += 1
        elif ln.startswith("### "):
            out.append(f"<h3>{inline(ln[4:])}</h3>")
            i += 1
        elif ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], [r for r in rows[2:]]
            th = "".join(f"<th>{inline(c)}</th>" for c in head)
            tr = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "- ", "|", "<!--")):
                para.append(lines[i])
                i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


def parse(md: str) -> tuple[dict, list[dict]]:
    """Returns the front matter (title, subtitle, note) and the chapters (## sections)."""
    parts = re.split(r"^## ", md, flags=re.M)
    intro = [l for l in parts[0].splitlines() if l.strip()]
    front = {"title": intro[0][2:], "subtitle": intro[1].replace("**", ""), "note": intro[2]}
    chapters = []
    for block in parts[1:]:
        lines = block.splitlines()
        body = lines[1:]
        first = next((j for j, l in enumerate(body) if l.strip()), 0)
        lead = body[first] if body and not body[first].startswith(("#", "-", "|", "<!--")) else ""
        rest = body[first + 1:] if lead else body
        chapters.append({"title": lines[0], "slug": slug(lines[0]), "lead": lead, "body": rest})
    return front, chapters


def cards(claims: dict) -> str:
    out = []
    for c in claims["claim"]:
        links = " ".join(f'<a href="{e["url"]}">{html.escape(e["text"])}</a>' for e in c["evidence"])
        label = claims["labels"][c["label"]]
        name, _, why = label.partition(": ")
        out.append(
            f'<article class="card" data-lens="{" ".join(c["lens"])}">'
            f'<h3>{html.escape(c["strength"])}</h3>'
            f'<p><span class="k">Decision</span> {html.escape(c["decision"])}</p>'
            f'<p><span class="k">What exists</span> {html.escape(c["output"])}</p>'
            f'<p class="ev"><span class="badge {c["label"]}" title="{html.escape(why)}">{html.escape(name)}</span> {links}</p>'
            f"</article>")
    return "\n".join(out)


def build_site(md: str, claims: dict) -> None:
    front, chapters = parse(md)
    by = {c["slug"]: c for c in chapters}
    summary = by["summary"]
    chap_html = []
    for ch in chapters:
        if ch["slug"] in ("summary", "evidence-map"):
            continue
        chap_html.append(
            f'<details class="ch" id="{ch["slug"]}"><summary><span>{html.escape(ch["title"])}</span>'
            f'<small>{inline(ch["lead"])}</small></summary><div class="body">{render(ch["body"])}</div></details>')
    lenses = '<button class="chip on" data-lens="all">All</button>' + "".join(
        f'<button class="chip" data-lens="{k}">{html.escape(v)}</button>' for k, v in claims["lenses"].items())
    paths = "".join(
        f'<button class="chip" id="path-{slug(p["name"])}" data-path="{",".join(p["chapters"])}">{html.escape(p["name"])}</button>' for p in claims["path"])
    tpl = (HERE / "template.html").read_text(encoding="utf-8")
    page = (tpl.replace("{{TITLE}}", html.escape(front["title"])).replace("{{SUBTITLE}}", inline(front["subtitle"]))
            .replace("{{NOTE}}", inline(front["note"])).replace("{{LEAD}}", inline(summary["lead"]))
            .replace("{{SUMMARY}}", render(summary["body"])).replace("{{LENSES}}", lenses).replace("{{PATHS}}", paths)
            .replace("{{CARDS}}", cards(claims)).replace("{{CHAPTERS}}", "\n".join(chap_html))
            .replace("{{PDF}}", PDF.name))
    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(page, encoding="utf-8")
    if PDF.exists():
        (OUT / PDF.name).write_bytes(PDF.read_bytes())
    (OUT / "claims.json").write_text(json.dumps(claims["claim"], indent=1), encoding="utf-8")


def build_pdf(md: str, claims: dict) -> None:
    from playwright.sync_api import sync_playwright
    build_site(md, claims)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
        pg = b.new_page()
        pg.goto((OUT / "index.html").as_uri())
        pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
        pg.emulate_media(media="print")
        pg.pdf(path=str(PDF), format="A4", print_background=True, margin={"top": "16mm", "bottom": "16mm", "left": "14mm", "right": "14mm"})
        b.close()
    build_site(md, claims)
    PDF_STAMP.write_text(source_hash() + "\n")


def online(md: str, claims: dict) -> list[str]:
    urls = set(re.findall(r"\]\((https://[^)\s]+)\)", md)) | {e["url"] for c in claims["claim"] for e in c["evidence"] if e["url"].startswith("https")}
    urls.discard(SITE_URL)  # this page itself; it exists only after the first deploy
    bad = []
    for u in sorted(urls):
        try:
            req = urllib.request.Request(u, method="HEAD", headers={"User-Agent": "portfolio-link-check"})
            urllib.request.urlopen(req, timeout=20)
        except Exception as e:  # noqa: BLE001 - report any failure
            bad.append(f"{u}: {e}")
    return bad


def main(argv: list[str]) -> int:
    md, claims = MD.read_text(encoding="utf-8"), load_claims()
    if "--sync" in argv:
        MD.write_text(synced(md, claims), encoding="utf-8")
        md = MD.read_text(encoding="utf-8")
    errs = problems(md, claims)
    if "--pdf" in argv:  # rebuilding the PDF is the fix for a stale one
        errs = [e for e in errs if "PDF is older" not in e]
    if "--online" in argv:
        errs += online(md, claims)
    if errs:
        print(f"{len(errs)} problem(s):")
        for e in errs:
            print(" -", e)
        return 1
    if "--pdf" in argv:
        build_pdf(md, claims)
    elif "--site" in argv:
        build_site(md, claims)
    print("portfolio OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
