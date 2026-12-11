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

print(f"Original size: {w}x{h}")
# Cut out the empty space from y=3590 to y=6300
top_part = im.crop((0, 0, w, 3590))
footer_part = im.crop((0, 6300, w, h))

new_h = top_part.size[1] + footer_part.size[1]
stitched = Image.new("RGB", (w, new_h), (255, 255, 255))
stitched.paste(top_part, (0, 0))
stitched.paste(footer_part, (0, top_part.size[1]))

stitched.save(img_path, format="PNG")
stitched.save(os.path.join(UI_DIR, "hinh_37_ui_products.png"), format="PNG")
print(f"SUCCESS: Cut 2710px blank space! New size: {stitched.size} (aspect ratio {stitched.size[1]/stitched.size[0]:.2f})")
