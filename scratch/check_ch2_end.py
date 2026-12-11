with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(885, min(len(lines), 925)):
    print(f"{i}: {lines[i]}", end="")
