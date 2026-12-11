from PIL import Image

im = Image.open("scratch/test_live_edge_home.png")
print("Size:", im.size)
# Check header
header = im.crop((0, 0, im.size[0], min(400, im.size[1])))
header.save("scratch/test_live_header.png")
# Check footer
footer = im.crop((0, max(0, im.size[1] - 500), im.size[0], im.size[1]))
footer.save("scratch/test_live_footer.png")
print("Saved header and footer samples.")
