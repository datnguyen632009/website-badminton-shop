from PIL import Image

p1 = "scratch/_sub1_hinh_31_ui_home.png"
p2 = "scratch/_sub2_hinh_31_ui_home.png"

im1 = Image.open(p1)
im2 = Image.open(p2)
print("Part 1 size:", im1.size)
print("Part 2 size:", im2.size)
