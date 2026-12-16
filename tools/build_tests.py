"""Build questions.js (window.TESTS) from the frozen Day 1 bank and the Day 2 source.

Usage:  python3 tools/build_tests.py
Day 1 (4 Dec 2026) is frozen in data/day1.json — never regenerate it.
Day 2 (5 Dec 2026) comes from tools/day2.py and must satisfy the syllabus blueprint counts.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import blueprint as BP

PAPER_MINUTES = {"paper1": 90, "paper2": 90}   # 90 + 90 = 180 minutes for the full test

AREAS = {"paper1": [a for a, _ in BP.PAPER1], "paper2": [a for a, _ in BP.PAPER2]}

def finish(qs, pid):
    order = AREAS[pid]
    qs = sorted(qs, key=lambda q: order.index(q["section"]))          # area order (stable)
    counts = [sum(q["section"] == a for q in qs) for a in order]
    assert counts == BP.EXPECTED[pid], f"day2 {pid} counts {counts} != {BP.EXPECTED[pid]}"
    seen = set()
    for i, q in enumerate(qs, 1):
        q["n"] = i
        key = json.dumps([q["q"], q.get("items"), q.get("lists"), q["options"]], ensure_ascii=False)
        assert key not in seen, f"duplicate question {q['q'][:60]}"
        seen.add(key)
    return [{"n": q["n"], **{k: v for k, v in q.items() if k != "n"}} for q in qs]

day1 = json.load(open(os.path.join(ROOT, "data", "day1.json")))

def paper_set(mod):
    return {
        "paper1": {"id": "paper1", "title": "Paper I", "subtitle": "General Paper on Teaching & Research Aptitude",
                   "minutes": PAPER_MINUTES["paper1"], "marksPerQ": 2, "groups": mod.GROUPS1, "questions": finish(mod.P1.qs, "paper1")},
        "paper2": {"id": "paper2", "title": "Paper II", "subtitle": "Code 90 — Political Science incl. International Relations",
                   "minutes": PAPER_MINUTES["paper2"], "marksPerQ": 2, "groups": mod.GROUPS2, "questions": finish(mod.P2.qs, "paper2")},
    }

HARD_BLURB = "NTA-style hard paper: match the lists, multi-statement, assertion–reason and chronology questions with close distractors."
# Day N is dated 3 Dec + N (Day 2 = 5 Dec … Day 9 = 12 Dec). Days 3–9 are added when tools/dayN.py exists.
tests = []
for n in range(9, 1, -1):
    path = os.path.join(HERE, f"day{n}.py")
    if not os.path.exists(path):
        continue
    mod = __import__(f"day{n}")
    tests.append({"id": f"day{n}", "day": n, "date": f"2026-12-{3 + n:02d}", "label": f"Day {n}", "level": "Hard",
                  "blurb": HARD_BLURB, "papers": paper_set(mod)})
tests.append({"id": "day1", "day": 1, "date": "2026-12-04", "label": "Day 1", "level": "Moderate",
              "blurb": "Fresh Full Practice Mock aligned to the syllabus blueprint.", "papers": day1})

# ---- real previous-year papers (tools/pyq_YYYY_MM_DD.py + data/pyq/pyq-YYYY-MM-DD.key.json) ----
import datetime, glob, re
ORDER_DEP = re.compile(r"\b(all|none|both|neither)\b[^.]*\b(above|below|these|those|of them|options?)\b|^\s*(both|neither)\b|\b(1|2|3|A|B|C) (and|&) (2|3|4|B|C|D)\b(?!.*only)", re.I)
def pyq_paper(mod, pid, key, review):
    P = getattr(mod, "P1" if pid == "paper1" else "P2")
    qs = sorted(P.qs, key=lambda q: q["nta_n"])
    lo, hi = (1, 50) if pid == "paper1" else (51, 150)
    assert [q["nta_n"] for q in qs] == list(range(lo, hi + 1)), f"{mod.__name__} {pid}: NTA numbers must be {lo}..{hi}"
    out = []
    for i, q in enumerate(qs, 1):
        k = key.get(q["qid"])
        assert k, f"{mod.__name__} Q{q['nta_n']}: Question Id {q['qid']} not in the official key"
        opts = [re.sub(r"\b([A-E])\s*-\s*([IVX]+)\b", r"\1-\2", o) if re.fullmatch(r"[\sA-E\-IVX,()]+", o) else o for o in q["options"]]
        d = {"n": i, "nta_n": q["nta_n"], "qid": q["qid"], "section": q["section"], "q": q["q"], "options": opts}
        # options that refer to other options ("All of the above", "None of these", "Both 1 and 2") keep NTA's order
        if any(ORDER_DEP.search(o) for o in opts): d["fixed"] = True
        for f in ("items", "lists", "group", "option_ids"):
            if q.get(f): d[f] = q[f]
        if k.startswith("opt:"):                     # key gives the correct OPTION ID → map to its position
            assert q.get("option_ids"), f"{mod.__name__} Q{q['nta_n']}: key uses option IDs but the question has no option_ids"
            assert k[4:] in q["option_ids"], f"{mod.__name__} Q{q['nta_n']}: correct option ID {k[4:]} not among {q['option_ids']}"
            k = str(q["option_ids"].index(k[4:]) + 1)
        if k == "D":
            d["answer"], d["dropped"] = q["mine"] - 1, True
        else:
            opts = [int(x) - 1 for x in k.split(",")]
            d["answer"] = opts[0]
            # NTA sometimes printed the keyed option twice: a student cannot tell identical texts apart, so accept both
            same = [j for j in range(4) if j not in opts and " ".join(d["options"][j].lower().split()) == " ".join(d["options"][opts[0]].lower().split())]
            opts = opts + same
            if len(opts) > 1: d["accept"] = opts[1:]
            if q["mine"] - 1 not in opts:
                review.append({"nta_n": q["nta_n"], "qid": q["qid"], "official": k, "solver": q["mine"], "q": q["q"][:120]})
        d["explanation"] = q["explanation"]
        out.append(d)
    return out

for path in sorted(glob.glob(os.path.join(HERE, "pyq_*.py")), reverse=True):
    modname = os.path.basename(path)[:-3]
    if modname == "pyqformat": continue
    mod = __import__(modname)
    m = mod.META
    tid = "pyq-" + m["date"]
    keyfile = json.load(open(os.path.join(ROOT, "data", "pyq", f"{tid}.key.json")))
    review = []
    papers = {pid: {"id": pid, "title": "Paper I" if pid == "paper1" else "Paper II",
                    "subtitle": "General Paper on Teaching & Research Aptitude" if pid == "paper1" else "Code 90 — Politics including International Relations",
                    "minutes": PAPER_MINUTES[pid], "marksPerQ": 2,
                    "groups": getattr(mod, "GROUPS1" if pid == "paper1" else "GROUPS2", {}),
                    "questions": pyq_paper(mod, pid, keyfile["key"], review)} for pid in ("paper1", "paper2")}
    dt = datetime.date.fromisoformat(m["date"])
    date_text = f"{dt.day} {dt.strftime('%B %Y')}"
    tests.append({"id": tid, "kind": "pyq", "date": m["date"], "label": f"PYQ · {dt.day} {dt.strftime('%b %Y')} ({m['shift']})",
                  "level": "Real paper",
                  "blurb": f"The exact NTA paper held on {date_text}, {m['shift']}. Answers from NTA's official final answer key.",
                  "exam": {"exam": m["exam"], "date": m["date"], "dateText": date_text, "shift": m["shift"],
                           "sourcePdf": m["source_pdf"], "keyUrl": keyfile["source"], "keyHeader": keyfile.get("header", "")},
                  "papers": papers})
    json.dump(review, open(os.path.join(ROOT, "data", "pyq", f"{tid}.review.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{tid}: {sum(len(p['questions']) for p in papers.values())} questions; solver disagrees with official key on {len(review)}")

for t in tests:                                    # same timing everywhere, including frozen Day 1
    for pid, p in t["papers"].items():
        p["minutes"] = PAPER_MINUTES[pid]

with open(os.path.join(ROOT, "questions.js"), "w") as f:
    f.write("// Generated by tools/build_tests.py. Day 1 = data/day1.json (frozen); Day N = tools/dayN.py. Do not edit by hand.\n")
    f.write("window.TESTS = " + json.dumps(tests, ensure_ascii=False, indent=1) + ";\n")
print("ok", {t["id"]: {p: len(v["questions"]) for p, v in t["papers"].items()} for t in tests})
