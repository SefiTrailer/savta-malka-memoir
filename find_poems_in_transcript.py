with open(r'c:\Users\Sefi\projects\סבתא מלכה\ראיון_ארוך_רציף.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Split by speakers
import re
pattern = r'(?=\*\*(?:מראיינת|סבתא מלכה):\*\*)'
turns = re.split(pattern, content)

matches = []
for idx, turn in enumerate(turns):
    if 'שיר' in turn or 'שיר' in turn:
        matches.append((idx, turn.strip()))

with open(r'c:\Users\Sefi\projects\סבתא מלכה\transcript_poems_search.txt', 'w', encoding='utf-8') as f:
    for idx, turn in matches:
        f.write(f"--- Turn {idx} ---\n{turn}\n\n")

print(f"Found {len(matches)} turns mentioning 'שיר'.")
