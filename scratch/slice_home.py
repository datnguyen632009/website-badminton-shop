import os
from PIL import Image

im = Image.open("docs/Báo Cáo/figures/hinh_31_ui_home.png")
w, h = im.size
# Slice it into 6 segments of height 2000 to see what each section shows
for i in range(min(6, h // 2000 + 1)):
    y1 = i * 2000
    y2 = min(h, (i + 1) * 2000)
    crop = im.crop((0, y1, w, y2))
    crop.save(f"scratch/slice_home_{i}.png")
    print(f"Slice {i}: y={y1}..{y2}, size={crop.size}")
