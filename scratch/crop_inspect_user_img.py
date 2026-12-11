import os
from PIL import Image

p = r"C:\Users\Admin\.gemini\antigravity\brain\7ccd529e-aca0-4ec3-9b5f-d68a10eb5dd4\.user_uploaded\media_1794668761376_5b830161.png"
im = Image.open(p)
print("Image size:", im.size)
# Save a thumbnail or copy to scratch
im.save("scratch/sample_5b830161.png")
