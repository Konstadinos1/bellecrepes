#!/usr/bin/env bash
# BelleCrêpes deploy: GitHub repo + Vercel production + smoke checks.
# Run when ready to publish (requires gh + vercel authed — both confirmed on this machine).
set -euo pipefail

REPO="Konstadinos1/bellecrepes"
SITE_DIR="$(cd "$(dirname "$0")/../site" && pwd)"

echo "==> 1/4 GitHub repo + push"
git -C "$(dirname "$SITE_DIR")" init -q 2>/dev/null || true
cd "$(dirname "$SITE_DIR")"
git add -A
git commit -m "feat: BelleCrêpes launch kit — AEO site + 6-module ops blueprint

- site/: bilingual FR/EN single-file site, Restaurant+Menu+FAQPage schema,
  llms.txt, sitemap, robots, vercel.json (outputDirectory fix)
- CANON.md single source of truth (menu/prices/COGS/gates)
- docs/01-06: ring-fencing, recipes+economics, equipment+station,
  SOPs+training, aggregators+packaging, roadmap+upsell" || true
git branch -M main
gh repo create "$REPO" --public --source . --push 2>/dev/null || git push -u origin main

echo "==> 2/4 Vercel link + deploy"
cd "$SITE_DIR"
vercel link --yes --project bellecrepes 2>/dev/null || vercel link --yes
vercel deploy --prod --yes

echo "==> 3/4 Smoke checks (expect 200)"
# NOTE: replace <deployment-url> with the URL printed by vercel, or set DOMAIN after DNS:
for path in "/" "/robots.txt" "/sitemap.xml" "/llms.txt"; do
  code=$(curl -s -o /dev/null -w "%{http_code}" "https://bellecrepes.ca${path}" || true)
  echo "  bellecrepes.ca${path} -> ${code}"
done

echo "==> 4/4 Post-deploy TODOs (from CANON.md §12)"
cat <<'EOF'
  [ ] Verify postal code + phone; add geo coords to schema, then redeploy
  [ ] Patch og:url/sitemap if domain differs from bellecrepes.ca
  [ ] G1 franchisor consent BEFORE public marketing push
  [ ] Google Rich Results Test on the live URL
EOF
