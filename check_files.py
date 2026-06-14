import os

files = os.listdir('.')
for f in files:
    if 'שיר' in f or 'poem' in f:
        print(f"File: {f}, Size: {os.path.getsize(f)} bytes")
        if os.path.isfile(f) and f.endswith('.txt'):
            with open(f, 'r', encoding='utf-8', errors='ignore') as file_content:
                print(f"Content snippet: {file_content.read()[:200]}")
