import json

log_path = r'C:\Users\Sefi\.gemini\antigravity-ide\brain\ab575efb-df5b-4e26-918b-7b793bdf2c12\.system_generated\logs\transcript.jsonl'

with open('user_inputs.txt', 'w', encoding='utf-8') as out:
    with open(log_path, 'r', encoding='utf-8') as f:
        for idx, line in enumerate(f):
            try:
                step = json.loads(line)
                if step.get('type') == 'USER_INPUT':
                    out.write(f"=== Step {step.get('step_index')} (Date: {step.get('created_at')}) ===\n")
                    out.write(step.get('content', ''))
                    out.write("\n\n" + "="*50 + "\n\n")
            except Exception as e:
                pass

print("User inputs extracted to user_inputs.txt")
