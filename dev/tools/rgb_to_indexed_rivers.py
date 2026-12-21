#!/usr/bin/env python3
"""Exact colour -> index conversion for a hand-corrected rivers.png (no topology changes).
usage: rgb_to_indexed_rivers.py in.png out.png"""
import sys
import numpy as np
from PIL import Image
a = np.array(Image.open(sys.argv[1]).convert("RGB"))
M = {(0,255,0):0,(255,0,0):1,(255,252,0):2,(23,200,246):4,(22,20,106):5,(22,155,245):8,(52,184,216):11,(29,168,201):15,(255,0,128):254,(255,255,255):255}
out = np.full(a.shape[:2], 255, np.uint8); seen = np.zeros(a.shape[:2], bool)
for c, i in M.items():
    m = (a == c).all(2); out[m] = i; seen |= m
if not seen.all(): sys.exit(f"{int((~seen).sum())} pixels with unknown colours, e.g. {tuple(a[~seen][0])}")
img = Image.fromarray(out, "P"); pal = [0]*768
for c, i in M.items(): pal[3*i:3*i+3] = c
img.putpalette(pal); img.save(sys.argv[2]); print("ok", img.size, dict(zip(*[x.tolist() for x in np.unique(out, return_counts=True)])))
