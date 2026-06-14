log_path = r'C:\Users\Sefi\projects\סבתא מלכה\savta_malka_transcript.txt'
log_path_system = r'C:\Users\Sefi\.gemini\antigravity-ide\brain\ab575efb-df5b-4e26-918b-7b793bdf2c12\.system_generated\logs\transcript.jsonl'

# Read first 500 bytes of the system transcript
with open(log_path_system, 'rb') as f:
    raw = f.read(2000)

print("Raw bytes snippet:")
print(raw[:300])

# Try decoding in different encodings
encodings = ['utf-8', 'utf-16', 'utf-16-le', 'utf-16-be', 'cp1255', 'iso-8859-8']
for enc in encodings:
    try:
        decoded = raw.decode(enc)
        print(f"--- Decoded with {enc} ---")
        print(decoded[:200])
    except Exception as e:
        print(f"Decoding with {enc} failed: {e}")
