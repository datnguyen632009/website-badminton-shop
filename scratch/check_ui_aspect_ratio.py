import os
from PIL import Image

for i in range(31, 47):
    path = f"docs/Báo Cáo/figures/hinh_{i:02d}_ui_*.png"
    # find match
    import glob
    matches = glob.glob(f"docs/Báo Cáo/figures/hinh_{i:02d}_ui_*.png")
    if matches:
        f = matches[0]
        with Image.open(f) as im:
            w, h = im.size
            ratio = h / w
            print(f"{os.path.basename(f)}: {w}x{h} (h/w={ratio:.2f})")
