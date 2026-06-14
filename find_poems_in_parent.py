import os
import re

search_dir = r'c:\Users\Sefi\projects'
keyword = 'מחצבה'
keyword_eng = 'machzava'

found_files = []

for root, dirs, files in os.walk(search_dir):
    if '.venv' in root or '__pycache__' in root or '.git' in root:
        continue
    for f in files:
        if f.endswith('.txt') or f.endswith('.md') or f.endswith('.docx') or f.endswith('.py'):
            path = os.path.join(root, f)
            try:
                # Check file name first
                if 'שיר' in f or 'poem' in f:
                    found_files.append((path, "Name contains keyword"))
                    continue
                
                # Check contents
                if f.endswith('.docx'):
                    import docx
                    doc = docx.Document(path)
                    text = "".join([p.text for p in doc.paragraphs])
                else:
                    with open(path, 'r', encoding='utf-8', errors='ignore') as file_obj:
                        text = file_obj.read()
                
                if keyword in text:
                    found_files.append((path, "Contains 'מחצבה'"))
            except Exception as e:
                pass

print(f"Search completed. Found {len(found_files)} potential files:")
for path, reason in found_files:
    print(f"File: {path} ({reason})")
