"""Day 6 (9 Dec 2026) — HARD paper. Focus slices: teaching methods, research tools and attitude scales, indigenous
knowledge, classroom communication, number/letter series, square of opposition, enrolment by gender, Indian digital
initiatives, Indian environmental law and the NGT, NEP 2020; post-structuralism/postcolonialism, early Cold War,
terrorism and counter-terrorism, Bretton Woods/WTO/G7/G20, India–China, Nepal, China's foreign policy, Iraq and Syria,
African RECs, Central Asia, Canada/Mexico/USMCA, postcolonial authors, new groupings and corridors."""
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
        "Indigenous knowledge is often described as if it were a store of quaint beliefs awaiting either preservation in "
        "a museum or verification in a laboratory. Both images misread it. The knowledge held by farming, fishing and "
        "forest communities is less a fixed inventory than a practice of continuous observation, tested against seasons, "
        "soils and the behaviour of animals over many generations. A hill farmer who reads the flowering of a particular "
        "shrub as a signal to sow is not reciting a superstition; she is applying a correlation that her community has "
        "refined through countless trials, even if it has never been written down. Such knowledge is local by design. Its "
        "strength lies in fine-grained attention to a particular place, and this is also its limit: what works in one "
        "valley may fail in the next. The modern habit of treating only universal, codified claims as real knowledge "
        "therefore discounts precisely the features that make indigenous practice valuable. At the same time, romanticising "
        "it does its holders no favours. Communities have themselves abandoned practices that ceased to work, and many "
        "welcome scientific tools that extend what they already know. The more serious danger comes from appropriation. "
        "When a plant remedy known to a community for centuries is patented by a distant firm, the community bears the "
        "cost of discovery while others collect the reward. Registers of traditional knowledge, prior informed consent and "
        "benefit-sharing agreements are attempts to correct this imbalance. They succeed only when communities are treated "
        "as partners in research rather than as sources of raw material, and when the people who hold the knowledge have "
        "a real say in how it is recorded, used and shared."
    ),
}
DI = {
    "title": "Study the table and answer the questions that follow. Enrolment in a state's universities by gender (in thousands).",
    "table": {
        "headers": ["Year", "Male", "Female"],
        "rows": [["2020", "48", "32"], ["2021", "50", "40"], ["2022", "52", "48"],
                 ["2023", "54", "56"], ["2024", "55", "65"]],
    },
}

A = "Teaching Aptitude"
P1.stm(A, "Which of the following statements about the seminar method are correct?",
       ["A participant presents a paper, which is then discussed critically by the group.",
        "The chairperson's main role is to deliver the core content of the session.",
        "It is best suited to the higher levels of education.",
        "It develops the ability to question ideas and to defend one's own.",
        "It is the most efficient method for introducing a new topic to a very large class of beginners."],
       ["A, B, C and D only", "A, C and D only", "A and D only", "A, C, D and E only"], 1,
       "A seminar centres on a presented paper and critical group discussion, suits advanced learners and builds argument skills. "
       "The chairperson moderates rather than teaches (B), and introducing a topic to a large beginners' class is a job for the lecture (E).")
P1.match(A, "List-I (Method)", "List-II (Distinctive feature)",
         ["Lecture", "Tutorial", "Case method", "Simulation"],
         ["A controlled, risk-free replica of a real situation in which learners act out roles or decisions",
          "Small-group or individual guidance, often remedial, by a tutor",
          "Analysis of a documented real-life problem to reach and defend decisions",
          "Largely one-way oral exposition to a large group"],
         ["A-IV, B-III, C-II, D-I", "A-II, B-IV, C-III, D-I", "A-IV, B-II, C-III, D-I", "A-IV, B-II, C-I, D-III"], 2,
         "Lecture: one-way exposition. Tutorial: small-group or individual guidance. Case method: analysis of a documented real problem. "
         "Simulation: acting within a safe replica of reality. The usual trap is to swap the case method and simulation, but a case is analysed, not enacted.")
P1.si(A, "Micro-teaching, a scaled-down teaching encounter, was developed at Stanford University in the 1960s.",
      "In the micro-teaching cycle, the re-teach phase comes before the teach phase.", SI_TF,
      "Statement I is true: micro-teaching was developed at Stanford in the early 1960s. Statement II is false: the cycle runs "
      "plan, teach, feedback, re-plan, re-teach and re-feedback, so re-teaching follows teaching and feedback.")
P1.mcq(A, "The case method of teaching was first introduced into legal education at Harvard in the 1870s by:",
       ["Oliver Wendell Holmes Jr.", "John Dewey", "Christopher Columbus Langdell", "William Heard Kilpatrick"], 2,
       "Dean C. C. Langdell introduced the case method at Harvard Law School, and business schools adopted it later. "
       "Kilpatrick is linked with the project method and Dewey with learning by doing, not the case method.")
P1.mcq(A, "In which group method do a few experts each deliver a short prepared presentation on a different aspect of one topic, after which the audience may put questions?",
       ["Panel discussion", "Symposium", "Brainstorming", "Workshop"], 1,
       "That describes a symposium. In a panel discussion, the experts converse informally with one another under a moderator "
       "instead of giving separate prepared speeches.")

A = "Research Aptitude"
P1.match(A, "List-I (Scale)", "List-II (Feature)",
         ["Likert scale", "Thurstone scale", "Guttman scale", "Semantic differential"],
         ["Pairs of bipolar adjectives rated on a seven-point continuum",
          "Cumulative items: endorsing a stronger item implies endorsing the weaker ones",
          "Summated ratings of degrees of agreement and disagreement",
          "Judges sort statements to fix their equal-appearing interval values"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I", "A-III, B-IV, C-I, D-II"], 1,
         "Likert: summated ratings. Thurstone: equal-appearing intervals fixed by judges. Guttman: cumulative scalogram. "
         "Semantic differential (Osgood): bipolar adjectives. The common trap is to swap Thurstone and Guttman.")
P1.stm(A, "Which of the following statements about questionnaires and schedules are correct?",
       ["A schedule is filled in by the enumerator, whereas a questionnaire is usually filled in by the respondent.",
        "Mailed questionnaires usually achieve higher response rates than schedules administered in person.",
        "Double-barrelled questions should be avoided.",
        "A questionnaire presupposes that respondents are literate.",
        "Pre-testing (piloting) is carried out after the main data collection."],
       ["A, B, C and D only", "A and C only", "A, C, D and E only", "A, C and D only"], 3,
       "A, C and D are correct. Mailed questionnaires are notorious for low response rates (B), and a pilot test is run "
       "before the main survey so that faulty items can be fixed (E).")
P1.mcq(A, "A 'coefficient of reproducibility' of about 0.90 or more is conventionally required to accept a:",
       ["Likert scale", "Thurstone scale", "Guttman scale", "Semantic differential scale"], 2,
       "The coefficient of reproducibility tests whether responses follow the cumulative pattern of a Guttman scalogram. "
       "Likert scales are checked instead through item analysis and internal consistency.")
P1.mcq(A, "The 'focused interview', in which the interviewer concentrates on a respondent's experience of a specific situation that the researcher has analysed in advance, is associated with:",
       ["Robert K. Merton and Patricia Kendall", "Rensis Likert", "Carl Rogers", "Louis Guttman"], 0,
       "Merton and Kendall described the focused interview in 1946. Carl Rogers is linked with the non-directive, client-centred interview, "
       "which follows the respondent's lead rather than a pre-analysed situation.")
P1.ar(A, "Responses from a structured interview are easier to compare and quantify across respondents than those from an unstructured interview.",
      "In a structured interview, every respondent is asked the same questions in the same wording and order.", AR_EXPL,
      "Both are true. Standardised wording and order are exactly why structured-interview data can be compared and coded easily.")

A = "Comprehension"
P1.mcq(A, "Which of the following best expresses the central argument of the passage?",
       ["Indigenous knowledge should be preserved unchanged, because scientific tools corrupt it",
        "Indigenous knowledge becomes valid only after laboratory verification",
        "Indigenous knowledge is a living, place-specific practice that should be neither dismissed nor romanticised, and its holders deserve a fair share of its benefits",
        "Universal, codified knowledge is always superior to local knowledge"], 2,
       "The author rejects both the 'museum' and the 'laboratory' images, warns against romanticising and against dismissal, and ends on fair benefit-sharing. "
       "The first option is the romanticisation the author criticises.", group="reading")
P1.mcq(A, "The example of the hill farmer is used to show that:",
       ["Practices that look like superstition may rest on correlations refined through repeated observation",
        "Unwritten knowledge is unreliable",
        "Farmers prefer tradition to science",
        "Flowering plants are the best guide to the weather"], 0,
       "The farmer is 'applying a correlation that her community has refined through countless trials'. "
       "The passage does not claim plants are the best guide to the weather; it uses the case to illustrate tested observation.", group="reading")
P1.mcq(A, "According to the passage, the local character of indigenous knowledge is:",
       ["Its only weakness", "Both a source of its strength and a limitation",
        "Irrelevant to its value", "Something communities try to eliminate"], 1,
       "The passage says its strength lies in attention to a particular place 'and this is also its limit'. "
       "Calling it 'only a weakness' ignores the first half of that sentence.", group="reading")
P1.mcq(A, "As used in the passage, 'appropriation' refers to:",
       ["Communities adopting scientific tools",
        "Governments recording traditional knowledge in registers",
        "Communities abandoning practices that no longer work",
        "Outsiders taking exclusive rights over a community's knowledge without sharing the rewards"], 3,
       "The patented plant remedy example shows appropriation: the community bears the cost of discovery while others collect the reward. "
       "Registers are presented as a remedy for appropriation, not an instance of it.", group="reading")
P1.mcq(A, "With which of the following statements would the author most likely DISAGREE?",
       ["Benefit-sharing works best when communities are partners in research",
        "Some communities have discarded practices that proved ineffective",
        "Only universal, codified claims deserve to be called knowledge",
        "Indigenous knowledge involves continuous observation"], 2,
       "The author criticises 'the modern habit of treating only universal, codified claims as real knowledge'. "
       "The other three statements are all made or endorsed in the passage.", group="reading")

A = "Communication"
P1.match(A, "List-I (Flanders category)", "List-II (Classroom behaviour)",
         ["Category 2", "Category 4", "Category 7", "Category 9"],
         ["Pupil talk – initiation", "Praises or encourages", "Criticises or justifies authority", "Asks questions"],
         ["A-IV, B-II, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-III, C-IV, D-I", "A-II, B-IV, C-III, D-I"], 3,
         "In Flanders' Interaction Analysis, 2 = praises or encourages, 4 = asks questions, 7 = criticises or justifies authority, "
         "and 9 = pupil talk (initiation). Category 8 is pupil talk in response, which is a common confusion with 9.")
P1.stm(A, "In Flanders' Interaction Analysis Categories, which of the following are classed as teacher's 'indirect influence'?",
       ["Accepts feelings", "Gives directions", "Praises or encourages", "Asks questions", "Lectures"],
       ["A, C and D only", "A, C, D and E only", "A and C only", "A, B, C and D only"], 0,
       "Indirect influence covers categories 1 to 4: accepts feelings, praises, accepts or uses pupils' ideas, and asks questions. "
       "Lecturing (5) and giving directions (6) are direct influence.")
P1.mcq(A, "Which of the following is an example of paralanguage in classroom communication?",
       ["Moving closer to a student who is distracted",
        "Raising the pitch and slowing the pace of speech to stress a key point",
        "Writing the key term on the board",
        "Holding eye contact with a student while asking a question"], 1,
       "Paralanguage concerns how something is said: pitch, pace, tone and volume. Moving closer is proxemics, "
       "eye contact is oculesics, and writing on the board is written verbal communication.")
P1.mcq(A, "In Flanders' system, an observer records the category of classroom behaviour at regular intervals of about:",
       ["Every 10 seconds", "Every 30 seconds", "Every 3 seconds", "Every minute"], 2,
       "The observer codes one category roughly every three seconds, producing a sequence that is entered into a 10 × 10 matrix. "
       "Longer intervals would miss most of the exchanges.")

A = "Mathematical Reasoning"
P1.mcq(A, "Find the next term: 5, 11, 24, 51, 106, ?",
       ["212", "213", "217", "218"], 2,
       "Each term is doubled and then 1, 2, 3, 4 … is added: 5×2+1 = 11, 11×2+2 = 24, 24×2+3 = 51, 51×2+4 = 106, so 106×2+5 = 217. "
       "213 assumes a constant +1.")
P1.mcq(A, "Find the wrong term in the series: 6, 12, 21, 33, 48, 64, 87",
       ["64", "33", "48", "87"], 0,
       "The differences should be 6, 9, 12, 15, 18, 21. After 48 the next term should be 66, and 66 + 21 = 87 confirms it. So 64 is wrong.")
P1.mcq(A, "Find the next term: AZ, CX, FU, JQ, ?",
       ["NL", "OL", "OM", "PL"], 1,
       "First letters move +2, +3, +4, +5 (A, C, F, J, O). Second letters move −2, −3, −4, −5 (Z, X, U, Q, L). "
       "NL keeps a +4 step for the first letter, and OM keeps a −4 step for the second.")
P1.mcq(A, "Find the next letter: B, E, J, Q, ?",
       ["W", "X", "Y", "Z"], 3,
       "The positions are 2, 5, 10 and 17, which is n² + 1. The next is 5² + 1 = 26, so Z. "
       "X repeats the last gap of 7 instead of the growing gaps 3, 5, 7, 9.")
P1.mcq(A, "Find the next term: 3, 5, 9, 10, 27, 20, 81, 40, ?",
       ["80", "243", "162", "121"], 1,
       "Two series alternate: 3, 9, 27, 81 (×3) and 5, 10, 20, 40 (×2). The ninth term belongs to the first series, so it is 81 × 3 = 243. "
       "80 wrongly continues the second series.")

A = "Logical Reasoning"
P1.stm(A, "In the traditional square of opposition, if 'Some scientists are not philosophers' is TRUE, which of the following can be inferred?",
       ["'All scientists are philosophers' is false.", "'No scientists are philosophers' is true.",
        "'Some scientists are philosophers' is false."],
       ["A only", "A and B only", "A and C only", "A, B and C"], 0,
       "A true O proposition makes its contradictory A false, but the E and I propositions remain undetermined. "
       "So only A can be inferred. B and C confuse 'true O' with 'true E'.")
P1.match(A, "List-I (Relation)", "List-II (Rule)",
         ["Contradictories", "Contraries", "Subcontraries", "Subalternation"],
         ["Cannot both be true, but can both be false", "Cannot both be false, but can both be true",
          "Cannot both be true and cannot both be false", "Truth of the universal guarantees the truth of the corresponding particular"],
         ["A-III, B-I, C-II, D-IV", "A-I, B-III, C-II, D-IV", "A-III, B-II, C-I, D-IV", "A-IV, B-I, C-II, D-III"], 0,
         "Contradictories (A–O, E–I) always have opposite truth values. Contraries (A–E) cannot both be true, subcontraries (I–O) cannot both be false, "
         "and in subalternation truth flows from universal to particular. Swapping contraries and subcontraries is the classic trap.")
P1.mcq(A, "In which standard-form categorical proposition is the predicate term distributed but the subject term undistributed?",
       ["A (universal affirmative)", "E (universal negative)", "I (particular affirmative)", "O (particular negative)"], 3,
       "In 'Some S are not P', the predicate is distributed and the subject is not. In E both terms are distributed, "
       "and in A only the subject is.")
P1.mcq(A, "The obverse of 'All judges are lawyers' is:",
       ["No lawyers are non-judges", "All non-lawyers are non-judges", "No judges are non-lawyers", "Some judges are not non-lawyers"], 2,
       "Obversion changes the quality and replaces the predicate with its complement: All S are P becomes No S are non-P. "
       "'All non-lawyers are non-judges' is the contrapositive. It is equivalent, but it is not the obverse.")
P1.ar(A, "If an A proposition is false, the truth value of the corresponding I proposition cannot be determined.",
      "In subalternation, truth passes down from the universal to the particular, and falsity passes up from the particular to the universal, but not the other way round.",
      AR_EXPL,
      "Both are true. Because falsity does not pass downward from A to I, a false A leaves I undetermined. R states exactly this rule.")

A = "Data Interpretation"
P1.mcq(A, "In which year did women first make up more than half of total enrolment?",
       ["2022", "2023", "2024", "2021"], 1,
       "In 2022 women were 48 of 100 (48%). In 2023 they were 56 of 110 (about 50.9%), the first year above half.", group="di")
P1.mcq(A, "The percentage increase in female enrolment from 2020 to 2024 is approximately:",
       ["50.8%", "103.1%", "203.1%", "33.0%"], 1,
       "(65 − 32)/32 = 33/32 ≈ 103.1%. 203.1% is the 2024 figure as a percentage of 2020, and 50.8% wrongly divides by the 2024 value.",
       group="di")
P1.mcq(A, "The Gender Parity Index (female ÷ male enrolment) in 2022 is approximately:",
       ["0.48", "1.08", "0.92", "0.96"], 2,
       "48/52 ≈ 0.92. 1.08 is the inverse (male ÷ female), and 0.48 is the female share of total enrolment.", group="di")
P1.mcq(A, "The average annual female enrolment over the five years (in thousands) is:",
       ["48.2", "48.0", "50.0", "60.25"], 0,
       "(32 + 40 + 48 + 56 + 65)/5 = 241/5 = 48.2. 48.0 is the median, and 60.25 divides by 4 instead of 5.", group="di")
P1.mcq(A, "In which year was the absolute increase in female enrolment over the previous year the largest?",
       ["2021", "2022", "2023", "2024"], 3,
       "The increases are 8, 8, 8 and 9 thousand, so 2024 is largest. 2021 had the largest percentage increase (25%), "
       "but not the largest absolute one.", group="di")

A = "ICT"
P1.match(A, "List-I (Initiative)", "List-II (Description)",
         ["SWAYAM Prabha", "Shodhganga", "National Digital Library of India", "DIKSHA"],
         ["National digital infrastructure for school education and teachers",
          "Group of DTH channels telecasting educational programmes round the clock",
          "Repository of Indian electronic theses and dissertations",
          "Single-window search of learning resources, developed by IIT Kharagpur"],
         ["A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-II, B-III, C-I, D-IV", "A-II, B-IV, C-III, D-I"], 1,
         "SWAYAM Prabha: DTH educational channels. Shodhganga: the theses repository (INFLIBNET). NDLI: IIT Kharagpur's single-window library. "
         "DIKSHA: the school education and teachers' platform. Do not confuse SWAYAM Prabha with SWAYAM's MOOCs.")
P1.stm(A, "Which of the following statements about SWAYAM are correct?",
       ["Its courses follow a four-quadrant approach: video lectures, reading material, self-assessment and a discussion forum.",
        "UGC regulations of 2021 allow up to 40% of the courses in a programme in a semester to be taken through SWAYAM.",
        "It offers courses only in engineering and technology.",
        "It was launched in 2017.",
        "Learning on it is free, though a fee may be charged for a proctored certification examination."],
       ["A, B and D only", "A, B, C, D and E", "A, B, D and E only", "B, D and E only"], 2,
       "SWAYAM, launched in July 2017, uses four quadrants, allows credit transfer up to 40% under the 2021 UGC regulations (up from 20% in 2016), "
       "and is free except for exam fees. It covers school to postgraduate subjects across disciplines, so C is false.")
P1.mcq(A, "e-PG Pathshala, which provides e-content for postgraduate subjects under the National Mission on Education through ICT, is executed by:",
       ["AICTE, through NITTTR", "UGC, with the INFLIBNET Centre", "NCERT, through CIET", "IGNOU, through its School of Education"], 1,
       "UGC executes e-PG Pathshala, and the INFLIBNET Centre hosts it. NCERT's CIET handles school-level e-content, not postgraduate e-content.")
P1.mcq(A, "NPTEL (National Programme on Technology Enhanced Learning) is a joint initiative of:",
       ["Five IITs", "IIT Bombay and IGNOU", "UGC and CEC", "Seven IITs and IISc Bangalore"], 3,
       "NPTEL was started by seven IITs (Bombay, Delhi, Guwahati, Kanpur, Kharagpur, Madras and Roorkee) together with IISc. "
       "CEC is UGC's coordinator for non-technical undergraduate content.")

A = "People, Development & Environment"
P1.match(A, "List-I (Act)", "List-II (Year)",
         ["Water (Prevention and Control of Pollution) Act", "Forest (Conservation) Act", "Environment (Protection) Act",
          "Biological Diversity Act"],
         ["2002", "1980", "1974", "1986"],
         ["A-II, B-III, C-IV, D-I", "A-III, B-II, C-I, D-IV", "A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I"], 3,
         "Water Act 1974, Forest (Conservation) Act 1980, Environment (Protection) Act 1986 and Biological Diversity Act 2002. "
         "Do not confuse the Forest Act of 1980 with the Air Act of 1981.")
P1.stm(A, "Which of the following statements about the National Green Tribunal are correct?",
       ["It was set up under the National Green Tribunal Act, 2010.",
        "It is bound by the procedure laid down in the Code of Civil Procedure, 1908.",
        "Appeals against its orders lie to the Supreme Court.",
        "The Wild Life (Protection) Act, 1972 is among the Acts listed in Schedule I of the NGT Act.",
        "Its principal bench sits in New Delhi."],
       ["A, C and E only", "A, B, C and E only", "A, C, D and E only", "C and E only"], 0,
       "The NGT is not bound by the CPC and is guided by the principles of natural justice (section 19). "
       "Schedule I lists Acts such as the Water, Air, Environment (Protection), Forest (Conservation) and Biological Diversity Acts, but not the Wild Life (Protection) Act.")
P1.si(A, "The Environment (Protection) Act, 1986 was enacted in the wake of the Bhopal gas tragedy.",
      "Parliament enacted it under Article 253 to implement decisions taken at the 1972 Stockholm Conference.", SI_TT,
      "Both are true. The Act followed Bhopal (December 1984), and its preamble refers to the Stockholm decisions. "
      "Article 253 empowers Parliament to legislate to implement international decisions.")
P1.mcq(A, "The principle of 'absolute liability' for enterprises engaged in hazardous activities was laid down by the Supreme Court in:",
       ["Vellore Citizens' Welfare Forum v. Union of India", "Indian Council for Enviro-Legal Action v. Union of India",
        "Rural Litigation and Entitlement Kendra v. State of U.P.", "M. C. Mehta v. Union of India (oleum gas leak case)"], 3,
       "The oleum gas leak case (1987) replaced strict liability with absolute liability. Vellore (1996) is known for adopting "
       "the precautionary and polluter-pays principles.")
P1.mcq(A, "Under section 20 of the NGT Act, 2010, the Tribunal must apply which principles while passing any order?",
       ["Sustainable development, the precautionary principle and the public trust doctrine",
        "Sustainable development, the precautionary principle and the polluter pays principle",
        "The precautionary principle, the polluter pays principle and absolute liability",
        "Inter-generational equity, the polluter pays principle and the public trust doctrine"], 1,
       "Section 20 names exactly three principles: sustainable development, precautionary and polluter pays. The public trust doctrine "
       "and absolute liability come from case law, not from section 20.")
P1.mcq(A, "The Compensatory Afforestation Fund Act, which placed the CAMPA funds on a statutory footing, was enacted in:",
       ["2006", "2010", "2016", "2019"], 2,
       "It was enacted in 2016. 2006 is the year of the Forest Rights Act, and 2010 is the year of the NGT Act.")

A = "Higher Education System"
P1.match(A, "List-I (Vertical of the proposed HECI)", "List-II (Function)",
         ["NHERC", "NAC", "HEGC", "GEC"],
         ["Framing expected learning outcomes (the higher education qualification framework)", "Funding and financing of institutions",
          "Accreditation", "Single-point regulation of higher education"],
         ["A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I", "A-IV, B-II, C-III, D-I"], 2,
         "NHERC regulates, NAC accredits, HEGC funds, and the General Education Council frames learning outcomes. "
         "Swapping the grants and accreditation roles is the usual trap.")
P1.stm(A, "Which of the following statements about the school structure proposed in NEP 2020 are correct?",
       ["It replaces the 10+2 structure with a 5+3+3+4 design.", "The foundational stage covers ages 3 to 8.",
        "The preparatory stage covers ages 11 to 14.", "The middle stage covers Grades 6 to 8.",
        "The secondary stage covers Grades 9 to 12 in two phases."],
       ["A, B and D only", "A, B, C, D and E", "B, D and E only", "A, B, D and E only"], 3,
       "The preparatory stage covers ages 8 to 11 (Grades 3 to 5). Ages 11 to 14 form the middle stage. All other statements are correct.")
P1.mcq(A, "Under NEP 2020, a student who leaves a multidisciplinary undergraduate programme after completing two years is awarded a:",
       ["Diploma", "Certificate", "Advanced diploma", "Bachelor's degree"], 0,
       "One year earns a certificate, two years a diploma, three years a bachelor's degree, and four years a bachelor's degree (with research).")
P1.mcq(A, "NEP 2020 proposes Multidisciplinary Education and Research Universities (MERUs) intended to attain the highest global standards, on a par with:",
       ["Central universities", "IITs and IIMs", "Deemed universities", "State open universities"], 1,
       "The policy describes MERUs as institutions 'at par with IITs, IIMs' for multidisciplinary education. "
       "Central universities are not the benchmark named.")
P1.stm(A, "Which of the following are proposed in NEP 2020?",
       ["A National Research Foundation", "PARAKH as a national assessment centre",
        "Abolition of Board examinations for Grades 10 and 12", "A National Educational Technology Forum", "A Gender-Inclusion Fund"],
       ["A, B and D only", "A, B, D and E only", "A, B, C, D and E", "B, D and E only"], 1,
       "NEP 2020 keeps the Board examinations but redesigns them to test core competencies rather than rote learning, so C is wrong. The other four are all proposed.")
P1.mcq(A, "NEP 2020 proposes that the system of affiliated colleges be phased out over a period of:",
       ["25 years", "10 years", "15 years", "20 years"], 2,
       "The policy envisages phasing out affiliation over fifteen years, as colleges become autonomous degree-granting colleges or constituents of universities.")


# =====================================================================================
# PAPER II
# =====================================================================================
P2 = Paper()

IR_PASSAGE = {
    "title": "Read the passage carefully and answer the questions that follow.",
    "text": (
        "Post-structuralist scholars of international relations begin from a deceptively simple claim: the categories "
        "through which we describe world politics are not neutral mirrors of reality but practices that help to produce it. "
        "When a theorist speaks of 'the state', 'anarchy' or 'security', she does not merely name objects that exist "
        "independently of speech; she reproduces boundaries between inside and outside, order and danger, self and other. "
        "Richard Ashley's critique of neorealism and R. B. J. Walker's reading of sovereignty as a spatial and temporal "
        "boundary both insist that such distinctions be historicised rather than assumed. Postcolonial scholars share this "
        "suspicion of universal categories but give it a different emphasis. Their concern is less with language in the "
        "abstract than with the way the discipline's vocabulary was formed in the encounter between Europe and the "
        "societies it colonised. The familiar story of a 'Westphalian' order spreading outward from Europe, they argue, "
        "silences the violence through which that order was imposed and treats the non-Western world as a passive "
        "recipient of history. Recovering the agency of colonised peoples therefore requires more than adding new cases to "
        "old theories; it requires asking whose experience the theories were built to explain. Critics from mainstream "
        "traditions object that both approaches are better at taking apart than at offering alternatives, and that their "
        "scepticism about objective knowledge makes policy guidance difficult. Defenders reply that exposing the assumptions "
        "behind 'common sense' is itself a political act, because it reveals choices where we had seen only necessities."
    ),
}

A = "IR Theories, Concepts & Approaches"
P2.mcq(A, "According to the passage, post-structuralists treat categories such as 'state' and 'security' as:",
       ["Practices that help to constitute the reality they describe", "Neutral labels for objects that exist independently",
        "Concepts that apply only to the non-Western world", "Purely economic categories"], 0,
       "The passage says such categories are 'not neutral mirrors of reality but practices that help to produce it'. "
       "The second option is exactly the view the passage rejects.", group="irp")
P2.mcq(A, "The postcolonial objection to the story of a 'Westphalian' order spreading from Europe is that it:",
       ["Overstates the role of the Church in European politics",
        "Exaggerates the violence of colonial rule",
        "Silences the violence of its imposition and casts non-Western societies as passive recipients of history",
        "Ignores the role of economic interdependence"], 2,
       "The passage says the story 'silences the violence through which that order was imposed' and treats the non-Western world as passive. "
       "The second option reverses the argument.", group="irp")
P2.mcq(A, "According to the passage, recovering the agency of colonised peoples requires:",
       ["Adding more non-Western case studies to existing theories",
        "Questioning whose experience existing theories were built to explain",
        "Abandoning the study of the state altogether",
        "Adopting the methods of the natural sciences"], 1,
       "The passage explicitly says it requires 'more than adding new cases to old theories', namely asking whose experience the theories were built to explain. "
       "Simply adding cases is the trap.", group="irp")
P2.mcq(A, "The mainstream critics mentioned in the passage object that post-structuralist and postcolonial approaches:",
       ["Rely too heavily on quantitative data", "Ignore language and discourse",
        "Accept the Westphalian narrative uncritically", "Are better at taking apart than at offering alternatives, which makes policy guidance difficult"], 3,
       "The critics say both approaches are 'better at taking apart than at offering alternatives' and that their scepticism hampers policy guidance. "
       "The other options are the opposite of these approaches' commitments.", group="irp")
P2.mcq(A, "The scholar whom the passage credits with reading sovereignty as a spatial and temporal boundary is the author of:",
       ["Inside/Outside: International Relations as Political Theory", "Writing Security", "Simulating Sovereignty",
        "On Diplomacy: A Genealogy of Western Estrangement"], 0,
       "R. B. J. Walker wrote Inside/Outside (1993). Writing Security is by David Campbell, Simulating Sovereignty by Cynthia Weber, "
       "and On Diplomacy by James Der Derian.", group="irp")
P2.match(A, "List-I (Concept)", "List-II (Scholar)",
         ["Strategic essentialism", "Third space", "Virtuous war", "'Double reading' of the anarchy problematique"],
         ["Richard K. Ashley", "James Der Derian", "Homi K. Bhabha", "Gayatri Chakravorty Spivak"],
         ["A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I", "A-IV, B-II, C-III, D-I"], 2,
         "Spivak: strategic essentialism. Bhabha: the third space of enunciation. Der Derian: virtuous war. "
         "Ashley: 'Untying the Sovereign State: A Double Reading of the Anarchy Problematique' (1988).")
P2.stm(A, "Which of the following statements about post-structuralism in IR are correct?",
       ["It draws on Michel Foucault's analysis of the relationship between power and knowledge.",
        "It uses Jacques Derrida's deconstruction to expose hierarchical binary oppositions.",
        "'Incredulity towards metanarratives' is Jean-François Lyotard's definition of the postmodern.",
        "It holds that a single objective, value-free theory of international relations is attainable.",
        "James Der Derian and Michael Shapiro co-edited International/Intertextual Relations (1989)."],
       ["A, B and C only", "A, B, C, D and E", "A, B, C and E only", "B, C and E only"], 2,
       "Post-structuralists reject the possibility of a single objective, value-free theory, so D is false. "
       "The Foucault, Derrida and Lyotard sources and the 1989 Der Derian–Shapiro volume are all correct.")
P2.si(A, "Edward Said's Orientalism (1978) drew on Michel Foucault's notion of discourse.",
      "Said argued that Orientalism was a neutral body of scholarship insulated from imperial power.", SI_TF,
      "Statement I is true: Said explicitly used Foucault's idea of discourse. Statement II inverts his thesis, "
      "which was that Orientalist knowledge was bound up with Western domination of the 'Orient'.")
P2.ar(A, "In 'Can the Subaltern Speak?', Gayatri Chakravorty Spivak uses the British abolition of sati as a central example, glossing it as 'white men saving brown women from brown men'.",
      "Spivak endorses Michel Foucault's and Gilles Deleuze's view that the oppressed, given the chance, can speak for themselves and know their own conditions.", AR_TF,
      "A is true: sati and its colonial abolition are the essay's central case, and the phrase is Spivak's. R is false: Spivak criticises Foucault and Deleuze "
      "for exactly this view, arguing that intellectuals who claim merely to let the oppressed speak conceal their own role in representing them.")
P2.mcq(A, "The Subaltern Studies collective in South Asian historiography was founded under the leadership of:",
       ["Partha Chatterjee", "Ranajit Guha", "Dipesh Chakrabarty", "Gyanendra Pandey"], 1,
       "Ranajit Guha launched Subaltern Studies in 1982. Chatterjee, Chakrabarty and Pandey were prominent members, not its founder.")
P2.mcq(A, "In Writing Security (1992), David Campbell argues that US foreign policy:",
       ["Is determined by the distribution of power in the international system",
        "Reflects the preferences of domestic economic interest groups",
        "Is best explained by the rational calculations of a unitary actor",
        "Helps constitute US identity by drawing boundaries between the self and 'dangerous' others"], 3,
       "For Campbell, foreign policy is a practice that produces the identity it claims to defend. "
       "The other options are structural-realist, pluralist and rational-actor explanations, which he rejects.")
P2.mcq(A, "Homi K. Bhabha's term for the colonised subject's imitation of the coloniser, which is 'almost the same, but not quite', is:",
       ["Hybridity", "Strategic essentialism", "Mimicry", "Orientalism"], 2,
       "That is Bhabha's 'mimicry', whose partial resemblance unsettles colonial authority. Hybridity is a related Bhabha concept about mixed cultural forms, "
       "and strategic essentialism is Spivak's term.")

A = "International History & Chronology"
P2.stm(A, "Arrange the following in chronological order:",
       ["Warsaw Pact signed", "Churchill's 'Iron Curtain' speech at Fulton", "Berlin Wall erected", "NATO founded", "Sputnik launched"],
       ["B, A, D, E, C", "B, D, A, E, C", "D, B, A, E, C", "B, D, E, A, C"], 1,
       "Iron Curtain speech 1946, NATO 1949, Warsaw Pact 1955, Sputnik 1957, Berlin Wall 1961.")
P2.stm(A, "Arrange the following in chronological order:",
       ["U-2 incident", "Korean War armistice", "Khrushchev's 'Secret Speech'", "Geneva Conference on Indochina", "Nixon–Khrushchev 'Kitchen Debate'"],
       ["D, B, C, E, A", "B, D, C, A, E", "B, C, D, E, A", "B, D, C, E, A"], 3,
       "Korean armistice July 1953, Geneva Conference 1954, Secret Speech February 1956, Kitchen Debate July 1959, U-2 incident May 1960.")
P2.match(A, "List-I (Text or doctrine)", "List-II (Associated figure)",
         ["Long Telegram (1946)", "NSC-68 (1950)", "'Massive retaliation' speech (1954)", "'Two camps' doctrine (1947)"],
         ["John Foster Dulles", "George F. Kennan", "Andrei Zhdanov", "Paul Nitze"],
         ["A-II, B-IV, C-I, D-III", "A-IV, B-II, C-I, D-III", "A-II, B-I, C-IV, D-III", "A-II, B-IV, C-III, D-I"], 0,
         "Kennan sent the Long Telegram, Nitze drafted NSC-68, Dulles announced massive retaliation, and Zhdanov set out the two-camps line at the founding of the Cominform. "
         "Do not credit NSC-68 to Kennan, who in fact opposed its militarised reading of containment.")
P2.stm(A, "Which of the following statements about Germany between 1948 and 1961 are correct?",
       ["The Berlin Blockade was lifted in May 1949.", "The German Democratic Republic was proclaimed before the Federal Republic of Germany.",
        "West Germany joined NATO in 1955.", "The Berlin Wall was erected in August 1961.", "The Federal Republic of Germany was established in 1949."],
       ["A, B, C and D only", "A, C and D only", "A, C, D and E only", "A, B, C, D and E"], 2,
       "The FRG came first (May 1949) and the GDR followed in October 1949, so B is false. The other statements are correct.")
P2.si(A, "The 'X Article', which set out the case for containment, appeared in Foreign Affairs in 1947.",
      "The author of the 'X Article' was Walter Lippmann.", SI_TF,
      "The article 'The Sources of Soviet Conduct' (July 1947) was by George Kennan. Lippmann was its best-known critic, "
      "in his book The Cold War, which popularised the term.")
P2.mcq(A, "The Communist Information Bureau (Cominform) was established in:", ["1945", "1949", "1955", "1947"], 3,
       "It was founded in September 1947 and dissolved in 1956. 1949 is the founding year of Comecon, and 1955 that of the Warsaw Pact.")
P2.mcq(A, "India declined to sign the San Francisco Peace Treaty (1951) with Japan and instead concluded a separate bilateral peace treaty with Japan in:",
       ["1951", "1952", "1956", "1958"], 1,
       "India signed its own Treaty of Peace with Japan in June 1952, objecting among other things to the US base arrangements in the San Francisco settlement. "
       "1951 is the San Francisco conference itself.")
P2.mcq(A, "The 'Open Skies' proposal for mutual aerial inspection was put forward at the 1955 Geneva Summit by:",
       ["Harry S. Truman", "Nikita Khrushchev", "Nikolai Bulganin", "Dwight D. Eisenhower"], 3,
       "Eisenhower proposed it in July 1955, and the Soviet leadership rejected it. The Open Skies Treaty came only in 1992.")
P2.mcq(A, "The Hungarian leader whose announcement of withdrawal from the Warsaw Pact preceded the Soviet suppression of the 1956 uprising was:",
       ["Imre Nagy", "János Kádár", "Mátyás Rákosi", "Alexander Dubček"], 0,
       "Imre Nagy declared neutrality and withdrawal from the Warsaw Pact. Kádár was installed by the Soviets afterwards, "
       "and Dubček led Czechoslovakia in 1968.")
P2.ar(A, "The Soviet Union was absent when the UN Security Council recommended assistance to South Korea in June 1950.",
      "The USSR was boycotting the Council in protest against the Republic of China (Taiwan) occupying China's seat.", AR_EXPL,
      "Both are true, and the boycott, begun in January 1950, explains the absence. Without it the USSR could have vetoed the resolutions.")

A = "Strategic Studies, Conflict & Security"
P2.match(A, "List-I (Security Council resolution)", "List-II (Subject)",
         ["1267 (1999)", "1373 (2001)", "1540 (2004)", "2178 (2014)"],
         ["Established the Counter-Terrorism Committee", "Sanctions regime directed first at the Taliban and later at Al-Qaida",
          "Foreign terrorist fighters", "Preventing non-state actors from acquiring weapons of mass destruction"],
         ["A-I, B-II, C-IV, D-III", "A-II, B-I, C-III, D-IV", "A-II, B-IV, C-I, D-III", "A-II, B-I, C-IV, D-III"], 3,
         "1267 created the Taliban (later Al-Qaida) sanctions regime, 1373 created the CTC, 1540 covers WMD and non-state actors, "
         "and 2178 covers foreign terrorist fighters. Mixing up 1267 and 1373 is the main trap.")
P2.match(A, "List-I (Convention)", "List-II (Year adopted)",
         ["Hague Convention for the Suppression of Unlawful Seizure of Aircraft", "Convention for the Suppression of Terrorist Bombings",
          "Convention for the Suppression of the Financing of Terrorism", "Convention for the Suppression of Acts of Nuclear Terrorism"],
         ["2005", "1999", "1970", "1997"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I", "A-III, B-IV, C-I, D-II"], 1,
         "Hague 1970, Terrorist Bombings 1997, Financing 1999, Nuclear Terrorism 2005. The bombings and financing conventions are often reversed.")
P2.stm(A, "Which of the following statements about the UN Global Counter-Terrorism Strategy are correct?",
       ["It was adopted by the General Assembly in 2006.", "It was adopted as a binding Security Council resolution under Chapter VII.",
        "It rests on four pillars.", "One pillar concerns ensuring respect for human rights and the rule of law.",
        "The General Assembly reviews it every two years."],
       ["A, C, D and E only", "A, C and D only", "A, B, C, D and E", "C, D and E only"], 0,
       "The Strategy is a General Assembly resolution (60/288), not a binding Chapter VII decision of the Security Council. "
       "Its four pillars include human rights and the rule of law, and it is reviewed every two years.")
P2.mcq(A, "India first proposed the draft Comprehensive Convention on International Terrorism (CCIT) at the UN in:",
       ["1996", "2001", "1986", "2008"], 0,
       "India tabled the CCIT draft in 1996. It remains stalled, chiefly over the definition of terrorism. "
       "2001 is the year of Resolution 1373, not of India's proposal.")
P2.mcq(A, "India became a full member of the Financial Action Task Force (FATF) in:", ["2006", "2010", "2001", "2014"], 1,
       "India became a full member in June 2010. It had been an observer since 2006, which is the main trap.")
P2.mcq(A, "In David Rapoport's 'four waves' of modern terrorism, the correct sequence is:",
       ["Anti-colonial, anarchist, New Left, religious", "Anarchist, anti-colonial, New Left, religious",
        "Anarchist, New Left, anti-colonial, religious", "Anarchist, anti-colonial, religious, New Left"], 1,
       "The order is anarchist (from the 1880s), anti-colonial (from the 1920s), New Left (from the 1960s) and religious (from 1979).")
P2.mcq(A, "'Dying to Win: The Strategic Logic of Suicide Terrorism' (2005) was written by:",
       ["Mia Bloom", "Bruce Hoffman", "Marc Sageman", "Robert A. Pape"], 3,
       "Pape wrote Dying to Win. Mia Bloom wrote the similarly titled Dying to Kill (2005), Hoffman wrote Inside Terrorism, "
       "and Sageman wrote Leaderless Jihad.")
P2.mcq(A, "The UN Office of Counter-Terrorism (UNOCT) was established by the General Assembly in:", ["2006", "2017", "2001", "2011"], 1,
       "UNOCT was created in June 2017 by GA resolution 71/291. 2006 is the year of the Global Counter-Terrorism Strategy.")
P2.mcq(A, "The Regional Anti-Terrorist Structure (RATS) of the Shanghai Cooperation Organisation is headquartered in:",
       ["Beijing", "Bishkek", "Astana", "Tashkent"], 3,
       "RATS is in Tashkent. Beijing hosts the SCO Secretariat, the organisation's other permanent body.")
P2.stm(A, "Which of the following statements about India's counter-terrorism framework are correct?",
       ["The National Investigation Agency was constituted under an Act of 2008.",
        "TADA was enacted in response to the 2001 attack on Parliament.",
        "POTA was repealed in 2004.",
        "The 2019 amendment to the UAPA allows the Centre to designate individuals as terrorists."],
       ["A, B, C and D", "A and D only", "B, C and D only", "A, C and D only"], 3,
       "TADA dates from 1985. The post-2001 law was POTO/POTA, which was repealed in 2004. The other statements are correct.")

A = "UN, International Organisations & Global Governance"
P2.match(A, "List-I (WTO Ministerial Conference)", "List-II (Outcome)",
         ["Singapore (1996)", "Doha (2001)", "Bali (2013)", "Nairobi (2015)"],
         ["Trade Facilitation Agreement concluded", "Working groups on investment, competition policy and transparency in government procurement",
          "Decision to eliminate agricultural export subsidies", "Launch of a development-oriented round of negotiations"],
         ["A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-I, C-IV, D-III"], 2,
         "Singapore gave rise to the 'Singapore issues', Doha launched the Development Agenda, Bali concluded the TFA, "
         "and Nairobi decided to eliminate agricultural export subsidies. Bali and Nairobi are easily swapped.")
P2.stm(A, "Arrange the following in chronological order:",
       ["Plaza Accord", "Bretton Woods Conference", "Jamaica Accords", "US suspends convertibility of the dollar into gold", "Louvre Accord"],
       ["B, C, D, A, E", "D, B, C, A, E", "B, D, C, A, E", "B, D, C, E, A"], 2,
       "Bretton Woods 1944, the Nixon shock 1971, the Jamaica Accords 1976, the Plaza Accord 1985, and the Louvre Accord 1987 (which tried to halt the dollar's fall after Plaza).")
P2.mcq(A, "In his plan for an International Clearing Union, John Maynard Keynes proposed an international unit of account called the:",
       ["Bancor", "SDR", "Unitas", "ECU"], 0,
       "Keynes proposed the bancor. Harry Dexter White's rival US plan proposed the unitas, and the SDR came only in 1969.")
P2.stm(A, "Which of the following statements about the World Bank Group are correct?",
       ["The IBRD was created at the Bretton Woods Conference.", "ICSID mainly provides concessional loans to the poorest countries.",
        "The IFC was established in 1956.", "IDA was established in 1960.", "MIGA was established in 1988."],
       ["A, C and D only", "A, C, D and E only", "A, B, C, D and E", "C, D and E only"], 1,
       "ICSID settles investment disputes. Concessional lending to the poorest countries is IDA's role. The other statements are correct.")
P2.si(A, "The first G20 Leaders' Summit was held in Washington, D.C., in November 2008.",
      "The G7 process grew out of a 1975 summit at Rambouillet attended by six countries, and Canada joined in 1976.", SI_TT,
      "Both are true. The G20 began as a finance ministers' forum in 1999 and was raised to leaders' level during the 2008 crisis. "
      "Rambouillet brought together France, West Germany, Italy, Japan, the UK and the US.")
P2.mcq(A, "The first Director-General of the WTO, who had also been the last Director-General of the GATT, was:",
       ["Arthur Dunkel", "Renato Ruggiero", "Peter Sutherland", "Mike Moore"], 2,
       "Peter Sutherland headed the WTO from January to April 1995 before Renato Ruggiero took over. "
       "Arthur Dunkel was the GATT head known for the 'Dunkel Draft'.")
P2.ar(A, "The United States can block IMF decisions that require an 85% majority of the total voting power.",
      "The United States holds a little over 16% of the total votes in the IMF.", AR_EXPL,
      "Both are true. With more than 15% of the votes, the US alone can prevent an 85% supermajority, which gives it an effective veto on such decisions.")
P2.mcq(A, "The general most-favoured-nation principle is set out in which Article of the GATT?",
       ["Article III", "Article XX", "Article XXI", "Article I"], 3,
       "Article I sets out general MFN treatment. Article III covers national treatment, Article XX general exceptions and Article XXI security exceptions.")
P2.mcq(A, "The New Development Bank set up by the BRICS countries is headquartered in:",
       ["Shanghai", "Beijing", "New Delhi", "Johannesburg"], 0,
       "The NDB is in Shanghai. Beijing hosts the AIIB, and Johannesburg hosts the NDB's Africa Regional Centre.")
P2.mcq(A, "The WTO Trade Facilitation Agreement, concluded at the Bali Ministerial Conference, entered into force in:",
       ["2013", "2015", "2019", "2017"], 3,
       "It entered into force in February 2017, once two-thirds of WTO members had ratified it. 2013 is the year it was concluded at Bali, not when it took effect.")

A = "India's Foreign Policy & Bilateral Relations"
P2.stm(A, "Arrange the following in chronological order:",
       ["Rajiv Gandhi's visit to Beijing", "Panchsheel Agreement on trade with the Tibet region",
        "Special Representatives mechanism on the boundary question set up", "Restoration of ambassador-level relations between India and China",
        "Doklam standoff"],
       ["D, B, A, C, E", "B, D, C, A, E", "B, D, A, C, E", "B, A, D, C, E"], 2,
       "Panchsheel Agreement 1954, ambassadors restored 1976, Rajiv Gandhi's visit December 1988, SR mechanism 2003, Doklam 2017.")
P2.match(A, "List-I (Boundary line)", "List-II (Description)",
         ["McMahon Line", "Johnson Line", "Macartney–MacDonald Line", "'Line of Control' (as a term)"],
         ["Survey of 1865 placing Aksai Chin within Kashmir", "Name given in the 1972 Simla Agreement to the line resulting from the ceasefire of 17 December 1971 in Jammu and Kashmir",
          "Drawn at the 1913–14 conference between British India, Tibet and China", "British proposal to China in 1899 leaving most of Aksai Chin to China"],
         ["A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-III, B-IV, C-I, D-II", "A-III, B-I, C-IV, D-II"], 3,
         "McMahon Line: Simla Conference 1913–14. Johnson Line: the 1865 survey including Aksai Chin. Macartney–MacDonald Line: the 1899 proposal. "
         "'Line of Control' is the name the Simla Agreement (1972) gave to the December 1971 ceasefire line in Jammu and Kashmir. Swapping the Johnson and Macartney–MacDonald lines is the classic trap.")
P2.si(A, "India and the People's Republic of China established diplomatic relations on 1 April 1950.",
      "Pakistan recognised the People's Republic of China before India did.", SI_TF,
      "Statement I is true. Statement II is false: India recognised the PRC on 30 December 1949, among the first non-communist states to do so, "
      "and Pakistan followed in January 1950.")
P2.mcq(A, "The India–China military standoff at Doklam in 2017 lasted approximately:", ["33 days", "52 days", "105 days", "73 days"], 3,
       "It lasted about 73 days, from mid-June to 28 August 2017. Doklam is territory disputed between Bhutan and China near the trijunction.")
P2.mcq(A, "When India and China set up the Special Representatives mechanism on the boundary question in 2003, India's first Special Representative was:",
       ["Brajesh Mishra", "J. N. Dixit", "M. K. Narayanan", "Shivshankar Menon"], 0,
       "Brajesh Mishra, then National Security Adviser, was the first, with Dai Bingguo for China. "
       "J. N. Dixit, Narayanan and Menon held the role later as successive NSAs.")
P2.stm(A, "Which of the following were outcomes of Prime Minister Vajpayee's visit to China in 2003?",
       ["A Declaration on Principles for Relations and Comprehensive Cooperation",
        "India's recognition of the Tibet Autonomous Region as part of the territory of the PRC",
        "Agreement to open border trade through Nathu La", "Signing of the Border Defence Cooperation Agreement"],
       ["A and B only", "A, B and C only", "A, B, C and D", "B, C and D only"], 1,
       "The BDCA came ten years later, in 2013, during Manmohan Singh's visit. The other three were outcomes of the 2003 visit.")
P2.ar(A, "India has not endorsed China's Belt and Road Initiative.",
      "The China–Pakistan Economic Corridor, a flagship BRI project, passes through territory claimed by India in Pakistan-occupied Kashmir.", AR_EXPL,
      "Both are true. India's principal stated objection is that CPEC violates its sovereignty and territorial integrity, "
      "which is why it has stayed out of the BRI forums.")
P2.mcq(A, "The Working Mechanism for Consultation and Coordination on India–China Border Affairs (WMCC) was established in:",
       ["2012", "2005", "2003", "2013"], 0,
       "The WMCC was set up in 2012. 2003 is the year of the Special Representatives mechanism, and 2005 that of the Political Parameters agreement.")
P2.mcq(A, "The first India–China informal summit between Narendra Modi and Xi Jinping (2018) was held at:",
       ["Mamallapuram", "Wuhan", "Xiamen", "Ahmedabad"], 1,
       "The first was at Wuhan (April 2018) and the second at Mamallapuram (October 2019). Xiamen hosted the 2017 BRICS summit, "
       "and Ahmedabad received Xi in 2014.")
P2.stm(A, "Which of the following statements are correct?",
       ["The Dalai Lama sought asylum in India in 1959.",
        "The Henderson Brooks–Bhagat report reviewed India's military performance in the 1965 war with Pakistan.",
        "Zhou Enlai came to New Delhi for boundary talks with Nehru in April 1960.",
        "China announced a unilateral ceasefire in November 1962."],
       ["A, C and D only", "A and D only", "A, B, C and D", "B, C and D only"], 0,
       "The Henderson Brooks–Bhagat inquiry examined the 1962 reverses against China, not the 1965 war. The other statements are correct.")
P2.mcq(A, "The India–China standoff of 1986–87 in the Sumdorong Chu valley took place in:",
       ["Depsang (Ladakh)", "Chumar (Ladakh)", "Tawang district (Arunachal Pradesh)", "Naku La (Sikkim)"], 2,
       "Sumdorong Chu lies in Tawang district in the eastern sector, and India responded with Operation Falcon. "
       "Depsang and Chumar were the scenes of the 2013 and 2014 face-offs in the western sector.")
P2.mcq(A, "The India–China understanding on patrolling arrangements announced in October 2024 chiefly concerned:",
       ["Galwan and Pangong Tso", "Depsang and Demchok", "Doklam and Naku La", "Tawang and Yangtse"], 1,
       "The October 2024 arrangement covered Depsang and Demchok, the remaining friction points in eastern Ladakh. "
       "Disengagement at Galwan and Pangong Tso had been completed earlier, in 2020–21.")

A = "South Asia"
P2.stm(A, "Arrange the following events in Nepal's history in chronological order:",
       ["Royal palace massacre", "India–Nepal Koshi Agreement", "Promulgation of Nepal's current constitution",
        "Treaty of Sugauli", "Restoration of multiparty democracy after the first Jana Andolan"],
       ["B, D, E, A, C", "D, E, B, A, C", "D, B, A, E, C", "D, B, E, A, C"], 3,
       "Sugauli 1816, Koshi Agreement 1954, first Jana Andolan 1990, royal massacre 2001, constitution 2015.")
P2.match(A, "List-I (India–Nepal agreement)", "List-II (Subject)",
         ["Koshi Agreement", "Gandak Agreement", "Mahakali Treaty", "Tripartite Agreement (1947)"],
         ["Integrated development of a boundary river, including the Pancheshwar project (1996)",
          "Terms of service of Gorkha soldiers in the British and Indian armies",
          "Barrage and embankments on a river system draining eastern Nepal (1954)",
          "Barrage at Valmikinagar on the river known in Nepal as the Narayani (1959)"],
         ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 0,
         "Koshi (1954) is in eastern Nepal. Gandak (1959) is the Narayani, with its barrage at Valmikinagar. The Mahakali Treaty (1996) covers Pancheshwar, "
         "and the 1947 Tripartite Agreement (UK–India–Nepal) governs Gorkha service.")
P2.si(A, "Nepal was declared a federal democratic republic by its first Constituent Assembly in May 2008.",
      "Bidya Devi Bhandari was the first President of the republic.", SI_TF,
      "Statement I is true. Statement II is false: Ram Baran Yadav was the first President (2008). "
      "Bhandari, elected in 2015, was the first woman to hold the office.")
P2.mcq(A, "Nepal's constitution of 2015 divides the country into how many provinces?", ["5", "14", "8", "7"], 3,
       "There are seven provinces. 14 was the number of the old administrative zones, which the provinces replaced.")
P2.mcq(A, "The territories added to Nepal's official political map through its constitutional amendment of 2020 were:",
       ["Lipulekh, Kalapani and Susta", "Kalapani, Limpiyadhura and Susta", "Lipulekh, Kalapani and Limpiyadhura",
        "Lipulekh, Limpiyadhura and Nathu La"], 2,
       "The 2020 map added Lipulekh, Kalapani and Limpiyadhura. Susta is a separate India–Nepal dispute on the Gandak, and it was not part of this map change.")
P2.mcq(A, "The Motihari–Amlekhgunj cross-border pipeline (2019) between India and Nepal carries:",
       ["Natural gas", "Petroleum products such as diesel", "Crude oil", "Drinking water"], 1,
       "It carries refined petroleum products and is described as South Asia's first cross-border petroleum products pipeline. "
       "It does not carry crude oil or gas.")
P2.mcq(A, "The Comprehensive Peace Accord that ended Nepal's Maoist insurgency was signed in:",
       ["2006", "1996", "2008", "2015"], 0,
       "It was signed in November 2006. 1996 is when the insurgency began, 2008 when the monarchy was abolished, and 2015 when the constitution was adopted.")
P2.stm(A, "Which of the following statements about India–Nepal relations are correct?",
       ["The 1950 Treaty of Peace and Friendship grants each other's nationals, on a reciprocal basis, the same privileges in residence, property and trade.",
        "The 1950 treaty was signed on Nepal's behalf by King Mahendra.",
        "Under the Treaty of Sugauli, Nepal renounced its claims to territory west of the Kali (Mahakali) river.",
        "An Eminent Persons Group was constituted in 2016 to review bilateral relations, including the 1950 treaty."],
       ["A, B, C and D", "A and C only", "A, C and D only", "C and D only"], 2,
       "The 1950 treaty was signed by the Rana Prime Minister Mohan Shumsher during King Tribhuvan's reign. Mahendra became king only in 1955. "
       "The other statements are correct.")

A = "Southeast Asia & Indo-Pacific"
P2.match(A, "List-I (Chinese initiative)", "List-II (Year)",
         ["Silk Road Economic Belt announced", "AIIB begins operations", "Global Development Initiative proposed",
          "Global Security Initiative proposed"],
         ["2022", "2013", "2021", "2016"],
         ["A-IV, B-II, C-III, D-I", "A-II, B-IV, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-III, C-IV, D-I"], 1,
         "Silk Road Economic Belt 2013, AIIB operational in January 2016, GDI at the UN General Assembly in 2021, and GSI at Boao in 2022. "
         "GDI and GSI are the commonly swapped pair.")
P2.mcq(A, "Xi Jinping first announced the 'Silk Road Economic Belt' in September 2013 during a visit to:",
       ["Kazakhstan", "Pakistan", "Indonesia", "Uzbekistan"], 0,
       "He announced it at Nazarbayev University in Kazakhstan. The 21st Century Maritime Silk Road was announced a month later in Indonesia.")
P2.stm(A, "Which of the following statements are correct?",
       ["Italy was the only G7 member to sign a Belt and Road MoU (2019).", "Italy withdrew from the Belt and Road Initiative in 2023.",
        "The Asian Infrastructure Investment Bank is headquartered in Shanghai.", "India is the second-largest shareholder in the AIIB.",
        "China opened its first overseas military base in Djibouti in 2017."],
       ["A, B, D and E only", "A, B and D only", "A, C, D and E only", "A, B, C, D and E"], 0,
       "The AIIB is headquartered in Beijing. Shanghai hosts the BRICS New Development Bank. The other statements are correct.")
P2.mcq(A, "The expression 'debt-trap diplomacy', applied to Chinese lending, was popularised in 2017 by:",
       ["C. Raja Mohan", "Brahma Chellaney", "Graham Allison", "Robert D. Kaplan"], 1,
       "Brahma Chellaney coined it in 2017. Graham Allison is associated with the 'Thucydides Trap', a different concept about power transition.")
P2.mcq(A, "The formulation of China's 'peaceful rise' (heping jueqi) was articulated in 2003 by:",
       ["Yan Xuetong", "Zhao Tingyang", "Wang Huning", "Zheng Bijian"], 3,
       "Zheng Bijian introduced it at the 2003 Boao Forum, and it was later softened to 'peaceful development'. "
       "Zhao Tingyang is known for reviving the Tianxia concept, and Yan Xuetong for 'moral realism'.")
P2.ar(A, "Deng Xiaoping's foreign-policy guidance is often summarised as 'hide your capabilities and bide your time' (taoguang yanghui).",
      "Deng sought a stable external environment so that China could concentrate on economic modernisation.", AR_EXPL,
      "Both are true. The low-profile posture served the goal of a peaceful environment for reform and opening.")
P2.stm(A, "Arrange the following in chronological order:",
       ["China joins the WTO", "Shanghai Communiqué", "Belt and Road Initiative announced", "Hong Kong reverts to Chinese sovereignty",
        "PRC takes China's seat at the UN"],
       ["E, B, D, A, C", "B, E, D, A, C", "E, B, A, D, C", "E, D, B, A, C"], 0,
       "UN seat October 1971, Shanghai Communiqué February 1972, Hong Kong 1997, WTO 2001, BRI 2013.")
P2.mcq(A, "The deep-sea port of Kyaukphyu, a key node in a Chinese economic corridor on the Bay of Bengal, is located in:",
       ["Bangladesh", "Cambodia", "Sri Lanka", "Myanmar"], 3,
       "Kyaukphyu is in Myanmar's Rakhine State and anchors the China–Myanmar Economic Corridor. Sri Lanka's Chinese-built port is Hambantota.")

A = "West Asia"
P2.stm(A, "Arrange the following in chronological order:",
       ["Iraqi invasion of Kuwait", "Overthrow of the Hashemite monarchy in Iraq", "Hafez al-Assad's 'Corrective Movement' in Syria",
        "US-led invasion of Iraq", "Hama massacre"],
       ["C, B, E, A, D", "B, C, E, A, D", "B, C, A, E, D", "B, E, C, A, D"], 1,
       "Iraqi monarchy overthrown 1958, Assad's takeover 1970, Hama 1982, Kuwait invaded 1990, Iraq invaded 2003.")
P2.match(A, "List-I (Security Council resolution)", "List-II (Subject)",
         ["678 (1990)", "687 (1991)", "986 (1995)", "2254 (2015)"],
         ["Oil-for-food programme", "Roadmap for a political transition in Syria",
          "Authorised 'all necessary means' to expel Iraq from Kuwait", "Ceasefire terms, including Iraqi WMD disarmament under UNSCOM"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-I, C-IV, D-II"], 2,
         "678 authorised force, 687 set the ceasefire and disarmament terms, 986 created oil-for-food, and 2254 set out the Syrian political roadmap. "
         "678 and 687 are the usual swap.")
P2.mcq(A, "Which UN envoy for Syria succeeded Kofi Annan in 2012?",
       ["Staffan de Mistura", "Geir Pedersen", "Martin Griffiths", "Lakhdar Brahimi"], 3,
       "Brahimi served from 2012 to 2014. De Mistura (2014–18) and Pedersen (from 2019) came later.")
P2.si(A, "The Ba'ath Party was founded in Damascus by Michel Aflaq and Salah al-Din al-Bitar.",
      "Syria and Iraq were united as the United Arab Republic from 1958 to 1961.", SI_TF,
      "Statement I is true. Statement II is false: the United Arab Republic united Egypt and Syria. Iraq was never part of it.")
P2.ar(A, "Syria acceded to the Chemical Weapons Convention in 2013.",
      "Accession followed a US–Russian framework agreed after the chemical attack in Ghouta in August 2013.", AR_EXPL,
      "Both are true. The Geneva framework of September 2013 averted US strikes, and Syria's accession and the removal of its declared stockpile followed from it.")
P2.mcq(A, "The Astana process on Syria, launched in 2017, was sponsored by:",
       ["Russia, Turkey and the United States", "Russia, Iran and Turkey", "Russia, Iran and Iraq", "The United States, Russia and the UN"], 1,
       "Russia, Iran and Turkey were the guarantors. The US was not a sponsor, and the separate UN-led Geneva track followed Resolution 2254.")
P2.stm(A, "Which of the following statements about Iraq are correct?",
       ["Security Council Resolution 1441 (2002) gave Iraq a 'final opportunity' to comply with its disarmament obligations.",
        "Saddam Hussein became President of Iraq in 1968.",
        "The Kurdistan Region held an independence referendum in 2017.",
        "The Kurdistan Regional Government is based in Erbil."],
       ["A, B, C and D", "A and C only", "B, C and D only", "A, C and D only"], 3,
       "In 1968 the Ba'ath coup made Ahmed Hassan al-Bakr president. Saddam took the presidency only in 1979. The other statements are correct.")

A = "Africa"
P2.match(A, "List-I (Regional economic community)", "List-II (Headquarters)",
         ["ECOWAS", "SADC", "EAC", "IGAD"],
         ["Gaborone", "Abuja", "Djibouti", "Arusha"],
         ["A-I, B-II, C-IV, D-III", "A-II, B-I, C-III, D-IV", "A-II, B-IV, C-I, D-III", "A-II, B-I, C-IV, D-III"], 3,
         "ECOWAS is in Abuja, SADC in Gaborone, the EAC in Arusha and IGAD in Djibouti. Swapping the EAC and IGAD is the trap.")
P2.stm(A, "Which of the following statements are correct?",
       ["SADC was preceded by the Southern African Development Coordination Conference, formed in 1980.",
        "The treaty re-establishing the East African Community entered into force in 2000.",
        "COMESA is headquartered in Nairobi.",
        "The Democratic Republic of the Congo joined the EAC in 2022.",
        "ECOWAS was established by the Treaty of Lagos in 1975."],
       ["A, B and D only", "A, B, C, D and E", "A, B, D and E only", "B, D and E only"], 2,
       "COMESA is headquartered in Lusaka. The other statements are correct: SADCC 1980, the EAC treaty in force 2000, the DRC's accession 2022, and Lagos 1975.")
P2.mcq(A, "The ECOWAS Monitoring Group (ECOMOG) was first deployed in 1990 in:",
       ["Sierra Leone", "Liberia", "Guinea-Bissau", "Côte d'Ivoire"], 1,
       "ECOMOG first went into Liberia's civil war in August 1990. Its Sierra Leone intervention came later in the 1990s.")
P2.mcq(A, "How many regional economic communities does the African Union officially recognise?", ["5", "6", "14", "8"], 3,
       "The AU recognises eight: AMU, CEN-SAD, COMESA, EAC, ECCAS, ECOWAS, IGAD and SADC. "
       "Five is the number of AU geographic regions, which is a frequent confusion.")
P2.si(A, "Mali, Burkina Faso and Niger announced their withdrawal from ECOWAS in January 2024.",
      "The three states had earlier, in 2023, formed the Alliance of Sahel States.", SI_TT,
      "Both are true. The Alliance of Sahel States was created by the Liptako-Gourma Charter in September 2023, "
      "and the three military-led states announced their ECOWAS exit in January 2024.")

A = "Europe, Russia & Former Soviet Region"
P2.match(A, "List-I (Event or feature)", "List-II (Country)",
         ["Tulip Revolution (2005)", "Permanent neutrality recognised by the UN General Assembly (1995)", "Andijan events (2005)",
          "Ayni airbase refurbished with Indian assistance"],
         ["Turkmenistan", "Tajikistan", "Kyrgyzstan", "Uzbekistan"],
         ["A-III, B-I, C-IV, D-II", "A-IV, B-I, C-III, D-II", "A-III, B-II, C-IV, D-I", "A-I, B-III, C-IV, D-II"], 0,
         "The Tulip Revolution was in Kyrgyzstan, permanent neutrality belongs to Turkmenistan, Andijan is in Uzbekistan, "
         "and Ayni is near Dushanbe in Tajikistan. Both 2005 events are easily swapped.")
P2.stm(A, "Arrange the following in chronological order:",
       ["Shanghai Five formed", "Collective Security Treaty signed at Tashkent", "India and Pakistan become full members of the SCO",
        "Treaty on a Central Asian Nuclear-Weapon-Free Zone signed at Semipalatinsk", "Iran becomes a full member of the SCO"],
       ["A, B, D, C, E", "B, A, C, D, E", "B, A, D, C, E", "B, D, A, C, E"], 2,
       "Tashkent treaty 1992, Shanghai Five 1996, Semipalatinsk 2006, India and Pakistan join 2017, Iran joins 2023.")
P2.si(A, "The agreement on the International North–South Transport Corridor was signed in 2000 by India, Iran and Russia.",
      "The Ashgabat Agreement, to which India acceded in 2018, is a pipeline agreement for supplying Turkmen gas to South Asia.", SI_TF,
      "Statement I is true. Statement II is false: the Ashgabat Agreement creates an international multimodal transport and transit corridor. "
      "The Turkmen gas pipeline project is TAPI.")
P2.mcq(A, "The shrinking of the Aral Sea is chiefly attributed to the diversion, for irrigation, of the waters of:",
       ["The Ili and the Irtysh", "The Amu Darya and the Syr Darya", "The Amu Darya and the Ural", "The Syr Darya and the Chu"], 1,
       "The Soviet-era cotton schemes drew off the Amu Darya and the Syr Darya, the Aral's two feeder rivers. "
       "The Ili flows into Lake Balkhash and the Irtysh into the Ob.")
P2.mcq(A, "The first India–Central Asia Summit (January 2022) was held:",
       ["Virtually", "In Tashkent", "In New Delhi", "In Astana"], 0,
       "It was held in virtual format on 27 January 2022, after the leaders' planned Republic Day visit was dropped because of the pandemic.")
P2.mcq(A, "In January 2022, the CSTO deployed a peacekeeping force for the first time under its collective security provisions, to:",
       ["Armenia", "Kyrgyzstan", "Kazakhstan", "Tajikistan"], 2,
       "It went to Kazakhstan at President Tokayev's request during the unrest. Armenia's appeals for CSTO help against Azerbaijan went unanswered, "
       "which later strained Armenia's ties with the bloc.")

A = "Americas"
P2.stm(A, "Which of the following statements about the United States–Mexico–Canada Agreement (USMCA) are correct?",
       ["It entered into force on 1 July 2020.", "In Canada it is known as CUSMA.",
        "It was signed on the sidelines of the G20 summit in Osaka.",
        "It requires 75% regional value content for passenger vehicles to qualify for duty-free treatment.",
        "It provides for a joint review six years after its entry into force."],
       ["A, B and D only", "A, B, D and E only", "A, B, C, D and E", "B, D and E only"], 1,
       "It was signed on 30 November 2018 on the sidelines of the G20 summit in Buenos Aires, not Osaka. The other statements are correct.")
P2.mcq(A, "The Estrada Doctrine (1930), which rejects the practice of granting or withholding formal recognition of foreign governments, originated in:",
       ["Mexico", "Ecuador", "Argentina", "Canada"], 0,
       "It is named after Mexico's Foreign Secretary Genaro Estrada. Ecuador gave its name to the opposite Tobar Doctrine, "
       "and Argentina to the Drago Doctrine on debt collection.")
P2.mcq(A, "The Canadian statesman awarded the 1957 Nobel Peace Prize for his role in creating the UN Emergency Force during the Suez crisis was:",
       ["Louis St. Laurent", "Lester B. Pearson", "John Diefenbaker", "Pierre Trudeau"], 1,
       "Lester Pearson won it while serving as External Affairs Minister. St. Laurent was his Prime Minister at the time, and Pearson himself became Prime Minister in 1963.")
P2.mcq(A, "The Zapatista uprising, launched on 1 January 1994, the day NAFTA came into force, began in the Mexican state of:",
       ["Oaxaca", "Guerrero", "Yucatán", "Chiapas"], 3,
       "The EZLN rose in Chiapas, deliberately timing the revolt to NAFTA's entry into force.")

A = "Thinkers, Books & Authors"
P2.match(A, "List-I (Author)", "List-II (Work)",
         ["Dipesh Chakrabarty", "Homi K. Bhabha", "Frantz Fanon", "Partha Chatterjee"],
         ["The Wretched of the Earth", "Nationalist Thought and the Colonial World", "Provincializing Europe", "The Location of Culture"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 1,
         "Chakrabarty wrote Provincializing Europe (2000), Bhabha The Location of Culture (1994), Fanon The Wretched of the Earth (1961), "
         "and Chatterjee Nationalist Thought and the Colonial World (1986).")
P2.mcq(A, "'Simulating Sovereignty: Intervention, the State and Symbolic Exchange' (1995) was written by:",
       ["Cynthia Weber", "Cynthia Enloe", "J. Ann Tickner", "Christine Sylvester"], 0,
       "Cynthia Weber wrote it. Cynthia Enloe is the feminist author of Bananas, Beaches and Bases, and the shared first name is the trap.")
P2.mcq(A, "'Discourse on Colonialism' (1950) was written by:",
       ["Albert Memmi", "Frantz Fanon", "Léopold Sédar Senghor", "Aimé Césaire"], 3,
       "Aimé Césaire wrote it. Memmi wrote The Colonizer and the Colonized, and Fanon, Césaire's student in Martinique, wrote Black Skin, White Masks.")
P2.stm(A, "Which of the following author–work pairs are correctly matched?",
       ["Ashis Nandy – The Intimate Enemy", "Ngũgĩ wa Thiong'o – Decolonising the Mind", "Edward Said – Culture and Imperialism",
        "Michel Foucault – Discipline and Punish", "Gayatri Chakravorty Spivak – The Location of Culture"],
       ["A, B and C only", "A, B, C, D and E", "B, C and D only", "A, B, C and D only"], 3,
       "The Location of Culture is by Homi Bhabha, not Spivak. The other four pairs are correct.")

A = "Contemporary International Developments"
P2.match(A, "List-I (Grouping or initiative)", "List-II (Description)",
         ["I2U2", "Indo-Pacific Economic Framework (IPEF)", "Supply Chain Resilience Initiative", "Indo-Pacific Partnership for Maritime Domain Awareness"],
         ["Quad initiative announced at the Tokyo summit (2022)", "India, Japan and Australia (2021)",
          "India, Israel, the UAE and the US", "US-led economic framework launched in Tokyo in May 2022"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-II, B-IV, C-III, D-I"], 2,
         "I2U2 brings together India, Israel, the UAE and the US. IPEF is the US-led economic framework launched in Tokyo in May 2022. "
         "The SCRI is a trilateral of India, Japan and Australia, and IPMDA is a Quad initiative. The SCRI is often wrongly treated as a Quad body.")
P2.stm(A, "Which of the following statements about the India–Middle East–Europe Economic Corridor (IMEC) MoU of 2023 are correct?",
       ["Saudi Arabia is a signatory.",
        "It envisages an eastern corridor linking India to the Gulf and a northern corridor linking the Gulf to Europe.",
        "France, Germany and Italy are among the signatories.", "Turkey is a signatory.", "The European Union is a signatory."],
       ["A, B, C and E only", "A, B and C only", "A, B, C, D and E", "B, C and E only"], 0,
       "The signatories were India, the US, Saudi Arabia, the UAE, the EU, France, Germany and Italy. Turkey is not one, "
       "and it has criticised the route for bypassing it.")
P2.si(A, "The first in-person Quad Leaders' Summit was held in Washington in September 2021.",
      "The 2023 Quad Leaders' Summit was held in Sydney as originally planned.", SI_TF,
      "Statement I is true. Statement II is false: the Sydney summit was cancelled, and the leaders met instead in Hiroshima in May 2023, "
      "on the sidelines of the G7.")
P2.mcq(A, "Which of the following is NOT a partner in the Indo-Pacific Economic Framework for Prosperity (IPEF)?",
       ["Fiji", "Brunei", "Cambodia", "India"], 2,
       "IPEF's 14 partners include Fiji, Brunei and India, but not Cambodia. Fiji, the one Pacific island partner, joined shortly after the launch.")

GROUPS1 = {"reading": READING, "di": DI}
GROUPS2 = {"irp": IR_PASSAGE}
