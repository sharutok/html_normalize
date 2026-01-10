from bs4 import BeautifulSoup
import re,html,string
from difflib import SequenceMatcher,unified_diff

orgi_html="original"
modi_html="modified"

def normalize_for_diff(file: str) -> str:
    with open(file+".html", "r", encoding="utf-8") as h:
        soup = BeautifulSoup(h, "html.parser")

    for tag in soup(["style"]):
        tag.decompose()

    text = soup.get_text(separator=" ")
    text = html.unescape(text)

    # Lowercase
    text = text.lower()

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text)
    stripped_text=text.strip()

    with open(f"_{file}.txt", "w", encoding="utf-8") as out:
        out.write(stripped_text)
    
    return stripped_text


orgi_stripped_text=normalize_for_diff(orgi_html)
modi_stripped_text=normalize_for_diff(modi_html)

seq_match = SequenceMatcher(None, orgi_stripped_text,modi_stripped_text)
ratio = seq_match.ratio()*100
if ratio > 98:
    print("No meaningful change → skip AI")
else:
    print("meaningful change",ratio)

