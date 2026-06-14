import pypdf
import os

reader = pypdf.PdfReader('שירים להרצאה מלכה רנדל.pdf')
print(f"Total pages: {len(reader.pages)}")

# Create a folder for images
os.makedirs('pdf_images', exist_ok=True)

for page_idx, page in enumerate(reader.pages):
    print(f"Checking page {page_idx + 1}...")
    # Get image resources from the page
    if '/Resources' in page and '/XObject' in page['/Resources']:
        xObject = page['/Resources']['/XObject'].get_object()
        img_idx = 1
        for obj in xObject:
            if xObject[obj]['/Subtype'] == '/Image':
                size = (xObject[obj]['/Width'], xObject[obj]['/Height'])
                data = xObject[obj].get_data()
                if '/Filter' in xObject[obj]:
                    ext = ''
                    if xObject[obj]['/Filter'] == '/DCTDecode':
                        ext = '.jpg'
                    elif xObject[obj]['/Filter'] == '/FlateDecode':
                        ext = '.png'
                    elif '/JPXDecode' in xObject[obj]['/Filter']:
                        ext = '.jp2'
                    else:
                        ext = '.png'
                else:
                    ext = '.png'
                
                img_name = f"pdf_images/page_{page_idx + 1}_img_{img_idx}{ext}"
                with open(img_name, "wb") as img_file:
                    img_file.write(data)
                print(f"  Saved image: {img_name} ({size[0]}x{size[1]})")
                img_idx += 1
    else:
        print(f"  No resources on page {page_idx + 1}")

print("Image extraction finished.")
