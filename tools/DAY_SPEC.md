# Day-paper specification (Days 3–9, 6–12 Dec 2026)

Each day is ONE Python file `tools/dayN.py` producing a full UGC-NET mock:
**Paper I = 50 questions, Paper II (Code 90 Politics incl. IR) = 100 questions**, at the SAME hard level as
`tools/day2.py` (read it first — it is the reference for style, difficulty, explanation quality and file layout).

## File layout (copy this skeleton exactly)

```python
"""Day N (D Dec 2026) — HARD paper. <one-line note on the day's focus slices>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qformat import Paper, SI, AR, SI_TT, SI_TF, SI_FT, AR_EXPL, AR_NOEXPL, AR_TF

P1 = Paper()
READING = {"title": "Read the passage carefully and answer the questions that follow.", "text": "..."}   # 220–300 words, original
DI = {"title": "Study the table and answer the questions that follow. <what/units>",
      "table": {"headers": [...], "rows": [[...], ...]}}                                                    # all cells strings
...  P1.mcq / P1.stm / P1.si / P1.ar / P1.match calls ...

P2 = Paper()
IR_PASSAGE = {"title": "Read the passage carefully and answer the questions that follow.", "text": "..."}  # 200–280 words, original
...  P2 calls ...

GROUPS1 = {"reading": READING, "di": DI}
GROUPS2 = {"irp": IR_PASSAGE}
```

Helper signatures (from `tools/qformat.py`):
- `mcq(area, q, [4 opts], ans_idx, expl, group=None)`
- `stm(area, q, [statement texts → shown as A, B, C…], [4 opts], ans_idx, expl)` — use for "which are correct" AND for chronology ("Arrange … in chronological order:")
- `si(area, s1, s2, SI_TT|SI_TF|SI_FT, expl)` — Statement I / Statement II (SI index 1 = both false, also allowed)
- `ar(area, assertion, reason, AR_EXPL|AR_NOEXPL|AR_TF|3, expl)` — 3 = "(A) is false but (R) is true"
- `match(area, "List-I (X)", "List-II (Y)", [4 left], [4 right], [4 coded opts like "A-III, B-I, C-IV, D-II"], ans_idx, expl)`

## Exact area names and counts (build FAILS if any count is off)

Paper I (50): Teaching Aptitude 5 · Research Aptitude 5 · Comprehension 5 (all `group="reading"`) · Communication 4 ·
Mathematical Reasoning 5 · Logical Reasoning 5 · Data Interpretation 5 (all `group="di"`) · ICT 4 ·
People, Development & Environment 6 · Higher Education System 6

Paper II (100): IR Theories, Concepts & Approaches 12 (exactly 5 of them `group="irp"` on the passage) ·
International History & Chronology 10 · Strategic Studies, Conflict & Security 10 ·
UN, International Organisations & Global Governance 10 · India's Foreign Policy & Bilateral Relations 12 · South Asia 8 ·
Southeast Asia & Indo-Pacific 8 · West Asia 7 · Africa 5 · Europe, Russia & Former Soviet Region 6 · Americas 4 ·
Thinkers, Books & Authors 4 · Contemporary International Developments 4

## Difficulty and format mix (match day2.py)

- Paper II: ≈ 12 match-the-list, ≈ 18 multi-statement/chronology (`stm`), ≈ 8 Statement I/II, ≈ 5 Assertion–Reason, 5 passage, rest single-answer.
- Paper I: ≈ 6 match, ≈ 10 `stm`, ≈ 3 SI/AR, passage 5, DI 5, rest single.
- Distractors must be NEAR-MISSES: in match questions wrong codes differ from the right one by swapping 2 pairs; in `stm`
  combinations include the "one extra statement" and "one missing statement" traps; in chronology swap one adjacent pair;
  single-answer options are same-category look-alikes (same era, same author school, adjacent years, sibling treaties).
- Include at least one subtly false statement in most `stm` questions (wrong year, wrong country, wrong author, wrong HQ).
- Vary which option index is correct (the app shuffles anyway, but keep it balanced).

## Accuracy rules (most important)

1. ONLY use facts you are highly confident of. If unsure of a date/name, choose a different fact. No guessing.
2. Avoid facts that changed recently or are contested; avoid events after mid-2025. For "Contemporary" use well-established 2022–2025 events only.
3. Every question must have exactly ONE defensible answer. No "all of the above / none of the above / both", no options that refer to other options.
4. Chronology items must have clearly distinct, well-known dates (no same-year pairs).
5. Explanations (1–3 sentences) must state the correct answer AND why the main trap is wrong. Every explanation > 40 characters.
6. DI and maths: compute answers exactly; make sure only one option is correct and the "obvious wrong method" appears as a distractor.
7. All questions ORIGINAL (do not copy NTA/past-paper text). Do not reuse any question already in `tools/day2.py` or `data/day1.json`.
8. Use plain ASCII-friendly text; curly quotes and en dashes are fine. No markdown inside strings.

## Topic slices per day (to keep the seven days different — stay mainly inside YOUR slice for each area)

| Area | Day 3 (6 Dec) | Day 4 (7 Dec) | Day 5 (8 Dec) | Day 6 (9 Dec) | Day 7 (10 Dec) | Day 8 (11 Dec) | Day 9 (12 Dec) |
|---|---|---|---|---|---|---|---|
| Teaching | teaching-learning process, maxims of teaching | learner characteristics (Piaget, Vygotsky, adolescence) | factors affecting teaching, classroom management | methods: lecture, seminar, tutorial, case, simulation | ICT-based support: flipped, blended, MOOCs pedagogy | evaluation systems: CBCS, grading, CCE, choice-based | models of teaching (Joyce & Weil, Glaser, Ausubel) |
| Research | types: fundamental/applied/action/evaluation | hypothesis, variables, operationalisation | sampling & sampling error | tools: questionnaire, interview, scales (Likert, Thurstone, Guttman) | data analysis: parametric vs non-parametric tests | research writing, thesis structure, APA/MLA/Chicago | ethics, IPR, plagiarism, UGC-CARE, Shodhganga |
| Comprehension passage theme | deliberative democracy | climate adaptation in cities | digital surveillance & privacy | indigenous knowledge systems | urbanisation & informal work | public health equity | history & philosophy of science |
| Communication | verbal vs non-verbal | barriers & noise | mass media characteristics | classroom communication | 7 Cs, effective communication | group & intercultural communication | theories: agenda-setting, two-step flow, uses & gratifications |
| Mathematical Reasoning | percentages, profit & loss | ratio, mixtures, ages | time, speed, distance | number & letter series | averages, simple & compound interest | time & work, pipes | number system, LCM/HCF, counting |
| Logical Reasoning | syllogism & Venn | Indian logic: pramanas | analogy & classification | propositions & square of opposition | deductive vs inductive, informal fallacies | Indian logic: anumana, hetvabhasa, vyapti | blood relations, direction, coding |
| DI dataset | bar-chart-style table of exports | state-wise literacy % table | budget allocation shares | multi-year enrolment by gender | production & sales of 4 firms | survey responses (counts & %) | population growth & density |
| ICT | abbreviations & terminology | number systems & memory units | internet, email, browsers | Indian digital initiatives (SWAYAM, NDL, DIKSHA, e-PG Pathshala, NPTEL) | cyber security & threats | software, OS, file formats | networking, cloud, AI basics |
| Environment | pollution & pollutants (PM2.5, AQI) | natural hazards & disasters | global conferences (Stockholm 1972 → Rio 1992 → Rio+20) | Indian environmental laws & NGT | energy (renewables, India's targets) | climate science (IPCC, GWP, carbon sinks) | SDGs, human–environment interaction |
| Higher Education | ancient & medieval centres of learning | post-independence commissions & policies | regulators: UGC, AICTE, NAAC, NIRF, NMC, BCI, NCTE | NEP 2020 details | value education, constitutional provisions on education | university governance: central/state/deemed/private | open & distance learning (IGNOU, NIOS, SWAYAM) |
| IR Theories | classical realism (Morgenthau's six principles, Carr, Niebuhr) | liberalism, idealism, functionalism (Mitrany), neofunctionalism (Haas) | Marxism, dependency, critical theory (Cox, Linklater, Frankfurt School) | post-structuralism & postcolonialism (Ashley, Walker, Der Derian, Spivak, Chakrabarty) | IPE, green theory, feminist IR (Strange, Tickner) | foreign-policy analysis (Allison's models, Snyder, Rosenau, Jervis, groupthink) | power (Dahl, Lukes, Nye), sovereignty (Krasner), balance of power, systems theory (Kaplan) |
| History & Chronology | Concert of Europe, Bismarck's alliances (1815–1914) | WWI and the peace settlements | interwar years & WWII conferences | early Cold War 1945–62 | détente era (SALT, Ostpolitik, Helsinki) | end of Cold War 1979–91 | decolonisation & NAM summits |
| Strategic | classical strategists (Sun Tzu, Kautilya, Clausewitz) | nuclear strategy (Brodie, Wohlstetter, Kahn) | arms-control treaties | terrorism & counter-terrorism (UN conventions, definitions) | non-traditional & human security (energy, water, cyber) | conflict resolution & peacebuilding (Galtung, Lederach, Burton) | geopolitics (Mackinder, Spykman, Haushofer, Ratzel) |
| UN & Global Governance | UN Charter articles & organs | Secretaries-General & peacekeeping history | specialised agencies & HQs | Bretton Woods, WTO, G7/G20 | human rights regime (UDHR, covenants, conventions) | international law (ICJ Art. 38, VCLT 1969, landmark ICJ cases) | UN reform, UNFCCC & environmental governance |
| India's FP | Nehru era, NAM, Panchsheel | India–US | India–Russia | India–China | India–Pakistan | India in multilateral forums (UN, G20, BRICS, SCO, IBSA) | diaspora, economic diplomacy, Gulf & Africa |
| South Asia | Pakistan | Bangladesh | Sri Lanka | Nepal | Bhutan & Maldives | Afghanistan | SAARC/BIMSTEC & river-water issues |
| SE Asia & Indo-Pacific | ASEAN institutions | South China Sea | Japan & the Koreas | China's foreign policy (BRI etc.) | Indo-Pacific strategies (FOIP, AOIP 2019, US) | Myanmar, Indonesia, Vietnam | Australia & Pacific islands |
| West Asia | Arab–Israeli conflict | Iran | Gulf & GCC | Iraq & Syria | Turkey | India–West Asia | energy & OPEC |
| Africa | decolonisation | AU institutions | conflicts (Rwanda, Darfur, DRC) | regional economic communities (ECOWAS, SADC, EAC) | India–Africa | apartheid & South Africa | China in Africa, Horn of Africa |
| Europe & Russia | European integration milestones | EU institutions | Russia's foreign policy | Central Asia | NATO enlargement | Ukraine, Georgia, Caucasus | OSCE, Council of Europe, ECHR |
| Americas | US foreign-policy doctrines | Latin American regionalism | Cuba | Canada, Mexico, USMCA | US–China | Brazil | Latin American thought (Prebisch, ECLA, Cardoso) |
| Thinkers & books | realists | liberals & institutionalists | Marxists & critical theorists | post-colonial & post-structural authors | Indian strategic thinkers & IR scholars | strategists & geopoliticians | historians of IR & English School |
| Contemporary (2022–mid-2025 only) | G20 & BRICS developments | climate COPs | wars & ceasefires (only well-established facts) | new groupings & corridors (I2U2, IMEC, Quad) | India's diplomatic initiatives | elections/leadership changes in major powers | technology & global governance (AI summits, space) |

## Self-check before finishing
Run from the repo root:
```bash
python3 -I -c "import sys; sys.path.insert(0,'tools'); import dayN as d; from collections import Counter; print(len(d.P1.qs), len(d.P2.qs)); print(Counter(q['section'] for q in d.P1.qs)); print(Counter(q['section'] for q in d.P2.qs))"
```
Counts must match exactly. Then re-read every question once more for factual accuracy and exactly-one-correct-answer.
