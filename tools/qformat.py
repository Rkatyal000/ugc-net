"""Shared question-format helpers for the day-wise papers (same API as tools/day2.py)."""

SI = ["Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
      "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"]
AR = ["Both (A) and (R) are true and (R) is the correct explanation of (A)",
      "Both (A) and (R) are true but (R) is NOT the correct explanation of (A)",
      "(A) is true but (R) is false", "(A) is false but (R) is true"]
SI_TT, SI_TF, SI_FT = 0, 2, 3
AR_EXPL, AR_NOEXPL, AR_TF = 0, 1, 2


class Paper:
    def __init__(self):
        self.qs = []

    def _add(self, area, q, opts, ans, expl, **kw):
        assert len(opts) == 4 and len(set(opts)) == 4 and 0 <= ans <= 3, q
        d = {"section": area, "q": q, "options": list(opts), "answer": ans, "explanation": expl}
        d.update({k: v for k, v in kw.items() if v is not None})
        self.qs.append(d)

    def mcq(self, area, q, opts, ans, expl, group=None):
        self._add(area, q, opts, ans, expl, group=group)

    def stm(self, area, q, items, opts, ans, expl):
        """Lettered statements A, B, C ... shown under the question."""
        self._add(area, q, opts, ans, expl, items=[[chr(65 + i), t] for i, t in enumerate(items)])

    def si(self, area, s1, s2, ans, expl, q="Given below are two statements:"):
        self._add(area, q, SI, ans, expl, items=[["Statement I", s1], ["Statement II", s2]])

    def ar(self, area, a, r, ans, expl):
        self._add(area, "Given below are two statements, one labelled as Assertion (A) and the other as Reason (R):",
                  AR, ans, expl, items=[["Assertion (A)", a], ["Reason (R)", r]])

    def match(self, area, h1, h2, left, right, opts, ans, expl, q=None):
        self._add(area, q or "Match List-I with List-II and choose the correct answer from the options given below:",
                  opts, ans, expl, lists={"heads": [h1, h2], "left": left, "right": right})
