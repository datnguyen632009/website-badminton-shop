import os
from PIL import Image

folder = "ui_design_screenshots"
for i in range(31, 47):
    fn = f"hinh_{i}_"
    match = [f for f in os.listdir(folder) if f.startswith(fn)]
    if match:
        p = os.path.join(folder, match[0])
        im = Image.open(p)
        print(f"Hình {i}: {match[0]:<35} size={im.size}")
    else:
        print(f"Hình {i}: NOT FOUND in {folder}")
