from PIL import Image
import numpy as np

im = Image.open("scratch/home_partB_products.png")
arr = np.array(im)
print("Part B shape:", arr.shape)
# Check if it has non-white content
print("Min pixel:", arr.min(), "Max pixel:", arr.max(), "Mean:", arr.mean())
