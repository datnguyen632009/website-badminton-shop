# -*- coding: utf-8 -*-
from PIL import Image

im = Image.open(r"docs\Báo Cáo\figures\hinh_45_ui_admin_orders.png")
print("Size of hinh 45:", im.size)
# Let's save smaller thumbnails of sections so we can understand what is on hinh 45
w, h = im.size
im.crop((0, 0, w, 600)).save(r"scratch/_th45_top.png")
im.crop((0, 600, w, 1400)).save(r"scratch/_th45_mid.png")
im.crop((0, 1400, w, h)).save(r"scratch/_th45_bot.png")
print("Saved 3 slices of hinh 45")
