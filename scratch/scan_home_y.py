from PIL import Image

im = Image.open("docs/Báo Cáo/figures/hinh_31_ui_home.png")
w, h = im.size
print("Width:", w, "Height:", h)

# In hinh_31_ui_home.png, let's sample colors every 500 pixels down the center
for y in range(0, h, 1000):
    p = im.getpixel((w // 2, y))
    print(f"y={y:5d}: RGB={p}")
