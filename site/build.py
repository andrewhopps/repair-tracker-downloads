"""Builds the Repair Tracker website (GitHub Pages) into an output folder.

    pip install markdown-it-py mdit-py-plugins
    python site/build.py _site

Copies the landing page, style and pictures from site/, and turns SETUP.md, LICENSE.md, PRIVACY.md and
RELEASE-NOTES.md (kept up to date by the "Publish new version" workflow) into pages with the same look.
The version number shown on the pages is the newest "## x.y.z" heading in RELEASE-NOTES.md.
"""
import html
import re
import shutil
import sys
from pathlib import Path

from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors_plugin

REPO = "https://github.com/andrewhopps/repair-tracker-downloads"
SITE = Path(__file__).resolve().parent
ROOT = SITE.parent

# Markdown file in the repository -> (page name, title, show a table of contents)
PAGES = {
    "SETUP.md": ("setup.html", "Setup guide", True),
    "LICENSE.md": ("license.html", "License", False),
    "PRIVACY.md": ("privacy.html", "Privacy", False),
    "RELEASE-NOTES.md": ("whats-new.html", "What's new", False),
}
LINKS = {md: page for md, (page, _, _) in PAGES.items()}
LINKS["README.md"] = "./"


def version() -> str:
    notes = (ROOT / "RELEASE-NOTES.md").read_text(encoding="utf-8")
    found = re.search(r"^##\s+v?(\d+\.\d+(?:\.\d+)?)", notes, re.M)
    if not found:
        return ""
    v = found.group(1)
    return v[:-2] if v.endswith(".0") and v.count(".") == 2 else v  # 1.0.0 -> 1.0


def fix_link(href: str) -> str:
    """Links between the .md files point at the matching pages; other repository files at GitHub."""
    if re.match(r"^[a-z]+:|^#|^/", href):
        return href
    path, _, anchor = href.partition("#")
    if path in LINKS:
        return LINKS[path] + ("#" + anchor if anchor else "")
    return f"{REPO}/blob/main/{href}"


def render(md_text: str, with_toc: bool) -> str:
    md = MarkdownIt("commonmark", {"html": False, "typographer": False}).enable(["table", "strikethrough"])
    md.use(anchors_plugin, min_level=2, max_level=3, permalink=False)
    tokens = md.parse(md_text)
    toc = []
    for i, tok in enumerate(tokens):
        for child in tok.children or []:
            if child.type == "link_open":
                child.attrSet("href", fix_link(child.attrGet("href") or ""))
        if tok.type == "heading_open" and tok.tag == "h2" and with_toc:
            text = tokens[i + 1].content
            toc.append(f'<li><a href="#{tok.attrGet("id")}">{html.escape(re.sub(r"[*`]", "", text))}</a></li>')
    body = md.renderer.render(tokens, md.options, {})
    if toc:
        nav = '<nav class="toc" aria-label="On this page"><strong>On this page</strong><ul>' + "".join(toc) + "</ul></nav>"
        # After the page title and its first paragraph.
        body = re.sub(r"(</h1>\s*(?:<p>.*?</p>\s*)?)", lambda m: m.group(1) + nav + "\n", body, count=1, flags=re.S)
    return body


def main() -> None:
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "_site").resolve()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    v = version()

    shutil.copytree(SITE / "img", out / "img")
    for name in ("style.css", "icon.svg"):
        shutil.copy(SITE / name, out / name)
    index = (SITE / "index.html").read_text(encoding="utf-8")
    (out / "index.html").write_text(index.replace("{{VERSION}}", v), encoding="utf-8")

    template = (SITE / "page.html").read_text(encoding="utf-8")
    for md_name, (page, title, with_toc) in PAGES.items():
        src = ROOT / md_name
        if not src.exists():
            print(f"skipping {md_name}: not found")
            continue
        body = render(src.read_text(encoding="utf-8"), with_toc)
        doc = template.replace("{{TITLE}}", html.escape(title)).replace("{{VERSION}}", v).replace("{{BODY}}", body)
        (out / page).write_text(doc, encoding="utf-8")

    (out / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built version {v or '(unknown)'} into {out}")


if __name__ == "__main__":
    main()
