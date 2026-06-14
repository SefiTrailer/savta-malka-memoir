import json

log_path = r'C:\Users\Sefi\.gemini\antigravity-ide\brain\ab575efb-df5b-4e26-918b-7b793bdf2c12\.system_generated\logs\transcript.jsonl'

with open(log_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines in transcript.jsonl: {len(lines)}")
print("First 5 lines:")
for idx, line in enumerate(lines[:5]):
    try:
        step = json.loads(line)
        print(f"Line {idx+1}: Step index: {step.get('step_index')}, Type: {step.get('type')}, Source: {step.get('source')}")
        content = step.get('content', '')
        print(f"  Content snippet: {content[:150]}")
    except Exception as e:
        print(f"Line {idx+1} failed to parse: {e}")
