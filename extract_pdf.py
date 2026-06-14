import pypdf

reader = pypdf.PdfReader('שירים להרצאה מלכה רנדל.pdf')
print(f"Total pages: {len(reader.pages)}")

with open('שירים טקסט מקור.txt', 'w', encoding='utf-8') as f:
    for page_idx, page in enumerate(reader.pages):
        text = page.extract_text()
        f.write(f"--- Page {page_idx + 1} ---\n")
        f.write(text)
        f.write("\n\n")

print("Finished extracting text from PDF.")
