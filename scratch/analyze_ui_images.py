# -*- coding: utf-8 -*-
import os
from PIL import Image

FIG_DIR = os.path.abspath(r"docs\Báo Cáo\figures")
UI_DIR = os.path.abspath(r"ui_design_screenshots")

print("--- FIGURES DIR ---")
for f in sorted(os.listdir(FIG_DIR)):
    if f.startswith("hinh_3") or f.startswith("hinh_4"):
        fp = os.path.join(FIG_DIR, f)
        try:
            im = Image.open(fp)
            print(f"{f:35s}: size={im.size}, mode={im.mode}")
        except Exception as e:
            print(f"{f:35s}: error {e}")

print("\n--- UI DESIGN SCREENSHOTS DIR ---")
if os.path.exists(UI_DIR):
    for f in sorted(os.listdir(UI_DIR)):
        fp = os.path.join(UI_DIR, f)
        try:
            im = Image.open(fp)
            print(f"{f:35s}: size={im.size}")
        except Exception as e:
            print(f"{f:35s}: error {e}")
