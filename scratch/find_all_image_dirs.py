import os

print("--- Searching for image directories ---")
for root, dirs, files in os.walk("."):
    pngs = [f for f in files if f.endswith(('.png', '.jpg'))]
    if len(pngs) > 3:
        print(f"{root}: {len(pngs)} images")
