# email-spanish-digest — Spanified static site

Static site for [spanified.com](https://spanified.com) — the landing + archive site
for the **Spain Daily** newsletter (English-language digest of Spanish news).

Built with **Jinja2 templates + a Python build script**. Output is plain HTML
served by GitHub Pages.

## Structure

```
├── build.py                 # zero-arg build script (idempotent)
├── templates/               # Jinja2 source templates
│   ├── base.html            # doctype/head/GA4/favicon + header + footer (blocks: title, description, content, extra_head)
│   ├── index.html           # landing page
│   ├── subscribe.html       # native Listmonk subscribe form (partials/subscribe-form.html)
│   ├── success.html         # "You're subscribed" (success.jpg bg)
│   ├── confirm.html         # "Confirm your subscription" (confirm.jpg bg)
│   ├── unsubscribe.html     # Brevo unsubscribe iframe
│   ├── digest.html          # single digest edition, mirrors the email look
│   └── archive.html         # archive listing + pagination (10/page)
├── data/digests/            # digest JSON (one file per edition: YYYY-MM-DD.json)
├── *.html                   # GENERATED static pages (root)
├── archive/                 # GENERATED digest + listing pages
│   ├── index.html           # archive page 1
│   ├── page-N.html          # archive page N
│   └── YYYY-MM-DD.html      # one page per digest edition
├── sitemap.xml              # GENERATED sitemap
├── es/, ru/                 # GENERATED translations, same paths as English
└── CNAME                    # spanified.com (manual, not generated)
```

## How to build

```bash
python3 build.py
```

No arguments, fully idempotent. Running it:

1. Renders the five static pages (`index`, `subscribe`, `success`, `confirm`,
   `unsubscribe`) to the repo root.
2. Renders every `data/digests/*.json` into `archive/YYYY-MM-DD.html`.
3. Renders the archive listing (`archive/index.html`) plus `archive/page-N.html`
   with 10 digests per page.
4. Regenerates `sitemap.xml`.

Requirements: Python 3 + Jinja2 (`pip install --user jinja2`).

## How to run locally

Always serve via `serve.py` (not `python -m http.server`) — it mimics
production clean URLs, so `/quiz/ai-or-real` works without the `.html`
extension:

```bash
py build.py --listmonk local   # forms point at the dev Listmonk
py serve.py                    # http://localhost:8000 (optional port arg)
```

Rebuild with plain `py build.py` (prod Listmonk) before committing/deploying.

## How the pipeline feeds data later

The newsletter pipeline (`spain-news-en`) produces one `digest.json` per edition
under `output/YYYY-MM-DD/digest.json`. To publish a new edition to the archive:

1. Copy the digest into `data/digests/` with the edition date as the filename:

   ```bash
   cp ~/workspace/spain-news-en/output/2026-09-13/digest.json \
      data/digests/2026-09-13.json
   ```

2. Run `python3 build.py`.
3. Commit and push (via a branch + PR; never directly to `main`).

The build reads `date`, `headline` (falls back to `variant`), `items`, and
`category`/`important`/`sources` from each digest. The weekend Mercadona line is
derived from the edition's own date (Saturday/Sunday).

## Languages

English lives at `/`, every other language at `/<code>/` with the same slugs.
The registry is `LANGS` in `build.py`. A page without a translation is simply not
built in that language, and links and the language switcher fall back.

To add a language `xx`:

1. `lang_xx.py`: copy `lang_ru.py` (UI strings keyed by the English text, months,
   plural rule, category meta, FAQs, amount-page sentences).
2. One `Language("xx", ...)` entry in `LANGS` and its import. `noindex=DIGEST_PAGES`
   keeps editions, archive lists and categories out of search engines;
   `english_media=False` leaves out the videos and the podcast. `SOCIALS` only
   needs an entry if the language has its own accounts; without one no social
   block is rendered (put `{% if socials() %}` around it in `templates/xx/` and
   the footer).
3. A Listmonk list: the two UUID constants (or `LISTMONK_XX_LIST_UUID`). The build
   warns when one is missing; it never falls back to another language's list.
4. Pages: `templates/xx/`, `templates/partials/xx/footer.html`,
   `templates/calc-copy/xx/` (one file per `calculator-*.html`).
5. Browser strings: `static/js/<calculator>-xx.js`, and the `xx` entries in
   `quiz-logic.js`, `subscribe-form.js`, `tooltips.js` and `calc-i18n.js`
   (number locale, space before %).
6. Content: `data/digests_xx/`, `data/articles_xx/`, `data/quizzes/xx/`,
   `data/election-2026/xx/`, `templates/partials/article-graphics/<slug>/xx/`.
7. `/xx/` in `.gitignore`.
8. Tests: `test_translations.py` runs for every registered language and fails
   while a "TODO xx" mark is left; `test_xx.py` holds what only that language has.

The build ends with a WARN listing the strings that still fall back to English;
`test_translations.py` checks every registered language.

## Don't touch

`CNAME` is maintained manually and is **not** generated by `build.py` — leave
it alone.
