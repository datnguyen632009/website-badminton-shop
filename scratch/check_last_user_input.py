import json

with open(r"C:\Users\Admin\.gemini\antigravity\brain\7ccd529e-aca0-4ec3-9b5f-d68a10eb5dd4\.system_generated\logs\transcript.jsonl", "r", encoding="utf-8") as f:
    lines = f.readlines()

for line in reversed(lines):
    data = json.loads(line)
    if data.get("source") == "USER_EXPLICIT" or data.get("type") == "USER_INPUT":
        print(f"Index: {data.get('step_index')}")
        print(f"Content: {data.get('content')}")
        print(f"Media: {data.get('media')}")
        break
