import argparse
import re
import math
from collections import Counter

def sentence_split(text):
    sents = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s for s in sents if s]

def tokenize(text):
    return re.findall(r"[A-Za-z']+", text.lower())

def summarize(text, ratio=0.2, min_sentences=2):
    sents = sentence_split(text)
    if not sents:
        return ""
    tokens = tokenize(text)
    if not tokens:
        return " ".join(sents[:max(min_sentences, 1)])
    freq = Counter(tokens)
    for k in list(freq.keys()):
        freq[k] = 1 + math.log(1 + freq[k])
    sent_scores = []
    for i, s in enumerate(sents):
        stoks = tokenize(s)
        if not stoks:
            sent_scores.append((0.0, i, s))
            continue
        score = sum(freq[t] for t in stoks) / (len(stoks) ** 0.5)
        sent_scores.append((score, i, s))
    sent_count = max(min_sentences, int(len(sents) * ratio))
    top = sorted(sent_scores, key=lambda x: x[0], reverse=True)[:sent_count]
    top_sorted = sorted(top, key=lambda x: x[1])
    return " ".join(s for (_, _, s) in top_sorted)

if __name__ == "__main__":
    # Example usage in Thonny
    text = """Artificial Intelligence (AI) enables machines to exhibit human-like intelligence.
    AI impacts industries through automation, decision-making, and personalization.
    It brings efficiency and innovation, but also raises concerns around bias, privacy, and jobs.
    Balanced adoption requires guidelines, transparency, and monitoring."""
    print(summarize(text, ratio=0.5))
