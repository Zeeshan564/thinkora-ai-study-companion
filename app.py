"""Thinkora — AI Study Companion (Day 3).
Paste notes -> summary, flashcards, and now practice questions (MCQ + short answer)."""
import re
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from flashcards import make_flashcards
from practice_questions import make_practice_questions

def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if len(s.strip()) > 20]

def summarize(text, max_sentences=5):
    sentences = split_sentences(text)
    if len(sentences) <= max_sentences: return sentences
    matrix = TfidfVectorizer(stop_words="english").fit_transform(sentences)
    scores = matrix.sum(axis=1).A1
    ranked = sorted(range(len(sentences)), key=lambda i: scores[i], reverse=True)
    return [sentences[i] for i in sorted(ranked[:max_sentences])]

st.set_page_config(page_title="Thinkora — AI Study Companion", page_icon="🧠")
st.title("🧠 Thinkora — AI Study Companion")
st.write("Paste your lecture notes and get a summary, flashcards, and practice questions for exam revision.")
st.caption("AI answers can make mistakes — always check with your notes or teacher.")
notes = st.text_area("Your lecture notes", height=260, placeholder="Paste notes here...")
count = st.slider("Summary sentences", 3, 10, 5)
card_count = st.slider("Flashcards", 3, 15, 8)
q_count = st.slider("Practice questions", 3, 20, 10)
col1, col2, col3 = st.columns(3)
make_summary = col1.button("Make summary")
make_cards = col2.button("Make flashcards")
make_qs = col3.button("Make practice questions")
if make_summary or make_cards or make_qs:
    if not notes.strip():
        st.warning("Please paste some notes first.")
    elif make_summary:
        st.subheader("📝 Summary")
        for s in summarize(notes, count): st.write(f"- {s}")
    elif make_cards:
        st.subheader("🃏 Flashcards")
        for i, c in enumerate(make_flashcards(notes, card_count), 1):
            with st.expander(f"Card {i}: {c['front']}"):
                st.write(f"**Answer:** {c['term']}"); st.write(c["back"])
    else:
        st.subheader("❓ Practice Questions")
        qs = make_practice_questions(notes, q_count)
        if not qs: st.info("Notes are too short — paste a few more sentences.")
        for i, q in enumerate(qs, 1):
            st.write(f"**Q{i}.** {q['question']}")
            if q["options"]:
                choice = st.radio("Choose one", q["options"], key=f"q{i}", index=None)
                if choice: st.success("Correct! ✅") if choice == q["answer"] else st.error(f"Not quite — answer: {q['answer']}")
            else:
                with st.expander("Show answer"):
                    st.write(f"**Answer:** {q['answer']}"); st.write(q["source"])
