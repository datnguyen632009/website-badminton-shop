# -*- coding: utf-8 -*-
from PIL import Image
import os

img_path = r"docs\Báo Cáo\figures\hinh_37_ui_products.png"
im = Image.open(img_path)
w, h = im.size

# Sample every 100 px from 4000 to h
for y in range(4000, h, 150):
    p = im.getpixel((w // 2, y))[:3]
    print(f"y={y:5d}: RGB={p}")
