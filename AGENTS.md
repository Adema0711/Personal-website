# Instructions for AI coding agents

## Scope
Static personal website of Aman Ademi (KBTU Information Systems student) in Kazakh (`kk`), Russian (`ru`) and English (`en`). Five pages: index, education, projects, about, contact. No backend, no database, no login, no forms.

## Repository map
- `content/site.json` — languages, page order, external links, photo paths
- `content/{kk,ru,en}.json` — every visible text, with the same structure in all three files
- `templates/` — Jinja2 templates; `base.html` holds header, navigation, language switch and footer
- `static/` — CSS, JS, images (copied to `dist/static/`)
- `public/` — root files: language-chooser `index.html`, `404.html`, `.htaccess`, `robots.txt`
- `build.py` — generator and translation-completeness check
- `dist/` — build output; never edit by hand

## Commands
- Build: `python build.py` (requires `pip install jinja2`)
- Preview: `python -m http.server -d dist 8000`

## Conventions
- Never hard-code visible text in templates; add a key to **all three** language files.
- Semantic HTML: one `h1` per page, landmarks (`header`, `nav`, `main`, `footer`), `alt` on images, `aria-current` for the active page and language.
- `<html lang>` must match the page language; all files UTF-8.
- External links open in a new tab with `rel="noopener noreferrer"` and a hidden "(opens in a new tab)" note.
- JavaScript is progressive enhancement only: every page must be readable with JS disabled.
- Animations must respect `prefers-reduced-motion`.
- No third-party CDNs, trackers, cookies or analytics.
- Relative links only (`../static/...`, `education.html`), so the site works both locally and on the host.

## Privacy rules (do not break)
Do not add: date of birth, age, home address, phone number, grades, ID numbers, documents, or photos of other people. Do not invent achievements, projects or course content; ask the owner.

## Acceptance criteria (summary)
- `python build.py` finishes without errors (all translations present).
- Every page is reachable from the navigation in every language, and the language switch keeps the visitor on the same page.
- Layout works at 360 px and at 1280 px width; no horizontal scrolling.
- No console errors; no broken links or missing images.
