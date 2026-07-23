# EasyTrack — Landing Page

Marketing landing page for **EasyTrack**, a privacy-focused calorie tracker for iOS
and Android. A single scrolling page: hero, scroll-pinned feature walkthrough, a
horizontally-scrolling screenshot gallery, a "how it works" section with count-up
stats, and a download call-to-action.

Built as a **dependency-free static site** — plain HTML, CSS and vanilla JS. No build
step, no framework, no tracking. It deploys by copying the files to any static host.

## Structure

```
.
├── index.html              # the whole page
├── assets/
│   ├── css/styles.css      # design tokens + component styles
│   ├── js/main.js          # reveals, count-up, scroll pins, parallax
│   ├── favicon.svg         # the ring mark
│   └── og-image.png        # social-share card (regenerate via tools/)
├── tools/
│   └── make_og_image.py    # renders assets/og-image.png (Pillow)
└── .github/workflows/pages.yml   # deploy to GitHub Pages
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

## Design & behaviour

- **Palette**: deep green `#0e3b23`, lime `#b6e84f`, emerald `#17b364`, light bg
  `#f6f7f4`. Type: Space Grotesk (display) + Instrument Sans (body), via Google Fonts.
- **Scroll effects**: entrance reveals and count-up stats use `IntersectionObserver`;
  the Features and Gallery pins and the hero parallax are driven by a single
  `requestAnimationFrame`-throttled scroll handler. All of this is **disabled under
  `prefers-reduced-motion`**, which falls back to a clean static layout.
- **Responsive**: the hero and feature columns stack on narrow screens; the nav text
  links collapse under 640px, leaving the logo and the CTA.

## Placeholders to swap before a real launch

- **App screenshots** — the gallery and mockups use hatched placeholders labelled
  `[ screenshot — … ]`. Drop real screens into `assets/` and set them as the
  `.shot` background (e.g. `style="background-image:url(assets/dashboard.png)"`).
- **Store buttons** — the App Store / Google Play buttons currently link to `#`
  ("Coming soon"). Wire them to the real listings and swap in the official store
  badges when the app ships.
- **Footer links** — Privacy / Support / Terms point to `#`; the Wiki link points at
  the project wiki. Fill in the real URLs.

© 2026 EasyTrack.
