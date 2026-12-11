from PIL import Image

# Check if product images are loaded in test_live_edge_home.png
im = Image.open("scratch/test_live_edge_home.png")
print("Size:", im.size)
# The user's photo shows "SẢN PHẨM NỔI BẬT"
# Let's crop vertical slices around y=2000 to y=5000 and save them to scratch
w, h = im.size
crop1 = im.crop((0, int(h * 0.25), w, int(h * 0.45)))
crop1.save("scratch/check_live_products_area.png")
print("Saved check_live_products_area.png")
