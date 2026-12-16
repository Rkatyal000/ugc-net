"""Audit the question banks: compare Day 2 with Day 1 and earlier versions, then run integrity checks on every day.

Usage:  python3 tools/audit.py            (run from the repo root)
"""
import json, re, subprocess, difflib, sys
from collections import Counter
from math import gcd
sys.path.insert(0, "tools")
import blueprint as BP

def load_js(text):
    i = min(x for x in (text.find("["), text.find("{")) if x >= 0)
    data = json.loads(text[i:text.rstrip().rstrip(";").rfind("]" if text[i] == "[" else "}") + 1])
    return {t["id"]: t["papers"] for t in data} if isinstance(data, list) else {"day1": data}

def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower())
def text(q): return q["q"] + " " + " ".join(t for _, t in q.get("items", [])) + " " + " ".join(q.get("lists", {}).get("left", []))

cur = load_js(open("questions.js").read())
old = load_js(subprocess.check_output(["git", "show", "be59f19:questions.js"], text=True))["day1"]
fails = []
def check(ok, msg):
    print(("  PASS  " if ok else "  FAIL  ") + msg)
    if not ok: fails.append(msg)

print("=" * 78 + "\n1. CROSS-DAY REPEATS (all days, all papers)\n" + "=" * 78)
days = list(cur)
pool = []
for d in days:
    for pid in ("paper1", "paper2"):
        for q in cur[d][pid]["questions"]:
            pool.append((d, pid, q["n"], norm(text(q)), q))
exact, near = [], []
for i in range(len(pool)):
    for j in range(i + 1, len(pool)):
        a_, b_ = pool[i], pool[j]
        if a_[0] == b_[0] or a_[1] != b_[1]: continue
        if a_[3] == b_[3] and a_[4]["options"] == b_[4]["options"]: exact.append((a_[:3], b_[:3])); continue
        if abs(len(a_[3]) - len(b_[3])) > 60: continue
        sm = difflib.SequenceMatcher(None, a_[3], b_[3])
        if sm.quick_ratio() >= 0.9 and sm.ratio() >= 0.9: near.append((round(sm.ratio(), 2), a_[:3], b_[:3], a_[4]["q"][:70]))
check(not exact, f"no question repeated verbatim across days ({len(exact)} found)")
print(f"  INFO  {len(near)} near-identical stems across days (>=0.90 similarity)")
for x in near[:40]: print("        ", x)
for day in days:
    print("\n" + "=" * 78 + f"\n2. INTEGRITY CHECKS · {day.upper()}\n" + "=" * 78)
    for pid, bp in (("paper1", BP.PAPER1), ("paper2", BP.PAPER2)):
        P = cur[day][pid]; qs = P["questions"]
        print(f"\n{P['title']}")
        check(len(qs) == (50 if pid == "paper1" else 100), f"{len(qs)} questions")
        check([q["n"] for q in qs] == list(range(1, len(qs) + 1)), "numbering 1..N")
        if day.startswith("pyq-"):
            import pyqformat as PF
            allowed = PF.PAPER1_AREAS if pid == "paper1" else PF.PAPER2_AREAS
            check(all(q["section"] in allowed for q in qs), "real paper: every question tagged with a known area")
            check([q["nta_n"] for q in qs] == list(range(1, 51) if pid == "paper1" else range(51, 151)), "real paper: NTA question order kept")
        else:
            counts = [sum(q["section"] == a for q in qs) for a, _ in bp]
            check(counts == BP.EXPECTED[pid], f"blueprint area counts {counts}")
        dup_ok = [q for q in qs if len({" ".join(o.lower().split()) for o in q["options"]}) < 4]
        key_dup = lambda q: sum(" ".join(o.lower().split()) == " ".join(q["options"][q["answer"]].lower().split()) for o in q["options"]) > 1
        check(all(len(q["options"]) == 4 for q in qs) and all(day.startswith("pyq-") and (q.get("dropped") or not key_dup(q) or q.get("accept")) for q in dup_ok),
              "4 distinct options each" + (f" (NTA printed duplicate options in Q{[q['nta_n'] for q in dup_ok]}, handled by its key)" if dup_ok else ""))
        check(all(0 <= q["answer"] <= 3 for q in qs), "valid answer index")
        check(all(len(q["explanation"]) > 15 for q in qs), "every question explained")
        dup = [k for k, v in Counter(norm(text(q)) + "|" + "|".join(q["options"]) for q in qs).items() if v > 1]
        check(not dup, "no duplicate questions")
        bad = [q["n"] for q in qs if not q.get("fixed") and re.search(r"\b(all|none|both|neither)\b[^.]*\b(above|below|these|options?)\b|option \(?[1-4]\)?\b", " ".join(q["options"]), re.I)]
        check(not bad, "options are shuffle-safe" + (f" {bad}" if bad else ""))
        for q in qs:
            if q.get("lists"):
                L = q["lists"]; n = len(L["left"])
                ok = len(L["right"]) == n and all(re.fullmatch(r"([A-D]-(I|II|III|IV), ){%d}[A-D]-(I|II|III|IV)" % (n - 1), o) for o in q["options"])
                ok = ok and all(sorted(x.split("-")[1] for x in o.split(", ")) == sorted(["I", "II", "III", "IV"][:n]) for o in q["options"])
                if not ok:
                    if day.startswith("pyq-") and not re.fullmatch(r"([A-D]-(I|II|III|IV), ){%d}[A-D]-(I|II|III|IV)" % (n - 1), q["options"][q["answer"]]) is None:
                        print(f"  INFO  {day} Q{q['nta_n']}: NTA printed a malformed code in a wrong option (kept verbatim)")
                    else:
                        check(False, f"{day} match Q{q.get('nta_n', q['n'])} codes malformed")
        check(True, f"formats: " + str(dict(Counter('match' if q.get('lists') else 'statements' if q.get('items') else 'passage/table' if q.get('group') else 'single' for q in qs))))

print("\n" + "=" * 78 + "\n3. DAY 2 ANSWERS RECOMPUTED FROM DATA\n" + "=" * 78)
p1 = cur["day2"]["paper1"]
ans = lambda q: q["options"][q["answer"]]
rows = {r[0]: list(map(int, r[1:])) for r in p1["groups"]["di"]["table"]["rows"]}
di = [q for q in p1["questions"] if q.get("group") == "di"]
tot = [sum(v[i] for v in rows.values()) for i in range(4)]
inc = [(tot[i] - tot[i - 1]) / tot[i - 1] for i in (1, 2, 3)]
check(ans(di[0]) == str(2022 + inc.index(max(inc))), f"highest YoY total growth year (totals {tot})")
check(ans(di[1]) == f"{round(rows['Digital'][3] / tot[3] * 100)}%", "Digital share of 2024")
check(ans(di[2]) == f"{round(((rows['Digital'][3] / rows['Digital'][0]) ** (1 / 3) - 1) * 100)}%", "Digital CAGR 2021→24")
gap = {k: abs(v[3] - sum(v) / 4) for k, v in rows.items()}
check(ans(di[3]) == min(gap, key=gap.get), "division closest to its own average")
a, b = rows["Training"][1], rows["Journals"][1]; g = gcd(a, b)
check(ans(di[4]) == f"{a // g} : {b // g}", "Training : Journals 2022")
m = {q["q"][:30]: q for q in p1["questions"] if q["section"] == "Mathematical Reasoning"}
get = lambda k: ans(next(q for kk, q in m.items() if kk.startswith(k)))
check(get("A sum of money doubles") == "15 years", "SI doubling → four times = 15 years")
check(get("Two successive discounts") == f"{round((1 - .8 * .9) * 100)}%", "20% then 10% = 28%")
work = 1 - 4 * (1 / 12 + 1 / 18)
check(get("A can complete") == str(round(work * 18)), "A+B 4 days then B alone = 8")
check(get("Find the next term") == str(31 + 25), "1,2,6,15,31 → 56")
check(get("The average of five") == str(23 * 31), "23 × 31 = 713")
lr = {q["q"][:25]: q for q in p1["questions"] if q["section"] == "Logical Reasoning"}
code = lambda w: "".join(chr((ord(c) - 64) % 26 + 65) for c in w)[::-1]
check(code("TEACH") == "IDBFU" and ans(next(q for k, q in lr.items() if k.startswith("In a certain code"))) == code("LEARN"), "TEACH→IDBFU rule gives LEARN→" + code("LEARN"))
print("\n" + ("ALL CHECKS PASSED" if not fails else f"{len(fails)} CHECK(S) FAILED"))
sys.exit(1 if fails else 0)
