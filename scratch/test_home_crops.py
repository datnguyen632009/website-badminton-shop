from PIL import Image

p = 'docs/Báo Cáo/figures/badmintonshop.vn_home.png'
im = Image.open(p)
w, h = im.size

# Crop 1: Hero banner only (y=0..950)
c1 = im.crop((0, 0, w, 950))
c1_1920 = c1.resize((1920, 960), Image.Resampling.LANCZOS)
c1_1920.save('scratch/home_hero_only_1920x960.png')

# Crop 2: Hero + Brand Filter pills + AI Test trigger (y=0..1300)
c2 = im.crop((0, 0, w, 1300))
c2_1920 = c2.resize((1920, 960), Image.Resampling.LANCZOS)
c2_1920.save('scratch/home_hero_filters_1920x960.png')

# Crop 3: Side-by-side composite:
# Left half: Top Header + Hero Banner + Brands
# Right half: Trending Products with real racket cards & prices
# Both side by side in one 1920x960 canvas!
hero_part = im.crop((0, 0, w, 1100))
prod_part = im.crop((0, 1150, w, 2250))

comp = Image.new('RGB', (1920, 960), (255, 255, 255))
left = hero_part.resize((960, 960), Image.Resampling.LANCZOS)
right = prod_part.resize((960, 960), Image.Resampling.LANCZOS)
comp.paste(left, (0, 0))
comp.paste(right, (960, 0))
comp.save('scratch/home_composite_1920x960.png')

print("All 3 candidates generated in scratch/")
