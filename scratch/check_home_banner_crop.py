from PIL import Image

p = r"docs/Báo Cáo/figures/badmintonshop.vn_home.png"
img = Image.open(p)
print(f"badmintonshop.vn_home.png: size = {img.size}")

# Let's crop y=0 to y=850 (or whatever covers navbar + banner)
# In 1594 width:
# Let's see what is at different y levels:
# y=0..100: top nav
# y=100..200: header
# y=200..260: orange nav
# y=260..850: banner area
crop_banner = img.crop((0, 0, 1594, 820))
print(f"Crop 0..820 ratio: {1594/820:.2f}:1")
crop_banner.resize((1920, 960), Image.Resampling.LANCZOS).save(r"scratch/test_home_banner.png")
print("Saved scratch/test_home_banner.png")
