with open(r"docs/Báo Cáo/update_java1_full_sync.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if "def add_image" in line or "hinh_31" in line or "width_in" in line or "UI_SCREENS" in line:
        print(f"L{i+1}: {line.strip()}")
