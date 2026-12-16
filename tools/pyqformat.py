"""Format helpers for REAL previous-year papers (PYQ days).

Unlike the practice days, a PYQ question keeps NTA's exact wording and option ORDER, carries its
NTA Question ID, and takes its answer ONLY from the official NTA final answer key
(data/pyq/<test-id>.key.json). The transcriber's own answer is stored separately as `mine` so the
build can report disagreements.
"""

PAPER1_AREAS = ["Teaching Aptitude", "Research Aptitude", "Comprehension", "Communication", "Mathematical Reasoning",
                "Logical Reasoning", "Data Interpretation", "ICT", "People, Development & Environment", "Higher Education System"]
PAPER2_AREAS = ["Political Theory & Thought", "Comparative Politics & Political Analysis", "Indian Government & Politics",
                "Public Administration & Governance",
                "IR Theories, Concepts & Approaches", "International History & Chronology", "Strategic Studies, Conflict & Security",
                "UN, International Organisations & Global Governance", "India's Foreign Policy & Bilateral Relations", "South Asia",
                "Southeast Asia & Indo-Pacific", "West Asia", "Africa", "Europe, Russia & Former Soviet Region", "Americas",
                "Thinkers, Books & Authors", "Contemporary International Developments"]


class PYQPaper:
    def __init__(self, paper):
        assert paper in ("paper1", "paper2")
        self.paper = paper
        self.areas = PAPER1_AREAS if paper == "paper1" else PAPER2_AREAS
        self.qs = []

    def q(self, n, qid, area, text, options, mine, expl, items=None, lists=None, group=None, option_ids=None):
        """n = NTA question number (1–150), qid = NTA Question Id (string of digits),
        options = the 4 option texts in NTA's order (option 1 first), mine = your own answer 1–4,
        expl = 1–3 sentences explaining the OFFICIAL answer (fill after comparing with the key)."""
        assert area in self.areas, f"Q{n}: unknown area {area!r}"
        assert isinstance(qid, str) and qid.isdigit(), f"Q{n}: qid must be a digit string"
        assert len(options) == 4 and all(isinstance(o, str) and o.strip() for o in options), f"Q{n}: need 4 options"
        assert mine in (1, 2, 3, 4), f"Q{n}: mine must be 1-4"
        assert isinstance(expl, str) and len(expl) > 25, f"Q{n}: explanation too short"
        d = {"nta_n": n, "qid": qid, "section": area, "q": text.strip(), "options": [o.strip() for o in options],
             "mine": mine, "explanation": expl.strip()}
        if items: d["items"] = [[k, t] for k, t in items]
        if lists: d["lists"] = lists
        if group: d["group"] = group
        if option_ids:   # NTA option IDs in option order (needed when the key gives the correct OPTION ID, e.g. Dec 2022 cycle)
            assert len(option_ids) == 4 and all(str(x).isdigit() for x in option_ids), f"Q{n}: option_ids must be 4 digit strings"
            d["option_ids"] = [str(x) for x in option_ids]
        self.qs.append(d)
