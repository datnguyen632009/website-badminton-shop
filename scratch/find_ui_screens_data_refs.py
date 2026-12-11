with open(r"docs/Báo Cáo/update_java1_full_sync.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if "UI_SCREENS_DATA" in line:
        print(f"L{i+1}: {line.strip()}")
