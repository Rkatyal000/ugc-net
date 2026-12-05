"""Day 2 (5 Dec 2026) — HARD paper in the style of recent NTA UGC-NET papers.

Formats used throughout: Match List-I/List-II with coded options, multi-statement
"choose the correct answer" combinations, Assertion–Reason, Statement I / Statement II,
and five-item chronological ordering — with near-miss distractors.
All questions are original. Area counts follow the syllabus blueprint (tools/blueprint.py EXPECTED).
"""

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


# =====================================================================================
# PAPER I
# =====================================================================================
P1 = Paper()

READING = {
    "title": "Read the passage carefully and answer the questions that follow.",
    "text": (
        "Rankings promise to make the quality of universities legible at a glance, and therein lies both their appeal "
        "and their danger. A single number compresses teaching, research, reputation and resources into one ordinal "
        "position, inviting students, governments and donors to treat a complex institution as if it were a product on "
        "a shelf. Because the indicators are chosen for what can be counted rather than what matters, institutions soon "
        "learn to manage the indicators instead of the substance they were meant to signal: citations are cultivated, "
        "selective admissions are expanded, and reputational surveys are courted. Economists call this Goodhart's law — "
        "when a measure becomes a target, it ceases to be a good measure. Yet it would be naive to conclude that "
        "measurement itself is the problem. Without any comparative information, students from families with no history "
        "of higher education would be left to rely on rumour, while well-connected applicants would continue to draw on "
        "private networks. The difficulty, then, is not that rankings exist but that they are mistaken for verdicts "
        "rather than read as partial evidence. A more defensible approach would publish disaggregated indicators, let "
        "users weight them according to their own purposes, and make visible the uncertainty around small differences "
        "in position. Such an approach is less dramatic than a league table, but it treats the public as capable of "
        "judgement rather than as an audience for spectacle."
    ),
}
DI = {
    "title": "Study the table and answer the questions that follow. Revenue of a publishing firm by division (₹ crore).",
    "table": {
        "headers": ["Division", "2021", "2022", "2023", "2024"],
        "rows": [["Books", "120", "150", "135", "180"], ["Journals", "80", "96", "120", "108"],
                 ["Digital", "40", "60", "90", "135"], ["Training", "60", "54", "75", "77"]],
    },
}

A = "Teaching Aptitude"
P1.stm(A, "Which of the following are characteristics of the reflective level of teaching?",
       ["It is problem-centred.", "Herbart is regarded as its chief proponent.",
        "The learner occupies the primary position.", "It aims mainly at rote retention of facts.",
        "It presupposes the memory and understanding levels."],
       ["A, C and E only", "A, B and C only", "B, D and E only", "A, C, D and E only"], 0,
       "The reflective level (Hunt) is problem-centred and learner-centred and builds on the memory and understanding levels. "
       "Herbart is linked to the memory level, and rote retention is a feature of the memory level, not the reflective one.")
P1.match(A, "List-I (Method)", "List-II (Associated with)",
         ["Project method", "Dalton plan", "Heuristic method", "Kindergarten"],
         ["Friedrich Froebel", "Helen Parkhurst", "W. H. Kilpatrick", "H. E. Armstrong"],
         ["A-III, B-II, C-IV, D-I", "A-III, B-IV, C-II, D-I", "A-II, B-III, C-IV, D-I", "A-III, B-II, C-I, D-IV"], 0,
         "Project method: Kilpatrick; Dalton plan: Helen Parkhurst; heuristic method: H. E. Armstrong; kindergarten: Froebel.")
P1.si(A, "Norm-referenced tests interpret a learner's performance by comparing it with that of a reference group.",
      "In criterion-referenced testing, a learner's score depends on how many classmates score below them.", SI_TF,
      "Statement I correctly describes norm-referenced testing. Statement II is false: criterion-referenced tests judge performance "
      "against a fixed standard of mastery, regardless of how others perform.")
P1.mcq(A, "Which of the following is NOT a level of the affective domain in Krathwohl's taxonomy?",
       ["Valuing", "Organisation", "Synthesis", "Characterisation by a value"], 2,
       "The affective levels are Receiving, Responding, Valuing, Organisation and Characterisation. Synthesis belongs to Bloom's original cognitive domain.")
P1.stm(A, "Which of the following statements about the revised Bloom's taxonomy (Anderson and Krathwohl, 2001) are correct?",
       ["'Create' is placed at the highest level.", "The levels are expressed as verbs rather than nouns.",
        "'Evaluate' is placed above 'Create'.", "It adds a knowledge dimension: factual, conceptual, procedural and metacognitive."],
       ["A, B and D only", "A, C and D only", "B, C and D only", "A, B, C and D"], 0,
       "The revision turned the levels into verbs, put Create at the top (above Evaluate) and added a four-type knowledge dimension.")

A = "Research Aptitude"
P1.mcq(A, "A researcher collects data from the same group of 300 students in 2018, 2021 and 2024. The design is best described as a:",
       ["Longitudinal panel study", "Longitudinal trend study", "Repeated cross-sectional survey", "Cross-sequential study"], 0,
       "A panel study follows the same individuals over time. A trend study samples the same population but different individuals each time.")
P1.match(A, "List-I (Description)", "List-II (Sampling technique)",
         ["Every k-th unit is selected after a random start", "Population divided into homogeneous subgroups and units drawn randomly from each",
          "Naturally occurring groups are randomly selected and all units in them studied", "Existing respondents refer further respondents"],
         ["Cluster sampling", "Snowball sampling", "Systematic sampling", "Stratified random sampling"],
         ["A-III, B-IV, C-I, D-II", "A-III, B-I, C-IV, D-II", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I"], 0,
         "Every k-th unit: systematic. Random draws from homogeneous strata: stratified. Whole groups sampled: cluster. Referral chains: snowball.")
P1.mcq(A, "A Type II error occurs when a researcher:",
       ["Rejects a true null hypothesis", "Fails to reject a false null hypothesis",
        "Fails to reject a true null hypothesis", "Rejects a false null hypothesis"], 1,
       "A Type II error is a false negative: the null is false but is not rejected. Rejecting a true null is a Type I error, and the other two options are correct decisions.")
P1.stm(A, "Under the widely used 'FFP' definition, which of the following constitute research misconduct?",
       ["Fabrication of data", "Falsification of results", "Plagiarism", "Honest error in data analysis",
        "Differences of opinion in interpreting data"],
       ["A, B and C only", "A, B, C and D only", "A, C and E only", "A, B, C, D and E"], 0,
       "FFP stands for fabrication, falsification and plagiarism. Honest error and differences of opinion are explicitly excluded from misconduct.")
P1.mcq(A, "In which design does a researcher examine possible causes after the effect has already occurred, without manipulating the independent variable?",
       ["Quasi-experimental design", "Ex post facto design", "Action research", "True experimental design"], 1,
       "Ex post facto ('after the fact') research studies variables that have already varied. Quasi-experiments still manipulate a treatment; they just lack random assignment.")

A = "Comprehension"
P1.mcq(A, "The author's central argument is that:",
       ["Rankings should be abolished because they distort institutional behaviour",
        "Rankings should be read as partial evidence rather than as final verdicts",
        "Measuring the quality of universities is inherently impossible",
        "Rankings mainly benefit well-connected applicants"], 1,
       "The author says that 'the difficulty… is not that rankings exist but that they are mistaken for verdicts rather than read as partial evidence'. Abolition is explicitly rejected as naive.",
       group="reading")
P1.mcq(A, "As used in the passage, Goodhart's law implies that:",
       ["Only indicators that can be counted should be used",
        "Measures become more accurate once institutions target them",
        "An indicator that is pursued as a target loses its reliability as a measure",
        "Reputational surveys are the most reliable indicator"], 2,
       "'When a measure becomes a target, it ceases to be a good measure.'", group="reading")
P1.mcq(A, "With which of the following statements would the author most likely AGREE?",
       ["Selective admissions are a reliable sign of teaching quality",
        "First-generation applicants could be disadvantaged if comparative information disappeared",
        "Small differences in rank reflect real differences in quality",
        "Users should not be trusted to weight indicators themselves"], 1,
       "The author argues that without comparative information, students from families with no history of higher education would have to rely on rumour.",
       group="reading")
P1.mcq(A, "The phrase 'an audience for spectacle' suggests that single-number league tables:",
       ["Attract larger audiences to universities", "Are produced mainly by the entertainment industry",
        "Treat the public as passive consumers of a dramatic simplification", "Are unpopular with the public"], 2,
       "The contrast is between treating the public as 'capable of judgement' and treating it as a passive audience for a dramatic but simplified display.",
       group="reading")
P1.mcq(A, "Which of the following is NOT proposed in the passage as part of a more defensible approach?",
       ["Publishing disaggregated indicators", "Letting users weight indicators for their own purposes",
        "Assigning a single composite score to each university", "Showing the uncertainty around small differences in position"], 2,
       "A single composite score is exactly what the author criticises. The other three are the proposed alternatives.", group="reading")

A = "Communication"
P1.match(A, "List-I (Model)", "List-II (Distinctive feature)",
         ["Aristotle", "Shannon–Weaver", "Osgood–Schramm", "Lasswell"],
         ["Circular model in which sender and receiver alternate encoding and decoding", "Verbal formula: who says what, in which channel, to whom, with what effect",
          "Speaker-centred rhetorical model", "Introduced 'noise' into a mathematical model of transmission"],
         ["A-III, B-IV, C-I, D-II", "A-III, B-I, C-IV, D-II", "A-II, B-IV, C-I, D-III", "A-III, B-IV, C-II, D-I"], 0,
         "Aristotle: speaker-centred rhetoric. Shannon–Weaver: noise in transmission. Osgood–Schramm: circular model. Lasswell: the five-question formula.")
P1.stm(A, "Which of the following pairings of non-verbal communication are correct?",
       ["Kinesics: body movements and gestures", "Proxemics: use of space", "Chronemics: quality of voice",
        "Haptics: communication through touch"],
       ["A, B and D only", "A, B and C only", "B, C and D only", "A, B, C and D"], 0,
       "Chronemics is the use of time. Voice quality belongs to paralanguage.")
P1.si(A, "Grapevine is a form of informal communication in organisations.",
      "Grapevine communication always follows the formal chain of command.", SI_TF,
      "Grapevine is informal, and by definition it does not follow the formal chain of command.")
P1.mcq(A, "In the communication process, 'encoding' refers to:",
       ["The receiver interpreting the symbols of a message", "The sender converting an idea into symbols that form a message",
        "The channel through which a message travels", "The removal of noise from a message"], 1,
       "Encoding is done by the sender. Interpreting the message is decoding, which is the receiver's task.")

A = "Mathematical Reasoning"
P1.mcq(A, "A sum of money doubles itself in 5 years at simple interest. In how many years will it become four times itself at the same rate?",
       ["10 years", "15 years", "20 years", "12.5 years"], 1,
       "Doubling means the interest equals P in 5 years, so the rate is 20% a year. Four times needs interest of 3P, which takes 3 × 5 = 15 years. (10 years would be the answer only under compound interest.)")
P1.mcq(A, "Two successive discounts of 20% and 10% are equivalent to a single discount of:",
       ["30%", "28%", "27%", "29%"], 1, "1 − (0.8 × 0.9) = 0.28, so 28%.")
P1.mcq(A, "A can complete a piece of work in 12 days and B in 18 days. They work together for 4 days, after which A leaves. In how many more days will B finish the remaining work?",
       ["6", "8", "9", "10"], 1,
       "Together they do 1/12 + 1/18 = 5/36 of the work per day, so 20/36 = 5/9 in 4 days. The remaining 4/9 at B's rate of 1/18 per day takes 8 days.")
P1.mcq(A, "Find the next term: 1, 2, 6, 15, 31, ?",
       ["52", "56", "57", "63"], 1, "The differences are 1, 4, 9, 16 (perfect squares), so the next difference is 25: 31 + 25 = 56.")
P1.mcq(A, "The average of five consecutive odd numbers is 27. What is the product of the smallest and the largest of them?",
       ["699", "703", "713", "725"], 2, "The numbers are 23, 25, 27, 29 and 31, and 23 × 31 = 713.")

A = "Logical Reasoning"
P1.stm(A, "Statements: All teachers are graduates. No graduate is illiterate. Some illiterates are workers. Which of the following conclusions follow?",
       ["No teacher is illiterate.", "Some workers are not graduates.", "Some graduates are workers."],
       ["Only A follows", "Only A and B follow", "Only B and C follow", "A, B and C all follow"], 1,
       "Teachers are a subset of graduates, who are disjoint from illiterates, so A follows. The illiterate workers cannot be graduates, so B follows. C is possible but not necessary.")
P1.mcq(A, "In Nyaya logic, a hetu (middle term) that is present in both similar (sapaksha) and dissimilar (vipaksha) instances, so that no definite conclusion follows, commits the fallacy of:",
       ["Viruddha", "Savyabhichara", "Asiddha", "Badhita"], 1,
       "Savyabhichara (anaikantika) is the 'erratic' or inconclusive middle. Viruddha proves the opposite, asiddha is an unproved middle, and badhita is contradicted by another pramana.")
P1.stm(A, "In the traditional square of opposition (with existential import), if 'Some politicians are honest' is FALSE, which of the following can be inferred?",
       ["'All politicians are honest' is false.", "'No politicians are honest' is true.", "'Some politicians are not honest' is true."],
       ["A only", "A and B only", "B and C only", "A, B and C"], 3,
       "If the I proposition is false, its contradictory E is true and its superaltern A is false. With existential import, O (the subaltern of E) is also true.")
P1.mcq(A, "In a certain code, TEACH is written as IDBFU. How is LEARN written in that code?",
       ["MFBSO", "OSBFM", "OSBEM", "NRAEL"], 1,
       "Each letter moves one step forward (TEACH becomes UFBDI) and the result is reversed (IDBFU). LEARN becomes MFBSO, which reversed is OSBFM.")
P1.mcq(A, "Pointing to a photograph, Ravi says: 'She is the daughter of the only son of my paternal grandfather.' How is the woman related to Ravi?",
       ["Cousin", "Sister", "Aunt", "Niece"], 1,
       "The only son of Ravi's paternal grandfather is Ravi's father, so his daughter is Ravi's sister.")

A = "Data Interpretation"
P1.mcq(A, "In which year did the firm's total revenue show the highest percentage increase over the previous year?",
       ["2022", "2023", "2024", "2023 and 2024 equally"], 0,
       "Totals are 300, 360, 420 and 500. The increases are 20% (2022), 16.7% (2023) and 19.0% (2024).", group="di")
P1.mcq(A, "The Digital division's share of total revenue in 2024 is approximately:",
       ["25%", "27%", "29%", "31%"], 1, "135 / 500 = 27%.", group="di")
P1.mcq(A, "The compound annual growth rate of the Digital division's revenue from 2021 to 2024 is:",
       ["45%", "50%", "79.2%", "237.5%"], 1,
       "135/40 = 3.375 = 1.5³, so the CAGR is 50%. 237.5% is the total growth, and 79.2% is that figure simply divided by 3.", group="di")
P1.mcq(A, "Which division's 2024 revenue is closest to its own four-year average?",
       ["Books", "Journals", "Digital", "Training"], 1,
       "Gaps between the average and 2024: Books 146.25 vs 180, Journals 101 vs 108, Digital 81.25 vs 135, Training 66.5 vs 77. Journals is closest.", group="di")
P1.mcq(A, "The ratio of Training revenue to Journals revenue in 2022 is:",
       ["9 : 16", "16 : 9", "3 : 5", "27 : 50"], 0, "54 : 96 simplifies to 9 : 16.", group="di")

A = "ICT"
P1.mcq(A, "The binary equivalent of the decimal number 45 is:",
       ["110101", "101011", "101101", "100111"], 2, "45 = 32 + 8 + 4 + 1, which is 101101 in binary.")
P1.match(A, "List-I (Protocol)", "List-II (Function)", ["DNS", "DHCP", "SMTP", "IMAP"],
         ["Sending e-mail between servers", "Resolving domain names to IP addresses",
          "Accessing and synchronising e-mail stored on a server", "Automatic allocation of IP addresses to devices"],
         ["A-II, B-IV, C-I, D-III", "A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-I, C-IV, D-III"], 0,
         "DNS resolves names to addresses, DHCP assigns IP addresses, SMTP sends mail, and IMAP accesses and synchronises mail stored on a server.")
P1.stm(A, "Which of the following statements are correct?",
       ["In the binary convention, 1 KB equals 1,024 bytes.", "RAM is non-volatile memory.",
        "Cache memory is faster than main memory.", "ROM retains its contents when power is switched off."],
       ["A, C and D only", "A, B and C only", "B, C and D only", "A and C only"], 0,
       "RAM is volatile and loses its contents without power. The other three statements are correct.")
P1.mcq(A, "An IPv6 address is how many bits long?", ["32", "64", "128", "256"], 2,
       "IPv6 addresses are 128 bits long. IPv4 addresses are 32 bits.")

A = "People, Development & Environment"
P1.match(A, "List-I (Agreement)", "List-II (Year adopted)",
         ["Ramsar Convention", "Montreal Protocol", "Basel Convention", "Kyoto Protocol"],
         ["1987", "1997", "1971", "1989"],
         ["A-III, B-I, C-IV, D-II", "A-III, B-IV, C-I, D-II", "A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV"], 0,
         "Ramsar 1971, Montreal 1987, Basel 1989, Kyoto 1997.")
P1.mcq(A, "The Montreal Protocol primarily regulates:",
       ["Greenhouse gas emission targets for developed countries", "Transboundary movement of hazardous wastes",
        "Substances that deplete the ozone layer", "Conservation of wetlands"], 2,
       "Montreal covers ozone-depleting substances. The distractors describe Kyoto, Basel and Ramsar.")
P1.si(A, "The Kigali Amendment (2016) to the Montreal Protocol provides for a phase-down of hydrofluorocarbons (HFCs).",
      "HFCs are among the major ozone-depleting substances.", SI_TF,
      "HFCs replaced ozone-depleting CFCs and do not deplete ozone. They were targeted at Kigali because they are potent greenhouse gases.")
P1.mcq(A, "Which of the following is a secondary air pollutant?",
       ["Sulphur dioxide", "Carbon monoxide", "Ground-level ozone", "Nitric oxide"], 2,
       "Ground-level ozone forms in the air from NOx and VOCs in sunlight. The other three are emitted directly, so they are primary pollutants.")
P1.mcq(A, "India's National Action Plan on Climate Change (2008) originally set out how many national missions?",
       ["6", "8", "10", "12"], 1, "The NAPCC launched eight national missions, including those on solar energy and enhanced energy efficiency.")
P1.stm(A, "Which of the following statements about the Sendai Framework for Disaster Risk Reduction are correct?",
       ["It succeeded the Hyogo Framework for Action.", "It sets seven global targets.",
        "It was adopted in Paris.", "It covers the period 2015–2030."],
       ["A, B and D only", "A, C and D only", "A and D only", "A, B, C and D"], 0,
       "The framework was adopted at Sendai, Japan, in 2015. It succeeded Hyogo, has seven targets and runs to 2030.")

A = "Higher Education System"
P1.match(A, "List-I (Ancient centre)", "List-II (Associated with)",
         ["Nalanda", "Vikramashila", "Takshashila", "Valabhi"],
         ["Pala king Dharmapala", "Gupta ruler Kumaragupta I", "Maitraka rulers of Saurashtra", "Gandhara region"],
         ["A-II, B-I, C-IV, D-III", "A-I, B-II, C-IV, D-III", "A-II, B-I, C-III, D-IV", "A-II, B-IV, C-I, D-III"], 0,
         "Nalanda was founded under Kumaragupta I and Vikramashila by Dharmapala. Takshashila lay in Gandhara, and Valabhi flourished under the Maitrakas.")
P1.stm(A, "Arrange the following in chronological order:",
       ["National Policy on Education", "Kothari Commission report", "Yash Pal Committee report",
        "University Education Commission (Radhakrishnan) report", "Programme of Action (revised NPE)"],
       ["D, B, A, E, C", "D, B, E, A, C", "B, D, A, E, C", "D, A, B, E, C"], 0,
       "Radhakrishnan Commission 1948–49, Kothari Commission 1964–66, NPE 1986, Programme of Action 1992, Yash Pal Committee 2009.")
P1.mcq(A, "The University Education Commission (1948–49) was chaired by:",
       ["D. S. Kothari", "S. Radhakrishnan", "A. Lakshmanaswami Mudaliar", "Yash Pal"], 1,
       "Radhakrishnan chaired the University Education Commission. Mudaliar chaired the Secondary Education Commission (1952–53).")
P1.stm(A, "Which of the following are provisions of NEP 2020?",
       ["A four-year undergraduate programme with multiple exit options", "Discontinuation of the M.Phil. programme",
        "A Higher Education Commission of India as a single overarching regulator (excluding medical and legal education)",
        "Raising public investment in education to 6% of GDP"],
       ["A, B and C only", "A, B, C and D", "A, C and D only", "B, C and D only"], 1, "All four statements are provisions of NEP 2020.")
P1.mcq(A, "'Coordination and determination of standards in institutions for higher education' appears in the Constitution of India as:",
       ["Entry 25, Concurrent List", "Entry 66, Union List", "Entry 11, State List", "Article 45"], 1,
       "Entry 66 of List I (Union List). Entry 25 of the Concurrent List covers education but is expressly subject to Entries 63–66 of List I.")
P1.mcq(A, "Which statutory body regulates teacher education programmes in India?",
       ["NCERT", "NAAC", "NCTE", "NIEPA"], 2,
       "The National Council for Teacher Education (NCTE Act, 1993) regulates teacher education. NCERT is an advisory and academic body.")


# =====================================================================================
# PAPER II
# =====================================================================================
P2 = Paper()

IR_PASSAGE = {
    "title": "Read the passage carefully and answer the questions that follow.",
    "text": (
        "Realists disagree less about whether power matters than about what states do with it. For defensive realists, "
        "the anarchic structure of the international system rewards caution: because aggressive expansion tends to provoke "
        "counter-balancing coalitions, a state that maximises security rather than power is behaving rationally. Offensive "
        "realists draw the opposite conclusion from the same premises. Since no state can be certain of others' intentions, "
        "and since intentions can change faster than capabilities, the safest position is to be the most powerful state in "
        "one's region and to prevent the rise of a peer competitor elsewhere. Neoclassical realists accept that systemic "
        "pressures set the broad parameters of foreign policy, but they insist that these pressures are filtered through "
        "domestic variables — leaders' perceptions, the extractive capacity of the state and the cohesion of elites — before "
        "they produce actual policy. This explains why states facing similar external environments often respond "
        "differently. Critics from outside the realist tradition reply that all three variants share an impoverished account "
        "of change: they can explain recurring patterns of competition, but they struggle to explain the peaceful end of the "
        "Cold War or the deepening of institutional cooperation in Europe."
    ),
}

A = "IR Theories, Concepts & Approaches"
P2.mcq(A, "According to the passage, defensive and offensive realists differ mainly over:",
       ["Whether international anarchy exists", "The conclusions they draw from shared structural premises",
        "Whether power matters at all", "The role of domestic politics"], 1,
       "Both start from anarchy and uncertainty. The passage says offensive realists 'draw the opposite conclusion from the same premises'.", group="irp")
P2.mcq(A, "Offensive realists, as described in the passage, recommend regional hegemony mainly because:",
       ["International institutions are unreliable", "Domestic elites demand expansion",
        "Intentions are uncertain and can change faster than capabilities", "Balancing coalitions never form"], 2,
       "The passage grounds the case for maximising power in uncertainty about intentions, which can change faster than capabilities.", group="irp")
P2.mcq(A, "Neoclassical realism, as described in the passage, adds which element to structural explanations?",
       ["Norms that constitute state identity", "Domestic intervening variables that filter systemic pressures",
        "Complex economic interdependence", "Class relations in the world economy"], 1,
       "Leaders' perceptions, state extractive capacity and elite cohesion are intervening domestic variables. The norms option describes constructivism.", group="irp")
P2.mcq(A, "The critics mentioned at the end of the passage argue that realism:",
       ["Cannot explain recurring competition", "Overstates the role of domestic politics",
        "Has difficulty explaining transformative change", "Ignores the existence of anarchy"], 2,
       "The critics concede that realism explains recurring patterns but say it struggles with change such as the peaceful end of the Cold War.", group="irp")
P2.mcq(A, "Which scholar is most closely associated with the 'offensive' variant described in the passage?",
       ["Kenneth Waltz", "Stephen Walt", "John Mearsheimer", "Gideon Rose"], 2,
       "Mearsheimer's The Tragedy of Great Power Politics is the key offensive-realist text. Waltz and Walt are defensive realists, and Rose coined the term 'neoclassical realism'.",
       group="irp")
P2.match(A, "List-I (Concept)", "List-II (Scholar)",
         ["Balance of threat", "Hegemonic stability theory (original formulation)", "Two-level games", "Securitisation"],
         ["Robert Putnam", "Ole Wæver", "Stephen Walt", "Charles Kindleberger"],
         ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 0,
         "Walt developed balance of threat, Kindleberger first formulated hegemonic stability (The World in Depression), Putnam two-level games, and Wæver securitisation (Copenhagen School).")
P2.si(A, "Kenneth Waltz located the causes of war in three 'images': the individual, the state and the international system.",
      "In Theory of International Politics, Waltz argued that unit-level attributes of states are the primary explanation of international outcomes.", SI_TF,
      "Statement I summarises Man, the State and War (1959). Statement II is the opposite of Waltz's systemic argument, which explains outcomes by structure, not unit attributes.")
P2.stm(A, "Which of the following statements about constructivism in IR are correct?",
       ["Alexander Wendt distinguished Hobbesian, Lockean and Kantian cultures of anarchy.",
        "Nicholas Onuf introduced the term 'constructivism' into IR in World of Our Making (1989).",
        "Constructivists deny that material factors have any effect on international politics.",
        "Norms may be regulative as well as constitutive."],
       ["A, B and D only", "A, C and D only", "A and B only", "A, B, C and D"], 0,
       "Constructivists do not deny material factors. They argue that the meaning of material factors depends on shared ideas.")
P2.mcq(A, "Which of the following is NOT one of the three characteristics of 'complex interdependence' identified by Keohane and Nye?",
       ["Multiple channels connecting societies", "Absence of a hierarchy among issues",
        "A minor role for military force", "Primacy of military security over other issues"], 3,
       "Complex interdependence specifically denies that military security dominates the agenda.")
P2.ar(A, "The English School treats diplomacy and war as institutions of international society.",
      "Hedley Bull identified the balance of power, international law, diplomacy, war and the great powers as the institutions of international society.",
      AR_EXPL, "Both are true. Bull's list of five institutions, in The Anarchical Society, is exactly why the English School treats war and diplomacy as institutions.")
P2.mcq(A, "In world-systems analysis, the 'semi-periphery':",
       ["Consists of states outside the capitalist world-economy", "Exports only raw materials to the core",
        "Combines core and peripheral activities and helps stabilise the system", "Is the zone where the hegemonic power is located"], 2,
       "For Wallerstein, the semi-periphery mixes core-like and periphery-like production and acts as a political buffer that stabilises the world-system.")
P2.mcq(A, "'Bananas, Beaches and Bases: Making Feminist Sense of International Politics' was written by:",
       ["J. Ann Tickner", "Cynthia Enloe", "Christine Sylvester", "Jean Bethke Elshtain"], 1,
       "Cynthia Enloe (1989). Tickner wrote Gender in International Relations, and Elshtain wrote Women and War.")

A = "International History & Chronology"
P2.stm(A, "Arrange the following in chronological order:",
       ["Treaty of Utrecht", "Peace of Westphalia", "Congress of Vienna", "Treaty of Versailles", "Treaty of Paris ending the Crimean War"],
       ["B, A, C, E, D", "A, B, C, E, D", "B, A, E, C, D", "B, C, A, E, D"], 0,
       "Westphalia 1648, Utrecht 1713, Vienna 1815, Paris 1856, Versailles 1919.")
P2.stm(A, "Arrange the following events in chronological order:",
       ["Berlin Blockade begins", "Cuban Missile Crisis", "Hungarian uprising", "Prague Spring", "Korean War begins"],
       ["A, E, C, B, D", "E, A, C, B, D", "A, E, B, C, D", "A, C, E, B, D"], 0,
       "Berlin Blockade 1948, Korean War 1950, Hungary 1956, Cuba 1962, Prague Spring 1968.")
P2.match(A, "List-I (Doctrine)", "List-II (Core idea)",
         ["Brezhnev Doctrine", "Nixon Doctrine", "Carter Doctrine", "Eisenhower Doctrine"],
         ["The US would use force to defend its interests in the Persian Gulf", "Allies to provide the primary manpower for their own defence",
          "Intervention to protect socialism in Warsaw Pact states", "Assistance to Middle Eastern states against international communism"],
         ["A-III, B-II, C-I, D-IV", "A-III, B-I, C-II, D-IV", "A-II, B-III, C-I, D-IV", "A-III, B-II, C-IV, D-I"], 0,
         "Brezhnev 1968 (limited sovereignty), Nixon 1969 (Guam), Carter 1980 (Persian Gulf), Eisenhower 1957 (Middle East).")
P2.si(A, "The Locarno Treaties (1925) guaranteed Germany's western borders with France and Belgium.",
      "The Locarno Treaties guaranteed Germany's eastern borders with Poland and Czechoslovakia in the same way.", SI_TF,
      "Only the western frontiers were guaranteed. In the east Germany signed arbitration treaties, not guarantees, which was the much-criticised 'Locarno gap'.")
P2.mcq(A, "The Atlantic Charter (1941) was issued by:",
       ["Roosevelt, Churchill and Stalin", "Roosevelt and Churchill", "Churchill and de Gaulle", "Truman and Attlee"], 1,
       "Roosevelt and Churchill issued it in August 1941. Stalin joined them at Tehran and Yalta, and Truman and Attlee met at Potsdam.")
P2.mcq(A, "The Treaty of Brest-Litovsk (1918) was signed between:",
       ["Germany and France", "Soviet Russia and the Central Powers", "Russia and Japan", "Poland and Soviet Russia"], 1,
       "It took Soviet Russia out of the First World War. The Poland–Soviet peace was signed at Riga in 1921.")
P2.stm(A, "Which of the following statements about the League of Nations are correct?",
       ["The United States never joined the League.", "The USSR joined in 1934 and was expelled in 1939.",
        "Germany joined in 1926 and withdrew in 1933.", "Japan withdrew in 1935 over the Abyssinian crisis."],
       ["A, B and C only", "A, C and D only", "B and C only", "A, B, C and D"], 0,
       "Japan withdrew in 1933 over Manchuria, not Abyssinia. Italy's invasion of Abyssinia came in 1935.")
P2.mcq(A, "The Suez Canal was nationalised in 1956 by:",
       ["Anwar Sadat", "Mohammed Naguib", "Gamal Abdel Nasser", "Hosni Mubarak"], 2,
       "Nasser's nationalisation in July 1956 triggered the Anglo-French-Israeli intervention.")
P2.mcq(A, "The Helsinki Final Act (1975) was signed at the conclusion of the:",
       ["Organization for Security and Co-operation in Europe", "Conference on Security and Co-operation in Europe",
        "North Atlantic Council", "Council of Europe"], 1,
       "It was signed at the CSCE. The CSCE became the OSCE only in 1995.")
P2.stm(A, "Arrange the following by the year of independence:",
       ["Algeria", "Zimbabwe", "Ghana", "Angola", "Kenya"],
       ["C, A, E, D, B", "C, E, A, D, B", "A, C, E, D, B", "C, A, E, B, D"], 0,
       "Ghana 1957, Algeria 1962, Kenya 1963, Angola 1975, Zimbabwe 1980.")

A = "Strategic Studies, Conflict & Security"
P2.match(A, "List-I (Thinker)", "List-II (Idea)", ["Giulio Douhet", "Julian Corbett", "Antoine-Henri Jomini", "Basil Liddell Hart"],
         ["Interior lines and fixed principles of war", "Command of the air", "The indirect approach",
          "Maritime strategy as an adjunct to operations on land"],
         ["A-II, B-IV, C-I, D-III", "A-II, B-I, C-IV, D-III", "A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I"], 0,
         "Douhet: air power. Corbett: Some Principles of Maritime Strategy. Jomini: interior lines. Liddell Hart: the indirect approach.")
P2.mcq(A, "Thomas Schelling developed the distinction between 'compellence' and deterrence in:",
       ["The Strategy of Conflict", "Arms and Influence", "Nuclear Weapons and Foreign Policy", "The Absolute Weapon"], 1,
       "Arms and Influence (1966). The Strategy of Conflict (1960) is also Schelling's but came earlier. Kissinger and Brodie wrote the other two.")
P2.stm(A, "Which of the following are part of India's nuclear doctrine as made public in 2003?",
       ["No first use", "Retaliation will be massive and designed to inflict unacceptable damage",
        "The option of nuclear retaliation against a major attack with biological or chemical weapons",
        "Retaliatory attacks can be authorised only by the civilian political leadership through the Nuclear Command Authority",
        "First use against non-nuclear-weapon states"],
       ["A, B, C and D only", "A, B and D only", "A, B, D and E only", "A, C and E only"], 0,
       "The doctrine pledges non-use against non-nuclear-weapon states, so E is wrong. A to D are all in the 2003 statement.")
P2.mcq(A, "NATO formally adopted the strategy of 'flexible response' (MC 14/3) in:", ["1957", "1962", "1967", "1983"], 2,
       "1967. McNamara's Athens speech in 1962 argued for it, but formal adoption came in 1967.")
P2.ar(A, "The Anti-Ballistic Missile Treaty (1972) strictly limited missile defence systems.",
      "Unrestricted missile defences could undermine the mutual vulnerability on which nuclear deterrence rested.", AR_EXPL,
      "The treaty's logic was to preserve mutual vulnerability. The US withdrew in 2002.")
P2.mcq(A, "New START limits each side's deployed strategic warheads to:", ["1,550", "1,800", "2,200", "6,000"], 0,
       "1,550 deployed warheads. 6,000 was the START I ceiling, and 1,700–2,200 was the Moscow Treaty (SORT) range.")
P2.mcq(A, "Which treaty established the African nuclear-weapon-free zone?",
       ["Treaty of Rarotonga", "Treaty of Pelindaba", "Treaty of Bangkok", "Treaty of Semipalatinsk"], 1,
       "Pelindaba covers Africa. Rarotonga covers the South Pacific, Bangkok Southeast Asia and Semipalatinsk Central Asia.")
P2.mcq(A, "The term 'fourth-generation warfare' was introduced in 1989 by:",
       ["Martin van Creveld", "William S. Lind and co-authors", "Mary Kaldor", "Rupert Smith"], 1,
       "Lind et al., 'The Changing Face of War: Into the Fourth Generation' (1989). Van Creveld wrote The Transformation of War, Kaldor coined 'new wars' and Smith 'war amongst the people'.")
P2.match(A, "List-I (Concept)", "List-II (Scholar)", ["New wars", "Positive peace", "Greed versus grievance", "Ripeness and the mutually hurting stalemate"],
         ["Paul Collier", "I. William Zartman", "Mary Kaldor", "Johan Galtung"],
         ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 0,
         "Kaldor coined 'new wars', Galtung 'positive peace', Collier (with Hoeffler) 'greed vs grievance', and Zartman 'ripeness'.")
P2.mcq(A, "The Chemical Weapons Convention entered into force in:", ["1993", "1995", "1997", "2000"], 2,
       "It was opened for signature in 1993 and entered into force in April 1997.")

A = "UN, International Organisations & Global Governance"
P2.stm(A, "Which of the following statements about the UN Security Council are correct?",
       ["Non-permanent members are elected for two-year terms.", "A retiring non-permanent member is eligible for immediate re-election.",
        "Decisions on procedural matters require nine affirmative votes.", "In practice, an abstention by a permanent member is not treated as a veto."],
       ["A, C and D only", "A, B and C only", "A and C only", "A, B, C and D"], 0,
       "Under Article 23(2), a retiring member is NOT eligible for immediate re-election.")
P2.match(A, "List-I (UN Charter provision)", "List-II (Subject)", ["Article 2(4)", "Article 2(7)", "Article 39", "Article 99"],
         ["Secretary-General may bring threats to peace to the Council's attention", "Non-intervention in matters within domestic jurisdiction",
          "Prohibition of the threat or use of force", "Determination of a threat to the peace, breach of the peace or act of aggression"],
         ["A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-III, B-II, C-I, D-IV", "A-III, B-IV, C-II, D-I"], 0,
         "2(4) prohibits force, 2(7) protects domestic jurisdiction, 39 is the gateway to Chapter VII, and 99 is the Secretary-General's political power.")
P2.mcq(A, "The 'Uniting for Peace' resolution (1950) is General Assembly resolution:", ["242", "377 (V)", "1373", "2758"], 1,
       "377 (V). 242 is the Security Council's 1967 Middle East resolution, 1373 its 2001 counter-terrorism resolution, and 2758 the GA's 1971 China representation resolution.")
P2.mcq(A, "UN peacekeeping is often described as 'Chapter Six and a Half' because it lies between:",
       ["Chapters V and VI", "Chapters VI and VII", "Chapters VII and VIII", "Chapters VIII and IX"], 1,
       "It sits between peaceful settlement (Chapter VI) and enforcement (Chapter VII), a phrase attributed to Dag Hammarskjöld.")
P2.mcq(A, "The UN Trusteeship Council suspended its operations in:", ["1975", "1989", "1994", "2005"], 2,
       "1994, after Palau, the last remaining trust territory, became independent.")
P2.mcq(A, "The International Law Commission was established by the UN General Assembly in:", ["1945", "1947", "1950", "1966"], 1,
       "By resolution 174 (II) of 1947.")
P2.ar(A, "The WTO Appellate Body has been unable to hear appeals since December 2019.",
      "The United States blocked the appointment of new Appellate Body members.", AR_EXPL,
      "The appointment block left the body without a quorum, which is why it stopped functioning.")
P2.mcq(A, "The Special Drawing Right (SDR) was created by:", ["The World Bank in 1969", "The IMF in 1969", "The IMF in 1944", "The BIS in 1971"], 1,
       "The IMF created the SDR in 1969 as a supplementary reserve asset. 1944 was Bretton Woods itself.")
P2.mcq(A, "Which body of independent experts monitors implementation of the International Covenant on Civil and Political Rights?",
       ["Human Rights Council", "Human Rights Committee", "Office of the High Commissioner for Human Rights", "Third Committee of the General Assembly"], 1,
       "The Human Rights Committee is the ICCPR treaty body. The Human Rights Council is an intergovernmental body of 47 states.")
P2.stm(A, "Arrange the following in chronological order:",
       ["UNCTAD established", "GATT signed", "WTO established", "Doha Round launched", "Uruguay Round launched"],
       ["B, A, E, C, D", "B, E, A, C, D", "A, B, E, C, D", "B, A, C, E, D"], 0,
       "GATT 1947, UNCTAD 1964, Uruguay Round 1986, WTO 1995, Doha Round 2001.")

A = "India's Foreign Policy & Bilateral Relations"
P2.match(A, "List-I (Agreement)", "List-II (Partner)",
         ["Logistics Exchange Memorandum of Agreement (2016)", "Treaty of Peace, Friendship and Cooperation (1971)",
          "Land Boundary Agreement implemented in 2015", "Treaty of Peace and Friendship (1950)"],
         ["Nepal", "United States", "Bangladesh", "Soviet Union"],
         ["A-II, B-IV, C-III, D-I", "A-IV, B-II, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-III, C-IV, D-I"], 0,
         "LEMOA with the US, the 1971 treaty with the USSR, the LBA with Bangladesh, and the 1950 treaty with Nepal.")
P2.stm(A, "Which of the following were principles of the Gujral Doctrine?",
       ["India would not insist on reciprocity from Bangladesh, Bhutan, Maldives, Nepal and Sri Lanka.",
        "Pakistan would be included among the neighbours receiving non-reciprocal concessions.",
        "No South Asian country should allow its territory to be used against another country of the region.",
        "Disputes should be settled through peaceful bilateral negotiations."],
       ["A, C and D only", "A, B and D only", "A, B, C and D", "C and D only"], 0,
       "Non-reciprocity was extended to the five smaller neighbours listed, and Pakistan was not among them.")
P2.stm(A, "Arrange the following in chronological order:",
       ["Agra Summit", "Mumbai terror attacks", "Lahore Declaration", "Pokhran-II tests", "Islamabad Joint Statement resuming the India–Pakistan composite dialogue"],
       ["D, C, A, E, B", "D, C, E, A, B", "C, D, A, E, B", "D, A, C, E, B"], 0,
       "Pokhran-II May 1998, Lahore February 1999, Agra July 2001, Islamabad Joint Statement January 2004, Mumbai November 2008. The composite dialogue was first agreed in 1997, so this item specifies its 2004 resumption.")
P2.mcq(A, "Which pair is correctly matched with the year India joined the regime?",
       ["Missile Technology Control Regime – 2016", "Wassenaar Arrangement – 2018", "Australia Group – 2016", "Nuclear Suppliers Group – 2017"], 0,
       "MTCR 2016, Wassenaar 2017, Australia Group 2018. India is not a member of the NSG.")
P2.ar(A, "India did not sign the Nuclear Non-Proliferation Treaty.",
      "India regarded the NPT as discriminatory because it divided states into nuclear-weapon and non-nuclear-weapon states using a 1 January 1967 cut-off.",
      AR_EXPL, "Both are true, and India's objection to the treaty's discriminatory structure explains why it did not sign.")
P2.mcq(A, "India's first 'strategic partnership' was established in 1998 with:", ["Russia", "France", "United States", "Japan"], 1,
       "France in 1998. Russia followed in 2000.")
P2.mcq(A, "The Simla Agreement (1972) was signed by:",
       ["Indira Gandhi and Yahya Khan", "Indira Gandhi and Zulfikar Ali Bhutto", "Lal Bahadur Shastri and Ayub Khan", "Indira Gandhi and Ayub Khan"], 1,
       "Indira Gandhi and Z. A. Bhutto. Shastri and Ayub Khan signed the Tashkent Declaration (1966).")
P2.stm(A, "Which of the following statements about India–China relations are correct?",
       ["The Panchsheel principles were set out in the 1954 agreement on trade with the Tibet region.",
        "Rajiv Gandhi visited China in 1988.",
        "The 1993 agreement dealt with maintaining peace and tranquillity along the Line of Actual Control.",
        "The Special Representatives mechanism on the boundary question was set up in 2003.",
        "The 2005 Agreement on Political Parameters and Guiding Principles was signed during Rajiv Gandhi's visit."],
       ["A, B, C and D only", "A, B and C only", "A, C, D and E only", "B, C and E only"], 0,
       "The 2005 agreement was signed during Wen Jiabao's visit to India, not Rajiv Gandhi's 1988 visit.")
P2.mcq(A, "India's maritime vision 'SAGAR' (2015) stands for:",
       ["Strategic Alliance for Growth and Regional security", "Security And Growth for All in the Region",
        "South Asian Growth and Regional cooperation", "Sea And Geostrategic Areas of the Region"], 1,
       "Security And Growth for All in the Region, announced in Mauritius in 2015.")
P2.mcq(A, "The India–US '123 Agreement' takes its name from:",
       ["Article 123 of the India–US treaty", "Section 123 of the US Atomic Energy Act of 1954",
        "UN Security Council Resolution 123", "Its three-phase implementation schedule"], 1,
       "Section 123 of the US Atomic Energy Act governs agreements for civil nuclear cooperation.")
P2.mcq(A, "India's 'Act East Policy' was announced in 2014 at the summit meetings held in:",
       ["Jakarta", "Nay Pyi Taw", "Kuala Lumpur", "Vientiane"], 1,
       "It was announced at the ASEAN–India and East Asia Summits in Nay Pyi Taw, Myanmar, in November 2014.")
P2.si(A, "India and Japan signed an Agreement for Cooperation in the Peaceful Uses of Nuclear Energy in 2016.",
      "India was the first state outside the NPT with which Japan concluded such an agreement.", SI_TT,
      "Both are true. The 2016 agreement was a notable exception to Japan's NPT-based policy.")

A = "South Asia"
P2.stm(A, "Arrange the following in chronological order:",
       ["SAARC established", "SAFTA comes into force", "BIMSTEC formed", "Afghanistan joins SAARC", "SAPTA signed"],
       ["A, E, C, B, D", "A, C, E, B, D", "A, E, C, D, B", "E, A, C, B, D"], 0,
       "SAARC 1985, SAPTA 1993, BIMSTEC 1997, SAFTA 2006, Afghanistan's entry 2007.")
P2.match(A, "List-I (Agreement)", "List-II (Partner country)",
         ["Mahakali Treaty (1996)", "Ganga Waters Treaty (1996)", "Indus Waters Treaty (1960)", "Chukha hydroelectric project agreement (1974)"],
         ["Bhutan", "Pakistan", "Nepal", "Bangladesh"],
         ["A-III, B-IV, C-II, D-I", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-II, C-IV, D-I"], 0,
         "Mahakali with Nepal, Ganga with Bangladesh, Indus with Pakistan, Chukha with Bhutan.")
P2.mcq(A, "The Indo-Sri Lanka Accord (1987) led to which amendment to the Sri Lankan Constitution, creating provincial councils?",
       ["Sixth Amendment", "Thirteenth Amendment", "Eighteenth Amendment", "Nineteenth Amendment"], 1,
       "The Thirteenth Amendment (1987) created provincial councils.")
P2.si(A, "India and Bhutan revised their 1949 Treaty of Friendship in 2007.",
      "The 2007 treaty retained the clause that Bhutan would be 'guided by the advice' of India in its external relations.", SI_TF,
      "The 2007 revision removed the 'guided by the advice' clause, replacing it with cooperation on national interests.")
P2.mcq(A, "The Durand Line (1893) was agreed between British India and:",
       ["Amir Sher Ali Khan", "Amir Abdur Rahman Khan", "Amir Habibullah Khan", "Amir Amanullah Khan"], 1,
       "It was agreed with Amir Abdur Rahman Khan, and Sir Mortimer Durand negotiated it.")
P2.mcq(A, "India's 'Operation Cactus' (1988) was undertaken to:",
       ["Evacuate Indians from Lebanon", "Assist Sri Lanka against the LTTE", "Foil a coup attempt in the Maldives", "Deliver earthquake relief to Nepal"], 2,
       "Operation Cactus reversed a mercenary coup attempt in Malé. Operation Pawan was the IPKF operation in Sri Lanka.")
P2.mcq(A, "Nepal's monarchy was formally abolished by its Constituent Assembly in:", ["2006", "2008", "2015", "2001"], 1,
       "May 2008. The 2006 people's movement preceded it, and the new constitution followed in 2015.")
P2.mcq(A, "The Chittagong Hill Tracts Peace Accord was signed in:", ["1991", "1997", "2001", "2008"], 1,
       "December 1997, between the Bangladesh government and the PCJSS.")

A = "Southeast Asia & Indo-Pacific"
P2.stm(A, "Arrange the following in chronological order:",
       ["ASEAN Regional Forum first meets", "First East Asia Summit", "ASEAN Charter enters into force", "ASEAN founded", "ASEAN Free Trade Area agreed"],
       ["D, E, A, B, C", "D, A, E, B, C", "D, E, B, A, C", "E, D, A, B, C"], 0,
       "ASEAN 1967, AFTA 1992, ARF 1994, EAS 2005, Charter 2008.")
P2.match(A, "List-I (Country)", "List-II (Year of joining ASEAN)", ["Brunei", "Vietnam", "Laos and Myanmar", "Cambodia"],
         ["1997", "1999", "1984", "1995"],
         ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 0,
         "Brunei 1984, Vietnam 1995, Laos and Myanmar 1997, Cambodia 1999.")
P2.mcq(A, "The Zone of Peace, Freedom and Neutrality (ZOPFAN) declaration was adopted by ASEAN in:", ["1967", "1971", "1976", "1995"], 1,
       "Kuala Lumpur, 1971. The 1995 Bangkok treaty created the Southeast Asian nuclear-weapon-free zone.")
P2.stm(A, "Which of the following statements about the Quad are correct?",
       ["Its origins are traced to the Tsunami Core Group of 2004.", "The first Quad Leaders' Summit was held virtually in March 2021.",
        "It is based on a formal treaty with a mutual defence commitment.", "Australia withdrew from the early Quad in 2008."],
       ["A, B and D only", "A, B and C only", "B and D only", "A, B, C and D"], 0,
       "The Quad is an informal grouping with no treaty and no mutual defence clause.")
P2.mcq(A, "The Five Power Defence Arrangements (1971) comprise the UK, Australia, New Zealand, Malaysia and:",
       ["Brunei", "Singapore", "Thailand", "Indonesia"], 1,
       "Singapore. The FPDA replaced the Anglo-Malayan Defence Agreement after Britain withdrew east of Suez, and its consultative commitment covers Malaysia and Singapore.")
P2.mcq(A, "Under AUKUS (2021), the central undertaking is to help Australia acquire:",
       ["Nuclear-armed submarines", "Conventionally armed nuclear-powered submarines", "A sea-based missile defence shield", "A replacement for the ANZUS Treaty"], 1,
       "The submarines are nuclear-powered but conventionally armed. Australia remains a non-nuclear-weapon state under the NPT.")
P2.ar(A, "Chinese leaders have described dependence on the Strait of Malacca as the 'Malacca dilemma'.",
      "A large share of China's oil imports from West Asia and Africa passes through the Strait of Malacca.", AR_EXPL,
      "Dependence on this chokepoint is precisely the dilemma. The phrase is associated with Hu Jintao (2003).")
P2.mcq(A, "The Treaty of Amity and Cooperation in Southeast Asia was signed in 1976 at:", ["Bangkok", "Bali", "Manila", "Kuala Lumpur"], 1,
       "Bali, at the First ASEAN Summit. The Bangkok Declaration (1967) founded ASEAN.")

A = "West Asia"
P2.stm(A, "Arrange the following in chronological order:",
       ["Camp David Accords", "Oslo I Accord", "Iran–Iraq War begins", "Iranian Revolution", "Israel–Jordan peace treaty"],
       ["A, D, C, B, E", "D, A, C, B, E", "A, C, D, B, E", "A, D, C, E, B"], 0,
       "Camp David September 1978, Iranian Revolution February 1979, Iran–Iraq War September 1980, Oslo I 1993, Israel–Jordan 1994.")
P2.match(A, "List-I (Instrument)", "List-II (Year)", ["Sykes–Picot Agreement", "Balfour Declaration", "UN Partition Plan (GA Res. 181)", "UN Security Council Resolution 242"],
         ["1947", "1916", "1967", "1917"],
         ["A-II, B-IV, C-I, D-III", "A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-I, C-IV, D-III"], 0,
         "Sykes–Picot 1916, Balfour 1917, Partition Plan 1947, Resolution 242 in 1967.")
P2.si(A, "The Gulf Cooperation Council was founded at Abu Dhabi in 1981.", "The GCC Secretariat is located in Abu Dhabi.", SI_TF,
      "The GCC was founded at Abu Dhabi in May 1981, but its Secretariat is in Riyadh.")
P2.mcq(A, "Which of the following countries was NOT part of the P5+1 that negotiated the JCPOA with Iran?",
       ["Germany", "Italy", "China", "Russia"], 1, "The P5+1 are the five permanent members plus Germany, so Italy was not part of it.")
P2.mcq(A, "The wave of protests known as the Arab Spring began in December 2010 in:", ["Egypt", "Tunisia", "Libya", "Syria"], 1,
       "Tunisia, after Mohamed Bouazizi's self-immolation in Sidi Bouzid.")
P2.stm(A, "Which of the following statements about OPEC are correct?",
       ["It was founded at the Baghdad Conference of 1960.", "Its headquarters is in Vienna.",
        "Its founding members were Iran, Iraq, Kuwait, Saudi Arabia and Venezuela.", "Qatar left OPEC with effect from January 2019.",
        "Egypt is a member of OPEC."],
       ["A, B, C and D only", "A, C and D only", "A, B, D and E only", "B, C, D and E only"], 0, "Egypt has never been an OPEC member.")
P2.mcq(A, "The dispute over the Shatt al-Arab waterway was a major issue between:", ["Iraq and Kuwait", "Iran and Iraq", "Saudi Arabia and Yemen", "Iran and the UAE"], 1,
       "Iran and Iraq (Algiers Agreement 1975; war 1980–88). Iran and the UAE dispute the Tunbs and Abu Musa islands.")

A = "Africa"
P2.match(A, "List-I (Idea)", "List-II (Thinker-statesman)", ["Ujamaa", "Consciencism", "Négritude", "Zambian Humanism"],
         ["Léopold Sédar Senghor", "Kenneth Kaunda", "Julius Nyerere", "Kwame Nkrumah"],
         ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 0,
         "Ujamaa: Nyerere. Consciencism: Nkrumah. Négritude: Senghor. Humanism: Kaunda.")
P2.mcq(A, "The New Partnership for Africa's Development (NEPAD) was adopted in:", ["1999", "2001", "2002", "2008"], 1,
       "At the OAU summit in Lusaka, 2001, a year before the African Union was launched in 2002.")
P2.si(A, "South Sudan became independent in July 2011.", "On independence, South Sudan became the 54th member state of the African Union.", SI_TT,
      "Both are true. Morocco's return in 2017 later brought AU membership to 55.")
P2.mcq(A, "Morocco rejoined the African Union in:", ["1984", "2002", "2017", "2020"], 2,
       "2017. Morocco had left the OAU in 1984 over the admission of the Sahrawi Republic.")
P2.mcq(A, "The 'Ezulwini Consensus' (2005) sets out the African Union's common position on:",
       ["The AfCFTA rules of origin", "Reform of the UN Security Council", "Climate finance", "External debt relief"], 1,
       "It demands at least two permanent seats with full rights, including the veto, and five non-permanent seats for Africa.")

A = "Europe, Russia & Former Soviet Region"
P2.stm(A, "Arrange the following in chronological order:",
       ["Single European Act signed", "Treaty of Lisbon enters into force", "Schengen Agreement signed", "Treaty of Amsterdam signed", "Treaty of Nice signed"],
       ["C, A, D, E, B", "A, C, D, E, B", "C, A, E, D, B", "C, D, A, E, B"], 0,
       "Schengen 1985, SEA 1986, Amsterdam 1997, Nice 2001, Lisbon in force 2009.")
P2.match(A, "List-I (Doctrine)", "List-II (Core idea)", ["Primakov Doctrine", "Sinatra Doctrine", "'Gerasimov Doctrine'", "Hallstein Doctrine"],
         ["Non-recognition of states that recognised the GDR", "Freedom for Warsaw Pact states to choose their own path",
          "A multipolar world to counterbalance US dominance", "Blending military and non-military means of conflict"],
         ["A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-III, B-IV, C-II, D-I", "A-III, B-II, C-I, D-IV"], 0,
         "Primakov: multipolarity. Sinatra: 'they do it their way'. Gerasimov: a label for blended non-linear warfare. Hallstein: West Germany's non-recognition policy.")
P2.si(A, "The United Kingdom left the European Union on 31 January 2020.", "The UK held its referendum on EU membership in June 2016.", SI_TT,
      "Both are true. The referendum was held on 23 June 2016, and the UK's exit took effect on 31 January 2020.")
P2.mcq(A, "Which of the following is NOT a member of the Collective Security Treaty Organization (CSTO)?",
       ["Kyrgyzstan", "Belarus", "Uzbekistan", "Tajikistan"], 2, "Uzbekistan suspended its participation in 2012 and is not a member. Kyrgyzstan, Belarus and Tajikistan are members.")
P2.mcq(A, "The Minsk agreements (2014–15) sought to settle the conflict in:", ["Georgia", "Eastern Ukraine (Donbas)", "Transnistria", "Nagorno-Karabakh"], 1,
       "Minsk I and II concerned the Donbas conflict in eastern Ukraine.")
P2.mcq(A, "The Eurasian Economic Union came into force in:", ["2000", "2010", "2015", "2019"], 2,
       "1 January 2015. The 2000 date is EurAsEC, and 2010 is the customs union.")

A = "Americas"
P2.stm(A, "Which of the following statements are correct?",
       ["The OAS Charter was signed at Bogotá in 1948.", "The Rio Treaty (Inter-American Treaty of Reciprocal Assistance) was signed in 1947.",
        "The Alliance for Progress was launched by President Kennedy in 1961.", "The Good Neighbor Policy is associated with President Theodore Roosevelt."],
       ["A, B and C only", "A, B, C and D", "B, C and D only", "A and C only"], 0,
       "The Good Neighbor Policy belongs to Franklin D. Roosevelt. Theodore Roosevelt is linked to the 1904 Corollary.")
P2.mcq(A, "The Roosevelt Corollary (1904) to the Monroe Doctrine asserted:",
       ["A US pledge of non-intervention in Latin America", "A US right to exercise 'international police power' in the Western Hemisphere",
        "A ban on further European colonisation in the Americas", "An 'Open Door' for trade with China"], 1,
       "It claimed a US right to intervene in Latin American states. The non-intervention pledge was FDR's later policy, and the ban on colonisation was the 1823 Monroe Doctrine itself.")
P2.mcq(A, "Which regional body brings together the 33 Latin American and Caribbean states but excludes the US and Canada?",
       ["OAS", "CELAC", "Mercosur", "ALBA"], 1, "CELAC was formed in 2010–11. The OAS includes the US and Canada.")
P2.mcq(A, "The Bay of Pigs invasion (April 1961) took place under US President:", ["Dwight D. Eisenhower", "John F. Kennedy", "Lyndon B. Johnson", "Richard Nixon"], 1,
       "It took place under Kennedy, though the plan had been prepared under Eisenhower.")

A = "Thinkers, Books & Authors"
P2.match(A, "List-I (Author)", "List-II (Work)", ["Hans J. Morgenthau", "Reinhold Niebuhr", "John H. Herz", "Raymond Aron"],
         ["Peace and War: A Theory of International Relations", "Moral Man and Immoral Society", "Political Realism and Political Idealism",
          "Scientific Man versus Power Politics"],
         ["A-IV, B-II, C-III, D-I", "A-II, B-IV, C-III, D-I", "A-IV, B-III, C-II, D-I", "A-IV, B-II, C-I, D-III"], 0,
         "Morgenthau 1946, Niebuhr 1932, Herz 1951, Aron (Paix et guerre, 1962).")
P2.mcq(A, "'The Rise and Fall of the Great Powers' (1987) was written by:", ["Robert Gilpin", "Paul Kennedy", "Charles Kindleberger", "Immanuel Wallerstein"], 1,
       "Paul Kennedy. Gilpin wrote War and Change in World Politics.")
P2.mcq(A, "Who wrote 'Imagined Communities'?", ["Ernest Gellner", "Benedict Anderson", "Eric Hobsbawm", "Anthony D. Smith"], 1,
       "Benedict Anderson (1983). Gellner and Hobsbawm each wrote books on nations and nationalism.")
P2.si(A, "Robert Gilpin wrote 'War and Change in World Politics'.",
      "Gilpin argued that hegemonic wars arise from a disequilibrium between the distribution of power and the governance of the international system.", SI_TT,
      "Both are true. This is the core of Gilpin's 1981 argument.")

A = "Contemporary International Developments"
P2.mcq(A, "The theme of India's G20 Presidency (2023) was:",
       ["Recover Together, Recover Stronger", "One Earth, One Family, One Future", "Building a Just World and a Sustainable Planet",
        "Solidarity, Equality, Sustainability"], 1,
       "Vasudhaiva Kutumbakam: One Earth, One Family, One Future. The other three were the themes of Indonesia (2022), Brazil (2024) and South Africa (2025).")
P2.stm(A, "Which of the following statements about the recent expansion of BRICS are correct?",
       ["Egypt, Ethiopia, Iran and the UAE became members on 1 January 2024.", "Argentina declined its invitation to join.",
        "Indonesia became a full member in January 2025.", "Saudi Arabia formally confirmed full membership in 2024."],
       ["A, B and C only", "A, B, C and D", "A and C only", "B, C and D only"], 0,
       "Saudi Arabia was invited but did not formally confirm full membership.")
P2.mcq(A, "The first Global Stocktake under the Paris Agreement concluded at:", ["COP26, Glasgow", "COP27, Sharm el-Sheikh", "COP28, Dubai", "COP29, Baku"], 2,
       "COP28 (2023), as part of the 'UAE Consensus'. COP27 is known for the loss-and-damage fund and COP29 for the new climate-finance goal.")
P2.mcq(A, "India first convened the 'Voice of the Global South' Summit (virtually) in:", ["November 2022", "January 2023", "September 2023", "January 2024"], 1,
       "12–13 January 2023, at the start of India's G20 Presidency.")

GROUPS1 = {"reading": READING, "di": DI}
GROUPS2 = {"irp": IR_PASSAGE}
