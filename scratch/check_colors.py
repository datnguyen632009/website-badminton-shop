from PIL import Image

im = Image.open("scratch/home_3000_6000_thumb.png")
colors = im.getcolors(maxcolors=100000)
print("Unique colors in products region:", len(colors) if colors else ">100000")
# Print most common colors
colors.sort(reverse=True, key=lambda x: x[0])
for count, col in colors[:5]:
    print(f"  Count {count:6d}: {col}")
