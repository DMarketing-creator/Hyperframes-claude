#!/bin/bash
# builds + renders the six designed (motion-graphic) videos sequentially
cd "$(dirname "$0")/.."
for s in smile-ai-recruiter mps-solutions mclink-ph-brand mclink-ph-followme mclink-asia-rental mclink-asia-solutions; do
  echo "[$(date +%T)] build+render $s"; python3 promo-tools/build.py promo-tools/specs/$s-motion.json --render --reuse || echo "[$(date +%T)] FAILED $s"
done
echo "[$(date +%T)] ALL DONE"
