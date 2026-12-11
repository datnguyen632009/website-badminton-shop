import json

with open(r'C:\Users\Admin\.gemini\antigravity\brain\e76bc547-992f-4f2d-89e3-9e35c3f3e56f\.system_generated\logs\transcript_full.jsonl', 'r', encoding='utf-8', errors='ignore') as f:
    for line in f:
        d = json.loads(line)
        if d.get('step_index') == 3774:
            print("Keys:", d.keys())
            print("Content:", str(d)[:500])
