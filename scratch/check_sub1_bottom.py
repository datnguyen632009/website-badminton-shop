from PIL import Image

im1 = Image.open("scratch/_sub1_hinh_31_ui_home.png")
w, h = im1.size
print("Sub1 size:", w, h)
# Crop the bottom 2000 pixels of Sub1
im1.crop((0, max(0, h - 2000), w, h)).save("scratch/sub1_bottom.png")
print("Saved sub1_bottom.png")
