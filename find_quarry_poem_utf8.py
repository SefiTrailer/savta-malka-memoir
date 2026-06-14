with open(r'c:\Users\Sefi\projects\סבתא מלכה\ראיון_ארוך_רציף.md', 'r', encoding='utf-8') as f:
    content = f.read()

import re
matches = [m.start() for m in re.finditer('מחצבה', content)]

with open(r'c:\Users\Sefi\projects\סבתא מלכה\quarry_search_utf8.txt', 'w', encoding='utf-8') as f:
    f.write(f"Found {len(matches)} occurrences of 'מחצבה'\n\n")
    for i, m in enumerate(matches):
        start = max(0, m - 500)
        end = min(len(content), m + 800)
        f.write(f"--- Occurrence {i+1} ---\n")
        f.write(content[start:end])
        f.write("\n\n" + "="*40 + "\n\n")

print("Done searching.")
