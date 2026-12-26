#!/bin/bash
# usage: gen.sh CODE ASPECT "characters" "scene"
CODE=$1; AR=$2; CHAR=$3; SCENE=$4
ROOT=/home/user/ppt-master
PROMPT="Use the attached reference sheet ONLY as the visual reference for the mascot characters. Create a brand-new single illustration (do not copy the sheet layout, do not show mascots that are not mentioned).
Characters: ${CHAR}. Keep each character exactly as in the reference: same species, fur colors, proportions, face, clothing and accessories. Do not add ears, tails, limbs or accessories. Not humans. No human beings anywhere in the picture.
Scene: ${SCENE}
Style: soft pastel watercolor with light pencil texture, thin hand-drawn outlines, gentle shadows, natural color transitions, big expressive eyes and light blush, friendly mood, drawn by the same artist as the reference sheet.
Palette: pastel, muted and calm, dominated by warm beige, sand, cream, soft honey-gold and light caramel; avoid bright, dark or saturated colors. The background is light and soft and fades into an off-white watercolor wash at the edges. No frame, no border.
Absolutely no text, letters, numbers, logos or writing anywhere in the image."
GEMINI_API_KEY=dummy-key-proxy-injects python3 $ROOT/skills/ppt-master/scripts/image_gen.py "$PROMPT" \
  --backend gemini --reference-image $ROOT/projects/korean_mascots/mascots_reference.png \
  --aspect_ratio "$AR" -o $ROOT/projects/pyeonida_lesson/images -f "$CODE"
