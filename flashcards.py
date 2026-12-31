"""Thinkora Day 2 — flashcard generation from lecture notes.

Turns notes into cloze-deletion flashcards: the most important
term in each key sentence is blanked out on the front of the card,
and the full sentence + term is the answer on the back.
Pure Python (small TF-IDF implementation), no extra dependencies,
so it is easy to test and run anywhere.
"""

import math
import re
from collections import Counter

STOP_WORDS = {
    "the", "a", "an", "and", "or", "but", "if", "of", "to", "in", "on",
    "for", "with", "by", "at", "from", "as", "is", "are", "was", "were",
    "be", "been", "being", "it", "its", "this", "that", "these", "those",
    "which", "who", "whom", "into", "using", "used", "use", "can", "all",
    "also", "than", "then", "so", "such", "each", "other", "more", "most",
    "process", "parts", "part", "mainly", "using", "called", "known",
}


def split_sentences(text: str) -> list[str]:
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    return [s.strip() for s in sentences if len(s.strip()) > 25]


def _words(sentence: str) -> list[str]:
    return [w for w in re.findall(r"[a-zA-Z]{4,}", sentence.lower())
            if w not in STOP_WORDS]


def make_flashcards(text: str, max_cards: int = 10) -> list[dict]:
    """Return [{'front': ..., 'back': ..., 'term': ...}, ...]."""
    sentences = split_sentences(text)
    if not sentences:
        return []

    doc_freq = Counter()
    sentence_words = []
    for sentence in sentences:
        words = _words(sentence)
        sentence_words.append(words)
        doc_freq.update(set(words))

    n = len(sentences)

    def tfidf(word: str, words: list[str]) -> float:
        tf = words.count(word) / max(len(words), 1)
        idf = math.log((1 + n) / (1 + doc_freq[word])) + 1
        return tf * idf * (1 + len(word) / 12)

    # Rank sentences by the importance of their best term.
    ranked = sorted(
        range(n),
        key=lambda i: max((tfidf(w, sentence_words[i]) for w in set(sentence_words[i])), default=0),
        reverse=True,
    )

    cards, used_terms = [], set()
    for idx in ranked:
        if len(cards) >= max_cards:
            break
        candidates = sorted(set(sentence_words[idx]),
                            key=lambda w: tfidf(w, sentence_words[idx]), reverse=True)
        for term in candidates:
            if term in used_terms:
                continue
            pattern = re.compile(rf"\b{re.escape(term)}\b", re.IGNORECASE)
            if not pattern.search(sentences[idx]):
                continue
            cards.append({
                "front": "Fill in the blank: " + pattern.sub("_____", sentences[idx], count=1),
                "back": sentences[idx],
                "term": term,
            })
            used_terms.add(term)
            break
    return cards


if __name__ == "__main__":
    demo = (
        "Photosynthesis is the process by which green plants convert sunlight "
        "into chemical energy stored in glucose. Chlorophyll in the leaves "
        "absorbs light energy, mainly from the blue and red parts of the "
        "spectrum. The light dependent reactions split water molecules and "
        "release oxygen as a byproduct. In the Calvin cycle, carbon dioxide "
        "is fixed into organic molecules using ATP and NADPH. Temperature, "
        "light intensity and carbon dioxide concentration all affect the "
        "rate of photosynthesis in plants."
    )
    for i, card in enumerate(make_flashcards(demo, max_cards=5), 1):
        print(f"Card {i} [{card['term']}]\n  Q: {card['front']}\n  A: {card['back']}\n")
