#!/bin/bash
# usage: gen.sh CODE ASPECT "character description" "scene"
CODE=$1; AR=$2; CHAR=$3; SCENE=$4
ROOT=/home/user/ppt-master
PROMPT="Use the attached reference sheet ONLY as the visual reference for the mascot character. Create a brand-new single illustration (do not copy the sheet layout, do not show other mascots).
Character: ${CHAR}. Keep the character exactly as in the reference: same species, fur colors, proportions, face, clothing and accessories. Do not add ears, tails, limbs or accessories. Not a human.
Scene: ${SCENE}
Style: soft pastel watercolor with light pencil texture, thin hand-drawn outlines, gentle shadows, natural color transitions, big expressive eyes and light blush, friendly mood, drawn by the same artist as the reference sheet.
Palette: pastel, dominated by lavender, pink, peach and cream; avoid dark or saturated backgrounds. The background is light and soft and fades into an off-white watercolor wash at the edges. No frame, no border.
Absolutely no text, letters, numbers, logos or writing anywhere in the image."
GEMINI_API_KEY=dummy-key-proxy-injects python3 $ROOT/skills/ppt-master/scripts/image_gen.py "$PROMPT" \
  --backend gemini --reference-image $ROOT/projects/korean_mascots/mascots_reference.png \
  --aspect_ratio "$AR" -o $ROOT/projects/banmal_lesson/images -f "$CODE"
