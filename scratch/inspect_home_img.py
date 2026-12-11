# -*- coding: utf-8 -*-
from PIL import Image

im = Image.open(r"docs\Báo Cáo\figures\hinh_31_ui_home.png")
w, h = im.size
print(f"hinh_31_ui_home.png size: {w}x{h}")

# Check crops
# 1. Top fold: y=0 to y=2500
# 2. Products fold: y=2500 to y=6000
# Let's save small sample crops to scratch
im.crop((0, 0, w, min(2500, h))).save(r"scratch\_sample_home_top.png")
im.crop((0, 2500, w, min(5500, h))).save(r"scratch\_sample_home_products.png")
print("Saved sample crops to scratch!")
