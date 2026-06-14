import fitz

pdf_path = 'שירים להרצאה מלכה רנדל.pdf'
print(f"Opening {pdf_path}...")
doc = fitz.open(pdf_path)

for idx, page in enumerate(doc):
    text = page.get_text()
    print(f"=== Page {idx + 1} ===")
    print(text.strip())
    print("-" * 40)
