# -*- coding: utf-8 -*-
from PIL import Image

img_path = r"docs\Báo Cáo\figures\hinh_37_ui_products.png"
im = Image.open(img_path)
w, h = im.size

# Check where content ends before the big white band
# Let's check from y=3000 to y=4500
last_content_y = 3000
for y in range(3000, 4500, 10):
    # Check if this row has non-background pixels
    # Background is (248, 250, 252)
    has_content = False
    for x in range(int(w * 0.2), int(w * 0.8), 20):
        r, g, b = im.getpixel((x, y))[:3]
        if abs(r - 248) > 10 or abs(g - 250) > 10 or abs(b - 252) > 10:
            has_content = True
            break
    if has_content:
        last_content_y = y

print(f"Last content before blank gap is at y={last_content_y}")
