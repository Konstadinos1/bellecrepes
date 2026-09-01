# CANON — BelleCrêpes / La Belle Sucrée Inc.
> SINGLE SOURCE OF TRUTH. Every file in this project (website schema, module docs, aggregator menus)
> MUST reconcile to this file. Change a number here first, then propagate.
> Created: 2026-08-29. Status: PRE-LAUNCH.

## 1. IDENTITY & LEGAL
| Field | Value | Status |
|---|---|---|
| Operating (DBA) name | BelleCrêpes | confirmed concept name |
| Legal entity | La Belle Sucrée Inc. (Quebec corporation, to be incorporated) | TODO: REQ |
| NEQ | PENDING — register via Registraire des entreprises ( REQ ~$42, 1-day online ) | TODO |
| Host facility | 5600 Boul. Robert-Bourassa, Laval, QC H7V 0B3 (verify postal code — flagged for correction) | VERIFY |
| Geo coordinates | OMITTED from schema until verified (nominatim pull blocked). Add pre-deploy. | TODO |
| Phone | NOT PUBLISHED until host phone confirmed in writing. No phone in schema/v1 site. | TODO |
| Relationship wording | "Marque indépendante exploitée à l'intérieur de Bellepros — independent dessert brand operating inside the host restaurant" | locked |
| Franchisor consent | Written consent from Bellepros franchisor required BEFORE public branding | GATE G1 |
| Trademark | Wordmark "BelleCrêpes" + "La Belle Sucrée" — CIPO filing ($336/class) after G1 | TODO |

## 2. CONCEPT
- Japanese-style handheld rolled crêpes (40 cm), live butane-torched crème brûlée finish,
  caramelized Belgian Liège waffles (pearl sugar), specialty dessert drinks.
- Counter: 6 linear ft inside host QSR. Shared cold storage + wash stations. Dedicated dry storage bin.
- Revenue channels: (1) delivery apps 20:00–01:00 evening/late-night window; (2) in-store counter add-on.
- Positioning: sub-$12 unit price, theatrical torching, late-night dessert monopoly in immediate trade area.
- Competitors: Gaufres & Glaces, Crêpinos, Wonderz Wafflez, Crepez, T-Swirl Crêpe.

## 3. HOURS (configurable — confirm at G1)
| Daypart | Hours | Channel |
|---|---|---|
| Lunch/dinner add-on | 11:00–21:00 | in-store counter only |
| Dessert + late-night delivery | 20:00–01:00 (Fri/Sat until 01:30) | Uber Eats / DoorDash / Skip |
| Website schema openingHours | Mo-Su 11:00-01:00 | aggregate of both |

## 4. MENU + PRICES (CAD, tax-exclusive; in-store price = CANON price; delivery = CANON +20% rounded to .x5)
### Crêpes (40 cm, rolled cone)
| # | Item (FR / EN) | In-store | Delivery (+20%) | Plate cost (loaded +10% waste) | FC% |
|---|---|---|---|---|---|
| C1 | Crème Brûlée Torché / Torched Crème Brûlée | 9.95 | 11.95 | 1.87 | 18.8% |
| C2 | Nutella-Framboise / Nutella Raspberry | 8.95 | 10.75 | 2.57 | 28.7% |
| C3 | Fraise Cheesecake / Strawberry Cheesecake | 9.45 | 11.35 | 2.37 | 25.1% |
| C4 | Banane Speculoos / Caramelized Banana Speculoos | 9.45 | 11.35 | 2.35 | 24.9% |
### Gaufres de Liège
| # | Item | In-store | Delivery | Plate cost | FC% |
|---|---|---|---|---|---|
| W1 | Gaufre Classique Sucre Perlé / Classic Pearl Sugar | 6.95 | 8.35 | 0.87 | 12.5% |
| W2 | Gaufre Chocolat-Noisette / Chocolate Hazelnut | 8.45 | 10.15 | 1.33 | 15.7% |
| W3 | Gaufre Brûlée Fraise / Torched Crème Brûlée Waffle | 9.45 | 11.35 | 1.62 | 17.1% |
### Boissons
| # | Item | In-store | Delivery | Plate cost | FC% |
|---|---|---|---|---|---|
| B1 | Milkshake vanille/fraise/choco | 6.95 | 8.35 | 1.85 | 26.6% |
| B2 | Limonade pétillante aux fruits / Sparkling fruit lemonade | 5.45 | 6.55 | 1.20 | 22.0% |
### Modifiers (applies to delivery + in-store)
| Type | Options | Price |
|---|---|---|
| Dip supplémentaire | Nutella / Caramel / Fraise / Chocolat blanc | +0.75 |
| Fruit frais | Fraises / Framboises / Banane | +1.25 |
| Couche croquante / Crunch layer | Éclats de cookie / Pacanes / Riz croustillant | +0.75 |
| Coupe de trempette extra / Extra dip cup | — | +1.00 |
| Boule de crème glacée / Ice cream scoop | vanille | +2.25 |

## 5. RECIPES (metric, Baker's % — full method in docs/02-RECIPES-ECONOMICS.md)
### Batter — yield 20 × 40 cm crêpes (~190 g batter portion each)
cake flour 1000 g (100%) · cornstarch 150 g (15%) · sugar 120 g (12%) · salt 8 g (0.8%) ·
eggs 8 × 50 g = 400 g (40%) · milk 3.25% 2000 ml (200%) · water 400 ml (40%) ·
melted butter 120 g (12%) · vanilla extract 20 ml (2%). REST 12 h refrigerated.
### Crème pâtissière vanille (custard) — yield 10 × 100 g portions (1090 g)
milk 500 ml · cream 35% 250 ml · vanilla bean/paste 10 g · yolks 120 g (~6) · sugar 150 g ·
cornstarch 50 g · butter 50 g. Brûlée top: 5 g fine sugar per crêpe, torched.
### Pâte à gaufre de Liège — yield 12 × 95 g waffles
bread flour 500 g (100%) · instant yeast 7 g (1.4%) · salt 6 g (1.2%) · sugar 40 g (8%) ·
eggs 100 g (20%) · warm milk 120 ml (24%) · butter room temp 225 g (45%) ·
pearl sugar 170 g (34%) folded LAST. Rest 30 min room temp before bake.

## 6. INGREDIENT COST ASSUMPTIONS (CAD, sanity-checked Montreal wholesale; replace with invoice actuals)
flour 1.10/kg · cornstarch 2.00/kg · sugar 1.20/kg · eggs 0.37/ea · milk 1.30/L ·
vanilla extract 0.12/ml · vanilla paste 0.12/g · cream 35% 5.00/L · hazelnuts 18.00/kg ·
cookie crumble 10.00/kg · whipped cream (33% sugar) 0.12/20 g dose ·
strawberries 8.00/kg · raspberries 18.00/kg · banana 0.50/ea · Nutella 7.00/kg ·
speculoos 10.00/kg · cheesecake bits 13.75/kg · white chocolate 10.00/kg ·
pearl sugar 5.00/kg · yeast+salt misc 0.20/waffle batch · packaging cone+clamshell+napkin+sticker 0.45 ·
waffle vented clamshell 0.35. WASTE/YIELD LOADING: +10% on all theoretical plate costs. Ice cream 5.50/L (1 scoop = 90 ml ≈ 50 g ≈ 0.50 theo → 0.55 loaded).
Milkshake B1: 250 ml ice cream + 120 ml milk + flavour = 1.68 theo → 1.85 loaded.
Lemonade B2: house lemon base + fruit purée 30 ml = 1.09 theo → 1.20 loaded.

## 7. EQUIPMENT (verify current SKUs with supplier rep before PO — models verified to brand level, not SKU level)
| Qty | Item | Spec | Est. cost | Supplier |
|---|---|---|---|---|
| 2 | Krampouz cast-iron crêpe maker (Eurodib NA line, ~40-44 cm, 3000 W) | 208-240 V / 1 ph, dedicated 20 A circuit | 1300–1600 ea | Eurodib MTL / Tzanet / Doyon Després |
| 1 | Rotating Belgian (Liège) waffle maker, deep plates | 120 V / 15 A | ~1700 | Eurodib / Tzanet |
| 1 | Iwatani 35FORTO butane torch + 8 oz canisters (food-safe) | UL-listed; flame permit check w/ SSIL + insurer | ~90 + 4/canister | Groupe Distinction / Amazon.ca |
| 2 | Rozell T-spreader (wood) + 40 cm palette spatula sets | Krampouz brand | ~120 | Eurodib |
| 1 set | Squeeze bottles 16 oz ×6, batter pitchers 2 L ×2, digital scale 5 kg/1 g, IR thermometer, probe thermo | smallwares | ~350 | Doyon Després / Nella |
| 1 | Under-counter fridge (host may dedicate existing reach-in shelf instead) | — | 0–1800 | TBD |
TOTAL CAPEx target: ≤ $5,500 (excluding fridge if shared). Payback target < 60 days at 40 add-ons/day.

## 8. OPS CONSTANTS
| Constant | Value |
|---|---|
| Griddle temp | 385 °F (196 °C) |
| Crêpe cook | 75–90 s first side, 15–20 s flip, 5 s rest |
| Waffle bake | 2 min 30 s – 3 min, rotate at 45 s if non-rotating |
| Torching | 25–35 s sweeping pass, 5 cm standoff, amber → amber-crack shell |
| Ticket target | ≤ 90 s assembly (delivery ≤ 8 min door-to-handoff) |
| Batter hold | 12 h rest min, 48 h max, 4 °C |
| Custard hold | 4 °C, 72 h max, labelled+dated |
| Liège dough | 4 °C up to 24 h after 30 min RT rest; bake straight from cold +30 s |
| Training | 3 h protocol (docs/04-SOPS-TRAINING.md) |

## 9. DELIVERY ARCHITECTURE
- MIDs: separate merchant accounts per app under "BelleCrêpes — La Belle Sucrée" (billing: LBSC entity, NOT host).
- Delivery price = CANON +20% (rounded to x.x5). Verified (C1): 11.95 − 28% commission (3.35) = 8.60 net − loaded plate 1.87 = 6.73 contribution (81%). Blended in-store FC% target 21–23%.
- Late-night combo (after 22:00): any crêpe + milkshake = −1.50 vs sum. BOGO gaufres Tue/Wed first 4 weeks.
- Packaging: vented kraft clamshell (waffle) / cone sleeve + clamshell (crêpe), condensation isolation: 60 s cooling
  vent open before closing; dips in leak-proof cups lidded, never pre-applied.
- Suppression protocol: menu pulled to "unavailable" if batter exhausted or > 12 open tickets.

## 10. LAUNCH GATES (docs/06-ROADMAP-UPSELL.md)
G1 (W1): franchisor written consent + NEQ + entity bank/MID open.
G2 (W2): equipment installed + recipe sign-off (blind taste vs benchmark).
G3 (W3): staff certified (3-h protocol) + soft-run 50 test orders.
G4 (W4): public launch — soft open in-store Thu, apps live Fri, UGC #SugarCrack push Sat.
Kill/slow signals: <25 add-ons/day by day 14 → re-price + menu tweak; FC% >32% → supplier re-quote.

## 10b. GROWTH SYSTEMS (added 2026-08-31)
| Doc | Contents |
|---|---|
| docs/07-GBP-LAUNCH-KIT.md | Google Business Profile fields, photo plan, Q&A seeding, reviews engine, citation order |
| docs/08-SOCIAL-LAUNCH-CALENDAR.md | IG/TikTok 30-day calendar, 4 shot-by-shot Reel scripts, influencer outreach |
| docs/09-BRAND-PROMPT-PACK.md | Copy-paste prompts for finance/legal/data/ops + reusable brand style block for image gen |
| docs/10-HUMAN-ONLY-CHECKLIST.md | The no-AI list: signatures, tasting, relationships, hands, money calls, 48h action stack |
| docs/11-COMMS-KIT.md | G1 meeting email + 15-min script + objection handling, internal alignment email, launch announcements, review responses |
| internal/G1-one-pager.html | Print-ready A4 one-pager for the franchisor meeting (the G1 ask, benefits, ring-fencing, 4-week plan) |
| internal/station-cards-print.html | 4 laminate-ready A6 station cards: opening, build order, torch safety, closing |
| site/blog/ | 6 FR AEO articles + index (Article+FAQPage schema each) — sitemap updated |

### Known limitation — vote global tally
The #debat vote records locally (1/device, localStorage) only. A live global tally needs a
database backend: Vercel Edge Config API returned 403 on the current token (Hobby tier limits),
Abacus counter API unreachable (403). Options when ready: (a) Supabase free tier (2 tables +
2 RPC endpoints + /api function), or (b) Vercel Edge Config once account tier allows. Until
then the site copy stays honest ("le décompte global sera publié au lancement").

## 11. WEBSITE TECH CANON
Stack: single-file HTML + Tailwind CDN + vanilla JS. Fonts: Anton (display) / Oswald (headings) / Inter (body).
Palette: night #14090F · plum #2B1420 · caramel #C9862B · amber #E8A54B · cream #F6EBD9 · muted #A78F7B.
Lang: FR default, EN toggle via data-fr/data-en + localStorage. Schema: Restaurant+Menu+FAQPage, NO fabricated geo/phone.
Domain: bellecrepes.ca (intended) — patch sitemap/OG URLs with actual deploy URL at ship time.
Deliver CTA state v1: "Commander bientôt — bientôt sur Uber Eats / DoorDash / Skip" (no fake order links).
Additions 08-31: PWA manifest.json · 404.html · favicons from La Belle Crêpe badge · og:image = counter render ·
nav logo = La Belle Crêpe badge cutout · blog engine live · #debat vote section (localStorage, 1/device).

## 12. OPEN VERIFICATION LIST (pre-public)
[ ] Postal code of 5600 Boul. Robert-Bourassa (H7V 0B3 unverified)
[ ] Geo coordinates (omitted until verified)
[ ] Host phone number + consent to publish
[ ] Current Krampouz/Eurodib NA model numbers + quotes (Tzanet, Doyon Després)
[ ] Franchisor written consent (G1 — HARD GATE)
[ ] SSIL open-flame rules + insurer rider for butane torching
[ ] MAPAQ permit scope for co-located sub-brand
