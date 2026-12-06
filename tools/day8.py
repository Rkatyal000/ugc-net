"""Day 8 (11 Dec 2026) — HARD paper. Focus slices: evaluation systems (CBCS, grading, CCE), research writing and
citation styles, public-health-equity passage, group and intercultural communication, time-and-work and pipes,
Indian logic (anumana, hetvabhasa, vyapti), survey-response DI, software/OS/file formats, climate science, university
governance; Paper II: foreign-policy analysis, end of the Cold War, conflict resolution and peacebuilding,
international law and the ICJ, India in multilateral forums, Afghanistan, Myanmar/Indonesia/Vietnam, India–West Asia,
apartheid South Africa, Ukraine/Georgia/Caucasus, Brazil, geopoliticians, and leadership changes 2022–25."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qformat import Paper, SI, AR, SI_TT, SI_TF, SI_FT, AR_EXPL, AR_NOEXPL, AR_TF

# =====================================================================================
# PAPER I
# =====================================================================================
P1 = Paper()

READING = {
    "title": "Read the passage carefully and answer the questions that follow.",
    "text": (
        "Public health has long celebrated averages: life expectancy rises, infant mortality falls, and a nation "
        "congratulates itself. Averages, however, can conceal as much as they reveal. When health outcomes are broken "
        "down by income, caste, gender or place of residence, a striking pattern appears: health does not simply divide "
        "the poor from everyone else but improves step by step with each rung of the social ladder. This gradient implies "
        "that ill health is not confined to a marginal group that charity can rescue; it is woven into the ordinary "
        "distribution of resources, power and opportunity. Programmes that target only the poorest therefore tend to treat "
        "the bottom of the slope while leaving its gradient intact, and they often carry a stigma that discourages the very "
        "people they aim to reach. Universal programmes avoid stigma but may be captured by those who are already better "
        "placed to use them, so that a free clinic becomes, in practice, a resource mainly for those who can afford the bus "
        "fare and the lost wages of a day's absence. The more promising path combines the two logics: services are offered "
        "to everyone, but their scale and intensity are increased in proportion to need. Such an approach requires data "
        "fine-grained enough to show who is being missed, and a willingness to measure success not by the national average "
        "but by the narrowing of gaps. Equity, in this sense, is not the same as equality. Equal provision to unequal people "
        "may simply reproduce the inequality that existed before the intervention began."
    ),
}
DI = {
    "title": "Study the table and answer the questions that follow. Responses of 1,200 students from four faculties to the "
             "statement 'Online classes are as effective as offline classes' (number of respondents).",
    "table": {
        "headers": ["Faculty", "Strongly agree", "Agree", "Neutral", "Disagree", "Strongly disagree", "Total"],
        "rows": [["Arts", "30", "90", "60", "75", "45", "300"],
                 ["Science", "30", "80", "45", "60", "35", "250"],
                 ["Commerce", "50", "110", "40", "30", "20", "250"],
                 ["Engineering", "60", "140", "80", "90", "30", "400"]],
    },
}

A = "Teaching Aptitude"
P1.stm(A, "Which of the following are features of the Choice Based Credit System (CBCS) as recommended by the UGC?",
       ["Courses are grouped as core, elective and ability-enhancement courses.",
        "Performance is graded on a 10-point scale.",
        "The SGPA is the credit-weighted average of the grade points earned in a semester.",
        "The CGPA is the simple arithmetic mean of the SGPAs, whatever the credits in each semester.",
        "Students may choose courses offered by other departments."],
       ["A, B and E only", "A, B, C and E only", "A, B, C, D and E", "B, C, D and E only"], 1,
       "CBCS uses core, elective and ability-enhancement courses, a 10-point grading scale, credit-weighted SGPA and "
       "inter-disciplinary choice. D is false: the CGPA is also credit-weighted, not a simple mean of SGPAs.")
P1.match(A, "List-I (Type of evaluation)", "List-II (Main purpose)",
         ["Placement evaluation", "Formative evaluation", "Diagnostic evaluation", "Summative evaluation"],
         ["Identifying the causes of persistent learning difficulties",
          "Determining a learner's entry behaviour before instruction begins",
          "Certifying achievement at the end of a course",
          "Monitoring progress during instruction to give feedback"],
         ["A-II, B-I, C-IV, D-III", "A-II, B-IV, C-I, D-III", "A-I, B-IV, C-II, D-III", "A-II, B-III, C-I, D-IV"], 1,
         "Placement checks entry behaviour, formative monitors progress during teaching, diagnostic probes the causes of "
         "persistent difficulties and summative certifies end-of-course achievement. The common trap swaps formative and "
         "diagnostic: both happen during instruction, but only diagnostic looks for root causes.")
P1.mcq(A, "In one semester a student earns grade A (8 points) in a 4-credit course, B+ (7 points) in a 3-credit course and "
          "O (10 points) in a 3-credit course. Under the UGC CBCS method, the SGPA is:",
       ["8.00", "8.33", "8.50", "8.30"], 3,
       "SGPA = (4×8 + 3×7 + 3×10) / (4 + 3 + 3) = 83 / 10 = 8.30. 8.33 is the trap: it is the simple mean of the grade "
       "points (25/3), which ignores credits.")
P1.si(A, "In Continuous and Comprehensive Evaluation (CCE), 'comprehensive' refers to covering both scholastic and "
         "co-scholastic areas of a learner's development.",
      "In CCE, formative assessment is carried out only once, at the end of each term.", SI_TF,
      "Statement I is correct. Statement II is false: formative assessment is continuous and spread through the term. "
      "The end-of-term test is the summative component.")
P1.mcq(A, "Under 'grading on the curve' (relative grading), a student's grade is determined mainly by:",
       ["Pre-set percentage cut-offs that apply to every batch",
        "The student's position relative to the scores of classmates",
        "Improvement over the student's own previous performance",
        "The number of credits the student has completed"], 1,
       "Curve grading is norm-referenced: grades depend on the distribution of scores in the group. Fixed cut-offs describe "
       "absolute grading, and comparing a learner with their own earlier performance is ipsative assessment.")

A = "Research Aptitude"
P1.stm(A, "Arrange the following chapters of an empirical thesis in their conventional sequence:",
       ["Discussion", "Introduction", "Results / Findings", "Review of literature", "Methodology"],
       ["B, D, E, C, A", "B, E, D, C, A", "D, B, E, C, A", "B, D, E, A, C"], 0,
       "The conventional order is Introduction, Review of literature, Methodology, Results and then Discussion. The "
       "discussion interprets the results, so it cannot come before them, and the methodology rests on the literature reviewed.")
P1.match(A, "List-I (Citation style)", "List-II (Characteristic in-text practice)",
         ["APA", "MLA", "Chicago (notes–bibliography)", "Vancouver"],
         ["Author–page citation without the year, e.g. (Sen 45)",
          "Numbered citations in order of first appearance",
          "Author–date citation, e.g. (Sen, 1999)",
          "Footnotes or endnotes supported by a bibliography"],
         ["A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-III, B-IV, C-I, D-II", "A-III, B-I, C-IV, D-II"], 3,
         "APA uses author–date, MLA author–page, Chicago notes–bibliography uses footnotes or endnotes, and Vancouver uses "
         "numbers in order of citation. The usual trap swaps APA and MLA, but MLA in-text citations omit the year.")
P1.mcq(A, "Under the APA Publication Manual (7th edition), an in-text citation uses the first author's surname followed by "
          "'et al.' from the very first citation when the work has:",
       ["Two or more authors", "Three or more authors", "Six or more authors", "Twenty-one or more authors"], 1,
       "APA 7 uses 'et al.' from the first citation for three or more authors. The six-author rule was part of APA 6, and "
       "the 21-author figure concerns the reference list, not in-text citations.")
P1.mcq(A, "In footnote referencing, the abbreviation 'op. cit.' indicates:",
       ["The same source as the immediately preceding note",
        "A work already cited earlier, but not in the immediately preceding note",
        "The same page of a work cited earlier",
        "That the material is quoted from a secondary source"], 1,
       "'Op. cit.' (opere citato, 'in the work cited') points back to a work cited earlier. 'Ibid.' refers to the "
       "immediately preceding note, and 'loc. cit.' to the same place or page.")
P1.stm(A, "Which of the following statements about reference lists and bibliographies are correct?",
       ["A reference list contains only the works actually cited in the text.",
        "A bibliography may also include works consulted but not cited.",
        "MLA style titles its list 'Works Cited'.",
        "APA style titles its list 'Bibliography'.",
        "Chicago's notes–bibliography system normally ends with a bibliography."],
       ["A, C and E only", "A, B, C, D and E", "A, B, C and E only", "B, C, D and E only"], 2,
       "APA titles its list 'References', not 'Bibliography', so D is false. The other four statements are correct, so the "
       "option that leaves out B misses a true statement.")

A = "Comprehension"
P1.mcq(A, "The central argument of the passage is that:",
       ["National averages are the most reliable measure of public health",
        "Health programmes should target only the poorest groups",
        "Universal health services should be abolished because they are captured by the better-off",
        "Health equity requires attention to the social gradient and to narrowing gaps, not just to averages"], 3,
       "The passage criticises reliance on averages and ends by defining success as 'the narrowing of gaps'. It criticises "
       "both purely targeted and purely universal programmes, so neither of those can be its central claim.", group="reading")
P1.mcq(A, "As used in the passage, the 'gradient' in health refers to the fact that:",
       ["Health improves progressively with each step up the social ladder",
        "Only the poorest group suffers from ill health",
        "Health outcomes are the same across all income groups",
        "Health declines as people move to cities"], 0,
       "The passage says health 'improves step by step with each rung of the social ladder'. The trap, that only the poor "
       "are unhealthy, is exactly what the author says the gradient disproves.", group="reading")
P1.mcq(A, "According to the passage, a weakness of universal programmes is that they:",
       ["Carry a stigma that deters the poor",
        "Are always more expensive than targeted programmes",
        "May be used mainly by those already better placed to use them",
        "Cannot be measured by national averages"], 2,
       "The free-clinic example shows universal services being 'captured' by those who can afford bus fare and lost wages. "
       "Stigma is the passage's criticism of targeted programmes, not universal ones.", group="reading")
P1.mcq(A, "The approach the author favours is best described as:",
       ["Identical services for all, irrespective of need",
        "Services for everyone, with their scale and intensity increased in proportion to need",
        "Services only for the poorest, delivered through charity",
        "Leaving health provision to the market"], 1,
       "The author wants to combine the two logics: services 'offered to everyone' but scaled 'in proportion to need'. "
       "Identical provision for all is what the final sentences warn may reproduce inequality.", group="reading")
P1.mcq(A, "Which of the following can be inferred from the passage's distinction between equity and equality?",
       ["Providing identical services to unequal groups may leave existing disparities unchanged",
        "Equality of provision always produces equity of outcome",
        "Equity requires abolishing universal services",
        "Equity and equality are interchangeable terms in public health"], 0,
       "The passage says 'equal provision to unequal people may simply reproduce the inequality' that existed before. That "
       "directly contradicts the claim that equal provision always yields equitable outcomes.", group="reading")

A = "Communication"
P1.match(A, "List-I (Stage in Tuckman's model)", "List-II (Characteristic)",
         ["Forming", "Storming", "Norming", "Performing"],
         ["Members test boundaries, and conflicts over roles and tasks surface",
          "Cohesion develops and shared standards of behaviour are accepted",
          "Members work interdependently and concentrate on the task",
          "Members orient themselves and depend heavily on the leader"],
         ["A-IV, B-II, C-I, D-III", "A-IV, B-I, C-III, D-II", "A-IV, B-I, C-II, D-III", "A-I, B-IV, C-II, D-III"], 2,
         "Forming is orientation and dependence on the leader, storming is conflict, norming builds cohesion and shared "
         "norms, and performing is interdependent task work. The near-miss swaps storming and norming, which reverses the "
         "conflict-then-cohesion sequence.")
P1.stm(A, "Which of the following are dimensions of national culture in Geert Hofstede's framework?",
       ["Power distance", "Individualism versus collectivism", "Uncertainty avoidance",
        "High-context versus low-context communication", "Long-term versus short-term orientation"],
       ["A, B, C, D and E", "A, B and C only", "A, B, C and E only", "A, C, D and E only"], 2,
       "Power distance, individualism, uncertainty avoidance and long-term orientation are Hofstede dimensions, along with "
       "masculinity–femininity and indulgence. The high-context versus low-context distinction comes from Edward T. Hall, not Hofstede.")
P1.mcq(A, "In intercultural communication, the tendency to judge the practices of another culture by the standards of one's "
          "own culture is called:",
       ["Cultural relativism", "Acculturation", "Stereotyping", "Ethnocentrism"], 3,
       "Ethnocentrism treats one's own culture as the yardstick. Cultural relativism is the opposite: it judges practices "
       "in their own cultural context. Stereotyping is an over-generalisation about members of a group.")
P1.mcq(A, "In small-group communication network studies (Bavelas, Leavitt), which network is the most centralised, with "
          "every message passing through a single member?",
       ["Wheel", "Circle", "All-channel", "Chain"], 0,
       "In the wheel, all members communicate only through the central person. The chain is partly centralised, while the "
       "circle and all-channel networks are decentralised.")

A = "Mathematical Reasoning"
P1.mcq(A, "Pipe A can fill a tank in 12 hours and pipe B in 15 hours, while pipe C can empty the full tank in 20 hours. "
          "If all three are opened together on an empty tank, it will be full in:",
       ["10 hours", "6 hours 40 minutes", "5 hours", "12 hours"], 0,
       "Net rate = 1/12 + 1/15 − 1/20 = (5 + 4 − 3)/60 = 1/10, so 10 hours. 6 h 40 min ignores the outlet, and 5 hours "
       "wrongly adds the outlet's rate.")
P1.mcq(A, "A is twice as efficient as B, and together they finish a job in 18 days. In how many days can A alone finish it?",
       ["36 days", "54 days", "27 days", "24 days"], 2,
       "Let B's daily rate be x, so A's is 2x and 3x = 1/18, giving x = 1/54. A's rate is 1/27, so A takes 27 days. "
       "54 days is B's time, and 36 days wrongly doubles the joint time.")
P1.mcq(A, "12 men can complete a piece of work in 20 days working 8 hours a day. How many days will 24 men take to complete "
          "a piece of work twice as large, working 10 hours a day?",
       ["8 days", "16 days", "12 days", "20 days"], 1,
       "The work needs 12 × 20 × 8 = 1,920 man-hours, so twice the work needs 3,840. 24 men × 10 hours = 240 man-hours a day, "
       "and 3,840 / 240 = 16 days. 8 days is the trap for forgetting that the work is doubled.")
P1.mcq(A, "A pipe can fill a tank in 6 hours, but because of a leak at the bottom it takes 8 hours. How long will the leak "
          "alone take to empty the full tank?",
       ["2 hours", "14 hours", "24 hours", "48 hours"], 2,
       "Leak rate = 1/6 − 1/8 = 1/24 of the tank per hour, so 24 hours. 2 hours simply subtracts the times, which is a "
       "common but invalid shortcut.")
P1.mcq(A, "A can finish a job in 10 days and B in 15 days. If they work on alternate days, starting with A, the job is "
          "completed in:",
       ["6 days", "12.5 days", "13 days", "12 days"], 3,
       "Each two-day cycle completes 1/10 + 1/15 = 1/6 of the job, so six cycles (12 days) complete it exactly. 6 days is "
       "the time if they worked together every day.")

A = "Logical Reasoning"
P1.match(A, "List-I (Member of the Nyaya five-membered inference)", "List-II (Function)",
         ["Pratijñā", "Udāharaṇa", "Upanaya", "Nigamana"],
         ["Statement of the thesis to be proved",
          "Restatement of the thesis as now established",
          "Statement of the universal concomitance, supported by an example",
          "Application of the universal rule to the case at hand"],
         ["A-I, B-III, C-IV, D-II", "A-II, B-III, C-IV, D-I", "A-I, B-IV, C-III, D-II", "A-I, B-III, C-II, D-IV"], 0,
         "Pratijñā states the thesis, udāharaṇa gives the universal rule with an example, upanaya applies it to the case and "
         "nigamana concludes. The main trap swaps pratijñā and nigamana: both state the thesis, but only nigamana does so as proved.")
P1.mcq(A, "In the standard Nyaya inference 'The hill has fire, because it has smoke; whatever has smoke has fire, as in a "
          "kitchen', the paksha (minor term) is:",
       ["The hill", "Fire", "Smoke", "The kitchen"], 0,
       "The paksha is the subject about which something is inferred, which here is the hill. Fire is the sādhya (major term), "
       "smoke is the hetu (middle term), and the kitchen is a sapaksha, a similar instance.")
P1.stm(A, "Which of the following are among the five hetvābhāsas (fallacies of the middle term) recognised in Nyaya?",
       ["Viruddha", "Satpratipakṣa", "Bādhita", "Upamāna", "Asiddha"],
       ["A, C and E only", "A, B, C, D and E", "A, B, D and E only", "A, B, C and E only"], 3,
       "The five are savyabhicāra, viruddha, satpratipakṣa, asiddha and bādhita. Upamāna (comparison) is a pramāṇa, a means "
       "of valid knowledge, not a fallacy.")
P1.mcq(A, "'Sound is eternal, because it is produced.' Since whatever is produced is non-eternal, the reason here proves the "
          "opposite of the thesis. This is the hetvābhāsa called:",
       ["Savyabhicāra", "Viruddha", "Asiddha", "Satpratipakṣa"], 1,
       "A viruddha (contradictory) hetu is pervaded by the absence of the sādhya and so proves the opposite. Savyabhicāra is "
       "an inconclusive middle found with and without the sādhya, so it does not prove the contrary.")
P1.si(A, "Vyāpti is the relation of invariable concomitance between the hetu and the sādhya.",
      "In Nyaya, svārthānumāna (inference for oneself) must be set out in all five formal members.", SI_TF,
      "Statement I is correct: vyāpti is the logical ground of anumāna. Statement II is false: the five-membered form belongs "
      "to parārthānumāna (inference for others), used to convince someone else.")

A = "Data Interpretation"
P1.mcq(A, "Which faculty has the highest percentage of its respondents who 'Agree' or 'Strongly agree'?",
       ["Arts", "Science", "Commerce", "Engineering"], 2,
       "Agreement shares are Arts 120/300 = 40%, Science 110/250 = 44%, Commerce 160/250 = 64% and Engineering 200/400 = 50%. "
       "Engineering has the largest count (200) but not the largest share.", group="di")
P1.mcq(A, "What percentage of all 1,200 respondents chose 'Agree' (excluding 'Strongly agree')?",
       ["49.2%", "35.0%", "37.5%", "42.0%"], 1,
       "Agree totals 90 + 80 + 110 + 140 = 420, and 420/1200 = 35%. 49.2% wrongly adds 'Strongly agree' (590/1200).",
       group="di")
P1.mcq(A, "The ratio of 'Strongly agree' responses in Commerce to 'Strongly disagree' responses in Arts is:",
       ["10 : 9", "9 : 10", "5 : 4", "6 : 5"], 0,
       "50 : 45 = 10 : 9. 9 : 10 reverses the order asked for.", group="di")
P1.mcq(A, "In how many faculties does the number of respondents who agree (Agree + Strongly agree) EXCEED the number who "
          "disagree (Disagree + Strongly disagree)?",
       ["1", "2", "4", "3"], 3,
       "Arts 120 vs 120 (equal, so not exceeding), Science 110 vs 95, Commerce 160 vs 50 and Engineering 200 vs 120. That "
       "makes three faculties. Answering 4 counts the Arts tie as an excess.", group="di")
P1.mcq(A, "Engineering's share of all 'Neutral' responses is approximately:",
       ["20.0%", "33.3%", "35.6%", "26.7%"], 2,
       "Neutral totals 60 + 45 + 40 + 80 = 225, and 80/225 = 35.6%. 33.3% is Engineering's share of all respondents, and "
       "20% is the neutral share within Engineering.", group="di")

A = "ICT"
P1.match(A, "List-I (File format)", "List-II (Characteristic)",
         ["SVG", "PNG", "JPEG", "GIF"],
         ["Palette of up to 256 colours, with support for simple animation",
          "XML-based vector graphics that scale without loss of quality",
          "Lossless compressed raster image",
          "Lossy compression widely used for photographs"],
         ["A-II, B-IV, C-III, D-I", "A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-II, B-I, C-IV, D-III"], 2,
         "SVG is XML vector graphics, PNG is lossless raster, JPEG is lossy for photographs, and GIF is a 256-colour "
         "palette format that supports animation. The near-miss swaps PNG and JPEG, which reverses lossless and lossy.")
P1.stm(A, "Which of the following are open-source software?",
       ["The Linux kernel", "LibreOffice", "Microsoft Excel", "Mozilla Firefox", "Apache HTTP Server"],
       ["A, B and E only", "A, B, D and E only", "A, B, C, D and E", "B, D and E only"], 1,
       "Linux, LibreOffice, Firefox and the Apache HTTP Server are all released under open-source licences. Microsoft Excel "
       "is proprietary, even though it can be used free on the web.")
P1.mcq(A, "Which of the following audio file formats uses lossless compression?",
       ["MP3", "AAC", "FLAC", "WMA (standard)"], 2,
       "FLAC (Free Lossless Audio Codec) reproduces the original audio exactly. MP3, AAC and standard WMA are lossy and "
       "discard data to reduce file size.")
P1.mcq(A, "The Android operating system is built on a modified version of the:",
       ["Windows NT kernel", "XNU (Darwin) kernel", "FreeBSD kernel", "Linux kernel"], 3,
       "Android uses a modified Linux kernel. XNU is the kernel of Apple's macOS and iOS, which is the usual trap for a "
       "mobile operating system.")

A = "People, Development & Environment"
P1.mcq(A, "The Intergovernmental Panel on Climate Change (IPCC) was established by:",
       ["UNEP and UNDP in 1992", "WMO and UNEP in 1988", "WMO and UNESCO in 1979", "WMO and UNEP in 1992"], 1,
       "The IPCC was set up in 1988 by the World Meteorological Organization and UNEP. 1992 is the year of the UNFCCC at Rio, "
       "and 1979 is the First World Climate Conference.")
P1.match(A, "List-I (IPCC body)", "List-II (Focus)",
         ["Working Group I", "Working Group II", "Working Group III", "Task Force on National Greenhouse Gas Inventories"],
         ["Mitigation of climate change", "Methodologies for national greenhouse gas inventories",
          "The physical science basis", "Impacts, adaptation and vulnerability"],
         ["A-III, B-I, C-IV, D-II", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II"], 3,
         "WG I covers the physical science basis, WG II impacts, adaptation and vulnerability, WG III mitigation, and the Task "
         "Force inventory methodologies. The common trap swaps WG II and WG III.")
P1.stm(A, "Which of the following statements about Global Warming Potential (GWP) are correct?",
       ["Carbon dioxide has a GWP of 1 by definition.",
        "Methane's 100-year GWP is higher than that of carbon dioxide.",
        "Nitrous oxide's 100-year GWP is lower than that of methane.",
        "Sulphur hexafluoride has one of the highest GWPs of the gases covered by the Kyoto Protocol.",
        "The GWP value of a gas depends on the time horizon chosen."],
       ["A, B, D and E only", "A, B, C, D and E", "A, B and D only", "B, C, D and E only"], 0,
       "C is false: nitrous oxide's 100-year GWP is roughly ten times methane's (about 270 against about 28 in recent IPCC "
       "assessments). SF6 runs into the tens of thousands, and GWP values change with the time horizon.")
P1.si(A, "The oceans absorb a substantial share of human carbon dioxide emissions and act as a carbon sink.",
      "Increased absorption of carbon dioxide by the oceans raises the pH of seawater.", SI_TF,
      "Statement I is correct. Statement II is false: dissolved CO2 forms carbonic acid and lowers the pH, which is ocean "
      "acidification.")
P1.mcq(A, "The IPCC shared the 2007 Nobel Peace Prize with:",
       ["Wangari Maathai", "Kofi Annan", "Al Gore", "Mohamed ElBaradei"], 2,
       "The 2007 prize went jointly to the IPCC and Al Gore. Maathai won in 2004, Annan (with the UN) in 2001 and ElBaradei "
       "(with the IAEA) in 2005.")
P1.ar(A, "Peatlands are important terrestrial carbon sinks.",
      "Waterlogged, oxygen-poor conditions in peatlands slow the decomposition of dead plant matter, so carbon accumulates over time.",
      AR_EXPL,
      "Both are true, and slow decomposition under waterlogging is precisely why peat stores carbon. Draining peat reverses "
      "this and releases CO2.")

A = "Higher Education System"
P1.match(A, "List-I (Institution)", "List-II (Legal category)",
         ["Jawaharlal Nehru University, New Delhi", "Banasthali Vidyapith, Rajasthan", "Indian Institute of Technology Bombay", "University of Mumbai"],
         ["State university", "Institution of National Importance", "Central university", "Deemed-to-be university"],
         ["A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II"], 0,
         "JNU is a central university (JNU Act, 1966); Banasthali Vidyapith is deemed to be a university under Section 3 of the UGC Act; "
         "IIT Bombay is an Institution of National Importance under the Institutes of Technology Act, 1961; the University of Mumbai is a state university. "
         "The usual trap is treating an IIT as a central university.")
P1.stm(A, "Which of the following statements about central universities in India are correct?",
       ["They are established by an Act of Parliament.",
        "The President of India is the Visitor of central universities.",
        "The Governor of the state in which a central university is located is its Chancellor.",
        "The Central Universities Act, 2009 established several new central universities."],
       ["A, B, C and D", "A, B and D only", "A and B only", "B, C and D only"], 1,
       "C is false: Governors are typically ex officio Chancellors of STATE universities. Central universities have the "
       "President as Visitor and their own Chancellors.")
P1.mcq(A, "A private university in India is established through:",
       ["An Act of Parliament", "A notification under Section 3 of the UGC Act", "An Act of the State Legislature",
        "An order of the AICTE"], 2,
       "Private universities are created by State Acts and must conform to the UGC (Establishment of and Maintenance of "
       "Standards in Private Universities) Regulations, 2003. Section 3 notifications are for deemed universities.")
P1.mcq(A, "Institutions such as the IITs and AIIMS derive their status as 'Institutions of National Importance' from:",
       ["An Act of Parliament", "Section 3 of the UGC Act", "An accreditation grade from NAAC", "A resolution of the AICTE"], 0,
       "Institutions of National Importance are declared by Acts of Parliament, such as the Institutes of Technology Act, "
       "1961. They are not deemed universities under Section 3 of the UGC Act.")
P1.mcq(A, "Which entry of the Seventh Schedule of the Constitution names Banaras Hindu University, Aligarh Muslim University "
          "and Delhi University?",
       ["Entry 66, Union List", "Entry 25, Concurrent List", "Entry 32, State List", "Entry 63, Union List"], 3,
       "Entry 63 of List I names these three universities and other institutions declared by Parliament to be of national "
       "importance. Entry 66 is about coordinating standards, and Entry 32 of the State List covers other universities.")
P1.stm(A, "Arrange the following in chronological order:",
       ["UGC Act passed", "IGNOU established", "Universities of Calcutta, Bombay and Madras established",
        "Central Universities Act enacted", "NAAC established"],
       ["C, A, E, B, D", "C, A, B, E, D", "A, C, B, E, D", "C, A, B, D, E"], 1,
       "The three presidency universities were founded in 1857, the UGC Act was passed in 1956, IGNOU was set up in 1985, "
       "NAAC in 1994 and the Central Universities Act in 2009. The near-miss swaps IGNOU and NAAC.")


# =====================================================================================
# PAPER II
# =====================================================================================
P2 = Paper()

IR_PASSAGE = {
    "title": "Read the passage carefully and answer the questions that follow.",
    "text": (
        "For much of the early Cold War, the study of foreign policy treated the state as a unitary and rational actor that "
        "surveyed its options, weighed costs and benefits, and chose the course most likely to maximise its interests. "
        "Graham Allison's study of the Cuban missile crisis unsettled this picture. Alongside the rational-actor account, he "
        "offered two alternative lenses. The first viewed government as a constellation of loosely allied organisations, "
        "each acting according to standard operating procedures and repertoires developed long before the crisis; outputs, "
        "on this view, are less chosen than produced. The second viewed policy as the result of bargaining among players "
        "who occupy different positions and therefore see different faces of the same problem, an insight captured in the "
        "aphorism that where one stands depends on where one sits. Neither lens denies that leaders reason, but both insist "
        "that reasoning is constrained: by routines that cannot be rewritten overnight, and by the need to build coalitions "
        "within the executive. Psychological approaches push the analysis further inside the decision-maker's head. Leaders "
        "interpret incoming information through existing beliefs, assimilating discrepant evidence to what they already "
        "expect, and small cohesive groups may suppress doubt in the interest of harmony. Critics reply that these "
        "approaches explain anomalies well but predict poorly, since almost any outcome can be attributed after the event "
        "to some routine, bargain or bias. Defenders answer that prediction is not the only test of explanation, and that "
        "the rational-actor model itself often succeeds only by reading back into decisions the intentions it claims to discover."
    ),
}

A = "IR Theories, Concepts & Approaches"
P2.mcq(A, "According to the passage, the second of Allison's alternative lenses explains policy as the outcome of:",
       ["Standard operating procedures of loosely allied organisations",
        "Value-maximising choice by a unitary state",
        "Bargaining among players whose positions shape how they see the problem",
        "Misperceptions in the minds of individual leaders"], 2,
       "The second lens is governmental (bureaucratic) politics: bargaining among players in different positions. Standard "
       "operating procedures belong to the first alternative lens, the organisational model.", group="irp")
P2.mcq(A, "The statement that outputs 'are less chosen than produced' means that, in the organisational lens:",
       ["Policy reflects routines and repertoires that existed before the crisis",
        "Leaders deliberately choose outputs to maximise the national interest",
        "Public opinion produces policy outcomes",
        "Policy is produced by bargaining between rival departments"], 0,
       "In the organisational model, behaviour flows from pre-existing procedures and repertoires rather than fresh choice. "
       "Bargaining between departments is the governmental-politics lens, not the organisational one.", group="irp")
P2.mcq(A, "The passage's remark that small cohesive groups 'may suppress doubt in the interest of harmony' describes the "
          "phenomenon analysed by:",
       ["Robert Jervis as the spiral model", "Graham Allison as governmental politics",
        "Herbert Simon as satisficing", "Irving Janis as groupthink"], 3,
       "Janis's groupthink describes cohesive groups seeking concurrence at the expense of critical appraisal. Jervis's work "
       "concerns individual misperception, the 'assimilating discrepant evidence' point in the same sentence.", group="irp")
P2.mcq(A, "According to the critics mentioned in the passage, the main weakness of the organisational, bureaucratic and "
          "psychological approaches is that they:",
       ["Assume that leaders do not reason at all",
        "Can explain outcomes after the event but offer weak prediction",
        "Ignore the Cuban missile crisis",
        "Treat the state as a unitary actor"], 1,
       "Critics say 'almost any outcome can be attributed after the event' to a routine, bargain or bias. The passage says "
       "explicitly that neither lens denies that leaders reason.", group="irp")
P2.mcq(A, "The defenders' reply implies that the rational-actor model:",
       ["Is the only approach that predicts accurately",
        "Rejects the idea that states have intentions",
        "May look successful partly because it infers intentions from the very outcomes it then explains",
        "Was abandoned after the Cuban missile crisis"], 2,
       "Defenders say the rational-actor model often succeeds 'only by reading back into decisions the intentions it claims "
       "to discover', which is a charge of circularity. They do not claim that it predicts accurately.", group="irp")
P2.match(A, "List-I (Concept / approach)", "List-II (Scholar)",
         ["Pre-theory of foreign policy", "Spiral model versus deterrence model",
          "Decision-making approach (1954)", "Operational code"],
         ["James Rosenau", "Richard Snyder, H. W. Bruck and Burton Sapin", "Alexander George", "Robert Jervis"],
         ["A-I, B-IV, C-III, D-II", "A-I, B-IV, C-II, D-III", "A-IV, B-I, C-II, D-III", "A-I, B-III, C-II, D-IV"], 1,
         "Rosenau proposed the pre-theory (1966), Jervis contrasted the spiral and deterrence models, Snyder, Bruck and "
         "Sapin pioneered the decision-making approach (1954), and Alexander George developed the operational code (1969).")
P2.stm(A, "Which of the following statements about Graham Allison's 'Essence of Decision' are correct?",
       ["It was first published in 1971.",
        "Its second edition (1999) was co-authored with Philip Zelikow.",
        "Its Model II is the 'Governmental Politics' model.",
        "Its case study is the Cuban missile crisis of 1962."],
       ["A, B, C and D", "A and D only", "B, C and D only", "A, B and D only"], 3,
       "C is false: Model II is the Organizational Behaviour (Process) model, and Governmental Politics is Model III. The "
       "other three statements are correct, so 'A and D only' leaves out a true statement.")
P2.si(A, "Irving Janis used the Bay of Pigs invasion as a leading case of groupthink.",
      "Janis treated the ExComm's handling of the Cuban missile crisis as another clear example of groupthink.", SI_TF,
      "Statement I is true. Statement II is false: Janis presented the Cuban missile crisis as a counter-example in which "
      "vigilant procedures helped avoid groupthink.")
P2.mcq(A, "Which of the following is NOT one of the five sets of variables in James Rosenau's 'pre-theory' of foreign policy?",
       ["Idiosyncratic", "Role", "Ideological", "Systemic"], 2,
       "Rosenau's five sets are idiosyncratic, role, governmental, societal and systemic. 'Ideological' sounds plausible but "
       "is not one of them.")
P2.ar(A, "The rational actor model treats the state as a unitary actor making value-maximising choices.",
      "In the rational actor model, government action is the output of the standard operating procedures of large organisations.",
      AR_TF,
      "(A) correctly describes Model I. (R) is false because it describes Model II, the organisational process model, not "
      "the rational actor model.")
P2.mcq(A, "The concept of 'cognitive dissonance', widely used in foreign-policy analysis to explain how leaders handle "
          "inconsistent information, was originally developed by:",
       ["Herbert Simon", "Leon Festinger", "Irving Janis", "Alexander George"], 1,
       "Leon Festinger developed cognitive dissonance theory (1957). Herbert Simon is linked to bounded rationality and "
       "'satisficing', a different idea about the limits of decision-making.")
P2.mcq(A, "Prospect theory, applied to foreign-policy decision-making by scholars such as Rose McDermott and Jack Levy, was "
          "developed by:",
       ["Daniel Kahneman and Amos Tversky", "Herbert Simon and James March",
        "Irving Janis and Leon Mann", "Leon Festinger and James Carlsmith"], 0,
       "Kahneman and Tversky (1979) showed that people are risk-averse over gains and risk-seeking over losses. Simon and "
       "March wrote on organisations and bounded rationality, which is a different tradition.")

A = "International History & Chronology"
P2.stm(A, "Arrange the following in chronological order:",
       ["INF Treaty signed", "Soviet invasion of Afghanistan", "Reykjavik summit",
        "Gorbachev becomes General Secretary of the CPSU", "Reagan's 'evil empire' speech"],
       ["B, D, E, C, A", "B, E, D, C, A", "B, E, C, D, A", "E, B, D, C, A"], 1,
       "Invasion of Afghanistan December 1979, 'evil empire' speech March 1983, Gorbachev March 1985, Reykjavik October 1986, "
       "INF Treaty December 1987. The near-miss puts Gorbachev before the 1983 speech.")
P2.stm(A, "Arrange the following in chronological order:",
       ["German reunification", "Chernobyl disaster", "Solidarity trade union founded in Poland",
        "Dissolution of the Soviet Union", "Fall of the Berlin Wall"],
       ["C, B, E, A, D", "B, C, E, A, D", "C, B, A, E, D", "C, E, B, A, D"], 0,
       "Solidarity 1980, Chernobyl 1986, Berlin Wall November 1989, reunification October 1990, dissolution of the USSR "
       "December 1991. Reunification cannot come before the Wall fell.")
P2.match(A, "List-I (US–Soviet summit)", "List-II (Year)",
         ["Geneva summit", "Reykjavik summit", "Washington summit (INF Treaty signed)", "Malta summit"],
         ["1986", "1985", "1989", "1987"],
         ["A-I, B-II, C-IV, D-III", "A-II, B-I, C-III, D-IV", "A-II, B-IV, C-I, D-III", "A-II, B-I, C-IV, D-III"], 3,
         "Geneva November 1985, Reykjavik October 1986, Washington December 1987 and Malta December 1989. Geneva was the first "
         "Reagan–Gorbachev meeting, so it comes before Reykjavik.")
P2.mcq(A, "The Geneva Accords of April 1988 on Afghanistan were signed by Afghanistan and Pakistan, with which two states "
          "as guarantors?",
       ["The United States and China", "The Soviet Union and India",
        "The United States and the Soviet Union", "The United Kingdom and the Soviet Union"], 2,
       "The US and USSR guaranteed the accords, which led to the Soviet withdrawal completed in February 1989. China backed "
       "the mujahideen but was not a guarantor.")
P2.si(A, "Boris Yeltsin was elected President of the Russian SFSR in June 1991.",
      "The START I Treaty was signed by George H. W. Bush and Mikhail Gorbachev in July 1991.", SI_TT,
      "Both are true: Yeltsin was elected on 12 June 1991, and START I was signed in Moscow on 31 July 1991. Reagan, who is "
      "often wrongly credited with it, had left office in 1989.")
P2.mcq(A, "The Belovezha Accords (December 1991), which declared that the USSR had ceased to exist, were signed by the "
          "leaders of:",
       ["Russia, Ukraine and Kazakhstan", "Russia, Ukraine and Belarus", "Russia, Belarus and Kazakhstan",
        "All eleven republics that met at Alma-Ata"], 1,
       "Yeltsin, Kravchuk and Shushkevich signed at Belovezha on 8 December 1991. The wider Alma-Ata Protocol of 21 December "
       "brought in eleven republics.")
P2.stm(A, "Which of the following statements about the years 1979–85 are correct?",
       ["Many historians date the 'Second Cold War' from the Soviet invasion of Afghanistan.",
        "The United States led a boycott of the 1980 Moscow Olympics.",
        "The Soviet bloc boycotted the 1984 Los Angeles Olympics.",
        "Reagan announced the Strategic Defense Initiative in 1983.",
        "Yuri Andropov succeeded Leonid Brezhnev in 1984."],
       ["A, B and D only", "A, B, C, D and E", "A, B, C and D only", "B, C, D and E only"], 2,
       "E is false: Andropov succeeded Brezhnev in November 1982, and it was Chernenko who took over in 1984. The other four "
       "statements are correct.")
P2.mcq(A, "In his address to the UN General Assembly in December 1988, Gorbachev announced:",
       ["The dissolution of the Warsaw Pact", "Soviet acceptance of a united Germany in NATO",
        "Soviet membership of the IMF", "A unilateral reduction of Soviet armed forces by 500,000 troops"], 3,
       "The December 1988 speech announced a unilateral cut of 500,000 troops. The Warsaw Pact dissolved only in 1991, and "
       "acceptance of a united Germany in NATO came in 1990.")
P2.mcq(A, "The Warsaw Pact was formally dissolved in:", ["1989", "1990", "1991", "1992"], 2,
       "It was formally dissolved on 1 July 1991, after its military structures were wound up earlier that year. The 1989 "
       "revolutions weakened it but did not formally end it.")
P2.mcq(A, "The 'Pan-European Picnic' of August 1989, which allowed East Germans to cross to the West, took place on the "
          "border between:",
       ["Austria and Czechoslovakia", "Austria and Hungary", "East and West Germany", "Hungary and Yugoslavia"], 1,
       "It took place near Sopron on the Austro-Hungarian border, where Hungary had already begun dismantling its border "
       "fence. The inner-German border opened only in November 1989.")

A = "Strategic Studies, Conflict & Security"
P2.match(A, "List-I (Concept)", "List-II (Scholar)",
         ["Structural violence", "Human needs theory of conflict",
          "Conflict transformation and the peacebuilding pyramid", "Principled negotiation"],
         ["Roger Fisher and William Ury", "John Burton", "John Paul Lederach", "Johan Galtung"],
         ["A-IV, B-III, C-II, D-I", "A-II, B-IV, C-III, D-I", "A-IV, B-II, C-III, D-I", "A-IV, B-II, C-I, D-III"], 2,
         "Galtung developed structural violence, Burton human needs theory, Lederach conflict transformation and the pyramid, "
         "and Fisher and Ury principled negotiation (Getting to Yes). The near-miss swaps Burton and Lederach.")
P2.stm(A, "Which of the following statements about Johan Galtung are correct?",
       ["He distinguished negative peace (absence of direct violence) from positive peace.",
        "He proposed a conflict triangle of attitudes, behaviour and contradiction.",
        "He founded the Journal of Peace Research in 1964.",
        "He developed the concept of 'cultural violence'.",
        "He coined the term 'human security'."],
       ["A, B and D only", "A, B, C and D only", "A, B, C, D and E", "B, C, D and E only"], 1,
       "E is false: 'human security' entered policy vocabulary through the UNDP Human Development Report of 1994. The other "
       "four statements are Galtung's contributions.")
P2.mcq(A, "In John Paul Lederach's peacebuilding pyramid, which level of leadership did he see as best placed to link the "
          "top and the grassroots?",
       ["Top-level leadership", "Grassroots leadership", "External mediators", "Middle-range leadership"], 3,
       "In Building Peace (1997), Lederach argued that middle-range leaders, such as respected academics, religious figures "
       "and NGO heads, connect elites and communities. Top-level leaders are the focus of traditional Track One diplomacy.")
P2.mcq(A, "The term 'Track Two diplomacy' (1981) is credited to:",
       ["John McDonald", "Louise Diamond", "Joseph Montville", "Roger Fisher"], 2,
       "Joseph Montville coined 'Track Two' with William Davidson in 1981. McDonald and Diamond later developed 'multi-track "
       "diplomacy' with nine tracks.")
P2.mcq(A, "The concept of 'post-conflict peace-building' entered formal UN usage through:",
       ["The Brahimi Report (2000)", "An Agenda for Peace (1992)", "In Larger Freedom (2005)",
        "The ICISS report on the Responsibility to Protect (2001)"], 1,
       "Boutros-Ghali's An Agenda for Peace (1992) set out preventive diplomacy, peacemaking, peacekeeping and post-conflict "
       "peace-building. The Brahimi Report came later and reviewed peace operations.")
P2.mcq(A, "In negotiation theory, 'BATNA', popularised by Fisher and Ury's Getting to Yes, stands for:",
       ["Bilateral Agreement Through Negotiated Arbitration", "Best Approach To a Negotiated Accord",
        "Balanced Alternative To Non-Agreement", "Best Alternative To a Negotiated Agreement"], 3,
       "BATNA is the best course a party can take if talks fail, and it sets the standard any deal must beat. The other "
       "expansions are invented look-alikes.")
P2.ar(A, "Galtung's 'structural violence' refers to avoidable harm built into social structures that prevents people from "
         "meeting their basic needs.",
      "Galtung founded the Peace Research Institute Oslo (PRIO) in 1959.", AR_NOEXPL,
      "Both statements are true, but founding PRIO is a biographical fact. It does not explain the content of the concept "
      "of structural violence.")
P2.stm(A, "Arrange the following in chronological order:",
       ["ICISS report 'The Responsibility to Protect'", "HIPPO report on UN peace operations",
        "Supplement to An Agenda for Peace", "UN Peacebuilding Commission established", "Brahimi Report"],
       ["C, E, A, D, B", "C, A, E, D, B", "E, C, A, D, B", "C, E, D, A, B"], 0,
       "Supplement to An Agenda for Peace 1995, Brahimi Report 2000, ICISS report 2001, Peacebuilding Commission 2005, HIPPO "
       "report 2015. The near-miss puts the ICISS report before Brahimi.")
P2.mcq(A, "The 'contact hypothesis', that contact between groups under appropriate conditions reduces prejudice, is "
          "associated with:",
       ["Muzafer Sherif", "Henri Tajfel", "Gordon Allport", "Herbert Kelman"], 2,
       "Allport set out the contact hypothesis in The Nature of Prejudice (1954). Sherif's Robbers Cave study stressed "
       "superordinate goals, Tajfel developed social identity theory, and Kelman ran problem-solving workshops.")
P2.mcq(A, "The Dayton Agreement (1995) ended the war in:",
       ["Kosovo", "Bosnia and Herzegovina", "Croatia", "North Macedonia"], 1,
       "Dayton ended the 1992–95 Bosnian war and created the two-entity state structure. The Kosovo conflict ended in 1999 "
       "under UNSC Resolution 1244.")

A = "UN, International Organisations & Global Governance"
P2.stm(A, "Which of the following are listed in Article 38(1) of the Statute of the International Court of Justice?",
       ["International conventions establishing rules expressly recognised by the contesting states",
        "International custom, as evidence of a general practice accepted as law",
        "The general principles of law recognised by civilised nations",
        "Judicial decisions and the teachings of the most highly qualified publicists, as subsidiary means",
        "Resolutions of the UN General Assembly, as a primary source"],
       ["A, B and C only", "A, B, C, D and E", "A, B, C and D only", "A, B, C and E only"], 2,
       "Article 38(1) lists treaties, custom, general principles and, as subsidiary means, judicial decisions and teachings. "
       "General Assembly resolutions are not listed, although they may serve as evidence of custom. 'A, B and C only' leaves out (d).")
P2.match(A, "List-I (ICJ case)", "List-II (Principle associated with it)",
         ["North Sea Continental Shelf cases (1969)", "Barcelona Traction case (1970)", "Nottebohm case (1955)",
          "Asylum case (1950)"],
         ["Regional or local custom must be proved by the state relying on it",
          "Obligations erga omnes owed to the international community as a whole",
          "Equidistance not yet a rule of customary law; the role of opinio juris",
          "A 'genuine link' is needed for a state to exercise diplomatic protection of its national"],
         ["A-III, B-II, C-IV, D-I", "A-I, B-II, C-IV, D-III", "A-III, B-IV, C-II, D-I", "A-III, B-II, C-I, D-IV"], 0,
         "North Sea: equidistance was not customary and opinio juris is required. Barcelona Traction: erga omnes. Nottebohm: "
         "genuine link. Asylum (Colombia v Peru): a regional custom must be proved. The Asylum and North Sea cases both involve "
         "custom but on different points.")
P2.mcq(A, "Under the Vienna Convention on the Law of Treaties (1969), a treaty that, at the time of its conclusion, conflicts "
          "with a peremptory norm of general international law (jus cogens) is void under:",
       ["Article 26", "Article 62", "Article 64", "Article 53"], 3,
       "Article 53 voids treaties that conflict with an existing jus cogens norm. Article 64 deals with a NEW peremptory norm "
       "emerging later, and Article 62 with a fundamental change of circumstances.")
P2.si(A, "The Vienna Convention on the Law of Treaties was adopted in 1969 and entered into force in 1980.",
      "India is a party to the Vienna Convention on the Law of Treaties.", SI_TF,
      "Statement I is true: the convention entered into force in January 1980. Statement II is false: India has not become "
      "a party, although it accepts many of the convention's rules as customary law.")
P2.mcq(A, "In the Jadhav case (India v. Pakistan), the ICJ held in 2019 that Pakistan had breached the:",
       ["Vienna Convention on Diplomatic Relations, 1961", "Vienna Convention on Consular Relations, 1963",
        "Vienna Convention on the Law of Treaties, 1969", "Third Geneva Convention, 1949"], 1,
       "The breach concerned consular access under Article 36 of the VCCR (1963). The 1961 convention covers diplomatic, "
       "not consular, relations.")
P2.ar(A, "Advisory opinions of the ICJ are legally binding on the UN organ that requests them.",
      "Under Article 96 of the UN Charter, the General Assembly and the Security Council may request an advisory opinion on "
      "any legal question.", 3,
      "(A) is false: advisory opinions are not binding in themselves, though they carry great authority. (R) correctly "
      "states Article 96(1).")
P2.mcq(A, "Judges of the International Court of Justice are elected for terms of:",
       ["Nine years, by the Security Council alone",
        "Six years, by the General Assembly and the Security Council voting independently",
        "Nine years, by the General Assembly and the Security Council voting independently",
        "Twelve years, by the General Assembly alone"], 2,
       "The 15 judges serve nine-year terms and need absolute majorities in both the General Assembly and the Security "
       "Council, which vote independently. Neither body elects them alone.")
P2.stm(A, "Arrange the following ICJ decisions in chronological order:",
       ["Gabčíkovo–Nagymaros Project judgment", "Corfu Channel (merits) judgment", "Chagos Archipelago advisory opinion",
        "Nicaragua v. United States (merits) judgment", "South West Africa cases (second phase) judgment"],
       ["B, D, E, A, C", "B, E, D, A, C", "E, B, D, A, C", "B, E, A, D, C"], 1,
       "Corfu Channel 1949, South West Africa 1966, Nicaragua 1986, Gabčíkovo–Nagymaros 1997, Chagos advisory opinion 2019. "
       "The near-miss swaps the 1966 and 1986 decisions.")
P2.mcq(A, "The ICJ delivered its advisory opinion on the Legality of the Threat or Use of Nuclear Weapons in:",
       ["1986", "1994", "1996", "2004"], 2,
       "It was delivered on 8 July 1996. 2004 is the year of the Wall advisory opinion, and 1986 of the Nicaragua merits judgment.")
P2.mcq(A, "The principle of pacta sunt servanda ('every treaty in force is binding upon the parties and must be performed by "
          "them in good faith') is stated in which article of the VCLT?",
       ["Article 26", "Article 27", "Article 31", "Article 60"], 0,
       "Article 26 states pacta sunt servanda. Article 27 bars invoking internal law to justify non-performance, Article 31 "
       "sets the general rule of interpretation, and Article 60 deals with material breach.")

A = "India's Foreign Policy & Bilateral Relations"
P2.stm(A, "Arrange the following in chronological order:",
       ["G20 Leaders' Summit in New Delhi", "Brasilia Declaration launching IBSA", "India becomes a full member of the SCO",
        "First BRIC leaders' summit at Yekaterinburg", "India begins its eighth term on the UN Security Council"],
       ["B, D, C, A, E", "D, B, C, E, A", "B, D, C, E, A", "B, C, D, E, A"], 2,
       "IBSA 2003, Yekaterinburg 2009, SCO membership 2017, UNSC term from January 2021, New Delhi G20 summit September 2023. "
       "The near-miss puts the G20 summit before the start of the 2021–22 UNSC term.")
P2.match(A, "List-I (Grouping)", "List-II (Founding or first-summit venue and year)",
         ["IBSA Dialogue Forum", "Shanghai Cooperation Organisation", "BIMSTEC", "BRIC (first leaders' summit)"],
         ["Brasilia, 2003", "Shanghai, 2001", "Yekaterinburg, 2009", "Bangkok, 1997"],
         ["A-III, B-II, C-IV, D-I", "A-I, B-IV, C-II, D-III", "A-II, B-I, C-IV, D-III", "A-I, B-II, C-IV, D-III"], 3,
         "IBSA was launched by the Brasilia Declaration (2003), the SCO founded at Shanghai (2001), BIMSTEC by the Bangkok "
         "Declaration (1997), and BRIC held its first summit at Yekaterinburg (2009).")
P2.mcq(A, "India's 2021–22 tenure on the UN Security Council was its ___ term as a non-permanent member.",
       ["seventh", "eighth", "sixth", "ninth"], 1,
       "India's terms were 1950–51, 1967–68, 1972–73, 1977–78, 1984–85, 1991–92, 2011–12 and 2021–22, making eight. Those "
       "who miss the 1950–51 term count seven.")
P2.mcq(A, "India became a full member of the Shanghai Cooperation Organisation in:",
       ["2015, at Ufa", "2018, at Qingdao", "2019, at Bishkek", "2017, at Astana"], 3,
       "India and Pakistan became full members at the Astana summit in June 2017. Ufa (2015) only began the accession "
       "process, and Qingdao (2018) was India's first summit as a full member.")
P2.mcq(A, "Which of the following is NOT a member of the G4, which jointly seeks permanent seats on the UN Security Council?",
       ["Brazil", "Germany", "South Africa", "Japan"], 2,
       "The G4 is Brazil, Germany, India and Japan. South Africa follows the African Union's Ezulwini Consensus. The "
       "'Uniting for Consensus' group, which includes Italy and Pakistan, opposes new permanent seats.")
P2.mcq(A, "The first President of the BRICS New Development Bank was:",
       ["K. V. Kamath", "Marcos Troyjo", "Dilma Rousseff", "Raghuram Rajan"], 0,
       "K. V. Kamath of India led the bank from 2015 to 2020. Marcos Troyjo of Brazil succeeded him, followed by Dilma "
       "Rousseff in 2023.")
P2.mcq(A, "The agreements establishing the New Development Bank and the BRICS Contingent Reserve Arrangement were signed at "
          "the summit held in:",
       ["Durban, 2013", "Fortaleza, 2014", "Ufa, 2015", "Goa, 2016"], 1,
       "Both were signed at Fortaleza in July 2014. Durban (2013) agreed in principle to set up the bank, which is why it is "
       "a close distractor.")
P2.ar(A, "India is not a member of the Nuclear Suppliers Group.",
      "The NSG takes decisions by consensus, and some participating governments have opposed admitting states that are not "
      "party to the NPT.", AR_EXPL,
      "Both are true. Because the NSG works by consensus, opposition from some members, notably China, has blocked India's "
      "application, so (R) explains (A).")
P2.stm(A, "Which of the following statements about India and the UN system are correct?",
       ["India contributed troops to the UN Operation in the Congo (ONUC) in the early 1960s.",
        "India deployed the first all-female Formed Police Unit in UN peacekeeping, to Liberia in 2007.",
        "India was among the founding members of the Group of 77 in 1964.",
        "India was an original member of the United Nations in 1945, before its independence.",
        "India has held a permanent seat on the UN Human Rights Council since 2006."],
       ["A, B and D only", "A, B, C, D and E", "B, C and D only", "A, B, C and D only"], 3,
       "E is false: the Human Rights Council has no permanent members, and its 47 seats are filled by election for "
       "three-year terms. A to D are all correct.")
P2.mcq(A, "The Indian delegate credited with changing the draft phrase 'All men are born free and equal' to 'All human beings "
          "are born free and equal' in the Universal Declaration of Human Rights was:",
       ["Vijaya Lakshmi Pandit", "Hansa Mehta", "Rajkumari Amrit Kaur", "Lakshmi Menon"], 1,
       "Hansa Mehta, India's representative on the Commission on Human Rights, pressed for gender-inclusive wording in "
       "Article 1. Vijaya Lakshmi Pandit is known as the first woman President of the General Assembly (1953).")
P2.mcq(A, "The IBSA Fund (IBSA Facility for Poverty and Hunger Alleviation) is managed by:",
       ["The New Development Bank", "The World Bank", "The UN Office for South-South Cooperation",
        "The Asian Development Bank"], 2,
       "The IBSA Fund is managed by the UN Office for South-South Cooperation. The New Development Bank belongs to BRICS, "
       "not IBSA.")
P2.mcq(A, "India held the G20 Presidency for the period:",
       ["1 December 2022 to 30 November 2023", "1 January to 31 December 2023",
        "1 September 2022 to 31 August 2023", "1 December 2023 to 30 November 2024"], 0,
       "G20 presidencies run from 1 December to 30 November. India took over from Indonesia and handed over to Brazil, "
       "whose presidency is the last option.")

A = "South Asia"
P2.stm(A, "Arrange the following in chronological order:",
       ["Saur Revolution in Afghanistan", "Treaty of Gandamak", "Taliban first capture Kabul",
        "Treaty of Rawalpindi", "Completion of the Soviet withdrawal from Afghanistan"],
       ["B, D, A, E, C", "D, B, A, E, C", "B, A, D, E, C", "B, D, A, C, E"], 0,
       "Gandamak 1879 (Second Anglo-Afghan War), Rawalpindi 1919 (Third), Saur Revolution April 1978, Soviet withdrawal "
       "February 1989, Taliban in Kabul September 1996.")
P2.match(A, "List-I (Event)", "List-II (Year)",
         ["Bonn Agreement", "India–Afghanistan Strategic Partnership Agreement", "US–Taliban Doha Agreement",
          "Taliban takeover of Kabul"],
         ["2011", "2020", "2001", "2021"],
         ["A-III, B-I, C-IV, D-II", "A-I, B-III, C-II, D-IV", "A-III, B-I, C-II, D-IV", "A-III, B-II, C-I, D-IV"], 2,
         "Bonn December 2001, the Strategic Partnership Agreement October 2011, Doha February 2020, Kabul August 2021. The "
         "near-miss swaps 2020 and 2021.")
P2.mcq(A, "The Salma Dam, built with Indian assistance and renamed the Afghan-India Friendship Dam in 2016, is in the "
          "province of:",
       ["Kandahar", "Herat", "Nangarhar", "Balkh"], 1,
       "The dam is on the Hari Rud in Herat province, in western Afghanistan. Kandahar is a common guess because of its "
       "prominence in the war.")
P2.mcq(A, "The Zaranj–Delaram highway, built by India's Border Roads Organisation, links Afghanistan's main ring road to the "
          "border with:",
       ["Pakistan", "Turkmenistan", "Tajikistan", "Iran"], 3,
       "Zaranj lies on the Iranian border, so the road gives Afghanistan access towards Iranian ports such as Chabahar. It "
       "was meant precisely to bypass Pakistan.")
P2.mcq(A, "The Bonn Conference (2001) chose which leader to head Afghanistan's Interim Administration?",
       ["Burhanuddin Rabbani", "Ashraf Ghani", "Hamid Karzai", "Abdullah Abdullah"], 2,
       "Hamid Karzai was chosen at Bonn. Rabbani had headed the earlier mujahideen government, and Ghani became president "
       "only in 2014.")
P2.stm(A, "Which of the following statements about Afghanistan are correct?",
       ["Afghanistan was admitted to the United Nations in 1946.",
        "Afghanistan became the eighth member of SAARC at the New Delhi summit in 2007.",
        "The Heart of Asia–Istanbul Process was launched in 2011.",
        "ISAF was authorised by UN Security Council Resolution 1386 in 2001.",
        "NATO's Resolute Support Mission replaced ISAF in 2010."],
       ["A, B and D only", "A, B, C and D only", "A, B, C, D and E", "B, C, D and E only"], 1,
       "E is false: Resolute Support replaced ISAF in January 2015. A to D are correct, so the 'A, B and D only' option "
       "wrongly leaves out the 2011 Istanbul Process.")
P2.mcq(A, "The US-led 'Operation Enduring Freedom' in Afghanistan began in:",
       ["October 2001", "September 2001", "December 2001", "March 2003"], 0,
       "Air strikes began on 7 October 2001, less than a month after 9/11. December 2001 was the Bonn Agreement, and March "
       "2003 the invasion of Iraq.")
P2.mcq(A, "Afghanistan's Wakhan Corridor separates Tajikistan from:",
       ["China", "Uzbekistan", "Pakistan", "Iran"], 2,
       "The narrow Wakhan strip runs between Tajikistan to the north and Pakistan to the south. It ends at the border with "
       "China, which it touches rather than separates.")

A = "Southeast Asia & Indo-Pacific"
P2.stm(A, "Arrange the following in chronological order:",
       ["Fall of Saigon", "Bandung Asian-African Conference", "Ne Win's military coup in Burma",
        "Proclamation of Indonesian independence", "Vietnam launches Doi Moi reforms"],
       ["D, C, B, A, E", "D, B, C, A, E", "B, D, C, A, E", "D, B, C, E, A"], 1,
       "Indonesian proclamation 1945, Bandung 1955, Ne Win's coup 1962, fall of Saigon 1975, Doi Moi 1986. Doi Moi came "
       "after reunification, not before it.")
P2.match(A, "List-I (Leader)", "List-II (Description)",
         ["Sukarno", "Suharto", "Ho Chi Minh", "Aung San"],
         ["Burmese nationalist leader assassinated in 1947",
          "Proclaimed Indonesian independence and articulated Pancasila",
          "Proclaimed the Democratic Republic of Vietnam in 1945",
          "Architect of Indonesia's 'New Order'"],
         ["A-IV, B-II, C-III, D-I", "A-II, B-IV, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-III, C-IV, D-I"], 1,
         "Sukarno proclaimed independence and articulated Pancasila, Suharto built the New Order (1966–98), Ho Chi Minh "
         "proclaimed the DRV on 2 September 1945, and Aung San was assassinated in July 1947.")
P2.si(A, "Myanmar's military seized power in a coup on 1 February 2021.",
      "ASEAN leaders agreed on a Five-Point Consensus on Myanmar at a meeting in Jakarta in April 2021.", SI_TT,
      "Both are true. The Five-Point Consensus (24 April 2021) called for an end to violence, dialogue, an ASEAN special "
      "envoy, humanitarian aid and a visit by the envoy.")
P2.mcq(A, "Indonesia's planned new capital, Nusantara, is located in:",
       ["East Kalimantan", "Sumatra", "Sulawesi", "West Java"], 0,
       "Nusantara is being built in East Kalimantan on Borneo, to relieve pressure on sinking, congested Jakarta in Java.")
P2.mcq(A, "India's Kaladan Multi-Modal Transit Transport Project links Kolkata by sea with the Myanmar port of:",
       ["Kyaukphyu", "Thilawa", "Sittwe", "Dawei"], 2,
       "Sittwe in Rakhine State is the port, with river and road links onward to Mizoram. Kyaukphyu, also in Rakhine, is "
       "the terminal of the China–Myanmar Economic Corridor.")
P2.stm(A, "Which of the following statements about Vietnam are correct?",
       ["The French defeat at Dien Bien Phu came in 1954.",
        "The 1954 Geneva Accords provided for a temporary division at the 17th parallel.",
        "China and Vietnam fought a brief border war in 1979.",
        "Vietnam joined the World Trade Organization in 2007.",
        "The United States normalised diplomatic relations with Vietnam in 1985."],
       ["A, C and D only", "A, B, C, D and E", "B, C, D and E only", "A, B, C and D only"], 3,
       "E is false: US–Vietnam relations were normalised in July 1995. Statements A to D are correct.")
P2.ar(A, "Myanmar's 1982 Citizenship Law left most Rohingya without citizenship.",
      "The law did not include the Rohingya among the 'national races' recognised by the state.", AR_EXPL,
      "Both are true. Full citizenship under the 1982 law turns on belonging to a recognised national race, so excluding "
      "the Rohingya explains their statelessness.")
P2.mcq(A, "Indonesia's 'Global Maritime Fulcrum' doctrine was announced in 2014 by President:",
       ["Susilo Bambang Yudhoyono", "Joko Widodo", "Megawati Sukarnoputri", "Prabowo Subianto"], 1,
       "Joko Widodo set out the doctrine soon after taking office in 2014, including at the East Asia Summit. Prabowo became "
       "president only in October 2024.")

A = "West Asia"
P2.match(A, "List-I (Arrangement with India)", "List-II (Partner country)",
         ["Comprehensive Economic Partnership Agreement (2022)", "Access to Duqm port for the Indian Navy (2018)",
          "Ten-year contract to operate the Shahid Beheshti terminal (2024)", "Strategic Partnership Council agreement (2019)"],
         ["Oman", "United Arab Emirates", "Iran", "Saudi Arabia"],
         ["A-IV, B-I, C-III, D-II", "A-II, B-I, C-III, D-IV", "A-I, B-II, C-III, D-IV", "A-II, B-IV, C-III, D-I"], 1,
         "The CEPA with the UAE was signed in February 2022, Duqm port access with Oman in 2018, the Chabahar (Shahid "
         "Beheshti) contract with Iran in 2024, and the Strategic Partnership Council with Saudi Arabia in 2019.")
P2.stm(A, "Which of the following statements about India's relations with Israel and Palestine are correct?",
       ["India recognised Israel in 1950.",
        "India and Israel established full diplomatic relations in 1992.",
        "Narendra Modi became the first Indian Prime Minister to visit Israel, in 2017.",
        "India voted against the UN General Assembly's partition plan for Palestine in 1947.",
        "India recognised the State of Palestine in 1974."],
       ["A, C and D only", "A, B, C, D and E", "A, B, C and D only", "B, C, D and E only"], 2,
       "E is false: in 1974 India recognised the PLO as the sole legitimate representative of the Palestinian people. It "
       "recognised the State of Palestine in 1988. A to D are correct.")
P2.mcq(A, "'Operation Raahat' (2015) evacuated Indian nationals from:",
       ["Libya", "Yemen", "Sudan", "Kuwait"], 1,
       "Operation Raahat evacuated Indians from Yemen in 2015. Libya (2011) was Operation Safe Homecoming, and Sudan (2023) "
       "was Operation Kaveri.")
P2.si(A, "India was invited as 'Guest of Honour' to the OIC Council of Foreign Ministers in Abu Dhabi in 2019.",
      "India is a member of the Organisation of Islamic Cooperation.", SI_TF,
      "Statement I is true: Sushma Swaraj addressed the meeting in March 2019. Statement II is false: India is not an OIC "
      "member and was famously kept out of the 1969 Rabat conference.")
P2.mcq(A, "The International North–South Transport Corridor agreement was signed in 2000 by India, Iran and:",
       ["Kazakhstan", "Azerbaijan", "Turkmenistan", "Russia"], 3,
       "Russia was the third founding signatory, and Azerbaijan, Kazakhstan and others joined later. Azerbaijan is a "
       "near-miss because of the route through the Caucasus.")
P2.stm(A, "Arrange the following in chronological order:",
       ["Riyadh Declaration (India–Saudi Arabia)", "India–UAE CEPA signed", "Airlift of Indians from Kuwait",
        "Delhi Declaration (India–Saudi Arabia)", "India–Israel full diplomatic relations established"],
       ["C, E, A, D, B", "E, C, D, A, B", "C, D, E, A, B", "C, E, D, A, B"], 3,
       "Kuwait airlift 1990, Israel relations 1992, Delhi Declaration 2006, Riyadh Declaration 2010, UAE CEPA 2022. The "
       "near-miss swaps the Delhi (2006) and Riyadh (2010) Declarations.")
P2.mcq(A, "The I2U2 grouping, whose first leaders' summit was held virtually in July 2022, comprises India, Israel, the "
          "United States and:",
       ["Saudi Arabia", "Egypt", "United Arab Emirates", "Bahrain"], 2,
       "The two 'U's are the US and the UAE. Bahrain is a near-miss because it also signed the Abraham Accords in 2020, but "
       "it is not in I2U2.")

A = "Africa"
P2.stm(A, "Arrange the following in chronological order:",
       ["Soweto uprising", "National Party comes to power", "Release of Nelson Mandela",
        "Union of South Africa formed", "Sharpeville massacre"],
       ["D, B, E, A, C", "B, D, E, A, C", "D, B, A, E, C", "D, E, B, A, C"], 0,
       "Union 1910, National Party victory 1948, Sharpeville March 1960, Soweto June 1976, Mandela's release February 1990.")
P2.match(A, "List-I (Person)", "List-II (Role)",
         ["Steve Biko", "Desmond Tutu", "F. W. de Klerk", "Oliver Tambo"],
         ["Chaired the Truth and Reconciliation Commission", "Led the ANC in exile for over two decades",
          "Founding figure of the Black Consciousness Movement", "Unbanned the ANC and released Mandela in 1990"],
         ["A-III, B-I, C-IV, D-II", "A-III, B-II, C-IV, D-I", "A-IV, B-I, C-III, D-II", "A-III, B-I, C-II, D-IV"], 0,
         "Biko led Black Consciousness, Tutu chaired the TRC, de Klerk unbanned the ANC in February 1990, and Tambo led the "
         "ANC in exile from the 1960s to 1990.")
P2.mcq(A, "The Freedom Charter was adopted by the Congress of the People at:",
       ["Sharpeville, 1960", "Rivonia, 1963", "Kliptown, 1955", "Soweto, 1976"], 2,
       "It was adopted at Kliptown, near Johannesburg, in June 1955. Rivonia is where the ANC leadership was arrested in "
       "1963, before the Rivonia Trial.")
P2.mcq(A, "The International Convention on the Suppression and Punishment of the Crime of Apartheid, which declared apartheid "
          "a crime against humanity, was adopted by the UN General Assembly in:",
       ["1965", "1984", "1960", "1973"], 3,
       "It was adopted in 1973. 1965 is the Convention on the Elimination of Racial Discrimination (CERD), and 1984 the "
       "Convention against Torture.")
P2.ar(A, "The Rivonia Trial (1963–64) ended with sentences of life imprisonment for Nelson Mandela and several co-accused.",
      "Mandela was sentenced to death at Rivonia, but the sentence was commuted after international pressure.", AR_TF,
      "(A) is true. (R) is false: the court handed down life sentences, not death sentences, so there was nothing to "
      "commute.")

A = "Europe, Russia & Former Soviet Region"
P2.stm(A, "Arrange the following in chronological order:",
       ["Russia–Georgia war", "Budapest Memorandum", "Russia's annexation of Crimea",
        "Ukraine's independence referendum", "Orange Revolution"],
       ["D, E, B, A, C", "D, B, E, A, C", "B, D, E, A, C", "D, B, A, E, C"], 1,
       "Referendum December 1991, Budapest Memorandum December 1994, Orange Revolution 2004, Georgia war August 2008, "
       "Crimea March 2014.")
P2.match(A, "List-I ('Colour' revolution)", "List-II (Country)",
         ["Rose Revolution (2003)", "Orange Revolution (2004)", "Tulip Revolution (2005)", "Bulldozer Revolution (2000)"],
         ["Georgia", "Kyrgyzstan", "Ukraine", "Serbia"],
         ["A-III, B-I, C-II, D-IV", "A-I, B-III, C-IV, D-II", "A-I, B-III, C-II, D-IV", "A-I, B-II, C-III, D-IV"], 2,
         "The Rose Revolution was in Georgia, Orange in Ukraine, Tulip in Kyrgyzstan and Bulldozer in Serbia, where it "
         "toppled Milošević. The Rose–Orange swap is the usual trap.")
P2.si(A, "Under the Budapest Memorandum (1994), Ukraine gave up its Soviet-era nuclear weapons and joined the NPT as a "
         "non-nuclear-weapon state, receiving security assurances from the US, the UK and Russia.",
      "France and China were signatories of the Budapest Memorandum.", SI_TF,
      "Statement I is true. Statement II is false: France and China gave separate, individual assurances but did not sign "
      "the Memorandum.")
P2.mcq(A, "The 2020 war over Nagorno-Karabakh ended with a ceasefire statement brokered by:",
       ["Russia", "Turkey", "The OSCE Minsk Group", "The European Union"], 0,
       "The 10 November 2020 trilateral statement was signed by Armenia, Azerbaijan and Russia, and Russian peacekeepers "
       "were deployed. Turkey backed Azerbaijan but did not broker the deal.")
P2.mcq(A, "After the August 2008 war with Georgia, Russia recognised the independence of:",
       ["Abkhazia and Adjara", "South Ossetia and Transnistria", "Abkhazia and South Ossetia", "Adjara and Nagorno-Karabakh"], 2,
       "Russia recognised Abkhazia and South Ossetia on 26 August 2008. Adjara is a Georgian autonomous republic that "
       "returned to Tbilisi's control in 2004, and Transnistria is in Moldova.")
P2.mcq(A, "Which of the following is NOT a member of GUAM (Organization for Democracy and Economic Development)?",
       ["Georgia", "Azerbaijan", "Moldova", "Armenia"], 3,
       "GUAM is Georgia, Ukraine, Azerbaijan and Moldova. Armenia, which has long been aligned with Russia, is not a member.")

A = "Americas"
P2.match(A, "List-I (Brazilian leader)", "List-II (Description)",
         ["Getúlio Vargas", "Juscelino Kubitschek", "Fernando Henrique Cardoso", "Luiz Inácio Lula da Silva"],
         ["Moved the capital to Brasília (1960)", "Workers' Party leader, President 2003–2010",
          "Co-author of a classic work on dependency and development; President 1995–2002",
          "Proclaimed the Estado Novo (1937)"],
         ["A-IV, B-I, C-II, D-III", "A-I, B-IV, C-III, D-II", "A-IV, B-III, C-I, D-II", "A-IV, B-I, C-III, D-II"], 3,
         "Vargas proclaimed the Estado Novo, Kubitschek inaugurated Brasília, Cardoso co-wrote Dependency and Development in "
         "Latin America with Enzo Faletto, and Lula led the Workers' Party (PT).")
P2.mcq(A, "Brazil was under military rule from:",
       ["1937 to 1945", "1954 to 1974", "1964 to 1985", "1968 to 1990"], 2,
       "The military seized power in 1964 and handed over to a civilian president in 1985. 1937–45 is Vargas's Estado Novo, "
       "which was a civilian dictatorship.")
P2.si(A, "Brazil hosted the first BRIC leaders' summit in 2009.",
      "Brazil hosted the G20 Leaders' Summit in Rio de Janeiro in November 2024.", SI_FT,
      "Statement I is false: the first BRIC summit was held at Yekaterinburg, Russia, in 2009, and Brazil hosted the second, "
      "in Brasília in 2010. Statement II is true.")
P2.stm(A, "Which of the following statements about Brazil are correct?",
       ["The Treaty of Tordesillas (1494) between Spain and Portugal laid the basis for Portuguese claims in Brazil.",
        "Brazil declared independence from Portugal in 1822.",
        "Brazil became a republic in 1889.",
        "Brazil abolished slavery in 1888, the last country in the Americas to do so.",
        "Brazil fought alongside the Axis powers in the Second World War."],
       ["B, C and D only", "A, B, C and D only", "A, B, C, D and E", "A, C and D only"], 1,
       "E is false: Brazil joined the Allies in 1942 and sent an expeditionary force to Italy. A to D are correct, and the "
       "Lei Áurea of 1888 ended slavery.")

A = "Thinkers, Books & Authors"
P2.match(A, "List-I (Author)", "List-II (Work)",
         ["Halford Mackinder", "Nicholas Spykman", "Alfred Thayer Mahan", "Friedrich Ratzel"],
         ["The Influence of Sea Power upon History (1890)", "Democratic Ideals and Reality (1919)",
          "America's Strategy in World Politics (1942)", "Politische Geographie (1897)"],
         ["A-III, B-II, C-I, D-IV", "A-II, B-III, C-I, D-IV", "A-II, B-III, C-IV, D-I", "A-I, B-III, C-II, D-IV"], 1,
         "Mackinder wrote Democratic Ideals and Reality, Spykman America's Strategy in World Politics, Mahan The Influence "
         "of Sea Power upon History, and Ratzel Politische Geographie. The near-miss swaps Mackinder and Spykman.")
P2.mcq(A, "'Who controls the Rimland rules Eurasia; who rules Eurasia controls the destinies of the world.' This dictum is "
          "associated with:",
       ["Halford Mackinder", "Nicholas Spykman", "Karl Haushofer", "Alfred Thayer Mahan"], 1,
       "It is Spykman's (The Geography of the Peace, 1944), and it deliberately recasts Mackinder's Heartland dictum ('Who "
       "rules East Europe commands the Heartland...').")
P2.si(A, "Karl Haushofer coined the term 'Lebensraum'.",
      "Halford Mackinder presented 'The Geographical Pivot of History' to the Royal Geographical Society in 1904.", SI_FT,
      "Statement I is false: Friedrich Ratzel coined 'Lebensraum'. Haushofer later popularised it in German Geopolitik. "
      "Statement II is true.")
P2.mcq(A, "The term 'geopolitics' was coined by:",
       ["Friedrich Ratzel", "Karl Haushofer", "Rudolf Kjellén", "Halford Mackinder"], 2,
       "The Swedish political scientist Rudolf Kjellén coined it around 1899. Ratzel, his main influence, used the term "
       "'political geography'.")

A = "Contemporary International Developments"
P2.stm(A, "Which of the following statements about leadership changes in 2022–25 are correct?",
       ["Rishi Sunak became Prime Minister of the United Kingdom in October 2022.",
        "Keir Starmer became Prime Minister after the UK general election of July 2024.",
        "Shigeru Ishiba became Prime Minister of Japan in October 2024.",
        "Lula da Silva defeated Jair Bolsonaro in Brazil's October 2022 presidential election.",
        "Friedrich Merz became Chancellor of Germany in January 2025."],
       ["A, B, C and D only", "A, B, C, D and E", "A, B and D only", "B, C, D and E only"], 0,
       "E is false: Germany's federal election was held in February 2025, and Merz became Chancellor in May 2025. A to D "
       "are correct.")
P2.match(A, "List-I (Person)", "List-II (Office assumed in 2024)",
         ["Mark Rutte", "António Costa", "Kaja Kallas", "Ursula von der Leyen"],
         ["Secretary General of NATO", "President of the European Commission (second term)",
          "EU High Representative for Foreign Affairs and Security Policy", "President of the European Council"],
         ["A-I, B-II, C-III, D-IV", "A-I, B-III, C-IV, D-II", "A-I, B-IV, C-III, D-II", "A-III, B-IV, C-I, D-II"], 2,
         "Rutte became NATO Secretary General in October 2024. Costa (European Council President), Kallas (High "
         "Representative) and von der Leyen (second Commission term) took office on 1 December 2024. The trap confuses the "
         "Council and Commission presidencies.")
P2.mcq(A, "Donald Trump's inauguration in January 2025 made him the second US President, after ___, to serve two "
          "non-consecutive terms.",
       ["Theodore Roosevelt", "Martin Van Buren", "Woodrow Wilson", "Grover Cleveland"], 3,
       "Grover Cleveland served 1885–89 and 1893–97. Theodore Roosevelt ran again in 1912 but lost.")
P2.mcq(A, "Xi Jinping began an unprecedented third term as General Secretary of the Chinese Communist Party at the:",
       ["19th Party Congress, 2017", "20th Party Congress, 2022", "14th National People's Congress, 2023",
        "Sixth Plenum of the 19th Central Committee, 2021"], 1,
       "The 20th Party Congress (October 2022) gave him a third term as General Secretary. The March 2023 National People's "
       "Congress gave him a third term as state President, which is a different office.")

GROUPS1 = {"reading": READING, "di": DI}
GROUPS2 = {"irp": IR_PASSAGE}
