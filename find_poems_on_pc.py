import os

search_paths = [
    r'c:\Users\Sefi\Downloads',
    r'c:\Users\Sefi\Documents',
    r'c:\Users\Sefi\Desktop',
    r'c:\Users\Sefi\projects'
]

found = []

for base_path in search_paths:
    if not os.path.exists(base_path):
        continue
    print(f"Searching in {base_path}...")
    for root, dirs, files in os.walk(base_path):
        # Skip virtual envs and system dirs
        if any(p in root.lower() for p in ['.venv', '__pycache__', 'node_modules', '.git', 'appdata']):
            continue
        for f in files:
            lower_f = f.lower()
            if 'שיר' in lower_f or 'poem' in lower_f or 'מלכה' in lower_f:
                path = os.path.join(root, f)
                found.append((path, "Filename matches"))
            elif f.endswith(('.txt', '.md', '.docx')):
                path = os.path.join(root, f)
                try:
                    # check content
                    if f.endswith('.docx'):
                        import docx
                        doc = docx.Document(path)
                        text = "\n".join([p.text for p in doc.paragraphs])
                    else:
                        with open(path, 'r', encoding='utf-8', errors='ignore') as file_obj:
                            text = file_obj.read()
                    
                    if 'מחצבה' in text or 'שירים' in text or 'מלכה רנדל' in text:
                        found.append((path, "Content matches"))
                except Exception as e:
                    pass

print(f"\nDone. Found {len(found)} files:")
for path, reason in found:
    print(f"- {path} ({reason})")
