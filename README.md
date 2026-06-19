# Unheard Voices

Digital storytelling platform presenting narratives of migrant women workers affected by the COVID-19 pandemic in Reay Road, Mumbai.

Created by Bhavya Gupta (MFA Design and Technology '21, Parsons School of Design) in collaboration with Khaana Chahiye Foundation and Akshay Khurana.

## Live site

https://webflow-unheard-voices.pages.dev

## Repository

https://github.com/akshaykhurana/webflow-unheard-voices

## About the project

Unheard Voices uses scroll-driven horizontal map navigation to guide visitors through nine women's stories, with video interviews, children's drawings, and contextual popups woven into an illustrated map of the community.

## Tech stack

- Static HTML, CSS, and JavaScript
- Scroll-driven interactions and lightbox video galleries
- Deployed on [Cloudflare Pages](https://pages.cloudflare.com/) (zero-build static hosting)

## Local development

Webflow interactions require a local static server — opening HTML files directly (`file://`) will not work.

Internal links use extensionless paths (`/about`, `/map`) like on Cloudflare Pages. **`python3 -m http.server` does not support those** and will 404 on navbar links.

**Option A — project server (recommended):**

```bash
python3 scripts/serve-local.py
```

Then open http://127.0.0.1:9877/map

**Option B — npx serve:**

```bash
npx serve .
```

Then open http://localhost:3000/map

## Pages

| Page | Description |
|------|-------------|
| `index.html` | Home splash screen |
| `map.html` | Interactive storytelling map |
| `about.html` | Project background |
| `credits.html` | Team and partner credits |
| `ethical-considerations.html` | Research methodology |

## Deployment

This site deploys to Cloudflare Pages with no build step:

- **Build command:** (none)
- **Build output directory:** `/` (repository root)

Cloudflare Pages automatically serves extensionless URLs (e.g. `/map` serves `map.html`). Do not add `_redirects` rules that rewrite back to `.html` files — that conflicts with Cloudflare's built-in HTML handling and causes redirect loops.

### Redeploying

**Option A — Cloudflare Dashboard (recommended for auto-deploy):**

1. Open [Cloudflare Pages](https://dash.cloudflare.com/?to=/:account/pages) → **webflow-unheard-voices** → **Settings** → **Builds & deployments**
2. Connect GitHub repository `akshaykhurana/webflow-unheard-voices`
3. Set production branch to `main`, leave build command empty, output directory `/`
4. Future pushes to `main` will deploy automatically

**Option B — Wrangler CLI:**

```bash
export CLOUDFLARE_ACCOUNT_ID=2a136d265eb4cedf2ff60ac20c25085e
wrangler pages deploy . --project-name=webflow-unheard-voices --branch=main
```
