import re
import os
import sys
import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# Force UTF-8 stdout/stderr
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

def split_conversational_overlaps(text):
    # Normalize RTL marks
    text = text.replace('\u202b', '').replace('\u202c', '').replace('\u200f', '').replace('\u200e', '')
    
    # 1. Split on hyphens (Whisper speaker turn indicators)
    text = re.sub(r'\s+-\s*|^-', '\n', text)
    
    # 2. Split on end-of-sentence short responses
    text = re.sub(r'(?<=[.?!,])\s+(כן|לא|נכון|תודה|בטח|אוקיי)\.?$', r'\n\1', text)
    
    # 3. Split on start-of-sentence short responses
    text = re.sub(r'^(כן|לא|נכון|תודה|בטח|אוקיי)\b\s+', r'\1\n', text)
    
    # 4. Split on specific known overlap transitions in the transcript
    text = re.sub(r'\b(מזל טוב)\s+(תודה)\b', r'\1\n\2', text)
    text = re.sub(r'\b(תודה)\s+(ואני רוצה)\b', r'\1\n\2', text)
    text = re.sub(r'\b(לא)\s+(ההורים כן)\b', r'\1\n\2', text)
    text = re.sub(r'\b(אורתודוקסית)\s+(לא)\b', r'\1\n\2', text)
    
    parts = [p.strip() for p in text.split('\n') if p.strip()]
    
    subparts = []
    for part in parts:
        sentence_splits = re.split(r'(?<=[.?!])\s+', part)
        for s in sentence_splits:
            s = s.strip()
            if s:
                subparts.append(s)
    return subparts

def process_dialogue(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')
    timestamp_pattern = re.compile(r'\[\d{2}:\d{2}:\d{2}\.\d{3} --> \d{2}:\d{2}:\d{2}\.\d{3}\]')
    
    raw_segments = []
    for line in lines:
        if line.startswith('תמלול ראיון') or line.startswith('קובץ מקור') or line.startswith('מצב בדיקה') or line.startswith('---'):
            continue
        
        if timestamp_pattern.search(line):
            text = timestamp_pattern.sub('', line).strip()
        else:
            text = line.strip()
            
        if text:
            raw_segments.append(text)

    # Parse into turns
    turns = []
    for seg in raw_segments:
        turns.extend(split_conversational_overlaps(seg))
                
    # Define speaker words
    savta_words = {
        'אני', 'לי', 'שלי', 'אותי', 'אצלי', 'ממני', 'עצמי', 'איתי', 'עלי',
        'הלכתי', 'ראיתי', 'נולדתי', 'גדלתי', 'הייתי', 'ידעתי', 'הבנתי', 'חשבתי', 'אמרתי',
        'הלכנו', 'היינו', 'ראינו', 'גדלנו', 'שמחנו', 'עשינו', 'שיחקנו', 'נפטרנו',
        'אושוויץ', 'פלאשוב', 'ברגן', 'בלזן', 'מחנה', 'שוודיה', 'פלשתינה', 'בארץ', 'הונגריה',
        'שלנו', 'אצלנו', 'כולנו', 'שלהם'
    }
    
    interviewer_words = {
        'את', 'לך', 'שלך', 'אותך', 'אצלך', 'ממך', 'עליך', 'איתך',
        'כלומר', 'זאת אומרת', 'נכון?'
    }
    
    interviewer_verbs = {
        'היית', 'הייתם', 'הלכת', 'הלכתם', 'עשית', 'עשיתם', 'ראית', 'ראיתם', 'נולדת', 
        'אמרת', 'שאלת', 'הכרת', 'למדת', 'נסעת', 'קראת', 'זכרת', 'שמעת', 'אכלת', 
        'חזרת', 'עברת', 'הבנת', 'קיבלת', 'יצאת', 'גרת', 'דיברת', 'למדתן', 'הלכתן', 
        'הגעת', 'הגעתם', 'עשיתן', 'ראיתן', 'רציתם', 'שמעתם', 'חוגגת', 'למדת'
    }
    
    rhetorical_questions = [
        'איך להסביר לך את זה', 'איך להסביר לך', 'מה לעשות', 'איך קוראים לזה', 
        'מי יודע', 'לא יודעת', 'מקושה כולם ביחד', 'איך להסביר'
    ]

    classified = []
    current_speaker = "מראיינת"  # Interviewer starts
    
    for idx, t in enumerate(turns):
        words = re.findall(r'\b\w+\b', t)
        
        savta_score = 0
        int_score = 0
        
        # Bigram checks
        if 'אני חושבת' in t or 'אני זוכרת' in t or 'אני לא' in t or 'אני הרגשתי' in t or 'אני אהבתי' in t:
            savta_score += 2.5
            
        if 'את זוכרת' in t or 'את חושבת' in t or 'את אומרת' in t or 'את יודעת' in t or 'את הכרת' in t or 'ממך לעשות' in t:
            int_score += 2.5
            
        for w in words:
            if w in savta_words:
                savta_score += 1.5
            if w in interviewer_words:
                int_score += 1.5
            if w in interviewer_verbs:
                int_score += 2.0
                
            if w.endswith('תי') and len(w) > 3 and w not in ['שתי', 'מתי', 'חנות']:
                savta_score += 1.5
            if w.endswith('נו') and len(w) > 3 and w not in ['אנחנו', 'שלנו', 'אצלנו', 'כולנו', 'שלנו', 'לנו']:
                savta_score += 1.2

        if '?' in t:
            is_rhetorical = False
            for rq in rhetorical_questions:
                if rq in t:
                    is_rhetorical = True
                    break
            if not is_rhetorical:
                int_score += 2.5
            else:
                savta_score += 1.0

        if len(words) > 25:
            savta_score += 2.0

        # Determine speaker
        if savta_score > int_score:
            speaker = "סבתא מלכה"
        elif int_score > savta_score:
            speaker = "מראיינת"
        else:
            # Tie breaker:
            # 1. If previous ended with '?' and was interviewer, and current has no interviewer cues, it is Savta's answer
            if idx > 0 and classified[idx-1][0] == "מראיינת" and t and not t.endswith('?') and '?' in turns[idx-1]:
                speaker = "סבתא מלכה"
            else:
                speaker = current_speaker
                
        current_speaker = speaker
        classified.append((speaker, t))

    # Group consecutive same-speaker turns
    grouped = []
    current_sp = None
    current_text = []
    
    for sp, text in classified:
        if sp == current_sp:
            current_text.append(text)
        else:
            if current_sp:
                grouped.append((current_sp, " ".join(current_text)))
            current_sp = sp
            current_text = [text]
            
    if current_sp:
        grouped.append((current_sp, " ".join(current_text)))
        
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('# טקסט רציף מהתמלול: ' + os.path.basename(input_path) + '\n\n')
        for speaker, text in grouped:
            f.write(f"**{speaker}:** {text}\n\n")

def process_monologue(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Normalize RTL marks
    content = content.replace('\u202b', '').replace('\u202c', '').replace('\u200f', '').replace('\u200e', '')
    
    lines = content.split('\n')
    timestamp_pattern = re.compile(r'\[\d{2}:\d{2}:\d{2}\.\d{3} --> \d{2}:\d{2}:\d{2}\.\d{3}\]')
    
    raw_segments = []
    for line in lines:
        if line.startswith('תמלול ראיון') or line.startswith('קובץ מקור') or line.startswith('מצב בדיקה') or line.startswith('---'):
            continue
        
        if timestamp_pattern.search(line):
            text = timestamp_pattern.sub('', line).strip()
        else:
            text = line.strip()
            
        if text:
            raw_segments.append(text)
            
    # Group monologue into readable paragraphs (around 6 sentences each)
    paragraph_sentences = []
    paragraphs = []
    sentence_count = 0
    
    for seg in raw_segments:
        # Split into sentences based on punctuation
        sentences = re.split(r'(?<=[.?!])\s+', seg)
        for s in sentences:
            s = s.strip()
            if not s:
                continue
            paragraph_sentences.append(s)
            sentence_count += 1
            if sentence_count >= 6:
                paragraphs.append(" ".join(paragraph_sentences))
                paragraph_sentences = []
                sentence_count = 0
                
    if paragraph_sentences:
        paragraphs.append(" ".join(paragraph_sentences))
        
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('# טקסט רציף מהתמלול: ' + os.path.basename(input_path) + '\n\n')
        f.write('\n\n'.join(paragraphs))

def create_word_doc(md_path, docx_path):
    doc = docx.Document()
    
    # Document global styles
    style = doc.styles['Normal']
    font = style.font
    font.name = 'FrankRuehl'
    font.size = Pt(11)
    
    def set_rtl_and_justified(p):
        pPr = p._element.get_or_add_pPr()
        bidi = OxmlElement('w:bidi')
        bidi.set(qn('w:val'), '1')
        pPr.append(bidi)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.read().split('\n')
        
    for line in lines:
        line = line.strip()
        if not line or line == '---':
            continue
            
        if line.startswith('#'):
            p = doc.add_paragraph()
            set_rtl_and_justified(p)
            text = line.lstrip('#').strip()
            run = p.add_run(text)
            run.font.name = 'FrankRuehl'
            run.font._element.rPr.rFonts.set(qn('w:cs'), 'FrankRuehl')
            run.font.size = Pt(14)
            run.font.rtl = True
            run.bold = True
        else:
            p = doc.add_paragraph()
            set_rtl_and_justified(p)
            
            # Parse bold text enclosed in **
            parts = line.split('**')
            for i, part in enumerate(parts):
                if not part:
                    continue
                run = p.add_run(part)
                run.font.name = 'FrankRuehl'
                run.font._element.rPr.rFonts.set(qn('w:cs'), 'FrankRuehl')
                run.font.size = Pt(11)
                run.font.rtl = True
                if i % 2 == 1:
                    run.bold = True

    doc.save(docx_path)
    print(f"Created Word document: {docx_path}")

def main():
    # Long transcript processing
    print("Processing long transcript (savta_malka_transcript.txt)...")
    process_dialogue('savta_malka_transcript.txt', 'ראיון_ארוך_רציף.md')
    create_word_doc('ראיון_ארוך_רציף.md', 'ראיון_ארוך_רציף.docx')
    
    # Short transcript processing
    print("Processing short transcript (torch_lighting_transcript.txt)...")
    process_monologue('torch_lighting_transcript.txt', 'טקס_המשואות_רציף.md')
    create_word_doc('טקס_המשואות_רציף.md', 'טקס_המשואות_רציף.docx')
    
    print("All transcripts processed successfully!")

if __name__ == '__main__':
    main()
