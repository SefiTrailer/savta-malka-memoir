from PIL import Image
import os

pdf_images_dir = r'c:\Users\Sefi\projects\סבתא מלכה\pdf_images'

png_files = ['page_3_img_2.png', 'page_8_img_2.png']

for f in png_files:
    src = os.path.join(pdf_images_dir, f)
    dst = os.path.join(pdf_images_dir, f.replace('.png', '_converted.jpg'))
    if os.path.exists(src):
        try:
            print(f"Converting {src} to {dst}...")
            img = Image.open(src)
            # Convert to RGB if necessary
            if img.mode != 'RGB':
                img = img.convert('RGB')
            img.save(dst, 'JPEG')
            print("Successfully converted.")
        except Exception as e:
            print(f"Error converting {src}: {e}")
    else:
        print(f"File not found: {src}")
