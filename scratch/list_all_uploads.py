import os
from PIL import Image

folder = r"C:\Users\Admin\.gemini\antigravity\brain\7ccd529e-aca0-4ec3-9b5f-d68a10eb5dd4\.user_uploaded"
for f in os.listdir(folder):
    if f.endswith((".jpg", ".png")):
        p = os.path.join(folder, f)
        img = Image.open(p)
        print(f"{f}: size={img.size}")
