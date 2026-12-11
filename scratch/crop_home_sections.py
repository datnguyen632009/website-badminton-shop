from PIL import Image

# Check where the "SẢN PHẨM NỔI BẬT" header is located in hinh_31_ui_home.png
# Let's inspect the image vertically
im = Image.open("docs/Báo Cáo/figures/hinh_31_ui_home.png")
w, h = im.size

# We can find sections by cropping small preview slices
# y = 0..2500 (Header, Banner, Stats)
im.crop((0, 0, w, 2500)).save("scratch/home_partA_header.png")
# y = 2500..5500 (AI banner, Filter, Featured products)
im.crop((0, 2500, w, 5500)).save("scratch/home_partB_products.png")
# y = 5500..9000 (New products, promotions)
im.crop((0, 5500, w, 9000)).save("scratch/home_partC_new.png")
# y = 9000..14226 (Footer, info)
im.crop((0, 9000, w, h)).save("scratch/home_partD_footer.png")

print("Saved parts A, B, C, D.")
