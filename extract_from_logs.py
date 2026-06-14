import json

log_path = r'C:\Users\Sefi\.gemini\antigravity-ide\brain\ab575efb-df5b-4e26-918b-7b793bdf2c12\.system_generated\logs\transcript.jsonl'

matches = []

with open(log_path, 'r', encoding='utf-8') as f:
    for line_idx, line in enumerate(f):
        try:
            step = json.loads(line)
            content = step.get('content', '')
            if 'שם במחצבה' in content or 'מחצבה' in content:
                matches.append((line_idx + 1, step.get('type'), content))
        except Exception as e:
            pass

with open('logs_extracted.txt', 'w', encoding='utf-8') as out:
    out.write(f"Found {len(matches)} matches in logs\n\n")
    for line_num, step_type, content in matches:
        out.write(f"=== Log Line {line_num} (Type: {step_type}) ===\n")
        out.write(content)
        out.write("\n\n" + "="*50 + "\n\n")

print("Done extracting from logs.")
