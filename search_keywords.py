import re

def search_keywords(input_path, keywords, output_path):
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Clean directional marks
    clean_content = content.replace('\u202b', '').replace('\u202c', '').replace('\u200f', '').replace('\u200e', '')
    
    # We want to extract blocks of dialogue. A block of dialogue usually starts with **מראיינת:** or **סבתא מלכה:**.
    # We can split the content by these markers, keeping the speaker tag.
    pattern = r'(?=\*\*(?:מראיינת|סבתא מלכה):\*\*)'
    turns = re.split(pattern, clean_content)
    
    results = {}
    for kw in keywords:
        results[kw] = []
        kw_pattern = re.compile(re.escape(kw), re.IGNORECASE)
        for i, turn in enumerate(turns):
            if kw_pattern.search(turn):
                # Get context: previous turn, matching turn, and next turn
                context = []
                if i > 0:
                    context.append(turns[i-1].strip())
                context.append(turn.strip())
                if i < len(turns) - 1:
                    context.append(turns[i+1].strip())
                
                results[kw].append((i, "\n---\n".join(context)))

    with open(output_path, 'w', encoding='utf-8') as f:
        for kw, matches in results.items():
            f.write(f"========================================================================\n")
            f.write(f"KEYWORD: '{kw}' - Found {len(matches)} matches\n")
            f.write(f"========================================================================\n\n")
            # Limit to top 15 matches to avoid giant files, but keep it substantial
            for idx, context_str in matches[:25]:
                f.write(f"--- Match in Turn {idx} ---\n")
                f.write(context_str)
                f.write("\n\n")
            f.write("\n\n")

keywords_to_search = [
    'אפרים', 'יעקב', 'יצחק', 'ברח', 'משטרה', 'שוטרים', 'חוק', 'טלאי', 'צהוב',
    'גטו', 'מטה סאלקה', 'מטהסאלקה', 'קרונות', 'עוגיות', 'סלקציה', 'מכות', 'שוט', 'אבנים', 'פלשוב',
    'נוישטאט', 'מצנח', 'חנוכה', 'שמן', 'ברגן', 'בלזן', 'שוודיה', 'בוכה', 'רופא',
    'קפריסין', 'מזרחי', 'חתונה', 'דוד', 'אמריקה', 'רונית', 'שרלה'
]

search_keywords(
    r'c:\Users\Sefi\projects\סבתא מלכה\ראיון_ארוך_רציף.md',
    keywords_to_search,
    r'C:\Users\Sefi\projects\סבתא מלכה\keyword_dumps.txt'
)
print("Finished searching and writing results.")
