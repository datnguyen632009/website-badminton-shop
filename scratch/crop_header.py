from PIL import Image
import os

p = "docs/Báo Cáo/figures/hinh_40_ui_stringing_warranty.png"
im = Image.open(p)
# Crop the top 400 pixels to see the header and orange bar
header_crop = im.crop((0, 0, im.size[0], min(500, im.size[1])))
header_crop.save("scratch/crop_hinh40_header.png")
print("Saved scratch/crop_hinh40_header.png with size", header_crop.size)
