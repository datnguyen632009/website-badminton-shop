from PIL import Image

im = Image.open("docs/Báo Cáo/figures/hinh_31_ui_home.png")
w, h = im.size
print("Home image size:", w, h)

# Let's crop from y=1200 to y=4500 where products usually sit
crop = im.crop((0, 1500, w, 5500))
crop.save("scratch/home_y1500_5500.png")
print("Saved home crop 1500..5500, size:", crop.size)
