import os
from PIL import Image

folder = r"C:\Users\Admin\.gemini\antigravity\brain\7ccd529e-aca0-4ec3-9b5f-d68a10eb5dd4\.user_uploaded"
files = [
    "media_1794746087212_b6ef1e83.jpg",
    "media_1794746184785_8cc54161.jpg",
    "media_1794746335681_1b5e1f3d.png",
    "media_1794746646316_ee8bcc78.jpg",
    "media_1794746655893_3c710162.jpg",
    "media_1794801198393_af2b7229.jpg"
]

for f in files:
    p = os.path.join(folder, f)
    if os.path.exists(p):
        img = Image.open(p)
        print(f"{f}: size={img.size}")
