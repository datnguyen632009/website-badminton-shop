import json

with open(r'C:\Users\Admin\.gemini\antigravity\brain\e76bc547-992f-4f2d-89e3-9e35c3f3e56f\.system_generated\logs\transcript.jsonl', 'r', encoding='utf-8', errors='ignore') as f:
    for line in f:
        for s in [3774, 3775, 3776, 3778, 3780, 3782]:
            pattern = f'"step_index":{s},'
            if pattern in line:
                d = json.loads(line)
                print(f"STEP: {s} | {d.get('source')}")
                if 'tool_calls' in d:
                    for tc in d['tool_calls']:
                        print("  TOOL:", tc.get('name'))
                        print("  ARGS:", str(tc.get('args'))[:200])
                if 'user_message' in d:
                    print("  USER:", str(d.get('user_message'))[:200])
                if 'model_response' in d:
                    print("  RESP:", str(d.get('model_response'))[:200])
