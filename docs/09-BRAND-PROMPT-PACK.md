# MODULE 9 — THE BRAND PROMPT PACK
**BelleCrêpes** · v1.0 · 2026-08-31
> The prompts the AI build team **cannot answer** — because they need your real files, your
> physical presence, your relationships, or your lawyer/accountant. Copy-paste each into
> ChatGPT/Claude/Gemini with the attachments noted. {{PLACEHOLDERS}} = fill before sending.
> Rule: every legal/accounting output = DRAFT for your licensed professional to review. Never file AI output raw.

---

## 9.1 STYLE SYSTEM (reusable prefix for ALL image-generation prompts)

Paste this block at the start of any Gemini/Midjour/DALL·E/Flux request to keep the brand look locked:

```
BRAND STYLE — BelleCrêpes / La Belle Sucrée:
Vintage Quebec dessert-brand badge aesthetic. Scalloped circular badge, deep crimson red
(#A62B2F) outer ring, aged cream (#F3EEE4) face, warm chocolate-brown lettering, gold
(#C9A45C) filigree accents. Hand-holding a folded crepe cone topped with fresh strawberries
and a small kitchen torch flame. Retro Americana-meets-Quebecoir signage lettering, flat
vector illustration with subtle grain texture, 2D, clean edges. Website palette: night
plum #14090F, caramel #C9862B, amber #E8A54B, cream #F6EBD9. NEVER: photorealistic 3D,
neon, glassmorphism, more than 4 colors, modern minimalist sans-serif.
Aspect ratio: {{1:1 for badges / 4:5 for social / 16:9 for banners}}
```

**Image prompts I can't run for you** (no image-gen in this session):
- "Crêpe roulée C1 product hero: {{STYLE BLOCK}} + single torched crepe cone on dark plum backdrop, dramatic side light, flame reflection on the sugar shell, no text" → app storefront icon set (1024px, per item)
- "Seasonal poster: {{STYLE BLOCK}} + {{ERABLIÈRE maple / ST-VALENTIN / NOËL}} theme badge variant" → seasonal menu art
- "Story template: {{STYLE BLOCK}} + empty center frame for daily special, torch flame in corner" → IG story frames ×5
- "Staff tee print: {{STYLE BLOCK}} + badge only, single color cream on {{black/red}}" → merch

## 9.2 FINANCE — needs your REAL files attached

**PROMPT F-1 · Actuals reconciliation** (attach: POS export folder + bank reconciliation .xlsx)
```
Tu es contrôleur pour un restaurant QSR à Laval. Voici 6 mois de données POS (Lightspeed)
et la réconciliation bancaire. 1) Réconcilie ventes POS vs dépôts, liste chaque écart >50$
avec hypothèse de cause. 2) Calcule le food cost % réel par catégorie fournisseur.
3) La catégorie "BELLE-CREPES" est une sous-marque : isole sa marge brute et son attach rate
(articles dessert ÷ transactions totales). 4) Compare aux cibles: FC% 21-23%, attach 25%.
5) Tableau: métrique | cible | réel | écart | action. Réponds en FR, tableau markdown.
```

**PROMPT F-2 · Break-even du comptoir dessert** (attach: latest P&L or bank summary)
```
Modélise le seuil de rentabilité d'un comptoir dessert (sous-marque) installé dans un
restaurant existant. Inputs: CAPEX équipement 5500$ CAD, coût matière chargé 1,70$/item,
prix moyen 9,00$, main-d'œuvre marginale 12h/sem à 17,50$/h chargé, redevance interne
300$/mois, commission livraison 28% sur 40% des ventes. Produis: 1) unités/jour pour
couvrir coûts fixes mensuels à 30/60/90 jours 2) graphique texte de sensibilité
(±20% volume, ±10% prix) 3) le seul scénario qui rend le projet non viable.
```

**PROMPT F-3 · GST/QST quarter prep** (attach: sales summary + expense exports of the quarter)
```
Prépare le travail de vérification pour ma déclaration TPS/TVQ trimestrielle (entité
"La Belle Sucrée Inc.", NEQ {{...}}). Liste: ventes taxables par taux, TPB à récupérer
par catégorie (équipement = 100%, emballage, ingrédients), les signaux d'erreur courants
(ventes sous 30k mais inscrit volontairement, pourboires, recharges livraison). Ne produis
PAS la déclaration — produis une liste de vérification signable par mon comptable.
```

## 9.3 LEGAL — drafts for lawyer review (Québec)

**PROMPT L-1 · Side letter first draft** (attach: the host franchise agreement PDF)
```
Tu es avocat en franchise (droit québécois). Lis cette convention de franchise. Rédige
une première ébauche de lettre d'entente (side letter) permettant à "La Belle Sucrée Inc."
d'exploiter la sous-marque dessert "BelleCrêpes" à l'intérieur du restaurant franchisé:
1) consentement sous-marque + conditions 2) réserve de PI (marques LBSC, usage nominatif
de la marque du franchiseur) 3) dérogation fournisseur pour la catégorie dessert
4) exclusion de la catégorie POS "BELLE-CREPES" de l'assiette de redevances 5) vitrines
Uber Eats/DoorDash/Skip au nom de LBSC 6) term lié à la convention principale + rachat
des actifs du comptoir à la résiliation. Cite les clauses précises de la convention que
chaque article modifie. Termine par: les 5 questions que mon avocat doit me poser.
```

**PROMPT L-2 · Trademark specimen + clearance memo**
```
Prépare un mémoire de dépôt de marque de commerce CIPO pour "BELLECRÊPES" (figuratif,
badge joint) : classes 43 (services de restaurant) et 30 (produits alimentaires), énoncé
de services/marchandises en termes acceptables par l'OPIC, et une recherche de conflits
préliminaire à documenter (critères de confusion art. 6 LCSM: similitude phonétique avec
"La Belle Province", "Bellepro's", "Crêperie Belle Crêpe" si existante). Format: memo
qu'un agent de marques peut reprendre tel quel.
```

**PROMPT L-3 · Lease addendum review checklist** (attach: host's commercial lease)
```
Relis ce bail commercial. Liste tout ce qui pourrait bloquer l'ajout d'un comptoir dessert
sous-marque exploité par une société distincte: clause d'usage exclusif (dessert/crêperie
déjà concédé?), définition de "ventes brutes" pour le loyer pourcentage, heures
d'opération permises (fermeture 1h du matin?), cession/sous-location (la présence d'une
autre entité est-elle une sous-location déguisée?), signalisation intérieure, assurances.
Pour chaque point: clause #, texte exact, risque H/M/F, rédaction d'amendement proposée.
```

## 9.4 ACCOUNTANT/BOOKKEEPER — the handoff pack

**PROMPT A-1**
```
Prépare le memo de comptabilisation inter-sociétés pour: locataire "La Belle Sucrée Inc."
occupant un comptoir chez le restaurant hôte (sociétés à directions communes).
Traite: facturation de licence mensuelle 300$ (TPS/TVQ applicables? oui — taxable),
ventes POS catégorie séparée déposées dans le compte LBSC, equipement LBSC hébergé chez
l'hôte (convention de prêt d'espace, note divulguée), année fiscale commune.
Produis: écritures types mensuelles (débit/crédit) + checklist de fin d'année pour le T2.
```

## 9.5 DATA-ANALYSIS — once you have 90 days of real sales

**PROMPT D-1 · Menu engineering matrix** (attach: POS item sales export)
```
Applique la matrice Kasavana-Smith sur ces ventes: classe chaque item (Star/Plowhorse/
Puzzle/Dog) avec popularité (mix %) et marge contributive. Ajoute le temps d'assemblage
estimé par item (crêpe 85s, gaufre 165s, boisson 60s) et signale les Dogs à retirer et
les Puzzles à repositionner. Recommande le nouveau menu à 7 items max pour un comptoir
6 pieds avec 1-2 opérateurs.
```

**PROMPT D-2 · Promotion ROI post-mortem** (attach: promo-period sales vs baseline)
```
Compare la semaine promo BOGO (dates {{}}) à la baseline 4 semaines précédentes:
volume, AOV, marge brute $ (pas %), canal. La promo a-t-elle créé de la demande ou
déplacé des ventes? Calcule le coût par client NOUVEAU (estimation via premier ordre
par compte app) et dis si on refait, on ajuste, ou on tue.
```

## 9.6 OPS & COPY VARIANTS — regeneration prompts

**PROMPT O-1** `Génère 10 noms de crépes saisonnières (hiver Québec) avec descriptions FR de 15 mots max, prix cible 10,95$, cohérents avec le ton "BelleCrêpes: théâtral, torché, Québec d'ici".`

**PROMPT O-2** `Rédige la séquence courriel B2B de 3 messages pour vendre le dessert de bureau (commandes 6-40 parts) aux PME de Laval: objet <45 caractères, 90 mots max/message, 1 seul CTA (lien menu groupe). Ton: direct, zéro corporate-speak, FR.`

**PROMPT O-3** `À partir de ces avis Google 1-3 étoiles {{coller}}, classe les causes racines (attente, produit, livraison, erreur commande), rédige 3 réponses publiques FR distinctes (excuse courte + action + hors-ligne), et propose 1 changement de process par cause.`

**PROMPT O-4** `Convertit le module SOP-BC-01 (ouverture) en fiche de poche LAMINÉE: max 14 lignes, verbes d'action, temps cibles par étape, FR. Contrainte: lisible debout, à 1 mètre, pendant le rush.`

## 9.7 WHAT NO PROMPT CAN DO (see docs/10 for the human list)

The prompt pack above still assumes a human holds the pen on: signatures, tasting,
negotiating, hiring, filming, and every relationship — franchisor, landlord, bank,
suppliers, staff, customers. That list is next.
