"""Extractive text summarizer using word-frequency scoring."""
import re
import sys
from collections import Counter

STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "if", "while", "is", "are",
    "was", "were", "be", "been", "being", "have", "has", "had", "do",
    "does", "did", "will", "would", "should", "could", "may", "might",
    "must", "shall", "can", "to", "of", "in", "on", "at", "by", "for",
    "with", "about", "as", "from", "into", "through", "during", "this",
    "that", "these", "those", "i", "you", "he", "she", "it", "we", "they",
    "them", "their", "his", "her", "its", "our", "your", "my", "me", "him",
    "us", "what", "which", "who", "whom", "whose", "when", "where", "why",
    "how", "so", "than", "then", "there", "here", "all", "any", "some",
    "no", "not", "very", "just", "also", "too", "only", "more", "most",
    "such", "own", "same", "out", "up", "down", "over", "under", "again",
}


def split_sentences(text):
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    return [s.strip() for s in sentences if s.strip()]


def tokenize(text):
    return re.findall(r"[a-z']+", text.lower())


def word_frequencies(text):
    counts = Counter(w for w in tokenize(text) if w not in STOPWORDS and len(w) > 2)
    if not counts:
        return counts
    top = max(counts.values())
    return {w: c / top for w, c in counts.items()}


def score_sentence(sentence, freqs):
    words = tokenize(sentence)
    if not words:
        return 0.0
    return sum(freqs.get(w, 0) for w in words) / len(words)


def summarize(text, num_sentences=3):
    sentences = split_sentences(text)
    if len(sentences) <= num_sentences:
        return " ".join(sentences)

    freqs = word_frequencies(text)
    scored = [(i, s, score_sentence(s, freqs)) for i, s in enumerate(sentences)]
    top = sorted(scored, key=lambda x: x[2], reverse=True)[:num_sentences]
    top_sorted = sorted(top, key=lambda x: x[0])
    return " ".join(s for _, s, _ in top_sorted)


def main():
    if len(sys.argv) < 2:
        print("Usage: python summarizer.py <file.txt> [num_sentences]")
        print("   or: python summarizer.py --stdin [num_sentences]")
        sys.exit(1)

    if sys.argv[1] == "--stdin":
        text = sys.stdin.read()
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    else:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            text = f.read()
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 3

    print(summarize(text, n))


if __name__ == "__main__":
    main()
