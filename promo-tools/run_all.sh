#!/bin/bash
# builds + renders all six promo videos sequentially (use --reuse to keep existing voice-over wavs)
cd "$(dirname "$0")/.."
EXTRA="$1"
for s in mclink-ph-brand mclink-ph-followme mps-solutions smile-ai-recruiter mclink-asia-rental mclink-asia-solutions; do
  echo "[$(date +%T)] build+render $s"; python3 promo-tools/build.py promo-tools/specs/$s.json --render $EXTRA || echo "[$(date +%T)] FAILED $s"
done
echo "[$(date +%T)] ALL DONE"
