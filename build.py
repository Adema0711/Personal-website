"""Static site generator for Aman Ademi's personal website.

Reads content/site.json + content/{kk,ru,en}.json, renders templates/*.html with Jinja2
and writes a ready-to-upload site into dist/ (upload the CONTENTS of dist/ to htdocs on InfinityFree).

Usage:
    pip install jinja2
    python build.py
"""
import json
import shutil
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
TEMPLATES = ROOT / "templates"
STATIC = ROOT / "static"
PUBLIC = ROOT / "public"   # files copied as-is to the site root (.htaccess, 404.html, index.html, robots.txt)
DIST = ROOT / "dist"

OG_LOCALES = {"kk": "kk_KZ", "ru": "ru_RU", "en": "en_US"}


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def check_keys(base, other, path=""):
    """Every language file must have the same structure as English, so no page is left untranslated."""
    problems = []
    if isinstance(base, dict):
        if not isinstance(other, dict):
            return [f"{path}: expected an object"]
        for key in base:
            if key not in other:
                problems.append(f"{path}.{key}: missing")
            else:
                problems += check_keys(base[key], other[key], f"{path}.{key}")
    elif isinstance(base, list):
        if not isinstance(other, list) or len(base) != len(other):
            return [f"{path}: list length differs"]
        for i, (a, b) in enumerate(zip(base, other)):
            problems += check_keys(a, b, f"{path}[{i}]")
    elif isinstance(other, str) and not other.strip():
        problems.append(f"{path}: empty text")
    return problems


def main():
    site = load(CONTENT / "site.json")
    langs = {l["code"]: load(CONTENT / f"{l['code']}.json") for l in site["languages"]}

    errors = []
    for code, data in langs.items():
        if code != "en":
            errors += [f"{code}{p}" for p in check_keys(langs["en"], data)]
    if errors:
        print("Translation check failed:\n  " + "\n  ".join(errors))
        sys.exit(1)

    env = Environment(
        loader=FileSystemLoader(TEMPLATES),
        autoescape=True,
        undefined=StrictUndefined,
        trim_blocks=False,
        keep_trailing_newline=True,
    )

    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(STATIC, DIST / "static")
    for item in PUBLIC.iterdir():
        shutil.copy(item, DIST / item.name)

    count = 0
    for code, c in langs.items():
        out_dir = DIST / code
        out_dir.mkdir(parents=True)
        for page in site["pages"]:
            html = env.get_template(f"{page}.html").render(
                site=site, c=c, p=c["pages"][page], page=page, og_locale=OG_LOCALES[code]
            )
            (out_dir / f"{page}.html").write_text(html, encoding="utf-8")
            count += 1

    # sitemap.xml with absolute URLs (needs site_url in content/site.json)
    if site.get("site_url"):
        urls = [f"{site['site_url']}/{code}/{page}.html" for code in langs for page in site["pages"]]
        xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        xml += "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
        (DIST / "sitemap.xml").write_text(xml, encoding="utf-8")

    print(f"Built {count} pages in {len(langs)} languages -> {DIST}")


if __name__ == "__main__":
    main()
