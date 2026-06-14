import os

for root, dirs, files in os.walk('.'):
    # Skip .venv and __pycache__
    if '.venv' in root or '__pycache__' in root or 'pdf_images' in root:
        continue
    for f in files:
        path = os.path.join(root, f)
        print(f"File: {path}, Size: {os.path.getsize(path)} bytes")
