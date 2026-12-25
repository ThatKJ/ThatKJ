#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="/Users/kirtan/gsoc/_artifacts/ThatKJ-profile"
SRC_JSON="/Users/kirtan/quant/public_wq_stats.json"
DST_JSON="$REPO_DIR/data/wq-stats.json"

python3 /Users/kirtan/quant/update_alpha_ledger.py

python3 - <<'PY'
import json
from pathlib import Path

allowed = {"active_alphas", "by_region", "completed_simulations", "source", "updated_at"}
src = Path("/Users/kirtan/quant/public_wq_stats.json")
data = json.loads(src.read_text(encoding="utf-8"))
assert set(data.keys()) <= allowed, f"Unexpected keys: {sorted(set(data.keys()) - allowed)}"
assert isinstance(data["active_alphas"], int)
assert isinstance(data["completed_simulations"], int)
assert isinstance(data["by_region"], dict)
dst = Path("/Users/kirtan/gsoc/_artifacts/ThatKJ-profile/data/wq-stats.json")
dst.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
PY

cd "$REPO_DIR"
git pull --rebase --autostash origin main
python3 scripts/update_profile.py || true

if git diff --quiet; then
  echo "No WQ stats changes to push."
  exit 0
fi

git config user.name "Kirtan"
git config user.email "kirtan12007@gmail.com"
git add data/wq-stats.json README.md assets/hero-dark-v2.svg assets/hero-light-v2.svg
git commit -m "Sync weekly WorldQuant aggregate stats"
git push origin main
