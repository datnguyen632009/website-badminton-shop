from PIL import Image

# Check if there is text or what is visible in check_live_products_area.png
im = Image.open("scratch/check_live_products_area.png")
print("Size of live products area:", im.size)
# Save a compressed version or check
im.resize((im.size[0]//2, im.size[1]//2)).save("scratch/preview_products_area.png")
print("Saved preview_products_area.png")
