# Aman Ademi — personal website

A personal website in **Kazakh, Russian and English**, built for the KBTU Software Engineering course (TSIS #01) with an AI-assisted ("vibe coding") workflow.

- Live site: https://ademi.freedev.app
- Hosting: InfinityFree (free subdomain, free SSL)
- AI tool: Claude (Anthropic), model Claude Opus 5.5

## Pages

| Page | File | Content |
|---|---|---|
| Home | `index.html` | Short introduction, photo, key facts, links to sections |
| Education | `education.html` | KBTU, gymnasium, music school, courses by year |
| Projects | `projects.html` | Projects and achievements |
| Life & plans | `about.html` | Hobbies, extracurricular activities, future plans |
| Contact | `contact.html` | Contact links and privacy statement |

Each page exists in three languages: `/kk/`, `/ru/`, `/en/`. The root `index.html` sends the visitor to the language they chose before or to their browser language, and shows a plain language list if JavaScript is off.

## How it works

Content is kept separate from presentation:

```
content/        site.json (links, languages, page list) + kk.json, ru.json, en.json (all texts)
templates/      Jinja2 HTML templates: base.html (header, nav, language switch, footer) + one per page
static/         css/style.css, js/main.js, js/head.js, js/lang-redirect.js, img/
public/         copied as-is to the site root: index.html, 404.html, .htaccess, robots.txt
build.py        renders templates × languages into dist/
dist/           the generated site — this is what gets uploaded
```

`build.py` also checks that the Kazakh and Russian files have exactly the same keys and list lengths as the English file, and stops if any text is missing or empty.

## Commands

```bash
pip install jinja2      # once
python build.py         # regenerate dist/
```

Preview locally: open `dist/kk/index.html` in a browser, or run `python -m http.server -d dist 8000` and open http://localhost:8000.

## Deploy to InfinityFree

1. Run `python build.py`.
2. In the InfinityFree File Manager (or FTP), open `htdocs/`, delete the default `index2.html`, and upload **the contents** of `dist/` (not the folder itself), including the hidden `.htaccess`.
3. Free subdomains are covered by InfinityFree's system-wide SSL certificate; `.htaccess` redirects HTTP to HTTPS and sets security headers (including a Content-Security-Policy). If a custom domain is used later, install its certificate before uploading `.htaccess`.
4. Check every language and page on the live URL, on desktop and on a phone.

## Editing content

Change text only in `content/*.json` (the same key in all three files), then run `python build.py`. Do not edit files in `dist/` by hand.

## License

- Code (`templates/`, `static/css`, `static/js`, `build.py`): MIT, see `LICENSE`.
- Texts and the photo (`content/`, `static/img/ademi.*`): © Aman Ademi, all rights reserved.
- Third-party: [Jinja2](https://jinja.palletsprojects.com/) (BSD-3-Clause), used only at build time. No CSS frameworks, fonts or scripts are loaded from other sites.
