#!/usr/bin/env bash
# Install fonts, KaTeX and Python deps into an assets folder (default ./hw-assets).
set -e
DIR="${1:-hw-assets}"
mkdir -p "$DIR" && cd "$DIR"
[ -f package.json ] || npm init -y >/dev/null
npm i --silent @fontsource/kalam @fontsource/gloria-hallelujah katex >/dev/null
pip install -q --break-system-packages pymupdf opencv-python-headless playwright pillow 2>/dev/null || true
python3 -c "import pymupdf, cv2, playwright" && echo "assets ready in $(pwd)"
