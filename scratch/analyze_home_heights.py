# -*- coding: utf-8 -*-
from PIL import Image
import os

im = Image.open(r"docs\Báo Cáo\figures\hinh_31_ui_home.png")
w, h = im.size
print(f"hinh_31_ui_home.png size: {w}x{h}")

# Let's save slices every 2000 px to see what is on each slice:
for y in range(0, h, 2000):
    y_end = min(y + 2000, h)
    crop = im.crop((0, y, w, y_end))
    crop_path = os.path.join(r"scratch", f"_home_slice_{y}_{y_end}.png")
    # Resize small so it's lightweight
    crop.resize((w // 4, (y_end - y) // 4)).save(crop_path)
    print(f"Slice {y} to {y_end} saved to {crop_path}")
