import os

figures_dir = 'docs/Báo Cáo/figures'
if os.path.exists(figures_dir):
    files = sorted(os.listdir(figures_dir))
    print(f"Total figures: {len(files)}")
    for f in files:
        if 'ui_' in f or 'hinh_' in f:
            print("  ", f)
else:
    print("figures_dir does not exist")
