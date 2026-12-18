# 15D Wings™ Help Centre

Standalone static HTML knowledge centre for **https://help.15dwings.com.ng**.

## Contents
- Landing page: `index.html`
- 32 customer-facing standalone article pages, each in a root-level slug directory with its own `index.html`
- Dedicated broker knowledge centre at `/brokers/`, with 14 broker operating articles in standalone HTML pages
- Shared customer-help styling: `assets/css/styles.css`
- Broker Help Centre visual system: `brokers/broker.css` (inspired by the `free-brokers` cinematic dark/lilac visual language)
- Broker guide search: `brokers/broker.js`
- Progressive enhancement: `assets/js/site.js`
- Local brand mark and aircraft imagery: `assets/images/`
- Crawler discovery: `robots.txt`, `sitemap.xml` and an AI-readable `llms.txt` index
- Clean-path handling: `_redirects`
- Baseline response headers: `_headers`
- Custom not-found page: `404.html`

## Broker resources

The broker knowledge centre is a separate section of the public Help Centre at `https://help.15dwings.com.ng/brokers/`. It covers brokerage roles, principal authority, mission workflows, payment evidence, Mission Integrity, operator onboarding/ORM, GIO and Welcome Protocol, commissions/refunds, urgent missions, empty legs, PIC authority, team permissions and AML/third-party payer disclosure.

The School of Brokerage remains inside the authenticated Broker App at `https://broker.15dwings.com.ng`; the public HTML articles provide searchable reference material and deep links from the learning modules. The School's first frontend release stores learning progress in the current browser only; it does not issue official certification or alter OII, eligibility, mission readiness or permissions.

## Deployment
Deploy the repository root as the static output directory (Cloudflare Pages or an equivalent static host). No build command is required. Attach `help.15dwings.com.ng` in the hosting provider, configure the required DNS records, and verify HTTPS before announcing the site. A public GitHub repository does not by itself publish the website on the custom domain.

## Content and policy
The articles distinguish 15D Wings™' customer coordination and aircraft-sourcing role from the licensed operator's responsibility for aircraft operation and the Pilot in Command's final authority. Fee and refund descriptions reflect the supplied published customer policy. The estimate-methodology article documents inspected booking-engine configuration values as preliminary assumptions, not guaranteed market prices or live operator quotes. Reconfirm all policy amounts and wording against current customer terms before changing them.

## Brand assets and typography
The 15D mark and aircraft category photographs are stored locally in this repository. The shared stylesheet loads Syncopate and Lexend from Google Fonts and Monument Extended from the supplied CDN stylesheet. Typography hierarchy: Syncopate Regular (400), uppercase, for main page and article titles; Monument Extended, uppercase, for subtitles and article section headings; Lexend, sentence case, for article paragraphs, lists, navigation copy and card titles. The stylesheet also defines the white, Facebook blue (`#1877F2`), navy (`#071426`) and gold (`#C5A059`) palette, responsive layouts, safe-area spacing, reduced-motion handling and narrow-screen overflow protection. If font hosting changes, preserve the same family names and hierarchy when updating the shared stylesheet.
