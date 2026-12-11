import os
from PIL import Image

f = "docs/Báo Cáo/figures/hinh_31_ui_home.png"
if os.path.exists(f):
    im = Image.open(f)
    print("hinh_31_ui_home.png size:", im.size)
    # Check middle section where products should be
    w, h = im.size
    # Crop around y = 2000 to 5000
    crop1 = im.crop((0, int(h * 0.2), w, int(h * 0.4)))
    crop1.save("scratch/crop_home_products_1.png")
    crop2 = im.crop((0, int(h * 0.4), w, int(h * 0.6)))
    crop2.save("scratch/crop_home_products_2.png")
    print("Saved home crop samples.")
