# Unheard Voices

Digital storytelling platform presenting narratives of migrant women workers affected by the COVID-19 pandemic in Reay Road, Mumbai.

Created by Bhavya Gupta (MFA Design and Technology '21, Parsons School of Design) in collaboration with Khaana Chahiye Foundation.

## Live site

<!-- Update after Cloudflare Pages deployment -->
https://unheard-voices.pages.dev

## About the project

Unheard Voices uses scroll-driven horizontal map navigation to guide visitors through nine women's stories, with video interviews, children's drawings, and contextual popups woven into an illustrated map of the community.

## Tech stack

- Static HTML, CSS, and JavaScript
- Scroll-driven interactions and lightbox video galleries
- Deployed on [Cloudflare Pages](https://pages.cloudflare.com/) (zero-build static hosting)

## Local development

Webflow interactions require a local static server — opening HTML files directly (`file://`) will not work.

```bash
npx serve .
```

Then open http://localhost:3000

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

Push to `main` to trigger automatic redeployment.
