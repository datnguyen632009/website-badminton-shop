with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("Line 420-435:")
for i in range(420, 435):
    print(f"{i}: {lines[i]}", end="")

print("\nLine 475-485:")
for i in range(475, 485):
    print(f"{i}: {lines[i]}", end="")
