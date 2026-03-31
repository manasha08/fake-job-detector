import re

STOPWORDS = {
    "a","an","the","and","or","but","in","on","at","to","for","of","with",
    "is","are","was","were","be","been","being","have","has","had","do","does",
    "did","will","would","could","should","may","might","shall","can","need",
    "this","that","these","those","it","its","we","our","you","your","they",
    "their","i","me","my","he","she","him","her","us","as","by","from","up",
    "about","into","through","during","before","after","above","below","between",
    "out","off","over","under","then","so","if","not","no","nor","than","too",
    "very","just","also","both","each","few","more","most","other","some","such",
}

class TextPreprocessor:

    SCAM_PATTERNS = [
        r"\b(whatsapp|telegram|wechat)\b",
        r"\bgift\s*card(s)?\b",
        r"\bwire\s*transfer\b",
        r"\bno\s*(experience|interview|resume|degree)\b",
        r"\bwork\s*from\s*home\b",
        r"\burgent\b",
        r"\b(upfront|registration)\s*fee\b",
        r"\bbank\s*(details|account)\b",
    ]

    def __init__(self):
        self.patterns = [re.compile(p, re.IGNORECASE) for p in self.SCAM_PATTERNS]

    def clean(self, text):
        text = text.lower()
        text = re.sub(r"\W", " ", text)
        text = re.sub(r"\s+", " ", text)
        tokens = [t for t in text.split() if t not in STOPWORDS]
        return " ".join(tokens)

    def scam_score(self, text):
        return sum(1 for p in self.patterns if p.search(text))