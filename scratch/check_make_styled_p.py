with open(r"docs/Báo Cáo/update_java1_full_sync.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if "def make_styled_p" in line:
        for j in range(i, i+25):
            print(f"L{j+1}: {lines[j].rstrip()}")
        break
