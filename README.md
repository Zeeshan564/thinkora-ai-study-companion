# Thinkora — AI Study Companion

Thinkora helps students turn lecture notes into a clear summary, flashcards, and practice questions for exam revision.

Built by **Zeeshan Aziz**, BS Artificial Intelligence student in Islamabad, Pakistan.
Building in public — daily progress on GitHub and LinkedIn.

## Problem
Students have long lecture notes but little time before exams. Reading everything again is slow, and making flashcards and practice questions by hand takes hours.

## Solution
Upload or paste your notes. Thinkora gives you:
- 📝 A short, clear summary
- 🃏 Flashcards for quick revision
- ❓ Practice questions to test yourself
- 📅 A simple revision plan (coming soon)
- 🇵🇰 Urdu + English note support (coming soon)

> AI answers can make mistakes. Always check important points with your lecture notes or teacher.

## Tech Stack
- Python
- Streamlit (first version UI)
- scikit-learn / TF-IDF for key-topic extraction
- FastAPI later for a full web version

## How to Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Roadmap
- [x] Day 1: Project plan, README, Streamlit starter app
- [x] Day 1: Paste-notes summary (extractive)
- [x] Day 2: Flashcard generator (fill-in-the-blank cards, wired into the Streamlit app)
- [ ] Practice question generator
- [ ] PDF upload
- [ ] Urdu/English support
- [ ] 7-day exam revision plan
- [ ] Deploy live demo

## Author
- GitHub: https://github.com/zeeshan564
- LinkedIn: https://www.linkedin.com/in/zeeshan-aziz-b8b053340
