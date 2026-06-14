import json

log_path = r'C:\Users\Sefi\.gemini\antigravity-ide\brain\ab575efb-df5b-4e26-918b-7b793bdf2c12\.system_generated\logs\transcript.jsonl'

print("Searching transcript.jsonl...")
with open(log_path, 'r', encoding='utf-8') as f:
    for line_idx, line in enumerate(f):
        try:
            step = json.loads(line)
            content = step.get('content', '')
            # If it's a USER_INPUT and has length > 100 or contains keywords
            if step.get('type') == 'USER_INPUT':
                if len(content) > 100 or 'שיר' in content or 'שירים' in content or 'מחצבה' in content:
                    print(f"Step {step.get('step_index')} (Length: {len(content)}):")
                    # print first 100 chars
                    print(content[:300].replace('\n', ' '))
                    print("-" * 40)
        except Exception as e:
            pass
