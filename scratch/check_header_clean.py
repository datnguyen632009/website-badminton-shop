from PIL import Image

im = Image.open("scratch/test_live_edge_home.png")
# Crop from y=0 to y=600
header = im.crop((0, 0, im.size[0], 450))
header.save("scratch/test_live_header_450.png")
print("Saved header with size:", header.size)
