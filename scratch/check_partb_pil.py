from PIL import Image

im = Image.open("scratch/home_partB_products.png")
print("Size:", im.size)
# Check colors of corners and center
print("Pixel (100, 100):", im.getpixel((100, 100)))
print("Pixel (1000, 1000):", im.getpixel((1000, 1000)))
print("Pixel (1366, 1500):", im.getpixel((1366, 1500)))
