"""Thinkora Day 3 — practice questions from lecture notes.

Builds MCQs and short-answer questions from the student's own notes.
TF-IDF finds the important term in each key sentence; other important
terms from the notes become the wrong MCQ options (distractors), so
every option looks plausible and comes from the same topic.
Pure Python, no extra dependencies.
"""
import math, random, re
from collections import Counter

STOP_WORDS = {"the","a","an","and","or","but","if","of","to","in","on","for","with","by","at","from","as","is","are","was","were","be","been","being","it","its","this","that","these","those","which","who","into","using","used","use","can","all","also","than","then","so","such","each","other","more","most","process","called","known"}

def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if len(s.strip()) > 25]

def _words(s):
    return [w for w in re.findall(r"[a-zA-Z]{4,}", s.lower()) if w not in STOP_WORDS]

def make_practice_questions(text, max_questions=10, seed=42):
    """Return [{'type':'mcq'|'short','question':...,'options':[...],'answer':...,'source':...}]"""
    sentences = split_sentences(text)
    if not sentences:
        return []
    rng = random.Random(seed)
    doc_freq = Counter(); sent_words = []
    for s in sentences:
        w = _words(s); sent_words.append(w); doc_freq.update(set(w))
    n = len(sentences)
    def tfidf(word, words):
        return (words.count(word)/max(len(words),1)) * (math.log((1+n)/(1+doc_freq[word]))+1) * (1+len(word)/12)
    # All important terms = distractor pool
    pool = sorted(doc_freq, key=lambda w: max(tfidf(w, sw) for sw in sent_words if w in sw), reverse=True)[:40]
    ranked = sorted(range(n), key=lambda i: max((tfidf(w, sent_words[i]) for w in set(sent_words[i])), default=0), reverse=True)
    questions, used = [], set()
    for idx in ranked:
        if len(questions) >= max_questions: break
        for term in sorted(set(sent_words[idx]), key=lambda w: tfidf(w, sent_words[idx]), reverse=True):
            if term in used: continue
            pat = re.compile(rf"\b{re.escape(term)}\b", re.IGNORECASE)
            if not pat.search(sentences[idx]): continue
            blanked = pat.sub("_____", sentences[idx], count=1)
            distractors = [w for w in pool if w != term and w not in sentences[idx].lower()]
            rng.shuffle(distractors)
            if len(questions) % 2 == 0 and len(distractors) >= 3:
                options = distractors[:3] + [term]; rng.shuffle(options)
                questions.append({"type":"mcq","question":f"Choose the correct word: {blanked}","options":options,"answer":term,"source":sentences[idx]})
            else:
                questions.append({"type":"short","question":f"Fill in the blank and explain in your own words: {blanked}","options":[],"answer":term,"source":sentences[idx]})
            used.add(term); break
    return questions

if __name__ == "__main__":
    demo = ("Photosynthesis is the process by which green plants convert sunlight into chemical energy stored in glucose. "
            "Chlorophyll in the leaves absorbs light energy, mainly from the blue and red parts of the spectrum. "
            "The light dependent reactions split water molecules and release oxygen as a byproduct. "
            "In the Calvin cycle, carbon dioxide is fixed into organic molecules using ATP and NADPH. "
            "Temperature, light intensity and carbon dioxide concentration all affect the rate of photosynthesis in plants. "
            "Mitochondria generate most of the chemical energy needed to power the cell through respiration.")
    for i,q in enumerate(make_practice_questions(demo,5),1):
        print(f"Q{i} [{q['type']}] {q['question']}")
        if q['options']: print("  Options:", ", ".join(q['options']))
        print("  Answer:", q['answer'], "\n")
