import re

with open('d:/website badminton/docs/LAB2/render_sample_style_erd.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines[885:945], 886):
    if 'route_fk(' in l:
        print(f'{i}: {l.strip()}')
