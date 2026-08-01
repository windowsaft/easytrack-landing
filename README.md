# EasyTrack — Landing Page

Marketing site for [EasyTrack](https://github.com/windowsaft/easytrack), a privacy-focused
calorie tracker. One scrolling page — hero, pinned feature walkthrough, screenshot gallery,
"how it works" and a download call-to-action — built as a dependency-free static site:
plain HTML, CSS and vanilla JS, no framework and no build step.

## Languages

- **English is the default**, served at `/` (`index.html`).
- **German** is served at `/de/` (`de/index.html`) — same layout, CSS and JS, translated copy.
- Screenshots use the same suffix convention as the wiki: **base `X.png` is English,
  `X.de.png` is German**. There is no i18n plugin here, so `de/index.html` references the
  `.de.png` files explicitly.
- An EN/DE switch sits in the nav.

## View locally

```bash
python -m http.server 8000
```

Then open `http://localhost:8000/`. Serve the folder rather than opening `index.html`
directly, so the scroll observers and relative asset paths behave as they do in production.

## Layout

- `index.html`, `de/index.html` — the page in each language.
- `assets/css/styles.css` — design tokens and component styles.
- `assets/js/main.js` — reveals, count-up stats, scroll pins and parallax; all of it is
  disabled under `prefers-reduced-motion`, which falls back to a static layout.
- `assets/screens/` — app screenshots, kept in sync with the wiki repo.
- `tools/make_og_image.py` — regenerates `assets/og-image.png`.
- `Dockerfile`, `nginx.conf` — the nginx image that serves the site.

## Deployment

A push to `master` builds a multi-arch Docker image (`.github/workflows/docker.yml`) and
pushes it to the GitHub Container Registry as `ghcr.io/windowsaft/easytrack-landing:latest`
(a `v*` tag also publishes the matching semver tags).

```bash
docker run -d -p 8080:80 ghcr.io/windowsaft/easytrack-landing:latest
```

## License

GPL-3.0, like the app.
