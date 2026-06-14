import re

def search_context(input_path, keyword, num_lines=15):
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    clean_content = content.replace('\u202b', '').replace('\u202c', '').replace('\u200f', '').replace('\u200e', '')
    turns = clean_content.split('\n')
    
    results = []
    for idx, turn in enumerate(turns):
        if keyword in turn:
            start = max(0, idx - 2)
            end = min(len(turns), idx + 8)
            results.append((idx, "\n".join(turns[start:end])))
    return results

input_file = r'c:\Users\Sefi\projects\סבתא מלכה\ראיון_ארוך_רציף.md'

keywords = ['דינמיט', 'חצוצרה', 'שחייה', 'קונסטנצה', 'שמונה', 'ביצי', 'כלורופורם', 'אל על', 'רונית', 'שרלה']

with open(r'c:\Users\Sefi\projects\סבתא מלכה\detailed_anecdotes.txt', 'w', encoding='utf-8') as f:
    for kw in keywords:
        f.write(f"=== Keyword: {kw} ===\n")
        res = search_context(input_file, kw)
        for idx, text in res[:5]:
            f.write(f"--- Line {idx} ---\n{text}\n\n")
        f.write("\n")

print("Done extracting specific anecdotes.")
