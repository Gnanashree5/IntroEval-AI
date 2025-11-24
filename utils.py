# utils.py (NO NLTK VERSION — FIXES punkt_tab error)
import re

FILLER_WORDS = {
    'um','uh','like','so','you know','actually','basically','right','i mean'
}

def clean_text(text):
    if not isinstance(text, str):
        text = str(text)
    text = text.strip()
    text = re.sub(r'\s+', ' ', text)
    return text

def word_count(text):
    # match words only
    words = re.findall(r"\b\w+\b", text)
    return len(words), words

def sentence_count(text):
    # simple sentence splitter
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    return len(sentences), sentences

def count_fillers(text):
    t = text.lower()
    count = 0
    for f in FILLER_WORDS:
        count += t.count(f)
    return count
