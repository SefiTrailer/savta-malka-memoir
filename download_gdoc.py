import urllib.request
import urllib.error

doc_id = '18YX5HN1ayjfV-NnBxJsQsfWPkK-2USSBeV8I7vzDTxA'
url = f'https://docs.google.com/document/d/{doc_id}/export?format=txt'

try:
    print(f"Downloading from {url}...")
    headers = {'User-Agent': 'Mozilla/5.0'}
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req) as response:
        content = response.read().decode('utf-8')
        with open('gdoc_content.txt', 'w', encoding='utf-8') as out:
            out.write(content)
    print("Download successful! Saved to gdoc_content.txt")
except Exception as e:
    print(f"Error downloading Google Doc: {e}")
