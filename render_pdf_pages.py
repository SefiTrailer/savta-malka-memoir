import fitz
import os

pdf_path = 'שירים להרצאה מלכה רנדל.pdf'
output_dir = 'pdf_images'
os.makedirs(output_dir, exist_ok=True)

print(f"Opening PDF: {pdf_path}...")
doc = fitz.open(pdf_path)
print(f"Total pages: {len(doc)}")

for idx, page in enumerate(doc):
    pix = page.get_pixmap(dpi=150) # Use 150 DPI for good readability
    out_path = os.path.join(output_dir, f"page_{idx + 1}_rendered.jpg")
    pix.save(out_path)
    print(f"Rendered page {idx + 1} to {out_path}")

print("Rendering completed successfully.")
