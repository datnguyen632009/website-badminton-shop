# -*- coding: utf-8 -*-
from PIL import Image
import os

REPO_ROOT = os.path.abspath(r"d:\website badminton")
FIG_DIR = os.path.join(REPO_ROOT, "docs", "Báo Cáo", "figures")
UI_DIR = os.path.join(REPO_ROOT, "ui_design_screenshots")

img_path = os.path.join(FIG_DIR, "hinh_37_ui_products.png")
im = Image.open(img_path)
im.load()
w, h = im.size
print(f"hinh_37_ui_products.png original size: {w}x{h}")

# Sample pixels along a vertical column (e.g. x = w // 2)
# The footer is dark: R, G, B < 60
# The blank space is white: R, G, B > 240
footer_start = None
for y in range(h - 1, int(h * 0.3), -2):
    r, g, b = im.getpixel((w // 2, y))[:3]
    if r < 60 and g < 60 and b < 60:
        footer_start = y
    else:
        if footer_start is not None and footer_start > y:
            break

print(f"Footer starts around y={footer_start}")

# Now scan upwards from footer_start to find the pagination buttons
content_end = footer_start
if footer_start:
    for y in range(footer_start - 10, int(h * 0.3), -2):
        # Sample 10 points across the row
        is_row_white = True
        for x_sample in range(int(w * 0.1), int(w * 0.9), int(w * 0.05)):
            r, g, b = im.getpixel((x_sample, y))[:3]
            if r < 235 or g < 235 or b < 235:
                is_row_white = False
                break
        if not is_row_white:
            content_end = y + 50 # 50px buffer below pagination
            break

print(f"Content ends around y={content_end}")
gap = footer_start - content_end
print(f"White gap: {gap} px")

if gap > 200:
    top_part = im.crop((0, 0, w, content_end))
    footer_part = im.crop((0, footer_start, w, h))
    
    new_h = top_part.size[1] + footer_part.size[1]
    new_im = Image.new("RGB", (w, new_h), (255, 255, 255))
    new_im.paste(top_part, (0, 0))
    new_im.paste(footer_part, (0, top_part.size[1]))
    
    new_im.save(img_path, format="PNG")
    new_im.save(os.path.join(UI_DIR, "hinh_37_ui_products.png"), format="PNG")
    print(f"SUCCESS: Cut {gap}px white space! New size: {new_im.size} (aspect ratio {new_im.size[1]/new_im.size[0]:.2f})")
else:
    print("Gap too small or not found.")
