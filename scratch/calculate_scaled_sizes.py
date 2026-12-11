import os
from PIL import Image

folder = "ui_design_screenshots"
for f in sorted(os.listdir(folder)):
    if f.endswith(".png"):
        p = os.path.join(folder, f)
        im = Image.open(p)
        w, h = im.size
        # Scaled to width 1920:
        scaled_h = int(round(1920 * h / w))
        # Scaled in Word at 6.10 inches width:
        word_h_in = 6.10 * h / w
        print(f"{f:<32}: orig=({w}x{h}) -> 1920x{scaled_h:<5} | Word size = 6.10 x {word_h_in:.2f} inches")
