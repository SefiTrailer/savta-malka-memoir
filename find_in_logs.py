import os
import json

app_data_dir = r'C:\Users\Sefi\.gemini\antigravity-ide\brain\ab575efb-df5b-4e26-918b-7b793bdf2c12'
keyword = 'שם במחצבה'
keyword2 = 'במחצבה'

found = []

for root, dirs, files in os.walk(app_data_dir):
    for f in files:
        if f.endswith('.jsonl') or f.endswith('.json') or f.endswith('.txt') or f.endswith('.md'):
            path = os.path.join(root, f)
            try:
                with open(path, 'r', encoding='utf-8', errors='ignore') as file_obj:
                    content = file_obj.read()
                if keyword in content or 'שם במחצבה' in content:
                    found.append((path, "Contains 'שם במחצבה'"))
                elif keyword2 in content and 'פלאשוב' in content:
                    found.append((path, "Contains 'במחצבה' and 'פלאשוב'"))
            except Exception:
                pass

print(f"Log search completed. Found {len(found)} files:")
for path, reason in found[:15]:
    print(f"File: {path} ({reason})")
