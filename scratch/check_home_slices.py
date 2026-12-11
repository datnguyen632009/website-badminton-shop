from PIL import Image

im = Image.open("scratch/home_y1500_5500.png")
print("Crop loaded successfully, dimensions:", im.size)
# Slice into smaller pieces to inspect
im.crop((0, 0, im.size[0], 1000)).save("scratch/home_test_p1.png")
im.crop((0, 1000, im.size[0], 2000)).save("scratch/home_test_p2.png")
im.crop((0, 2000, im.size[0], 3000)).save("scratch/home_test_p3.png")
im.crop((0, 3000, im.size[0], 4000)).save("scratch/home_test_p4.png")
print("Slices saved.")
