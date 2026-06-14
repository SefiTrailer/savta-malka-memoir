import json
import re

log_path = r'C:\Users\Sefi\.gemini\antigravity-ide\brain\ab575efb-df5b-4e26-918b-7b793bdf2c12\.system_generated\logs\transcript.jsonl'

matches = []

with open(log_path, 'r', encoding='utf-8') as f:
    for line_idx, line in enumerate(f):
        try:
            step = json.loads(line)
            # Check for view_file tool call on the poems file
            tool_calls = step.get('tool_calls', [])
            is_poems_view = False
            for tc in tool_calls:
                if tc.get('name') == 'view_file' or 'view_file' in str(tc):
                    args = tc.get('args', {})
                    if 'שירים' in str(args) or 'טקסט' in str(args):
                        is_poems_view = True
                        break
            
            # Also check content if it's a tool output
            content = step.get('content', '')
            if is_poems_view or (step.get('type') == 'VIEW_FILE' and ('שירים' in content or 'טקסט' in content)):
                matches.append((line_idx + 1, step.get('step_index'), step.get('type'), content))
        except Exception as e:
            pass

with open('poems_view_extracted.txt', 'w', encoding='utf-8') as out:
    out.write(f"Found {len(matches)} matches\n\n")
    for line_num, step_idx, step_type, content in matches:
        out.write(f"=== Log Line {line_num} (Step: {step_idx}, Type: {step_type}) ===\n")
        out.write(content)
        out.write("\n\n" + "="*50 + "\n\n")

print(f"Extracted {len(matches)} matches to poems_view_extracted.txt.")
