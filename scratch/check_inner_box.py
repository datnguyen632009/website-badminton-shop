from PIL import Image

im = Image.open(r"C:\Users\Admin\.gemini\antigravity\brain\7ccd529e-aca0-4ec3-9b5f-d68a10eb5dd4\.user_uploaded\media_1794814401007_e147a3d0.png")
w, h = im.size

# Let's inspect rows/columns to find the inner image border
# Inner image has gray header at around y=85, width ~ 560 px
print("Total size:", w, h)
