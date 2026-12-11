import os
from PIL import Image

dirs_to_check = [
    "ui_design_screenshots",
    "docs/Báo Cáo/figures",
    "scratch/widescreen_preview",
    "scratch"
]

for d in dirs_to_check:
    if os.path.exists(d):
        print(f"\n--- Directory: {d} ---")
        for f in os.listdir(d):
            if f.endswith((".png", ".jpg")):
                p = os.path.join(d, f)
                try:
                    im = Image.open(p)
                    print(f"  {f:<40} size={im.size}")
                except Exception as e:
                    pass
