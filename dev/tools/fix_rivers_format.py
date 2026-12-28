#!/usr/bin/env python3
"""Convert a rivers.png that an image editor saved as RGB/RGBA back to the 8-bit indexed format the game needs
(palette = the vanilla palette, indices 0..15, 254 sea, 255 land).
  python dev/tools/fix_rivers_format.py IN.png OUT.png"""
import sys, json
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
src, dst = sys.argv[1], sys.argv[2]
pal = json.load(open('dev/data/vanilla_rivers_palette.json'))
im = Image.open(src)
if im.mode == 'P':
    print('already indexed'); a = None
else:
    rgba = np.array(im.convert('RGBA'))
    print('alpha values:', np.unique(rgba[..., 3])[:5].tolist())
    packed = (rgba[..., 0].astype(np.uint32) << 16) | (rgba[..., 1].astype(np.uint32) << 8) | rgba[..., 2]
    del rgba
    counts = np.bincount(packed.ravel(), minlength=1 << 24)
    present = np.nonzero(counts)[0]
    pal_rgb = np.array([pal[i * 3:i * 3 + 3] for i in range(256)])
    first = {}
    for i in range(256):
        first.setdefault(tuple(pal_rgb[i]), i)
    keys = np.array(list(first)); vals = np.array(list(first.values()))
    lut = np.zeros(1 << 24, np.uint8)
    unknown = 0
    for k in present:
        rgb = ((k >> 16) & 255, (k >> 8) & 255, k & 255)
        if rgb in first: lut[k] = first[rgb]
        else:
            d = ((keys - np.array(rgb)) ** 2).sum(axis=1); j = int(np.argmin(d)); lut[k] = vals[j]; unknown += int(counts[k])
            print('colour', rgb, 'not in palette ->', int(vals[j]), 'pixels', int(counts[k]))
    out = lut[packed]
    print('pixels with a colour outside the palette:', unknown)
    u, c = np.unique(out, return_counts=True); print('indices:', dict(zip(u.tolist(), c.tolist())))
    o = Image.fromarray(out, 'P'); o.putpalette(pal); o.save(dst); print('saved', dst)
