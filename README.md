# 15D Wings™ Help Centre

Standalone static HTML knowledge centre for **https://help.15dwings.com.ng**.

## Contents
- Landing page: `index.html`
- 32 standalone article pages, each in a root-level slug directory with its own `index.html`
- Shared responsive styling: `assets/css/styles.css`
- Progressive enhancement: `assets/js/site.js`
- Local brand mark and aircraft imagery: `assets/images/`
- Crawler discovery: `robots.txt`, `sitemap.xml` and an AI-readable `llms.txt` index
- Clean-path handling: `_redirects`
- Baseline response headers: `_headers`
- Custom not-found page: `404.html`

## Deployment
Deploy the repository root as the static output directory (Cloudflare Pages or an equivalent static host). No build command is required. Attach `help.15dwings.com.ng` in the hosting provider, configure the required DNS records, and verify HTTPS before announcing the site. A public GitHub repository does not by itself publish the website on the custom domain.

## Content and policy
The articles distinguish 15D Wings™' customer coordination and aircraft-sourcing role from the licensed operator's responsibility for aircraft operation and the Pilot in Command's final authority. Fee and refund descriptions reflect the supplied published customer policy. The estimate-methodology article documents inspected booking-engine configuration values as preliminary assumptions, not guaranteed market prices or live operator quotes. Reconfirm all policy amounts and wording against current customer terms before changing them.

## Brand assets and typography
The 15D mark and aircraft category photographs are stored locally in this repository. The shared stylesheet loads Syncopate and Lexend from Google Fonts and Monument Extended from the supplied CDN stylesheet. Typography hierarchy: Syncopate Regular (400), uppercase, for main page and article titles; Monument Extended, uppercase, for subtitles and article section headings; Lexend, sentence case, for article paragraphs, lists, navigation copy and card titles. The stylesheet also defines the white, Facebook blue (`#1877F2`), navy (`#071426`) and gold (`#C5A059`) palette, responsive layouts, safe-area spacing, reduced-motion handling and narrow-screen overflow protection. If font hosting changes, preserve the same family names and hierarchy when updating the shared stylesheet.
