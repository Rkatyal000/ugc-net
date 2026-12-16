# NETPrep — UGC-NET Daily Mock Tests

A day-wise series of full-length, timed UGC-NET practice tests that runs entirely in the browser. All days are open now; today's paper is featured first. (To unlock one day per date again, set `LOCK_BY_DATE = true` in `app.js`.)

| Day | Date | Level |
|---|---|---|
| Day 1 | Fri 4 Dec 2026 | Moderate. Fresh Full Practice Mock, frozen in `data/day1.json` |
| Day 2 | Sat 5 Dec 2026 | Hard (`tools/day2.py`) |
| Days 3–9 | Sun 6 – Sat 12 Dec 2026 | Hard (`tools/day3.py` … `tools/day9.py`); each day covers a different slice of every syllabus area (see `tools/DAY_SPEC.md`) |

Hard days use NTA formats: match List-I/List-II with coded options, multi-statement combinations, Assertion–Reason, Statement I/II and 5-item chronology, plus passage and DI sets, all with near-miss distractors. Add `?preview=all` to the URL to open every day early (for teachers).

Every day has:


- **Paper I** (General Paper on Teaching & Research Aptitude): 50 questions, **90 minutes**
- **Paper II** (Code 90, Political Science incl. International Relations): 100 questions, **90 minutes** (180 minutes in total; set in `tools/build_tests.py` → `PAPER_MINUTES`)
- 2 marks per question, no negative marking, **auto-submit when time runs out**
- Result page with the total score, section-wise strengths and weaknesses, time per question, revision tips, and a review of every answer with its explanation
- **Questions and options are shuffled on every attempt**, so a retake is a fresh test
- Progress is saved in the browser (a refresh never loses answers). Works on phones too.

It is a plain static site (HTML/CSS/JS) with no build step and no server.

## Previous-year papers (real exams)
Nine real UGC-NET Politics incl. IR (090) papers (2022–2026, grouped by year on the site), transcribed **verbatim**, with NTA's wording, option order and question order unchanged. Each carries its NTA Question IDs, and answers come **only** from NTA's official final answer keys:

| Paper | Exam held | Official final key |
|---|---|---|
| UGC-NET December 2025 cycle | 3 Jan 2026, Shift 1 | [NTA PDF](https://cdnbbsr.s3waas.gov.in/s388a839f2f6f1427879fc33ee4acf4f66/uploads/2026/02/20260204406398176.pdf) |
| UGC-NET June 2025 | 27 Jun 2025, Shift 2 | [NTA PDF](https://ugcnet.nta.ac.in/images/UGC_JUNE_2025_FINALKEY/090.pdf) |
| UGC-NET December 2024 cycle | 16 Jan 2025, Shift 2 | [NTA PDF](https://ugcnet.nta.ac.in/images/KEY_PDF/090.PDF) |
| UGC-NET June 2024 cycle (re-exam) | 3 Sep 2024, Shift 1 | [NTA combined key, p. 95](https://ugcnet.nta.ac.in/images/91183668c5ad0679b66b542ceacd97f0893231eac9c21287ecd5b3b10512dd70.pdf) |
| UGC-NET December 2023 | 19 Dec 2023, Shift 2 | [NTA combined key, p. 97](https://ugcnet.nta.ac.in/images/final-answer-key.pdf) |
| UGC-NET December 2023 | 13 Dec 2023, Shift 2 | [NTA combined key, p. 75](https://ugcnet.nta.ac.in/images/final-answer-key.pdf) |
| UGC-NET June 2023 | 22 Jun 2023, Shift 2 | [NTA combined key, p. 79](https://nta.ac.in/Download/Notice/Notice_20230725163955.pdf) |
| UGC-NET December 2022 cycle | 21 Feb 2023, Shift 2 | [NTA combined key, p. 96](https://cdnbbsr.s3waas.gov.in/s301eee509ee2f68dc6014898c309e86bf/uploads/2023/04/2023041340.pdf) (correct *option IDs*) |
| UGC-NET December 2021 & June 2022 (merged) | 9 Jul 2022, Shift 1 | [NTA combined key, p. 21](https://cdnbbsr.s3waas.gov.in/s301eee509ee2f68dc6014898c309e86bf/uploads/2022/11/2022110662.pdf) (letters A–D) |

- Sources: `tools/pyq_YYYY_MM_DD.py` (transcriptions), `data/pyq/pyq-*.key.json` (official keys), `data/pyq/pyq-*.review.json` (questions where an independent solve differs from the official key; the key is always used).
- Questions whose options refer to other options ("All of the above", Statement I/II, Assertion–Reason) keep NTA's option order; other options are shuffled. Where NTA printed the keyed option twice, both copies are accepted.
- NTA rules are applied: a dropped question ("D") gives marks to anyone who attempted it, and where two options were accepted, both count.
- Transcription workflow: `tools/ocr_pdf.swift` (Apple Vision OCR), `tools/render_pages.swift` (page images for checking), and `tools/PYQ_SPEC.md`.

## After the test: report, tutor and past attempts
- **Download full report:** a self-contained HTML file (works offline; Print → Save as PDF). It covers scores, area-by-area and question-type analysis, a ranked practice plan with the questions to revisit, time analysis, every mistake with the correct answer and explanation, skipped and correct questions, progress, and the passages and tables.
- **Past attempts:** every submitted attempt is saved on the device (last 25). On the home page, **View** reopens it and **⬇ Report** downloads its report again.
- **NETPrep Tutor:** a chat on the results page, available only after submission. It knows that attempt and answers questions about it. It runs through the Vercel function `api/tutor.js`; the GLM key is stored only in the Vercel environment variable `ZAI_API_KEY` and is never in this repo. Optional variables: `ZAI_MODEL` (default `glm-4.7`) and `ZAI_BASE_URL`. The GitHub Pages copy uses the Vercel tutor endpoint.

## Teacher copy of every report
- On submission, the site sends the full report to `api/submit.js`. It is stored **privately** in the Vercel Blob store `netprep-submissions` (Mumbai region). If the student is offline, it is queued and re-sent on their next visit.
- **Teacher dashboard:** `/admin.html` (not linked from the site). It is password-protected via the Vercel env `ADMIN_PASSWORD` and lists every attempt, with View, Download, Delete, search, day filter and CSV export.
- **Email (optional):** set the Vercel env vars `RESEND_API_KEY` and `REPORT_EMAIL_TO` (and optionally `REPORT_EMAIL_FROM`) to also receive each report by email as an attachment.
- Students see a notice on the start panel that their report is shared with their teacher.

## Run locally
Double-click `index.html`.

## Publish a public link (GitHub Pages, free)
1. Create an empty **public** repository on GitHub, e.g. `ugc-net-practice` (no README).
2. Push this folder:
   ```bash
   git remote add origin https://github.com/<your-username>/ugc-net-practice.git
   git push -u origin main
   ```
3. On GitHub, open **Settings → Pages**, set **Source: Deploy from a branch**, choose **Branch: `main` / root**, and save.
4. After about a minute the site is live at `https://<your-username>.github.io/ugc-net-practice/`.

Other options: drag the folder onto https://app.netlify.com/drop, or import the repo on Vercel.

## Files
| File | Purpose |
|---|---|
| `index.html` | Page shell |
| `styles.css` | All styling |
| `app.js` | Exam engine: timer, auto-submit, palette, scoring, analysis |
| `questions.js` | All days' questions (generated by `tools/build_tests.py`) |
| `data/day1.json` | Day 1 bank, frozen |
| `tools/day2.py` … `tools/day9.py` | Hard day papers (source) |
| `tools/qformat.py`, `tools/DAY_SPEC.md` | Question helpers and the spec every day follows |
| `tools/build_tests.py` | Builds `questions.js` from all days; enforces blueprint counts |
| `tests/app.test.js` | End-to-end test suite |
| `tools/blueprint.py` | Syllabus blueprint: areas, question counts, the comprehension passage, the DI table and supplementary questions |
| `api/submit.js`, `api/admin.js`, `admin.html` | Teacher copy: store reports, the dashboard API and the dashboard page |
| `api/tutor.js` | Tutor server function (Vercel); reads `ZAI_API_KEY` from the environment |
| `tools/audit.py` | Question-bank audit (version comparison + integrity checks) |
| `tools/parse_pdfs.py` | Regenerates `questions.js` from the practice-paper PDFs' text |

## Tests
End-to-end tests load the real app into jsdom and drive it like a student: clicks, keyboard, the timer running out, reloads, and scoring checks (300/300, 0/300 and a mixed run checked section by section).
```bash
cd tests && npm install && npm test
```

## Auditing the question bank
```bash
python3 tools/audit.py
```
Compares the current paper with earlier versions in git history and checks every question: blueprint counts, 4 unique options, a valid answer, an explanation, no duplicates, shuffle-safe options, and the DI and maths answers recomputed from the data.

## Adding a new day
Write `tools/dayN.py` in the same format as `day2.py` and add it to the `tests` list in `tools/build_tests.py` (newest first). Then run `python3 tools/build_tests.py`, `python3 tools/audit.py` and the tests.

## Updating questions (Day 1 history)
Extract the PDF text (e.g. with `pypdf`) and run:
```bash
python3 tools/parse_pdfs.py paper1.txt paper2.txt questions.js
```
The paper layout follows the syllabus blueprint in `tools/blueprint.py` (Paper I: 10 areas, Paper II: 13 areas); the build fails if any area's count is off.

*Practice material. This is not an official NTA paper.*
