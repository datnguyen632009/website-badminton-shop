from PIL import Image
import os

for i in range(5):
    p = f"scratch/slice_home_{i}.png"
    if os.path.exists(p):
        im = Image.open(p)
        print(f"Slice {i}: size={im.size}")
