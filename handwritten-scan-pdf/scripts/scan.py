"""Make a PDF look scanned: greyscale, paper tone and grain, uneven light, binding shadow,
soft ink, small random skew/offset per page, JPEG pages at ~150 dpi.
Usage: python3 scan.py in.pdf out.pdf [--seed N] [--strength 1.0]
"""
import argparse, glob, os, random, subprocess, tempfile
import cv2, numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--seed", type=int, default=7)
ap.add_argument("--strength", type=float, default=1.0, help="0.5 = cleaner scan, 1.5 = rougher")
a = ap.parse_args()
rng = np.random.default_rng(a.seed); random.seed(a.seed); k = a.strength

tmp = tempfile.mkdtemp()
subprocess.run(["pdftoppm", "-r", "200", "-gray", "-png", a.src, f"{tmp}/p"], check=True)
files = sorted(glob.glob(f"{tmp}/p-*.png"))
first = cv2.imread(files[0], cv2.IMREAD_GRAYSCALE)
h, w = first.shape

# paper layer is the same size for every page: build the lighting once (small, then upscale)
sy, sx = np.mgrid[0:h // 8, 0:w // 8].astype(np.float32)
light = 238 + 8 * np.sin(sx / (w / 8) * np.pi) * np.sin(sy / (h / 8) * np.pi) - 6 * (sx / (w / 8))
edge = np.clip(1 - sx / (w / 8 * 0.035), 0, 1) ** 2
light = light - 35 * k * edge
light = cv2.resize(np.clip(light, 0, 255).astype(np.uint8), (w, h), interpolation=cv2.INTER_LINEAR)
ink_lut = np.array([255 - (255 - v) * (1 - 0.12 * k) for v in range(256)], np.uint8)

jpgs = []
for i, f in enumerate(files):
    im = cv2.imread(f, cv2.IMREAD_GRAYSCALE)
    if im.shape != (h, w):
        im = cv2.resize(im, (w, h))
    im = cv2.GaussianBlur(im, (0, 0), 0.6)
    im = cv2.LUT(im, ink_lut)                       # lighter, softer ink
    grain = rng.normal(0, 4.5 * k, (h // 2, w // 2)).astype(np.float32)
    grain = cv2.resize(grain, (w, h)).astype(np.int16)
    paper = np.clip(light.astype(np.int16) + grain, 0, 255).astype(np.uint8)
    im = cv2.min(im, paper)
    ang = random.uniform(-0.9, 0.9) * k
    M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, 1.0)
    M[:, 2] += (random.randint(-12, 12) * k, random.randint(-10, 10) * k)
    im = cv2.warpAffine(im, M, (w, h), flags=cv2.INTER_CUBIC, borderValue=232)
    im = cv2.convertScaleAbs(im, alpha=1.08, beta=-10)   # a touch more contrast
    im = cv2.resize(im, (int(w * 0.75), int(h * 0.75)), interpolation=cv2.INTER_AREA)  # ~150 dpi
    out = f"{tmp}/s-{i:03d}.jpg"
    cv2.imwrite(out, im, [cv2.IMWRITE_JPEG_QUALITY, 62])
    jpgs.append(out)

pages = [Image.open(j) for j in jpgs]
pages[0].save(a.out, save_all=True, append_images=pages[1:], resolution=150)
print(f"{len(pages)} pages -> {a.out} ({os.path.getsize(a.out)//1024} KB)")
