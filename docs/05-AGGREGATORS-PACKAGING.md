# MODULE 5 — THIRD-PARTY AGGREGATOR ARCHITECTURE & DELIVERY PACKAGING
**BelleCrêpes / La Belle Sucrée Inc.** · v1.0 · 2026-08-29
Companion: `CANON.md` §4 (prices), §9 (delivery rules) · All listings below are paste-ready for the portals.

---

## 5.1 STOREFRONT BUILD ORDER & ACCOUNT ARCHITECTURE

| # | Platform | Why this order | Account legal name |
|---|---|---|---|
| 1 | **Uber Eats** | Highest dessert-BC dessert demand in Laval; best new-store ranking boost (first 2 weeks) | BelleCrêpes — La Belle Sucrée Inc. |
| 2 | **DoorDash** | Second wave W+1 (avoid splitting launch-week volume while tuning prep times) | BelleCrêpes — La Belle Sucrée Inc. |
| 3 | **Skip The Dishes** | W+2 (Quebec late-night base, weakest UI for modifier trees) | BelleCrêpes — La Belle Sucrée Inc. |

- MIDs/bank rails: each platform pays out to the **LBSC business account** (Module 1 §1.2). Never the host's.
- Store hours: 20:00–01:00 daily (Fri/Sat to 01:30). In-store dessert window 11:00–21:00 is NOT on the apps — apps = evening/late-night only, keeps counter queue clean at dinner.
- Cuisine tags: "Desserts", "Crêpes", "Waffles", "Late night". Do NOT tag under host's cuisine tags (Burgers/Poutine) — pollutes search intent and the sub-brand.
- Prep time: launch at **20 min**, tighten weekly toward 12–15 as data comes in. Late-night (23:00+) auto-extends +5 min (single operator).
- Photos: torch flame shots are the thumbnail. Menu photo order: C1 (hero), W1, C2, W3, then the rest. Real photos only — no stock renders.

## 5.2 MENU HIERARCHY (paste-ready, bilingual)

### Section 1 — Crêpes roulées / Rolled Crêpes (40 cm)
| # | FR title | EN title | FR description (≤200 c) | EN description | In-store | Delivery |
|---|---|---|---|---|---|---|
| C1 | Crêpe Crème Brûlée Torchée | Torched Crème Brûlée Crêpe | Crêpe 40 cm roulée, crème pâtissière vanille, sucre brûlé au chalumeau. La coquille craque. | 40 cm rolled crêpe, vanilla bean custard, live-torched sugar shell. It cracks. | 9,95 $ | 11,95 $ |
| C2 | Crêpe Nutella-Framboise | Nutella Raspberry Crêpe | Nutella généreux, framboises fraîches, couche croquante, crème fouettée. | Loaded Nutella, fresh raspberries, crunch layer, whipped cream. | 8,95 $ | 10,75 $ |
| C3 | Crêpe Fraise Cheesecake | Strawberry Cheesecake Crêpe | Fraises fraîches, éclats de gâteau au fromage, coulis maison, crème fouettée. | Fresh strawberries, cheesecake bites, house coulis, whipped cream. | 9,45 $ | 11,35 $ |
| C4 | Crêpe Banane Speculoos | Caramelized Banana Speculoos Crêpe | Bananes caramélisées à la plaque, beurre de speculoos, éclats de cookie. | Griddle-caramelized banana, speculoos butter, cookie crumble. | 9,45 $ | 11,35 $ |

### Section 2 — Gaufres de Liège / Liège Waffles
| # | FR title | EN title | FR description | EN description | In-store | Delivery |
|---|---|---|---|---|---|---|
| W1 | Gaufre de Liège Classique | Classic Liège Waffle | Pâte briochée au beurre, perles de sucre caramélisées à la cuisson. | Buttery brioche dough, pearl sugar caramelized in the iron. | 6,95 $ | 8,35 $ |
| W2 | Gaufre Chocolat-Noisette | Chocolate Hazelnut Waffle | Gaufre de Liège, Nutella fondu, noisettes grillées concassées. | Liège waffle, melted Nutella, crushed toasted hazelnuts. | 8,45 $ | 10,15 $ |
| W3 | Gaufre Brûlée Fraise | Brûlée Strawberry Waffle | Crème pâtissière vanille, fraises, sucre brûlé au chalumeau. | Vanilla pastry cream, strawberries, blowtorch-torched sugar. | 9,45 $ | 11,35 $ |

### Section 3 — Boissons dessert / Dessert Drinks
| # | FR title | EN title | In-store | Delivery |
|---|---|---|---|---|
| B1 | Milkshake — vanille, fraise ou chocolat | Milkshake — vanilla, strawberry or chocolate | 6,95 $ | 8,35 $ |
| B2 | Limonade pétillante aux fruits | Sparkling Fruit Lemonade | 5,45 $ | 6,55 $ |

### Modifier trees (attached to C1–C4 and W2–W3)
| Group (type) | Options | App price | Rules |
|---|---|---|---|
| Trempette incluse / Included dip (SINGLE, required) | Nutella · Caramel · Fraise · Chocolat blanc | 0,00 $ | Pre-select Nutella; required group reduces "tastes plain" 1-star reviews |
| Fruits frais / Fresh fruit (MULTI, max 2) | Fraises · Framboises · Banane | 1,25 $ ea | — |
| Couche croquante / Crunch layer (MULTI, max 2) | Éclats de cookie · Pacanes caramélisées · Riz croustillant | 0,75 $ ea | Nut-allergen flag on pecans |
| Suppléments / Add-ons (MULTI) | Coupe de trempette extra 1,00 $ · Boule de crème glacée 2,25 $ · Crème fouettée extra 0,50 $ | — | Ice cream = delivery-safe only if bagged separately (see 5.4) |

**Menu hierarchy rule:** 3 sections, max 4 taps to checkout. No photo-heavy sub-modifiers (apps charge conv. rate for every added tap). Display sold-out honestly via the portal's item-level 86, never driver-messaging (protects accuracy rating).

## 5.3 ALGORITHMIC DELIVERY STRATEGY

### Pricing architecture (locked in CANON §4/§9)
- Delivery price = in-store +20%, rounded to x.x5. Verified margin (C1): 11.95 − 28% commission = 8.60 net − 1.87 plate = **6.73 contribution (81%)**. The +20% is not optional — without it the commission eats 25–30 points of gross margin and the whole sub-brand collapses to break-even at scale.
- Late-night combo (auto-applies 22:00–01:00): any crêpe + any milkshake = **−1,50 $ vs sum**. Purpose: raise late-night AOV past the 25 $ delivery-minimum friction point; combo math still ≥75% gross margin.
- Launch BOGO: **Gaufre Classique — 2 for 1** Tue+Wed, first 4 weeks, capped at 200 redemptions/wk (portal cap). Purpose: algorithmic velocity spike on the lowest-FC% item (12.5%) = cheap volume signal to rankers.
- NO stacking percent-off promos with the +20% markup visible to customers — run BOGO/combo mechanics instead; they read as generosity, not inflation.
- New-store playbook: first 14 days = accurate prep times + zero menu churn + <2% cancellation → protects the "new store boost" window; paid app ads (UE Ads) only AFTER rating ≥4.5 and 100+ orders.

### Operating discipline (feeds the ranking algorithms)
| Signal | Target | Method |
|---|---|---|
| Prep-time accuracy | ±3 min | Weekly recalibration vs actual ticket logs |
| Cancellation rate | <1% | Batter par + suppression protocol (CANON §9) |
| Missing/incorrect item | <0.5% | Label-check at Zone G; modifier readback on bag |
| Rating | ≥4.6 | Card insert (5.4) + fast refund <25 $ without argument |
| Menu uptime | >95% | 86 management at batter exhaustion, not mid-order |

### Payout reconciliation (weekly, 15 min)
Download UE/DD/Skip statements → match deposits to LBSC bank feed → log commission % actual per platform → update CANON §9 verified-margin line monthly. Watch for: promo co-funding deductions, adjustment clawbacks, tax-line drift.

## 5.4 DELIVERY PACKAGING SPECIFICATIONS

| Component | Spec | Qty/order | Unit cost |
|---|---|---|---|
| Crêpe cone sleeve | Kraft, tear-away perforation top (steam vent), fits 40 cm rolled cone, grease-dot resistant | 1 | ~0.12 |
| Kraft clamshell, vented | 19 × 19 × 6.5 cm, vent slots CLOSED for crêpe transport / OPEN 60 s for waffles | 1 | ~0.22 |
| Sauce cup + lid | 60 ml (2 oz), PP, leak-proof snap | 1 (required dip group) | ~0.06 |
| Napkin + seal sticker | 2-ply napkin; round sticker "BELLECRÊPES 🔥 La Belle Sucrée" over bag seam | 1 set | ~0.05 |
| Cutlery kit | OFF by default (nobody needs a fork for a cone — cut waste + cost) | 0 | 0 |
| Waffle humidity pad | Kraft liner in clamshell (absorbs steam) | waffles only | ~0.03 |

### Condensation isolation protocol (the difference between 5★ and 3★)
1. Build product LAST in the ticket batch — crêpe goes from griddle to sleeve in <60 s.
2. **60-second vent:** crêpe in clamshell with lid open 60 s at Zone G pass shelf before closing (steam escapes, shell stays crisp). Waffles same on rack, then pad + close.
3. Dips NEVER pre-applied. Required-dip group ships as lidded cup, taped upright inside bag.
4. Ice cream scoop (modifier): ships ONLY in separate insulated mini-bag with dry-ice-free gel pack (launch-month test; if melts >30% of orders, pull modifier off delivery, keep in-store only).
5. Bag seal sticker over seam + order label with item count. Driver handoff: sticker intact = order integrity claim protected.

### Insert card (every bag, bilingual)
> **LA FLAMME — THE FLAME 🔥**
> Ton dessert a été torché à la minute même. Tu l'as filmé? #SugarCrack @bellecrepes
> Your dessert was torched minutes ago. Filmed it? Tag us.
> Un souci avec ta commande? → [QR/URL à la commande de lancement] — on corrige, sans question.

(Back: 30-second reheat instructions: 15 s microwave crêpe WITHOUT lid / 400°F oven 3 min waffle.)
