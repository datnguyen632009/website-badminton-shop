import os
import glob
from PIL import Image

files = glob.glob(r"C:\Users\Admin\.gemini\antigravity\brain\7ccd529e-aca0-4ec3-9b5f-d68a10eb5dd4\.user_uploaded\*.*")
for f in files:
    if any(k in f for k in ["1e2b7cc9", "04b7e45f", "5b830161"]):
        im = Image.open(f)
        print("Found:", os.path.basename(f), "size:", im.size)
