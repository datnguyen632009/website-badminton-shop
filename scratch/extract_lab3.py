import json
import os

files_found = {}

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
                            files_found[p] = args.get('Content', '')
            except Exception as e:
                pass

print(f"Total files found in transcript: {len(files_found)}")
for p in files_found:
    print("Found:", p, "len:", len(files_found[p]))
