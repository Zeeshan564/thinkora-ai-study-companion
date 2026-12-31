"""Thinkora — AI Study Companion (Day 2).

Paste lecture notes and get:
- a simple extractive summary (TF-IDF), and
- fill-in-the-blank flashcards from the key sentences.
Practice questions come next in the roadmap.
"""

import re

import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer

from flashcards import make_flashcards


def split_sentences(text: str) -> list[str]:
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    return [s.strip() for s in sentences if len(s.strip()) > 20]


def summarize(text: str, max_sentences: int = 5) -> list[str]:
    sentences = split_sentences(text)
    if len(sentences) <= max_sentences:
        return sentences
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(sentences)
    scores = matrix.sum(axis=1).A1
    ranked = sorted(range(len(sentences)), key=lambda i: scores[i], reverse=True)
    chosen = sorted(ranked[:max_sentences])
    return [sentences[i] for i in chosen]


st.set_page_config(page_title="Thinkora — AI Study Companion", page_icon="🧠")
st.title("🧠 Thinkora — AI Study Companion")
st.write(
    "Paste your lecture notes and get a short summary plus "
    "fill-in-the-blank flashcards for exam revision."
)
st.caption("AI answers can make mistakes — always check with your notes or teacher.")

notes = st.text_area("Your lecture notes", height=260, placeholder="Paste notes here...")
count = st.slider("Summary sentences", min_value=3, max_value=10, value=5)
card_count = st.slider("Flashcards", min_value=3, max_value=15, value=8)

col1, col2 = st.columns(2)
with col1:
    make_summary = st.button("Make summary")
with col2:
    make_cards = st.button("Make flashcards")

if make_summary or make_cards:
    if not notes.strip():
        st.warning("Please paste some notes first.")
    elif make_summary:
        st.subheader("📝 Summary")
        for sentence in summarize(notes, count):
            st.write(f"- {sentence}")
    else:
        st.subheader("🃏 Flashcards")
        cards = make_flashcards(notes, max_cards=card_count)
        if not cards:
            st.info("Notes are too short to make flashcards — paste a few more sentences.")
        for i, card in enumerate(cards, 1):
            with st.expander(f"Card {i}: {card['front']}"):
                st.write(f"**Answer:** {card['term']}")
                st.write(card["back"])
