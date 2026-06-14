import pypdf

reader = pypdf.PdfReader('שירים להרצאה מלכה רנדל.pdf')
print(f"Total pages: {len(reader.pages)}")

with open('pdf_text_stats.txt', 'w', encoding='utf-8') as f:
    for idx, page in enumerate(reader.pages):
        text = page.extract_text()
        char_count = len(text) if text else 0
        f.write(f"Page {idx + 1}: {char_count} chars\n")
        if char_count > 50:
            f.write(f"Snippet: {repr(text[:150])}\n")
        f.write("-" * 20 + "\n")

print("Done writing stats to pdf_text_stats.txt")
