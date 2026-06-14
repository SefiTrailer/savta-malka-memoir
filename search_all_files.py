import os
import re
import docx

def search_text_file(path, kw):
    if not os.path.exists(path):
        return []
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()
    matches = []
    for idx, line in enumerate(lines):
        if kw in line:
            matches.append((idx + 1, line.strip()))
    return matches

def search_docx_file(path, kw):
    if not os.path.exists(path):
        return []
    doc = docx.Document(path)
    matches = []
    for idx, p in enumerate(doc.paragraphs):
        if kw in p.text:
            matches.append((idx + 1, p.text.strip()))
    return matches

keywords = ['שם במחצבה', 'במחצבה', 'מחצבה', 'פלאשוב', 'פלשוב']
files = [f for f in os.listdir('.') if os.path.isfile(f)]

with open('search_all_results.txt', 'w', encoding='utf-8') as out:
    for kw in keywords:
        out.write(f"=== Keyword: {kw} ===\n")
        for f in files:
            if f.endswith('.txt') or f.endswith('.md'):
                res = search_text_file(f, kw)
                if res:
                    out.write(f"  File {f}: Found {len(res)} matches\n")
                    for line_num, text in res[:5]:
                        out.write(f"    Line {line_num}: {text}\n")
            elif f.endswith('.docx'):
                res = search_docx_file(f, kw)
                if res:
                    out.write(f"  File {f}: Found {len(res)} matches\n")
                    for p_num, text in res[:5]:
                        out.write(f"    Paragraph {p_num}: {text}\n")
        out.write("\n")

print("Done searching all files.")
