from PIL import Image

im = Image.open(r"docs/Báo Cáo/figures/badmintonshop.vn_home.png")
print("badmintonshop.vn_home.png:", im.size)
# Check bottom 500 px
w, h = im.size
crop_bottom = im.crop((0, h - 600, w, h))
crop_bottom.save(r"scratch/check_home_footer.png")
print("Saved scratch/check_home_footer.png")
