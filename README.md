# 15D Wings™ Help Centre

Standalone static HTML knowledge centre for **https://help.15dwings.com.ng**.

## Structure
- `index.html` — knowledge-centre landing page
- `<article-slug>/index.html` — individual HTML articles with clean URLs
- `assets/css/styles.css` — responsive editorial styling
- `assets/js/site.js` — progressive-enhancement script
- `robots.txt` and `sitemap.xml` — crawler access and discovery
- `404.html` — not-found page

## Deployment
Deploy the repository root as the static output directory (Cloudflare Pages or an equivalent static host). No build command is required. Attach `help.15dwings.com.ng` in the hosting provider, configure the required DNS records, and verify HTTPS before announcing the site. A public GitHub repository does not by itself publish the website on the custom domain.

## Content and policy
The articles distinguish 15D Wings™' customer coordination and aircraft-sourcing role from the licensed operator's responsibility for aircraft operation and the Pilot in Command's final authority. Fee and refund descriptions reflect the supplied published customer policy. The estimate-methodology article documents inspected booking-engine configuration values as preliminary assumptions, not guaranteed market prices or live operator quotes. Reconfirm all policy amounts and wording against current customer terms before changing them.

## Brand assets and fonts
Syncopate and Lexend are loaded from Google Fonts. Monument Extended is not bundled; add only a properly licensed font file. The 15D Wings™ app icon and aircraft category images have been copied locally from the existing 15D Wings™ application repository into `assets/images/`; the article gallery uses those local files. Monument Extended is not bundled; add only a properly licensed font file.
