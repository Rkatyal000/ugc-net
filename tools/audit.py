"""Audit the question bank: compare versions from git history and run integrity checks.

Usage:  python3 tools/audit.py            (run from the repo root)
"""
import json, re, subprocess, difflib, sys
from collections import Counter

def load_js(text):
    return json.loads(text[text.index("{"):text.rindex("}") + 1])

def at(rev):
    return load_js(subprocess.check_output(["git", "show", f"{rev}:questions.js"], text=True))

def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower())

VERSIONS = [("Original paper (24 Nov)", "be59f19"), ("Fresh Mock as-is (3 Dec)", "288fa68"), ("Current: syllabus blueprint", "HEAD")]
banks = {name: at(rev) for name, rev in VERSIONS}
cur = banks["Current: syllabus blueprint"]

print("=" * 78, "\n1. HOW THE CURRENT PAPER DIFFERS FROM EARLIER VERSIONS\n" + "=" * 78)
for pid in ("paper1", "paper2"):
    cq = cur[pid]["questions"]
    print(f"\n{cur[pid]['title']} ({len(cq)} questions)")
    for name, _ in VERSIONS[:-1]:
        oq = [norm(q["q"]) for q in banks[name][pid]["questions"]]
        same = near = 0
        for q in cq:
            r = max(difflib.SequenceMatcher(None, o, norm(q["q"])).ratio() for o in oq)
            same += r == 1.0
            near += 0.75 <= r < 1.0
        print(f"  vs {name:28s}: identical {same:3d} | very similar {near:3d} | different {len(cq) - same - near:3d}")
    src = Counter("from Fresh Mock PDF" if q.get("src") else "newly written" for q in cq)
    print("  origin:", dict(src))

print("\n" + "=" * 78, "\n2. SECTION STRUCTURE (earlier vs now)\n" + "=" * 78)
for pid in ("paper1", "paper2"):
    for name, _ in VERSIONS:
        c = Counter(q["section"] for q in banks[name][pid]["questions"])
        print(f"\n{banks[name][pid]['title']} · {name}: {len(c)} sections")
        print("   " + " | ".join(f"{k} {v}" for k, v in c.items()))

print("\n" + "=" * 78, "\n3. INTEGRITY CHECKS ON THE CURRENT PAPER\n" + "=" * 78)
sys.path.insert(0, "tools")
import blueprint as BP
fails = []
def check(ok, msg):
    print(("  PASS  " if ok else "  FAIL  ") + msg)
    if not ok: fails.append(msg)

for pid, bp in (("paper1", BP.PAPER1), ("paper2", BP.PAPER2)):
    P = cur[pid]; qs = P["questions"]
    print(f"\n{P['title']}")
    check(len(qs) == (50 if pid == "paper1" else 100), f"{len(qs)} questions")
    check([q["n"] for q in qs] == list(range(1, len(qs) + 1)), "question numbers are 1..N with no gaps")
    counts = [sum(q["section"] == a for q in qs) for a, _ in bp]
    check(counts == BP.EXPECTED[pid], f"area counts match the syllabus blueprint {counts}")
    check(all(len(q["options"]) == 4 for q in qs), "every question has 4 options")
    check(all(len(set(map(norm, q["options"]))) == 4 for q in qs), "no duplicate options within a question")
    check(all(0 <= q["answer"] <= 3 for q in qs), "every answer index is valid")
    check(all(len(q["explanation"]) > 15 for q in qs), "every question has an explanation")
    check(all(len(q["q"]) > 8 for q in qs), "no empty or truncated question text")
    dup = [k for k, v in Counter(norm(q["q"]) for q in qs).items() if v > 1]
    check(not dup, "no duplicate questions within the paper" + (f" {dup}" if dup else ""))
    bad = [q["n"] for q in qs if re.search(r"\b(all|none|both) of the (above|options)\b|option \(?[1-4a-d]\)?\b", " ".join(q["options"]), re.I)]
    check(not bad, "no option depends on option order, so shuffling is safe" + (f" {bad}" if bad else ""))
    groups = Counter(q.get("group") for q in qs if q.get("group"))
    check(all(g in P["groups"] for g in groups), f"passage/table sets present: {dict(groups) or 'none'}")
    # every kept PDF question still carries the PDF's answer and wording
    pdf = {q["n"]: q for q in banks["Fresh Mock as-is (3 Dec)"][pid]["questions"]}
    kept = [q for q in qs if q.get("src")]
    check(all(pdf[q["src"]]["q"] == q["q"] and pdf[q["src"]]["options"] == q["options"] and pdf[q["src"]]["answer"] == q["answer"] for q in kept),
          f"all {len(kept)} kept PDF questions are unchanged (text, options, answer)")
    print("  answer spread in source order (A/B/C/D):", [sum(q['answer'] == i for q in qs) for i in range(4)], "(the app shuffles options)")

# recompute the data-interpretation answers from the table itself
print("\nData-interpretation answers recomputed from the table")
rows = {r[0]: list(map(int, r[1:])) for r in BP.DI_TABLE["table"]["rows"]}
di = [q for q in cur["paper1"]["questions"] if q.get("group") == "di"]
ans = lambda q: q["options"][q["answer"]]
total23 = sum(v[2] for v in rows.values()) * 100
check(ans(di[0]) == f"{total23:,}", f"2023 total = {total23:,}")
growth = {k: (v[2] - v[0]) / v[0] for k, v in rows.items()}
best = max(growth, key=growth.get)
check(ans(di[1]) == best and sorted(growth.values())[-1] > sorted(growth.values())[-2], f"highest % rise = {best} (unique)")
fell = [k for k, v in rows.items() if v[1] < v[0] or v[2] < v[1]]
check(fell == [ans(di[2])], f"only university that fell = {fell}")
avg = sum(rows['Q']) / 3 * 100
check(ans(di[3]) == f"{avg:,.0f}", f"average for Q = {avg:,.0f}")
from math import gcd
a, b = rows['P'][1], rows['T'][1]; g = gcd(a, b)
check(ans(di[4]) == f"{a//g} : {b//g}", f"P : T in 2022 = {a//g} : {b//g}")

print("\nMathematical-reasoning answers recomputed")
m = {q["src"]: q for q in cur["paper1"]["questions"] if q["section"] == "Mathematical Reasoning"}
check(ans(m[10]) == "48", "3, 8, 15, 24, 35 → 48 (n²−1)")
check(ans(m[11]) == str(int(24 * .25 + 16 * .5)), "debate participants = 14")
check(ans(m[12]) == str(96 // 12 * 7), "larger of 5:7 summing to 96 = 56")
check(ans(m[13]) == "4% decrease", "+20% then −20% = 4% decrease")
check(ans(m[15]) == str(int(sum([4, 7, 9, 10, 15]) / 5)), "mean of 4,7,9,10,15 = 9")

print("\n" + ("ALL CHECKS PASSED" if not fails else f"{len(fails)} CHECK(S) FAILED"))
sys.exit(1 if fails else 0)
