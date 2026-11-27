# BMCT Exam Hub

Interactive exam-prep site for **Building Materials & Concrete Technology (CEL202)**:
305 two-and-a-half-mark questions across 11 units, with model answers, keywords, marks split,
mnemonics, Hinglish explanations, diagrams, flashcards, a timed exam mode, rapid revision,
a differences hub, a glossary and a print view.

**Use it:** open `index.html` in any browser (works offline), or enable GitHub Pages
(Settings → Pages → Deploy from branch → `main` / root).

**Edit questions:** change `src/data/*.txt`, then rebuild:

```
python3 src/parse.py && python3 src/build.py
```

Progress (Got it / Partly / Missed) is saved only in your browser's localStorage.
