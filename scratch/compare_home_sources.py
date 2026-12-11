from PIL import Image

f1 = r"docs/Báo Cáo/figures/badmintonshop.vn_home.png"
f2 = r"ui_design_screenshots/hinh_31_ui_home.png"

im1 = Image.open(f1)
im2 = Image.open(f2)

print(f"badmintonshop.vn_home.png: size={im1.size}")
print(f"ui_design_screenshots/hinh_31_ui_home.png: size={im2.size}")

# Check top of both
crop1 = im1.crop((0, 0, im1.size[0], 400))
crop2 = im2.crop((0, 0, im2.size[0], 400))
print("Both loaded successfully.")
