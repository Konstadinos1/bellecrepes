# BelleCrêpes — La Belle Sucrée Inc.

Japanese-style rolled crêpes + Liège waffles + live-torched crème brûlée, launched as a
ring-fenced dessert sub-brand inside Bellepros, 5600 Boul. Robert-Bourassa, Laval QC.

## Repo map
| Path | What it is |
|---|---|
| `CANON.md` | SINGLE SOURCE OF TRUTH — menu, prices, costs, hours, gates. Change here first, propagate. |
| `site/` | Production website (deployed on Vercel). Single-file HTML + Tailwind CDN, FR/EN toggle, Restaurant+Menu+FAQPage JSON-LD, llms.txt, sitemap, robots. |
| `docs/01-RING-FENCING-COMPLIANCE.md` | Entity setup, NEQ, franchisor side letter, POS/royalty ring-fencing |
| `docs/02-RECIPES-ECONOMICS.md` | Master recipes (batter/custard/Liège, Baker's %) + COGS plate-costing matrix |
| `docs/03-EQUIPMENT-STATION.md` | Equipment PO list + 6-ft station layout + throughput math |
| `docs/04-SOPS-TRAINING.md` | 3-hour training protocol + opening/mid/closing SOPs + torch safety |
| `docs/05-AGGREGATORS-PACKAGING.md` | Uber Eats / DoorDash / Skip menu build, promo strategy, packaging spec |
| `docs/06-ROADMAP-UPSELL.md` | 4-week launch Gantt, gates G1–G4, cashier upsell scripts, #SugarCrack launch |
| `docs/07-GBP-LAUNCH-KIT.md` | Google Business Profile: fields, photos, Q&A seeding, reviews engine, citations |
| `docs/08-SOCIAL-LAUNCH-CALENDAR.md` | IG/TikTok 30-day launch calendar + Reel scripts + influencer outreach |
| `docs/09-BRAND-PROMPT-PACK.md` | Reusable prompts (finance/legal/data/ops) + image-gen brand style block |
| `docs/10-HUMAN-ONLY-CHECKLIST.md` | What no AI can do: signatures, tasting, relationships, the 48h action stack |

## Site stack
- Zero-build: single `index.html`, Tailwind CDN, vanilla JS. Fonts: Anton/Oswald/Inter.
- Bilingual: FR default, EN toggle persisted in localStorage (`data-fr`/`data-en` attributes).
- AEO: Restaurant schema (3 sections, 9 items), FAQPage schema (6 Q) mirroring visible FAQ,
  llms.txt for AI engines, geo/phone intentionally omitted until verified (see CANON §12).
- `/blog/` — 6 French AEO articles (Article+FAQPage schema), PWA manifest, 404 page.
- "Le grand débat" section — La Belle Sucrée vs La Belle Crêpe badge vote (localStorage, 1/device).

## Deploy
```bash
cd site
vercel link --yes --project bellecrepes
vercel deploy --prod --yes
```

## Before public launch (hard requirements)
1. G1: written franchisor consent (side letter) — see docs/01 §1.3
2. Verify postal code + phone; add geo coordinates to schema
3. Replace wholesale cost estimates with invoice actuals (docs/02)
4. Patch og:url/sitemap domain if not bellecrepes.ca
