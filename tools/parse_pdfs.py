"""Parse the UGC-NET "Fresh Full Practice Mock" papers (text extracted from the PDFs) into questions.js.

Usage:  python3 tools/parse_pdfs.py paper1.txt paper2.txt questions.js

Format handled: "Q12. question" / "(1) option" ... "(4) option" / "Answer key" with "12. 3" lines /
"Answer explanations" with "Q12 — Option 3: <option text>. <explanation>".
P1_SECTIONS/P2_SECTIONS below only validate the PDF parse; the final paper layout (areas, counts,
supplementary questions) comes from tools/blueprint.py.
"""
import json, re, sys

def r(a, b): return list(range(a, b + 1))

P1_SECTIONS = {
    "Teaching Aptitude": [1, 2, 28, 29, 50],
    "Research Aptitude": [3, 4, 5, 30, 31, 33, 34, 40, 41, 44, 45, 47, 48],
    "Comprehension & Communication": [6, 7, 8, 35, 46],
    "Reasoning & Mathematics": r(9, 13) + [38, 39],
    "Data Interpretation": [14, 15, 32, 49],
    "ICT": r(16, 19) + [36, 37, 43],
    "People, Development & Environment": r(20, 25),
    "Higher Education System": [26, 27, 42],
}
P2_SECTIONS = {
    "IR Theories & Concepts": r(1, 10) + r(77, 82) + [88],
    "International History & Chronology": r(11, 20),
    "Books, Authors & Thinkers": r(21, 30),
    "Strategic & Security Studies": r(31, 38) + [87, 89, 90],
    "UN & Global Governance": r(39, 48) + r(83, 86) + [91, 92, 93, 96, 97, 100],
    "India's Foreign Policy": r(55, 60) + [75, 94, 98, 99],
    "South & Southeast Asia, Indo-Pacific": [50, 51, 53, 54, 61, 62, 76, 95],
    "West Asia & Africa": [49, 52, 63, 64, 65, 66, 74],
    "Europe, Russia & Americas": r(67, 73),
}

NOISE = re.compile(r"^(Original UGC-NET practice material.*|Page \d+)$")

def clean(text):
    return [s.strip().replace("*", "") for s in text.splitlines()
            if s.strip() and not NOISE.match(s.strip())]

def parse(path, sections, n):
    lines = clean(open(path).read())
    qstart = next(i for i, s in enumerate(lines) if s.startswith("Q1. "))
    kstart = lines.index("Answer key")
    estart = lines.index("Answer explanations")
    qs, cur, field = {}, None, None
    for s in lines[qstart:kstart]:
        m = re.match(r"Q(\d+)\.\s*(.*)", s)
        o = re.match(r"\(([1-4])\)\s*(.*)", s)
        if m:
            cur = {"n": int(m.group(1)), "q": m.group(2), "opts": {}}
            qs[cur["n"]] = cur; field = "q"
        elif o and cur is not None:
            field = int(o.group(1)); cur["opts"][field] = o.group(2)
        elif cur is not None:  # wrapped line
            if field == "q": cur["q"] += " " + s
            else: cur["opts"][field] += " " + s
    key = {}
    for s in lines[kstart + 1:estart]:
        m = re.fullmatch(r"(\d+)\.\s*([1-4])", s)
        if m: key[int(m.group(1))] = int(m.group(2))
    expl, cur = {}, None
    for s in lines[estart + 1:]:
        if s.startswith("Performance review sheet"): break
        m = re.match(r"Q(\d+)\s*—\s*Option\s*([1-4]):\s*(.*)", s)
        if m:
            cur = int(m.group(1)); expl[cur] = m.group(3)
            if key[cur] != int(m.group(2)): sys.exit(f"{path}: key mismatch Q{cur}")
        elif cur is not None:
            expl[cur] += " " + s
    sec_of = {q: name for name, qn in sections.items() for q in qn}
    assert sorted(sec_of) == r(1, n), "section map must cover every question exactly once"
    assert sum(len(v) for v in sections.values()) == n, "a question is in two sections"
    assert len(qs) == n and len(key) == n and len(expl) == n, (len(qs), len(key), len(expl))
    res = []
    for i in r(1, n):
        q = qs[i]
        assert sorted(q["opts"]) == [1, 2, 3, 4], f"Q{i} options"
        opts = [q["opts"][k] for k in (1, 2, 3, 4)]
        ans = key[i] - 1
        e = expl[i].strip()
        # explanations restate the correct option first ("<option text>. <why>"); keep only the why
        if e.startswith(opts[ans]):
            rest = e[len(opts[ans]):].lstrip(". ").strip()
            e = rest or e
        res.append({"n": i, "section": sec_of[i], "q": q["q"], "options": opts, "answer": ans, "explanation": e})
    return res

def assemble(parsed, blueprint, expected, pid):
    """Order questions by syllabus area; keep the listed PDF questions and add the supplementary ones."""
    by_n = {q["n"]: q for q in parsed}
    out, used = [], set()
    for area, spec in blueprint:
        for n in spec.get("src", []):
            assert n not in used, f"{pid}: PDF Q{n} used twice"
            used.add(n)
            q = dict(by_n[n]); q["src"] = n; q["section"] = area
            out.append(q)
        for (text, opts, ans, expl, group) in spec.get("extra", []):
            assert len(opts) == 4 and len(set(opts)) == 4 and 0 <= ans <= 3, text
            q = {"src": None, "section": area, "q": text, "options": opts, "answer": ans, "explanation": expl}
            if group: q["group"] = group
            out.append(q)
    counts = [sum(1 for q in out if q["section"] == area) for area, _ in blueprint]
    assert counts == expected, f"{pid} blueprint counts {counts} != {expected}"
    for i, q in enumerate(out, 1):
        q["n"] = i
    return [{k: q[k] for k in ("n", "src", "section", "group", "q", "options", "answer", "explanation") if k in q} for q in out]

sys.path.insert(0, __import__("os").path.dirname(__file__))
import blueprint as BP

p1 = assemble(parse(sys.argv[1], P1_SECTIONS, 50), BP.PAPER1, BP.EXPECTED["paper1"], "paper1")
p2 = assemble(parse(sys.argv[2], P2_SECTIONS, 100), BP.PAPER2, BP.EXPECTED["paper2"], "paper2")
MOCK = "Fresh Full Practice Mock"
data = {
    "paper1": {"id": "paper1", "mock": MOCK, "title": "Paper I", "subtitle": "General Paper on Teaching & Research Aptitude",
               "minutes": 60, "marksPerQ": 2, "groups": BP.GROUPS, "questions": p1},
    "paper2": {"id": "paper2", "mock": MOCK, "title": "Paper II", "subtitle": "Code 90 — Political Science incl. International Relations",
               "minutes": 120, "marksPerQ": 2, "groups": {}, "questions": p2},
}
with open(sys.argv[3], "w") as f:
    f.write("// Generated by tools/parse_pdfs.py (+ tools/blueprint.py) from the 'Fresh Full Practice Mock' PDFs. Do not edit by hand.\n")
    f.write("window.PAPERS = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
print("ok", len(p1), len(p2))
