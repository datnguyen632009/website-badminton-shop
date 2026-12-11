import os
from PIL import Image

f1 = r"docs/Báo Cáo/figures/badmintonshop.vn_home.png"
f2 = r"docs/Báo Cáo/figures/hinh_31_ui_home.png"

for p in [f1, f2]:
    if os.path.exists(p):
        img = Image.open(p)
        print(f"{p}: size={img.size}, mode={img.mode}")
    else:
        print(f"{p}: NOT FOUND")
