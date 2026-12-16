# Spec: transcribing a REAL previous-year UGC-NET paper (Politics incl. IR, code 090)

Goal: one Python file `tools/pyq_<YYYY>_<MM>_<DD>.py` that reproduces the real exam **exactly** — Paper I questions 1–50 and
Paper II questions 51–150 — using `tools/pyqformat.py`. Answers come ONLY from the official NTA key; you never set them.

## Inputs (all already on disk)
- OCR text of the whole PDF: `/tmp/pyq_ocr/full/<name>.txt` (page markers `=== PAGE n ===`).
- The PDF itself (for page images): given in your task.
- Render a page to PNG when the OCR is unclear (tables, match lists, statements, symbols), then Read the PNG:
  `swift tools/render_pages.swift <pdf> /tmp/pyq_png/<name> <first> [last] 1.4`  (run from the repo root)
- Official key: `data/pyq/<test-id>.key.json` → `{"key": {"<QuestionId>": "1".."4" | "1,2" | "D"}}`.

## The PDF layout (NTA "question paper master")
- Each question block starts `Question Number : N Question Id : <digits> Question Type : MCQ ...`, then the English question,
  options `1.`–`4.` (or `(1)`–`(4)`), then `Options :` with option IDs. **The same question then usually repeats in Hindi** (OCR
  garbage) with the same Question Id — skip the Hindi repeat. Use only English.
- Comprehension / data-interpretation sets: a block with `Question Type : COMPREHENSION` holds the passage/table, followed by
  sub-questions. Put the passage in a group (see below) and give each sub-question `group="<key>"`.
- Section headers (General Paper / Politics) are not questions.

## File layout
```python
"""<Exam> · <date> · <shift> — real UGC-NET Politics incl. IR (090) paper, transcribed verbatim."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyqformat import PYQPaper

META = {"exam": "UGC-NET December 2025 cycle", "date": "2026-01-03", "shift": "Shift 1",
        "source_pdf": "<original file name>", "key": "data/pyq/<test-id>.key.json"}
P1 = PYQPaper("paper1")
P2 = PYQPaper("paper2")
GROUPS1 = {"g1": {"title": "...", "text": "...", "table": {"headers": [...], "rows": [[...], ...]}}}   # text and/or table
GROUPS2 = {}
P1.q(1, "37674913427", "Data Interpretation", "Total number of HDDs ...", ["18", "20", "22.22", "25"], 3,
     "Females from A on Wed+Thu = 288+432 = 720; males from B on Thu+Fri = 570+330 = 900; (900-720)/900 = 20% less.", group="g1")
...
```

## Rules (strict)
1. **Verbatim.** Copy NTA's English wording, numbers and option text exactly; only fix obvious OCR errors (check the page image
   when unsure). Never paraphrase, never reorder options. Option 1 must be NTA's option 1, etc.
2. **Structure** like the site's practice papers:
   - Lettered statements (A. … B. … ) → `items=[["A","..."],["B","..."],...]` and keep the stem ("Choose the correct answer…") in `text`.
   - "Statement I / Statement II" → `items=[["Statement I","..."],["Statement II","..."]]`.
   - "Assertion (A) / Reason (R)" → `items=[["Assertion (A)","..."],["Reason (R)","..."]]`.
   - Match List-I/List-II → `lists={"heads": ["List-I (<head>)", "List-II (<head>)"], "left": [A..D texts], "right": [I..IV texts]}`
     and options as NTA prints them, e.g. `"A-II, B-III, C-IV, D-I"` (normalise "(A)-(II)" to that style).
   - Tables in passages: flatten multi-row headers into single header cells (e.g. "Shop A: HDDs sold").
3. **All 150 questions**, numbered by NTA's Question Number, with their Question Id string. If a question is genuinely missing or
   unreadable in the PDF, still include it from the page image; report any you could not recover.
4. **Area** for each question from `pyqformat.PAPER1_AREAS` (Q1–50) or `PAPER2_AREAS` (Q51–150). Use the 4 political-science
   areas for political theory/thought, comparative politics, Indian government & politics, public administration.
5. **`mine`** = YOUR independent answer (solve it before looking at the key).
6. Then open the key. **`expl`** must explain the OFFICIAL answer (1–3 sentences; for maths/DI show the working). If the key says
   `D`, write "NTA dropped this question; ...". If it lists two options (e.g. "1,2"), explain why both were accepted.
   If your `mine` differs from the key, keep your `mine` value as you solved it (the build reports it) but explain the key's answer.
7. No markdown in strings. Do not edit any other file.

## Self-check before finishing
```bash
python3 -I -c "import sys,json; sys.path.insert(0,'tools'); import <module> as m; \
k=json.load(open('data/pyq/<test-id>.key.json'))['key']; qs=m.P1.qs+m.P2.qs; \
print(len(m.P1.qs), len(m.P2.qs)); print('nums', sorted(q['nta_n'] for q in qs)==list(range(1,151))); \
print('ids in key', sum(q['qid'] in k for q in qs)); \
print('mine != key:', [(q['nta_n'], q['mine'], k[q['qid']]) for q in qs if k.get(q['qid']) not in ('D',) and str(q['mine']) not in k[q['qid']].split(',')])"
```
Expect `50 100`, `nums True`, `ids in key 150`. Report the disagreement list in your final message with a one-line reason each.

## Option-ID keys (Dec 2022 cycle papers)
Some official keys give the correct **option ID** instead of 1–4 (the key JSON then has values like `"opt:7815"`). For those
papers pass `option_ids=["7813","7814","7815","7816"]` (the NTA option IDs printed with options 1–4, from the page image —
OCR often garbles them) to every `P.q(...)` call. The build maps the key's option ID to the option's position and fails if it is
not one of the four.

## Other paper layouts
- "Test Date / Test Slot / SI. No. / QBID" response-style PDFs: the QBID is the Question Id; SI. No. is the question number.
- "PREVIEW QUESTION BANK" HTML exports: each question row starts with its number and the client question id (e.g. `101 90051`);
  that id is the Question Id used by the key.
- Letter keys (A–D) are already converted to 1–4 in the key JSON.
