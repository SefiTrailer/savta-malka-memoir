import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, Inches
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re
import os

def get_poem_name(first_line):
    first_line_clean = first_line.strip('*').strip()
    # Mapping first line snippets to the actual titles
    mapping = {
        'הֶרֶף עַיִן מָחַק': 'הֶרֶף עַיִן מָחַק',
        'הַגִּיר הִשְׁמִיעַ': 'הַגִּיר הִשְׁמִיעַ',
        'זֶרַע הַפֻּרְעָנוּת': 'זֶרַע הַפֻּרְעָנוּת',
        'בַּמִּצְרַיִם': 'בַּמִּצְרַיִם',
        'שָׁם בַּמַּחְצֵבָה': 'שָׁם בַּמַּחְצֵבָה',
        'אִי שֶׁקֶט נֶאֱרַג': 'אִי שֶׁקֶט נֶאֱרַג',
        'שֶׁלֶג לָבָן': 'שֶׁלֶג לָבָן מְכַסֶּה סְלָעִים שׁוּחֹרִים',
        'הַלַּיְלָה': 'הַלַּיְלָה - צְלָלִים מְבִיטִים',
        'בַּתְּקוּפָה הָאֲפֵלָה': 'בַּתְּקוּפָה הָאֲפֵלָה',
        'בְּשֵׁנִית נוֹלַדְתִּי': 'בְּשֵׁנִית נוֹלַדְתִּי',
        'אָז': 'אָז',
        'מִלְמוּל חֲרִישִׁי': 'מִלְמוּל חֲרִישִׁי',
        'הָעֲרָפֶל': 'הָעֲרָפֶל - טַבַּעַת חֶנֶק',
        'דִּלּוּגֵי זְמַן': 'דִּלּוּגֵי זְמַן',
        'אִמִּי': 'אִמִּי',
        'כְּרָכִים עָבֵי כֶּרֶס': 'כְּרָכִים עָבֵי כֶּרֶס'
    }
    for key, val in mapping.items():
        if key in first_line_clean:
            return val
    return first_line_clean

def create_word_doc(md_path, docx_path):
    doc = docx.Document()
    
    # Set page margins to standard book format (1 inch top/bottom, 2 inches left/right)
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(2)
        section.right_margin = Inches(2)
    
    # Configure Normal style font globally to 14 pt (improved readability layout)
    style = doc.styles['Normal']
    font = style.font
    font.name = 'FrankRuehl'
    font.size = Pt(14)
    
    def set_rtl_and_justified(p):
        pPr = p._element.get_or_add_pPr()
        bidi = OxmlElement('w:bidi')
        bidi.set(qn('w:val'), '1')
        pPr.append(bidi)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def set_rtl_and_centered(p):
        pPr = p._element.get_or_add_pPr()
        bidi = OxmlElement('w:bidi')
        bidi.set(qn('w:val'), '1')
        pPr.append(bidi)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    lines = content.split('\n')
    
    # Pre-parse lines to detect types and allow contextual transitions
    parsed_lines = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        is_header1 = stripped.startswith('# ')
        is_header2 = stripped.startswith('## ')
        is_hr = (stripped == '---')
        # A poem line starts and ends with double asterisks and has only one bold segment
        is_poem = stripped.startswith('**') and stripped.endswith('**') and stripped.count('**') == 2
        
        parsed_lines.append({
            'text': stripped,
            'is_header1': is_header1,
            'is_header2': is_header2,
            'is_hr': is_hr,
            'is_poem': is_poem
        })
        
    # Write paragraphs to document
    idx = 0
    while idx < len(parsed_lines):
        pl = parsed_lines[idx]
        
        if pl['is_hr']:
            doc.add_page_break()
            idx += 1
            continue
            
        if pl['is_header1']:
            # RTL and right aligned, bold, size 14
            p = doc.add_paragraph()
            pPr = p._element.get_or_add_pPr()
            bidi = OxmlElement('w:bidi')
            bidi.set(qn('w:val'), '1')
            pPr.append(bidi)
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            
            p.paragraph_format.space_before = Pt(24)
            p.paragraph_format.space_after = Pt(18)
            p.paragraph_format.line_spacing = 2.0
            
            text = pl['text'].lstrip('#').strip()
            run = p.add_run(text)
            run.font.name = 'FrankRuehl'
            run.font._element.rPr.rFonts.set(qn('w:cs'), 'FrankRuehl')
            run.font.size = Pt(14)  # Standardized to 14 pt
            run.bold = True
            run.font.rtl = True
            idx += 1
            continue
            
        if pl['is_header2']:
            # RTL and right aligned, bold, size 14
            p = doc.add_paragraph()
            pPr = p._element.get_or_add_pPr()
            bidi = OxmlElement('w:bidi')
            bidi.set(qn('w:val'), '1')
            pPr.append(bidi)
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            
            p.paragraph_format.space_before = Pt(18)
            p.paragraph_format.space_after = Pt(12)
            p.paragraph_format.line_spacing = 2.0
            
            text = pl['text'].lstrip('#').strip()
            run = p.add_run(text)
            run.font.name = 'FrankRuehl'
            run.font._element.rPr.rFonts.set(qn('w:cs'), 'FrankRuehl')
            run.font.size = Pt(14)  # Standardized to 14 pt
            run.bold = True
            run.font.rtl = True
            idx += 1
            continue
            
        if pl['is_poem']:
            # Gather all consecutive poem lines
            poem_lines = []
            while idx < len(parsed_lines) and parsed_lines[idx]['is_poem']:
                poem_lines.append(parsed_lines[idx]['text'])
                idx += 1
                
            # Add page break before the poem to ensure it starts on its own page
            doc.add_page_break()
            
            # Poem Title (Right aligned, bold, size 14)
            p_title = doc.add_paragraph()
            pPr = p_title._element.get_or_add_pPr()
            bidi = OxmlElement('w:bidi')
            bidi.set(qn('w:val'), '1')
            pPr.append(bidi)
            p_title.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            
            p_title.paragraph_format.space_before = Pt(18)
            p_title.paragraph_format.space_after = Pt(18)
            p_title.paragraph_format.line_spacing = 2.0
            
            first_line = poem_lines[0]
            poem_name = get_poem_name(first_line)
            run_title = p_title.add_run("שם השיר: " + poem_name)
            run_title.font.name = 'FrankRuehl'
            run_title.font._element.rPr.rFonts.set(qn('w:cs'), 'FrankRuehl')
            run_title.font.size = Pt(14)
            run_title.bold = True
            run_title.font.rtl = True
            
            # Poem Lines (Centered, bold, size 14)
            for poem_line in poem_lines:
                p_line = doc.add_paragraph()
                set_rtl_and_centered(p_line)
                p_line.paragraph_format.space_before = Pt(2)
                p_line.paragraph_format.space_after = Pt(2)
                p_line.paragraph_format.line_spacing = 2.0
                
                text = poem_line.strip('*')
                run_line = p_line.add_run(text)
                run_line.font.name = 'FrankRuehl'
                run_line.font._element.rPr.rFonts.set(qn('w:cs'), 'FrankRuehl')
                run_line.font.size = Pt(14)
                run_line.bold = True
                run_line.font.rtl = True
                
            # Add page break after the poem to isolate it on its own page
            doc.add_page_break()
            continue
            
        # Normal prose paragraph
        p = doc.add_paragraph()
        set_rtl_and_justified(p)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.line_spacing = 2.0
        
        # Parse inline markdown bold text (if any)
        parts = pl['text'].split('**')
        for i, part in enumerate(parts):
            if not part:
                continue
            run = p.add_run(part)
            run.font.name = 'FrankRuehl'
            run.font._element.rPr.rFonts.set(qn('w:cs'), 'FrankRuehl')
            run.font.size = Pt(14)
            run.font.rtl = True
            if i % 2 == 1:
                run.bold = True
                
        idx += 1

    doc.save(docx_path)
    print(f"Created {docx_path} successfully with updated alignment and pagination.")

if __name__ == '__main__':
    md_file = 'ספר_סבתא_מלכה.md'
    docx_file = 'ספר_סבתא_מלכה.docx'
    create_word_doc(md_file, docx_file)
