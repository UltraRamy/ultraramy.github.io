# ultraramy.github.io

Personal portfolio of Ramy Ardya. Static HTML, no JavaScript.

## Edit and build

1. Edit `content.py`.
2. Run `python build.py` (Python 3.9+, no packages needed). It regenerates the pages, sitemap and robots file in `docs/`.
3. Styles and images are in `docs/assets/`. Do not hand-edit the generated HTML.

## Preview

    python -m http.server 8000 -d docs

Then open http://localhost:8000/.

## Deploy

GitHub Pages serves the `docs/` folder of the `main` branch (Settings → Pages → Deploy from a branch).
Commit and push to publish.

## Google Search Console

1. Add a URL-prefix property for `https://ultraramy.github.io/`.
2. Verify with the HTML file method: put the file Google gives you in `docs/` and push.
3. Submit `sitemap.xml`, then use URL Inspection to request indexing for the main pages.

## Adding a CVE write-up

There is no article route yet. Add one only when the approved text exists, and add it to the sitemap routes in `build.py`.
