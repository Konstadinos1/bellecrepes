# STRATEGIC MEMO — Crêpe / Waffle / Ice Cream / Breakfast-Restart QSR
## Shop-in-Shop Pilot inside an Independent Bellepros, Laval QC
**Date:** 2026-11-27 · **Entity:** 6337902 Canada Inc. · **Host:** 5600 Boul. Robert-Bourassa, Laval (Bellepros Laval 440)
**Status:** Pre-launch decision memo · **Currency:** CAD · **Companion:** `CANON.md` (single source of truth)

> **Read this first:** a prior build of this exact concept already exists in this repo
> (`docs/01`–`11`, 2026-08-29 → 08-31). It validated a dessert-first, late-night, delivery-led
> counter at ~$5.5K CAPEX with a ring-fenced entity ("La Belle Sucrée Inc."). This memo
> **extends** that build to all-day breakfast — it does not replace it. Where the two conflict, the conflict is named.

---

## 0. THE DECISION

**Go — but re-sequence. Launch dessert-first on the existing rail, add breakfast at Day 60 only if the Day-30 gate clears.** Do not spend against the $15.6K–$29.8K Path 1 number. Realistic Path 1 CAPEX is **$40K–$75K** (section 3), and the all-day breakfast model is only survivable if the AM daypart carries its own labour.

Three things in the baseline need correcting before a dollar moves:

| # | Baseline claim | Verdict | Why |
|---|---|---|---|
| 1 | Path 1 CAPEX $15.6K–$29.8K | **Understated by $25K–$45K.** | Missing make-up air load on the shared hood, coffee station (grinder, filtration, water line), opening inventory, training labour, and a 15% contingency. Each is a real cheque, not a rounding error. |
| 2 | Break-even 23.6 orders/day | **Right annually, wrong monthly.** | January needs **28.2/day** at 45% AM mix. Dessert-only needs **~30 peak-season orders/day just to hold $0 in January**. See section 4. |
| 3 | "Reuse Type I hood for breakfast proteins" | **Conditionally valid — with a capacity clause.** | A hood is not infinite. Adding eggs/bacon/smoked meat to a host line that is *already* running lunch flat-top at 11:00 is a throughput collision, not an equipment gift. See section 5. |

**Brand name — do not ship "La Belle Crêpe."** It sits one generic noun away from Foodtastic's registered *La Belle & La Bœuf* (1,200+ restaurants, 27 brands; Laval presence at Centropolis). Your own prompt flags the conflict class and then proposes a name inside it. Section 7 gives three alternatives with real clearance headroom.

---

## 1. WHAT THE PRIOR BUILD PROVED (and what it didn't)

The 2026-08 build (`docs/01`–`06`, `CANON.md`) is more conservative than this prompt and was built bottom-up. Treat its numbers as the anchor:

| Metric | Prior build (dessert-only, bottom-up) | This prompt's Path 1 | Read |
|---|---|---|---|
| CAPEX | **$5,500** | $15,600–$29,800 | The delta is entirely the breakfast/coffee build-out. |
| Blended FC% | **21–23%** (line-item, +10% waste load) | 14–23% | Use 21–23%. The 14% floor assumes zero savoury and zero waste. |
| Avg check | $9.00 (dessert) | $16.50 AM / $12.44 PM | AM check is the whole thesis — and the whole risk. |
| Channel | Delivery-led, 20:00–01:00 window | In-store counter | Two different businesses sharing a griddle. |
| Entity | La Belle Sucrée Inc. (separate, ring-fenced) | 6337902 Canada Inc. (assumed name, $0) | **See section 2 — this is a real conflict.** |
| Franchisor | Written consent = GATE G1 (hard) | Not mentioned | If the host is franchised, G1 is still a hard gate. |

**What it proved:** dessert attach at 40/day pays back $5.5K in under 60 days. Late-night dessert delivery is a near-monopoly daypart (Chomedey comps run to 01:00).

**What it did not prove:** that a breakfast daypart can be staffed, or that a $16.50 AM check is achievable in a counter-service shop-in-shop. Nobody has tested that. That is what the 90-day pilot is for.

---

## 2. RING-FENCING — THE BASELINE CONTRADICTS ITSELF

The prompt says "Operating Entity: 6337902 Canada Inc. (Trade Name) — REQ assumed trade name on existing corp = $0." But the prior build already created a **separate** entity design, "La Belle Sucrée Inc.", specifically so that dessert revenue never touches the host's royalty base and the host's franchise agreement is never breached.

You cannot have both. Pick one:

| Option | Cost | Royalty exposure | Franchise-agreement exposure | Verdict |
|---|---|---|---|---|
| **A. Assumed name on 6337902 Canada Inc.** | $397 + $106/yr | **Dessert + breakfast sales enter the host royalty base** — 5–6% of every crêpe dollar leaves the building | Sub-branding under the host's marks without consent = breach risk | **Reject** unless the host is genuinely independent (no franchisor) |
| **B. Separate entity (La Belle Sucrée Inc.)** | $42 + side letter $750–1,500 | Excluded via POS category split (already designed in `docs/01` §1.5) | Cleanest separation; de-facto sub-franchising risk is lowest when operationally independent | **Recommend** — it's already designed and mostly free |

**Check first:** is this Bellepros *independent* (your own store) or *franchised*? The prompt says "independent Bellepros restaurant." If truly independent, option A's franchise risk evaporates — but the royalty-attribution and clean-books arguments for B still stand, and B costs $42. **Stay with the separate entity.** Do not dissolve the ring-fence to save $397.

**G1 is still a gate.** Even with common ownership, get the side letter signed (6 clauses, `docs/01` §1.3): consent, IP carve-out, supplier carve-out, POS separation, app storefronts, term + exit buyout.

---

## 3. REALISTIC CAPEX — PATH 1

| Line | Low | High | Note |
|---|---|---|---|
| Dessert rail (prior build, proven) | $5,500 | $7,000 | 2× Krampouz 208–240V, Liège iron, torch, smallwares |
| Crêpe makers — add 1× 208/240V high-output | $1,300 | $1,530 | 30–40/hr → 60/hr. Needed once breakfast loads the plate. |
| Waffle: Waring WW200 double | $1,064 | $1,095 | 50/hr single footprint |
| Refrigerated prep table, 27"–48" mega-top | $1,869 | $2,894 | Replaces fridge + topping rail |
| Hard-scoop dipping cabinet, 4–6 tub | $985 | $1,342 | Skip soft-serve ($11.5K–$30K) unless host already owns one |
| Coffee: Jura E6/E8 super-auto | $2,095 | $2,995 | Grinder + water filtration + line install |
| Grinder (espresso-dedicated) | $600 | $1,200 | **Missed in baseline** |
| Water filtration + line | $400 | $900 | **Missed in baseline** |
| Hood make-up air assessment / top-up | $0 | $4,000 | **Missed in baseline** — only if the existing MUA can't absorb added load |
| Electrical: CMEQ master electrician, 2× dedicated 20A circuits | $1,800 | $3,500 | Krampouz 208–240V + one 5-20P |
| Smallwares (ATE1 pad, APA1 stone, guides, pitchers) | $350 | $600 | |
| Opening inventory (dry, dairy, coffee, packaging) | $2,500 | $4,000 | **Missed in baseline** |
| Training labour (3-h protocol × 4 staff + 50 test orders) | $1,200 | $2,200 | **Missed in baseline** |
| Signage: interior fascia + menu board (FR-first) | $0 | $1,500 | Interior = $0 permit; exterior $112/sign + landlord |
| Permits: occupancy cert, reno permit | $250 | $1,000 | $250+ occ; $172 + $6.10/$1K reno |
| MEV-WEB activation on host K-Series | $0 | $0 | Lightspeed Restaurant (K) is on RQ's certified list — verified |
| Trademark (CIPO, Cl. 30 + 43) | $640 | $640 | $491.06 + $149.04 |
| Entity + side letter + accountant | $1,500 | $2,500 | |
| Contingency 15% | ~$2,700 | ~$4,500 | |
| **TOTAL** | **~$25,000** | **~$40,000** | With hood MUA + full coffee build: **$40K–$75K** |

**What to leave alone (S/M/L value-for-effort):**

| Item | Verdict | Why |
|---|---|---|
| Soft-serve machine | **Leave alone** | $11.5K–$30K vs. $985–$1,342 dipping cabinet. Only buy if the host already owns one. |
| Exterior signage | **Leave alone at launch** | $112/sign + landlord approval. Interior fascia is $0 and sufficient for a shop-in-shop. |
| RACJ liquor permit (mimosa) | **Defer to Month 6** | $688/yr + $289 + ~90 days. Not a Day-1 revenue line. |
| Second POS terminal | **Leave alone** | Host's certified K-Series with a dedicated brand tab is compliant and free. |
| Liège 4×7 rotating iron (2nd) | **Leave alone** | Waring WW200 already gives 50/hr. Add only after waffle mix >30% |

---

## 4. WINTER CASH-FLOW — THE REAL CURVE

Modelled month-by-month with Quebec dessert seasonality (May = 100), labour flexed at 55% variable, 20% delivery at 28% net commission after +20% menu markup. Full model: `internal/winter_stress.py`.

| Month | Orders/day | Revenue/mo | EBITDA/mo | Cumulative (after $22.7K CAPEX) |
|---|---|---|---|---|
| Jan | 35.3 | $16,250 | **$6,942** | **−$15,758** |
| Feb | 37.2 | $15,409 | $6,720 | −$9,038 |
| Mar | 44.0 | $19,910 | $9,200 | **+$162** ← cash-positive |
| Apr | 51.2 | $22,137 | $10,665 | $10,827 |
| May | 63.0 | $27,500 | $13,815 | $24,642 |
| Jun | 72.2 | $30,038 | $15,426 | $40,068 |
| Jul | 78.3 | $33,425 | $17,385 | $57,453 |
| Aug | 76.0 | $32,485 | $16,810 | $74,263 |
| Sep | 63.0 | $26,613 | $13,370 | $87,632 |
| Oct | 52.4 | $23,425 | $11,363 | $98,995 |
| Nov | 42.8 | $18,920 | $8,710 | $107,705 |
| Dec | 45.1 | $20,490 | $9,576 | $117,281 |
| **Annual** | | **$286,502** | **$139,981** | |

Model cross-check: $139,981 vs. the prompt's $144,200 — within 3%. Framework is sound.

**Three findings the annual number hides:**

1. **January break-even is 28.2 orders/day, not 23.6.** And it gets worse as AM mix falls: 35% AM → 30.4/day; 25% AM → 33.2/day; 15% AM → 36.8/day. **The breakfast thesis is load-bearing — if AM only reaches 25% of mix, you need 40% more total traffic to hold the same line.**
2. **The dessert-only baseline cannot survive January on its own.** At 40 peak-season orders/day (the prior build's target), January delivers ~15/day and **+$41/day**. At 30/day it's **$3/day**. The "13.0/day break-even" is a summer number. Dessert-only works as an *attach*, not as a *business*.
3. **Payback is seasonal, not linear.** Cumulative cash is negative until **March**. Budget working capital for **3 months of fixed costs (~$22K)** on top of CAPEX — this is not in the Path 1 model at all.

**Implication for sequencing:** if you launch in May, you ride the curve up and bank cash by August. If you launch in **November**, you launch into the trough and burn for four months. **Target a March–May open. If the decision is made now, use Dec–Feb for permits, G1, electrical, and hiring — not for revenue.**

---

## 5. HOOD & LINE CAPACITY — THE BREAKFAST CONSTRAINT

"Reuse the Type I hood" is correct on compliance (NFPA 96 Type I + ULC/ORD-C1254.6 suppression is required for eggs, bacon, sausage, smoked meat — the host already has it) but incomplete on physics.

| Constraint | Reality | Mitigation |
|---|---|---|
| **Hood capacity** | Adding 3–4 protein SKUs to a hood that already serves the host's lunch line is a *load* question, not a *presence* question | Get the mechanical contractor to confirm the existing MUA handles added BTU. If not: $4K–$15K top-up (in CAPEX high case) |
| **Flat-top changeover friction** | Host cooks burgers at 11:00. Breakfast wants the same surface at 10:30 | **Time-box breakfast to 07:00–10:30. Hard stop.** No shared-surface overlap |
| **5:30 AM dead hours** | Classic casse-croûte failure mode | **Open 07:00, not 05:30.** You are not competing with Ben & Florentine's 06:15 — you're capturing the 07:00–09:00 commuter + REM walk-in |
| **Cook-from-raw ticket time** | Eggs to order = 90s+ per plate, kills counter throughput | **Batch-and-hold**: pre-cooked bacon/sausage in hot hold, eggs cooked to order on a *dedicated* small flat-top only. Crêpes are 75–90s — same ticket window |
| **Aroma transfer** | Onion/garlic/bacon on a sweet plate = product failure | **Dedicated savoury crêpe plate** (second Krampouz). Never share the sweet plate. Non-negotiable |
| **Make-up air** | Heated MUA $15K–$55K new; you're reusing, but capacity must be checked | Mechanical assessment before PO — $0–$500 |

**Never** propose cooking grease proteins on a front-of-house rolling cart without hood coverage. The cart is for *assembly and finishing* (torching, filling, packaging) only, positioned under the hood line or outside the grease zone.

---

## 6. OPERATING MODEL — COUNTER, NOT TABLE

| Dimension | Path 1 (counter shop-in-shop) | Path 1B (sit-down inside host) | Verdict |
|---|---|---|---|
| Labour floor | 1 FT + flex PT, **$16.60/hr counter (non-tipped)** | Servers at **$13.30 tipped** + 8% dine-in allocation | Counter. Tipped servers add a tip-declaration regime (TP-1019.4-V, TP-1086.R.1-V) you don't want at this scale |
| Tip handling | Tip prompt on **pre-tax** subtotal only (Bill 72) | Pool rules under CNESST s.50 — employer can't impose | Counter. One rule, one risk |
| Avg check | $14.24 blended | $19.61 (Path 3) | Counter first. Sit-down is a Month-12 decision, not a Day-1 one |
| Table turnover | N/A | Constrained by host seating | Don't fight the host's seating model |

**Staffing floor (counter, 07:00–15:00 breakfast+dessert window):**

| Shift | Role | Hours | Fully burdened rate | Daily cost |
|---|---|---|---|---|
| 06:30–15:00 | 1 FT lead (crêpe + flat-top + espresso) | 8.5 | $19.75–$20.00/hr | $168–$170 |
| 07:00–14:00 | 1 PT counter (flex, weekends + Jun–Aug) | 7 | $19.75/hr | $138 |
| **Daily labour floor** | | | | **$306–$308** |
| **Monthly (26 operating days)** | | | | **~$7,950** |

That is **above** the $7,272 Path 1 fixed — because Path 1 understates the breakfast labour floor. At 35 orders/day in January, labour alone is **$8.79/order** against a $14.24 check. **Breakfast must do ≥45 orders/day to carry its own labour.** That is the Day-60 gate.

---

## 7. BRAND — DO NOT SHIP "LA BELLE CRÊPE"

Your own guardrail flags *La Belle et la Crêpe* as high-conflict against Foodtastic's *La Belle & La Bœuf*, then proposes *La Belle Crêpe* as the working name. That name is one generic noun away from a 1,200-restaurant group's registered mark with Laval locations. CIPO §6(5) confusion analysis weighs: inherent distinctiveness, length of use, and **the fame of the prior mark** — Foodtastic's is famous in Quebec. Plus the *Therme* descriptiveness problem: laudatory adjective + generic noun.

**Three alternatives with real clearance headroom (all French-first, Bill 96 clean):**

| Name | Rationale | Risk | Effort |
|---|---|---|---|
| **SUCRÉ-SALÉ** | Describes the exact product truth (sweet AND savoury) — the *one* thing a dessert-only crêperie can't claim. Distinctive as a *pair*, not a single generic | Medium — descriptive-ish but distinctive in combination | S |
| **LA ROULADE** | "Rolled" — owns the rolled-crêpe format. Abstract enough to clear, concrete enough to sell | Low | S |
| **CÔNE & GEAUFRE** (or **CONE & WAFFLE** FR-first) | Format-name, category-defining, no "belle" anywhere | Low | S |
| **LE BILLIG** | Breton for the crêpe griddle. Authentic, memorable, zero conflict | Low — but Le Billig exists in Québec City (Tripadvisor) — **check CIPO** | M |

**Recommend: LA ROULADE** or **SUCRÉ-SALÉ**. Both are defensible, neither touches "Belle," and both work on a 6-ft fascia. Run a CIPO search on the shortlist **before** the G1 meeting so the side letter names the final mark.

**Trademark budget:** $640.10 for Classes 30 + 43 ($491.06 + $149.04). File **after** G1 consent. Exam wait ~8.2 months.

---

## 8. QUEBEC COMPLIANCE CHECKLIST

| # | Item | Requirement | Cost | Timing |
|---|---|---|---|---|
| 1 | **MEV-WEB** | Ring through host's certified Lightspeed Restaurant (K) — **verified on RQ's certified SEV list**. Dedicated brand tab. Square/TouchBistro/Shopify are NOT certified | $0 | Before first sale |
| 2 | **Electrical** | Every appliance + LED sign must carry **CSA, cULus, or cETLus**. Reject plain UL/ETL/CE. Dedicated 20A/240V → **CMEQ master electrician** | $1,800–$3,500 | Before install |
| 3 | **Hood** | Type I NFPA 96 + ULC/ORD-C1254.6 suppression — host has it. Confirm **MUA capacity** for added load | $0–$15,000 | Before menu commit |
| 4 | **MAPAQ cold chain** | Batter and dairy at **0–4°C at all times**, daily temp logs. No unchilled pitchers at the griddle | $0 | Daily |
| 5 | **MAPAQ certification** | Handler $95–$130; manager $185–$215. All staff | $400–$900 | Pre-open |
| 6 | **CNESST labour** | Counter = **$16.60/hr general minimum (eff. May 1, 2026)**, non-tipped. Experienced cooks $21.50–$24.00 | — | Ongoing |
| 7 | **Bill 72 tips** | Tip prompts on **pre-tax** subtotal only | $0 | POS config |
| 8 | **CNESST s.50** | No employer-managed tip pools; no deducting card fees from tips | $0 | Policy |
| 9 | **OQLF Bill 96** | French markedly predominant on signage/menus. Digital boards: French 2× longer than English | $0–$12/mo (Yodeck) | At launch |
| 10 | **Laval permits** | Interior signage $0; exterior $112/sign + landlord; occupancy cert $250+; reno permit $172 + $6.10/$1K | $250–$1,000 | Pre-open |
| 11 | **Google Business Profile** | Separate GBP requires **permanent separate signage, distinct packaging/website, walk-in pickup** | $0 | Post-launch |
| 12 | **RACJ liquor** | $688/yr + $289 application, ~90 days. Defer | $977 | Month 6+ |
| 13 | **Trademark** | CIPO Cl. 30 + 43 = $640.10. File after G1 | $640 | Post-G1 |
| 14 | **Side letter / lease** | Permitted-use, signage, hours, percentage-rent definition, dessert exclusivity clauses in host lease | $750–$1,500 | **G1 — hard gate** |

---

## 9. SEQUENCING — 90-DAY PILOT WITH GATES

| Phase | Days | Scope | CAPEX | Gate to pass |
|---|---|---|---|---|
| **0. Pre-work** | −60 → 0 | G1 side letter, entity, CMEQ circuits, hood MUA assessment, MAPAQ certs, CIPO search, hiring | ~$6K | Signed consent + electrical passed |
| **1. Dessert rail live** | 1 → 30 | Crêpe + waffle + coffee, 11:00–21:00 + late-night apps. **No breakfast yet.** | ~$8K (cum. $14K) | **Day 30:** ≥30 dessert orders/day, FC ≤25%, ≥4.0 app rating |
| **2. Breakfast add** | 31 → 60 | 07:00–10:30 savoury rolls + espresso. Hard stop at 10:30 | ~$12K (cum. $26K) | **Day 60:** ≥45 AM orders/day, AM check ≥$15, labour ≤35% of AM revenue |
| **3. Full model** | 61 → 90 | All-day, ice cream, matcha, delivery apps full menu | ~$14K (cum. $40K) | **Day 90:** blended ≥$14 check, monthly EBITDA >$0, Jan-ready break-even ≤32/day |

**Kill signals:**

| Signal | Threshold | Action |
|---|---|---|
| Dessert attach | <25/day at Day 14 | Re-price + menu tweak (prior build's rule). Do **not** add breakfast |
| Breakfast AM | <35 orders/day at Day 45 | Cut AM to weekends only. Keep dessert rail |
| Food cost | >28% blended | Supplier re-quote; cut the two highest-FC items |
| Labour | >38% of revenue | Cut one PT shift; batch-and-hold more |
| Cash | Cumulative < −$35K at Day 90 | **Stop.** Dessert-only fallback (proven, $5.5K, pays back <60d) |

---

## 10. WHAT TO LEAVE ALONE

| Item | Why |
|---|---|
| **Soft-serve machine** ($11.5K–$30K) | Dipping cabinet at $985–$1,342 delivers the same attach rate. Only if host already owns one. |
| **Exterior signage** | $112/sign + landlord. Interior fascia is $0 and enough for shop-in-shop. |
| **Sit-down table service (Path 1B/3)** | Tipped-server regime + fixed payroll. Juliette & Chocolat and Cacao 70 both died on this. Counter only. |
| **Second POS terminal** | Host's K-Series is certified and free. |
| **RACJ permit** | 90 days + $977 for a line that is <5% of revenue at this scale. |
| **5:30 AM open** | Dead hours, staff attrition, and you lose the 07:00 commuter anyway. |
| **Discounting to build traffic** | Trains the market to wait for coupons. Use BOGO on waffles Tue/Wed (prior build) — a mechanic, not a price cut. |

---

## 11. OPEN ITEMS — VERIFY BEFORE SPENDING

| # | Item | Owner | Why it matters |
|---|---|---|---|
| 1 | **Is the host independent or franchised?** | You | Determines whether G1 is a signature or a formality. Changes the entity decision |
| 2 | **Hood MUA capacity** | Mechanical contractor | $0 or $15K — the single biggest CAPEX swing |
| 3 | **Host's actual opening hour** | You | If the host opens at 11:00, the 07:00 breakfast needs its own door, its own staff, its own POS session |
| 4 | **CIPO clearance on LA ROULADE / SUCRÉ-SALÉ** | You + CIPO search | Before the G1 side letter names the mark |
| 5 | **Separate exterior door / walk-in pickup** | You + landlord | Required for a separate Google Business Profile |
| 6 | **Bellepros Laval 440 POS daypart data** | You | The only way to replace the seasonality ESTIMATE in section 4 with a real curve |

---

*Model: `internal/winter_stress.py` · Prior build: `docs/01`–`11`, `CANON.md` · MEV-WEB certification verified against Revenu Québec's certified SEV list (Lightspeed Restaurant POS (K), Lightspeed Commerce inc.), 2026-11-27.*
