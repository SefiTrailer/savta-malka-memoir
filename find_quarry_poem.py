with open(r'c:\Users\Sefi\projects\סבתא מלכה\ראיון_ארוך_רציף.md', 'r', encoding='utf-8') as f:
    content = f.read()

import re
# Find occurrences of 'מחצבה'
matches = [m.start() for m in re.finditer('מחצבה', content)]
print(f"Found {len(matches)} occurrences of 'מחצבה'")
for i, m in enumerate(matches):
    start = max(0, m - 300)
    end = min(len(content), m + 500)
    print(f"--- Occurrence {i+1} ---")
    print(content[start:end])
    print("="*40)
