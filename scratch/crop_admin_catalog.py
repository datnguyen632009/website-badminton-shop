# -*- coding: utf-8 -*-
from PIL import Image
import os

FIG_DIR = r"docs\Báo Cáo\figures"
UI_DIR = r"ui_design_screenshots"

im_path = os.path.join(FIG_DIR, "hinh_44_ui_admin_catalog.png")
im = Image.open(im_path)
w, h = im.size
print(f"hinh_44_ui_admin_catalog.png original size: {w}x{h}")

# Crop to first 4200 px so it's a clean readable page
if h > 5000:
    crop_im = im.crop((0, 0, w, 4200))
    crop_im.save(im_path, format="PNG")
    crop_im.save(os.path.join(UI_DIR, "hinh_44_ui_admin_catalog.png"), format="PNG")
    print(f"Cropped hinh_44 to {crop_im.size} (aspect ratio {crop_im.size[1]/crop_im.size[0]:.2f})")
