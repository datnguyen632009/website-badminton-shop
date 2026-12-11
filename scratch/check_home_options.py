from PIL import Image

p1 = "docs/Báo Cáo/figures/badmintonshop.vn_home.png"
p2 = "ui_design_screenshots/hinh_31_ui_home.png"

im1 = Image.open(p1)
im2 = Image.open(p2)

print(f"badmintonshop.vn_home.png: {im1.size}")
print(f"ui_design_screenshots/hinh_31_ui_home.png: {im2.size}")
