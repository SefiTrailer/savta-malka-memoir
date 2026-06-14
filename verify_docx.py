import docx
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document('ספר_סבתא_מלכה.docx')
print(f"Total paragraphs: {len(doc.paragraphs)}")

poem_title_count = 0
poem_line_count = 0
header_count = 0

for idx, p in enumerate(doc.paragraphs):
    pPr = p._element.pPr
    bidi_val = None
    if pPr is not None:
        bidi = pPr.find(qn('w:bidi'))
        if bidi is not None:
            bidi_val = bidi.get(qn('w:val'))
            
    align = p.alignment
    
    # Check if run sizes and bold are set correctly
    runs_info = []
    has_size_14 = False
    has_bold = False
    for r in p.runs:
        if r.font.size == docx.shared.Pt(14):
            has_size_14 = True
        if r.bold:
            has_bold = True
        runs_info.append(f"text='{r.text}', size={r.font.size.pt if r.font.size else None}, bold={r.bold}")
        
    text = p.text.strip()
    
    # Main title or Chapter headers (starts with # or or specific text)
    is_chapter_or_book_header = idx == 0 or text.startswith('פרק') or text.startswith('פתיחה') or text.startswith('סיפור חייה')
    
    if is_chapter_or_book_header and text:
        header_count += 1
        print(f"Header {header_count} (P {idx}): text='{text}', align={align}, size_14={has_size_14}, bold={has_bold}")
        if align != WD_ALIGN_PARAGRAPH.RIGHT:
            print("  WARNING: Header is NOT right-aligned!")
            
    elif text.startswith("שם השיר:"):
        poem_title_count += 1
        print(f"Poem Title {poem_title_count} (P {idx}): text='{text}', align={align}, size_14={has_size_14}, bold={has_bold}")
        if align != WD_ALIGN_PARAGRAPH.RIGHT:
            print("  WARNING: Poem Title is NOT right-aligned!")
            
    elif align == WD_ALIGN_PARAGRAPH.CENTER and has_size_14 and has_bold:
        poem_line_count += 1

print(f"\nSummary Check:")
print(f"Total right-aligned headers: {header_count}")
print(f"Total poem titles (right-aligned): {poem_title_count}")
print(f"Total poem lines (centered, 14pt, bold): {poem_line_count}")
