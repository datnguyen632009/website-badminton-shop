import os
from PIL import Image

folder = "ui_design_screenshots"
print(f"--- Files in {folder} ---")
for f in sorted(os.listdir(folder)):
    p = os.path.join(folder, f)
    if os.path.isfile(p):
        im = Image.open(p)
        print(f"{f:<35} size={im.size} (W/H={im.size[0]/im.size[1]:.2f}, H/W={im.size[1]/im.size[0]:.2f})")
