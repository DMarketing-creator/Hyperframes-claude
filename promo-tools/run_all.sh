#!/bin/bash
# builds + renders all six promo videos sequentially
cd "$(dirname "$0")/.."
render() { ( cd "$1" && npx hyperframes render --fps 30 --quality high --output "renders/$2.mp4" && ffmpeg -v error -y -i "renders/$2.mp4" -vf scale=720:-2 -c:v libx264 -crf 24 -c:a aac -b:a 128k "renders/$2_share.mp4" ) ; }
echo "[$(date +%T)] render 1"; render mclink-ph-brand-9x16 McLink_PH_Brand_9x16_66s
for s in mclink-ph-followme mps-solutions smile-ai-recruiter mclink-asia-rental mclink-asia-solutions; do
  echo "[$(date +%T)] build+render $s"; python3 promo-tools/build.py promo-tools/specs/$s.json --render
done
echo "[$(date +%T)] ALL DONE"
