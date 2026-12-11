import re

with open('docs/LAB4/generate_lab4.py', 'r', encoding='utf-8') as f:
    text = f.read()

matches = re.findall(r'wireframe_\d+_[a-z0-9_]+\.png', text)
print(f"Total wireframe references: {len(matches)}")
print("Unique wireframes referenced:")
for m in sorted(set(matches)):
    print(f"  {m}")
