from PIL import Image
im = Image.open("rivers.png")
print(im.mode, im.size)
print(im.getpalette()[:60])
import collections
print(sorted(collections.Counter(im.getdata()).items()))