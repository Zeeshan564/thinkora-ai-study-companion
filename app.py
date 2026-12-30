"""Thinkora - AI Study Companion (starter).

Paste lecture notes and get an extractive summary using TF-IDF
sentence ranking, plus key terms for flashcards and practice.
"""

import re

import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer


def split_sentences(text):
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    return [s.strip() for s in sentences if len(s.strip()) > 20]


def summarize(text, num_sentences=5):
    sentences = split_sentences(text)
    if len(sentences) <= num_sentences:
        return sentences
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(sentences)
    scores = matrix.sum(axis=1).A1
    ranked = sorted(range(len(sentences)), key=lambda i: scores[i], reverse=True)
    chosen = sorted(ranked[:num_sentences])
    return [sentences[i] for i in chosen]


def key_terms(text, num_terms=10):
    vectorizer = TfidfVectorizer(stop_words="english", max_features=num_terms)
    vectorizer.fit([text])
    return list(vectorizer.get_feature_names_out())


st.set_page_config(page_title="Thinkora", page_icon="🧠")
st.title("🧠 Thinkora — AI Study Companion")
st.write("Turn lecture notes into summaries, flashcards, and practice questions.")

notes = st.text_area("Paste your lecture notes", height=250)
num_sentences = st.slider("Summary sentences", 1, 10, 5)

if st.button("Summarize"):
    if not notes.strip():
        st.warning("Please paste some notes first.")
    else:
        st.subheader("Summary")
        for sentence in summarize(notes, num_sentences):
            st.write("- " + sentence)
        st.subheader("Key Terms")
        st.write(", ".join(key_terms(notes)))
        st.info("Flashcards and practice questions: coming soon.")
