import json

with open(r'C:\Users\Admin\.gemini\antigravity\brain\e76bc547-992f-4f2d-89e3-9e35c3f3e56f\.system_generated\logs\transcript.jsonl', 'r', encoding='utf-8', errors='ignore') as f:
    for line in f:
        d = json.loads(line)
        s = d.get('step_index')
        if s in [3790, 3791]:
            print(f"STEP {s}: {str(d)[:400]}")
