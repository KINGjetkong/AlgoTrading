#!/usr/bin/env bash
# Re-score every repo in repos.csv through Capability Atlas.
# Requires: git clone https://github.com/TreyEvreux/capability-atlas && python -m venv .venv
#           && .venv/bin/pip install -e .   (see that repo's README)
set -euo pipefail
cd "$(dirname "$0")/../.."          # capability-atlas repo root
mkdir -p research/entropy-money-atlas/atlas_raw
tail -n +2 research/entropy-money-atlas/repos.csv | cut -d, -f2 |
while read -r url; do
  slug=$(echo "$url" | sed 's#https://github.com/##; s#/#__#g')
  .venv/bin/atlas adapter github "$url" --project-ref entropy-money-atlas --save \
    > "research/entropy-money-atlas/atlas_raw/${slug}.json"
  echo "scored $url"
done
