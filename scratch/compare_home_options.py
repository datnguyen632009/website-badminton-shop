from PIL import Image

im1 = Image.open('scratch/home_hero_only_1920x960.png')
im2 = Image.open('scratch/home_hero_filters_1920x960.png')

print("im1 size:", im1.size)
print("im2 size:", im2.size)

# Let's inspect the sharpness and text readability by sampling a small region from both
# For example, the banner title "BỨT PHÁ MỌI GIỚI HẠN" or logo "SMASH BADMINTON STORE"
# In im1 (1920x960): logo is around x=100..400, y=80..180
crop_logo1 = im1.crop((100, 70, 500, 180))
crop_logo1.save('scratch/preview_logo1.png')

crop_logo2 = im2.crop((100, 50, 500, 140))
crop_logo2.save('scratch/preview_logo2.png')

print("Logo previews saved.")
