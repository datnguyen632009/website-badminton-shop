import os
from PIL import Image

out_dir = "docs/Báo Cáo/figures"
for i in range(31, 47):
    # check matching files
    import glob
    matches = glob.glob(f"{out_dir}/hinh_{i:02d}_ui_*.png")
    for f in matches:
        with Image.open(f) as im:
            sz = os.path.getsize(f) / 1024
            print(f"{os.path.basename(f)}: {im.size[0]}x{im.size[1]} ({sz:.1f} KB)")
