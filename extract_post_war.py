with open(r'c:\Users\Sefi\projects\סבתא מלכה\ראיון_ארוך_רציף.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Extract from line 1800 to 2537 (end)
post_war_lines = lines[1800:]

with open(r'c:\Users\Sefi\projects\סבתא מלכה\post_war_transcript.txt', 'w', encoding='utf-8') as f:
    f.writelines(post_war_lines)

print("Extracted post-war lines.")
