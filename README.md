# Text Summarizer

A lightweight extractive text summarizer in Python. No external dependencies — uses pure standard library.

## How it works

1. Splits text into sentences.
2. Tokenizes the text, removes stopwords.
3. Builds a normalized word-frequency table.
4. Scores each sentence by the average frequency of its non-stopword tokens.
5. Returns the top N sentences in their original order.

## Usage

```bash
# Summarize a file (default 3 sentences)
python summarizer.py article.txt

# Specify number of sentences
python summarizer.py article.txt 5

# Read from stdin
cat article.txt | python summarizer.py --stdin 4
```

## Library use

```python
from summarizer import summarize

text = open("article.txt").read()
print(summarize(text, num_sentences=3))
```

## Example

Input (excerpt):
> Artificial intelligence is transforming industries worldwide. Machine learning models can now translate languages, diagnose diseases, and write code. However, AI also raises important questions about ethics, jobs, and safety. Researchers continue to study how to make these systems more reliable and fair.

Output (2 sentences):
> Artificial intelligence is transforming industries worldwide. However, AI also raises important questions about ethics, jobs, and safety.
