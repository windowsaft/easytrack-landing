# EasyTrack — Landing Page

Marketing landing page for **EasyTrack**, a privacy-focused calorie tracker for iOS
and Android. A single scrolling page: hero, scroll-pinned feature walkthrough, a
horizontally-scrolling screenshot gallery, a "how it works" section with count-up
stats, and a download call-to-action.

Built as a **dependency-free static site** — plain HTML, CSS and vanilla JS. No build
step, no framework, no tracking. It deploys by copying the files to any static host.
English (`/`) and German (`/de/`) versions share the same CSS, JS and screenshots.

## Structure

```
.
├── index.html              # the page (English)
├── de/index.html           # the page (German) — same layout, translated copy
├── assets/
│   ├── css/styles.css      # design tokens + component styles
│   ├── js/main.js          # reveals, count-up, scroll pins, parallax
│   ├── screens/*.png       # real app screenshots (hero, features, gallery)
│   ├── favicon.svg         # the ring mark
│   └── og-image.png        # social-share card (regenerate via tools/)
├── tools/
│   └── make_og_image.py    # renders assets/og-image.png (Pillow)
├── Dockerfile              # nginx image serving the static site
├── nginx.conf              # server block (gzip, caching, security headers)
└── .github/workflows/
    ├── pages.yml           # deploy to GitHub Pages
    └── docker.yml          # build & push a container image to GHCR
```

## Develop

No tooling required. Open `index.html` in a browser, or serve the folder so the
scroll observers and relative asset paths behave exactly as in production:

```bash
python -m http.server 8000
# then open http://localhost:8000
```

## Deploy

The site is static, so any host works (GitHub Pages, Netlify, Cloudflare Pages, an
S3 bucket). The included **GitHub Pages** workflow (`.github/workflows/pages.yml`)
publishes the repo root on every push to `main` once Pages is enabled for the repo
(Settings → Pages → Source: GitHub Actions).

### Self-host with Docker

`.github/workflows/docker.yml` builds a small nginx image and pushes it to the GitHub
Container Registry (GHCR) on every push to `main` (and on `v*` tags). To run it on
your own server:

```bash
docker run -d --name easytrack-landing --restart unless-stopped \
  -p 8080:80 ghcr.io/<owner>/<repo>:latest
# then open http://<server>:8080
```

`<owner>/<repo>` is your GitHub path (the workflow names the image automatically).
Tags: `:latest` tracks `main`; a semver tag like `v1.2.3` also publishes `:1.2.3`
and `:1.2`. If the package is private, `docker login ghcr.io` first. Multi-arch
(amd64 + arm64) images are built, so it runs on a normal server or a Raspberry Pi.

To build and run locally without the registry:

```bash
docker build -t easytrack-landing .
docker run -d -p 8080:80 easytrack-landing
```

## Design & behaviour

- **Palette**: deep green `#0e3b23`, lime `#b6e84f`, emerald `#17b364`, light bg
  `#f6f7f4`. Type: Space Grotesk (display) + Instrument Sans (body), via Google Fonts.
- **Scroll effects**: entrance reveals and count-up stats use `IntersectionObserver`;
  the Features and Gallery pins and the hero parallax are driven by a single
  `requestAnimationFrame`-throttled scroll handler. All of this is **disabled under
  `prefers-reduced-motion`**, which falls back to a clean static layout.
- **Responsive**: the hero and feature columns stack on narrow screens; the nav text
  links collapse under 640px, leaving the logo and the CTA.

## To swap when the app ships

- **Store buttons** — the App Store / Google Play buttons currently render as
  non-clickable "Coming soon" chips (`.store-btn.is-soon` with a `.store-soon` badge).
  When the app is live, turn each back into an `<a href="…">` pointing at the real
  listing, drop the `is-soon` class and the `Soon`/`Bald` badge, and revert the
  labels ("Download on the / Get it on"). The nav/hero "Coming soon" CTAs can then
  link to the stores too.
- **Footer links** — Privacy links to the on-page privacy section; Support / Terms
  still point to `#`, and the Wiki link is commented out until the wiki is ready.
  Fill in real URLs (both `index.html` and `de/index.html`).

© 2026 EasyTrack.
