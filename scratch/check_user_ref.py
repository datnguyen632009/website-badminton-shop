from PIL import Image

p = r"C:\Users\Admin\.gemini\antigravity\brain\7ccd529e-aca0-4ec3-9b5f-d68a10eb5dd4\.user_uploaded\media_1794814401007_e147a3d0.png"
im = Image.open(p)
print(f"User reference image size: {im.size}")
w, h = im.size
print(f"W/H ratio: {w/h:.2f}, H/W ratio: {h/w:.2f}")
