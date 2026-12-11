import json
import os

target_dir = r"D:\website badminton\AISOF309\LAB3"
os.makedirs(target_dir, exist_ok=True)

# Also rename AISOF309/lab3 if it exists and is different
lower_lab3 = r"D:\website badminton\AISOF309\lab3"
# On Windows, LAB3 and lab3 point to the same directory

files_to_restore = {}

with open(r'C:\Users\Admin\.gemini\antigravity\brain\e76bc547-992f-4f2d-89e3-9e35c3f3e56f\.system_generated\logs\transcript_full.jsonl', 'r', encoding='utf-8', errors='ignore') as f:
    for line in f:
        if 'write_file' in line:
            try:
                d = json.loads(line)
                tc = d.get('tool_calls', [])
                for call in tc:
                    if call.get('name') == 'write_file':
                        args = call.get('args', {})
                        p = args.get('Path', '')
                        if 'AISOF309' in p and 'LAB3' in p.upper():
                            files_to_restore[p] = args.get('Content', '')
            except Exception:
                pass

print("Restoring", len(files_to_restore), "files...")
for path, content in files_to_restore.items():
    # normalize path
    norm_path = os.path.normpath(path)
    os.makedirs(os.path.dirname(norm_path), exist_ok=True)
    with open(norm_path, 'w', encoding='utf-8') as out:
        out.write(content)
    print(f"Restored: {norm_path} ({len(content)} chars)")
