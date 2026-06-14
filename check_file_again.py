import os

path = r'c:\Users\Sefi\projects\סבתא מלכה\שירים טקסט מקור.txt'
print(f"File size: {os.path.getsize(path)} bytes")
with open(path, 'r', encoding='utf-8') as f:
    lines = f.readlines()
print(f"Total lines: {len(lines)}")
print("First 15 lines:")
for l in lines[:15]:
    print(l.strip())
