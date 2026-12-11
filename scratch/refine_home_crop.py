from PIL import Image

img = Image.open(r"docs/Báo Cáo/figures/badmintonshop.vn_home.png")
w, h = img.size
print(f"Original size: {w}x{h}")

# In badmintonshop.vn_home.png:
# Let's inspect where sections are:
# 0 to 850: Header + Hero Banner with badminton player + AI Copilot button
# 850 to 1400: Brands / Flash sale / AI Matchmaker banner / 4 Products
# Let's check:
crop_hero = img.crop((0, 0, w, 820))
crop_hero.resize((1920, 960), Image.Resampling.LANCZOS).save(r"docs/Báo Cáo/figures/hinh_31_ui_home.png")
print("Saved 1920x960 hero banner to docs/Báo Cáo/figures/hinh_31_ui_home.png")
