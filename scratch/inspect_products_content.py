from PIL import Image

im = Image.open("docs/Báo Cáo/figures/hinh_31_ui_home.png")
# Let's crop y=3000 to 6000 and check standard deviation of pixels (if white/blank, std is near 0)
crop = im.crop((100, 3000, 2600, 6000))
# Let's save a thumbnail
crop.thumbnail((800, 1000))
crop.save("scratch/home_3000_6000_thumb.png")
print("Saved scratch/home_3000_6000_thumb.png")
