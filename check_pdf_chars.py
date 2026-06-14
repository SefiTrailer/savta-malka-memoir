import pypdf

reader = pypdf.PdfReader('שירים להרצאה מלכה רנדל.pdf')
page = reader.pages[2] # Page 3 (0-indexed 2)
print("Raw Text extracted from Page 3:")
text = page.extract_text()
print(repr(text))
print("Number of characters:", len(text))
print("Unique characters:", set(text))
