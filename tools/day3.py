"""Day 3 (6 Dec 2026) — HARD paper. Slices: maxims & teaching-learning process, types of research, deliberative
democracy passage, verbal vs non-verbal, percentages & profit-loss, syllogism & Venn, exports DI, ICT terminology,
pollution & AQI, ancient/medieval learning centres; classical realism, Concert of Europe & Bismarck, classical
strategists, UN Charter articles & organs, Nehru era/NAM/Panchsheel, Pakistan, ASEAN institutions, Arab–Israeli
conflict, African decolonisation, European integration, US doctrines, realist authors, G20 & BRICS."""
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
        "Most accounts of democracy begin with the vote: citizens hold preferences, elections aggregate them, and the "
        "side with more support prevails. Deliberative democrats do not deny the importance of voting, but they object "
        "that this picture treats preferences as fixed before politics begins. On their view, the legitimacy of a "
        "decision depends less on the arithmetic of counting than on the quality of the reasoning that precedes it. A "
        "law is legitimate, they argue, when it could be justified to those bound by it through reasons that they, as "
        "free and equal citizens, could accept — not merely when it commands a majority. Deliberation is expected to do "
        "several things at once: to expose participants to perspectives they had not considered, to filter out claims "
        "that cannot be defended in public, and to transform narrow interests into judgements about the common good. "
        "Critics raise two serious objections. The first is practical: millions of citizens cannot all sit in one room, "
        "and most people have neither the time nor the inclination to deliberate about every issue. The second is "
        "political: the norms of calm, reasoned argument may quietly favour the educated and the articulate, while "
        "dismissing testimony, protest and emotion as unreasonable. Defenders have responded by shifting attention from "
        "the nation to smaller forums. Randomly selected citizens' assemblies, given expert briefings and time to talk, "
        "have in several countries produced recommendations that surprised politicians by their sophistication. Such "
        "bodies cannot replace elections, but they can show what an informed public might conclude, and they remind us "
        "that public opinion is not simply found; it is also formed."
    ),
}
DI = {
    "title": "Study the table and answer the questions that follow. Exports of a country by commodity group (₹ thousand crore).",
    "table": {
        "headers": ["Commodity group", "2020", "2021", "2022", "2023"],
        "rows": [["Engineering goods", "80", "96", "120", "132"], ["Textiles", "60", "54", "63", "72"],
                 ["Pharmaceuticals", "40", "50", "55", "66"], ["Gems & jewellery", "70", "84", "77", "70"]],
    },
}

A = "Teaching Aptitude"
P1.stm(A, "Which of the following are correctly stated maxims of teaching?",
       ["Proceed from the known to the unknown.", "Proceed from the concrete to the abstract.",
        "Proceed from the whole to the part.", "Proceed from the abstract to the concrete.",
        "Proceed from analysis to synthesis."],
       ["A, B, D and E only", "A, B, C and E only", "A, B and C only", "A, B, C, D and E"], 1,
       "Known→unknown, concrete→abstract, whole→part and analysis→synthesis are standard maxims. D reverses the "
       "concrete-to-abstract maxim, so any option containing D is wrong; 'A, B and C only' misses the valid maxim E.")
P1.match(A, "List-I (Classroom practice)", "List-II (Maxim followed)",
         ["Teaching single-digit addition before addition with carrying in multi-digit sums",
          "Showing a real seed sprouting before introducing the term 'germination'",
          "Reading the whole poem aloud before analysing individual stanzas",
          "Letting learners infer a grammar rule from several example sentences"],
         ["From particular to general", "From whole to part", "From simple to complex", "From concrete to abstract"],
         ["A-III, B-II, C-IV, D-I", "A-I, B-IV, C-II, D-III", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II"], 2,
         "Single-digit before carrying is simple→complex; a real seed before the term is concrete→abstract; whole poem "
         "first is whole→part; inferring a rule from examples is particular→general (induction). The near-miss codes swap two of these pairs.")
P1.mcq(A, "Which sequence correctly gives the five formal steps of teaching developed by Herbart's followers?",
       ["Preparation, Presentation, Association, Generalisation, Application",
        "Presentation, Preparation, Association, Application, Generalisation",
        "Preparation, Presentation, Generalisation, Association, Application",
        "Preparation, Association, Presentation, Generalisation, Application"], 0,
       "The Herbartian steps run Preparation → Presentation → Association (comparison) → Generalisation → Application. "
       "Generalisation can only follow comparison of the presented material, so placing it before Association is the main trap.")
P1.si(A, "John Adams described teaching as a bipolar process whose two poles are the teacher and the learner.",
      "In B. S. Bloom's tripolar view of teaching, the three poles are the teacher, the learner and the school building.", SI_TF,
      "Statement I is the standard bipolar view attributed to John Adams. Statement II is false: Bloom's three poles are "
      "educational objectives, learning experiences and evaluation (change of behaviour), not physical or personal poles.")
P1.mcq(A, "In Robert Gagné's 'nine events of instruction', which event comes FIRST?",
       ["Informing learners of the objective", "Stimulating recall of prior learning", "Gaining attention",
        "Presenting the stimulus material"], 2,
       "Gagné begins with gaining attention (reception). Informing learners of the objective is the second event and "
       "recall of prior learning the third, which is why they are the most tempting wrong answers.")

A = "Research Aptitude"
P1.match(A, "List-I (Type of research)", "List-II (Description)",
         ["Fundamental research", "Applied research", "Action research", "Evaluation research"],
         ["Judges the merit or effectiveness of a programme against its objectives",
          "Seeks to extend theory and general knowledge without an immediate practical goal",
          "Uses existing knowledge to solve a specific practical problem",
          "Undertaken by practitioners to improve their own practice in a local setting"],
         ["A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-II, B-III, C-I, D-IV", "A-II, B-IV, C-III, D-I"], 1,
         "Fundamental: theory-building (II); applied: practical problem-solving (III); action: practitioner improving own "
         "practice (IV); evaluation: judging a programme's effectiveness (I). Swapping C and D confuses action with evaluation research.")
P1.mcq(A, "The term 'action research' is generally credited to:",
       ["Stephen M. Corey", "Donald Schön", "Lawrence Stenhouse", "Kurt Lewin"], 3,
       "Kurt Lewin coined 'action research' in the 1940s (notably his 1946 paper). Stephen Corey popularised it in "
       "American education in the 1950s, but did not originate the term.")
P1.stm(A, "Which of the following are features of action research?",
       ["It proceeds in cycles of planning, acting, observing and reflecting.",
        "It is usually conducted by practitioners themselves.",
        "Its primary aim is to produce universally generalisable laws.",
        "It addresses an immediate problem in a specific setting.",
        "It requires large random samples to be valid."],
       ["A, B and D only", "A, B, C and D only", "A, D and E only", "B, C and D only"], 0,
       "Action research is cyclical, practitioner-led and local. Universal generalisation (C) is the aim of fundamental "
       "research, and large random samples (E) are not required — its findings are context-bound.")
P1.si(A, "Formative evaluation is carried out while a programme is being developed or implemented, in order to improve it.",
      "The distinction between formative and summative evaluation was introduced by Michael Scriven.", SI_TT,
      "Both are true. Scriven introduced the formative/summative distinction in 1967; summative evaluation judges a "
      "programme at its end, whereas formative evaluation feeds back into improving it.")
P1.mcq(A, "Which of the following is the best example of EVALUATION research?",
       ["A teacher tries peer tutoring to deal with poor spelling in her own class",
        "A study tests a general theory of human motivation",
        "A study assesses whether a mid-day meal scheme raised school attendance as intended",
        "Engineers develop a low-cost water filter for villages"], 2,
       "Judging whether a programme met its stated objectives is evaluation research. The teacher's peer-tutoring "
       "project is action research, the motivation study is fundamental, and the water filter is applied research.")

A = "Comprehension"
P1.mcq(A, "According to the passage, deliberative democrats hold that the legitimacy of a decision depends mainly on:",
       ["The size of the majority that supports it",
        "The quality of the public reasoning that precedes it",
        "Whether experts have approved it",
        "Whether it is decided by a citizens' assembly"], 1,
       "The passage says legitimacy 'depends less on the arithmetic of counting than on the quality of the reasoning that "
       "precedes it'. Majority size is precisely what they say is not enough.", group="reading")
P1.mcq(A, "Which of the following is NOT mentioned in the passage as something deliberation is expected to do?",
       ["Expose participants to perspectives they had not considered",
        "Filter out claims that cannot be defended in public",
        "Guarantee unanimous agreement among participants",
        "Transform narrow interests into judgements about the common good"], 2,
       "The passage lists the other three functions. It never claims deliberation produces unanimity.", group="reading")
P1.mcq(A, "The 'political' objection described in the passage is that deliberation:",
       ["Takes too much time for ordinary citizens",
        "Cannot be organised for millions of people at once",
        "May privilege articulate, educated participants and dismiss other forms of expression",
        "Always produces recommendations politicians ignore"], 2,
       "The political objection concerns bias in the norms of reasoned argument. Time and scale are the PRACTICAL "
       "objection, which is the main trap.", group="reading")
P1.mcq(A, "The author's view of randomly selected citizens' assemblies is best described as:",
       ["They should replace elections as the basis of democratic legitimacy",
        "They are a useful complement that shows what an informed public might conclude",
        "They are too unsophisticated to influence policy",
        "They confirm that public opinion is fixed in advance"], 1,
       "The author says such bodies 'cannot replace elections' but can show what an informed public might conclude, so "
       "they are a complement, not a replacement.", group="reading")
P1.mcq(A, "The closing remark that public opinion 'is not simply found; it is also formed' implies that:",
       ["Opinion polls are always inaccurate",
        "Citizens' views can change through information and discussion rather than being merely measured",
        "Governments should manufacture public opinion",
        "Public opinion does not exist before elections"], 1,
       "The point echoes the earlier criticism that aggregative models treat preferences as fixed; deliberation can "
       "shape opinion. It is not a claim that polls are useless or that governments should manipulate opinion.", group="reading")

A = "Communication"
P1.match(A, "List-I (Category of non-verbal behaviour, Ekman and Friesen)", "List-II (Example)",
         ["Emblems", "Illustrators", "Regulators", "Adaptors"],
         ["Self-touching or fidgeting movements that release tension",
          "Gestures with a direct verbal translation, such as a thumbs-up",
          "Nods and eye contact that manage turn-taking in conversation",
          "Hand movements that accompany speech and depict what is being said"],
         ["A-II, B-III, C-IV, D-I", "A-IV, B-II, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-IV, C-III, D-I"], 3,
         "Emblems have a direct verbal equivalent, illustrators accompany speech, regulators manage the flow of "
         "conversation and adaptors relieve tension. Emblems and illustrators are the pair most often confused.")
P1.mcq(A, "In Albert Mehrabian's widely cited (and often over-generalised) findings on communicating feelings and attitudes, "
          "the share of the message attributed to TONE OF VOICE is:",
       ["7%", "38%", "55%", "93%"], 1,
       "The 7–38–55 rule gives 7% to words, 38% to tone of voice and 55% to facial expression. 93% is the combined "
       "non-verbal share, not the tone component.")
P1.stm(A, "Which of the following statements are correct?",
       ["Paralanguage, such as pitch and pace of speech, is part of non-verbal communication.",
        "Non-verbal cues can contradict the verbal message they accompany.",
        "Written communication is a form of non-verbal communication.",
        "Oculesics is the study of eye behaviour in communication.",
        "Non-verbal communication is always intentional."],
       ["A, B and D only", "A, B, C and D only", "B, D and E only", "A, D and E only"], 0,
       "Written messages use words, so they are verbal communication, not non-verbal. Much non-verbal behaviour (blushing, "
       "fidgeting) is unintentional, so E is false.")
P1.ar(A, "When a speaker's words and body language conflict, listeners tend to rely more on the non-verbal cues to judge feelings.",
      "Non-verbal behaviour is generally harder to control consciously than the choice of words.", AR_EXPL,
      "Both are true, and the reason explains the assertion: because non-verbal cues 'leak' more easily, listeners "
      "treat them as the more honest signal when the two channels conflict.")

A = "Mathematical Reasoning"
P1.mcq(A, "A trader marks his goods 40% above the cost price and then allows a discount of 20% on the marked price. His profit is:",
       ["20%", "12%", "15%", "8%"], 1,
       "Selling price = 1.40 × 0.80 = 1.12 of cost, so the profit is 12%. Subtracting the percentages (40 − 20 = 20%) is the common wrong method.")
P1.mcq(A, "By selling an article for ₹ 720, a man loses 10%. At what price should he sell it to gain 15%?",
       ["₹ 828", "₹ 900", "₹ 936", "₹ 920"], 3,
       "Cost price = 720 ÷ 0.9 = ₹ 800, so the required price is 800 × 1.15 = ₹ 920. ₹ 828 comes from wrongly applying 15% to the selling price.")
P1.mcq(A, "If A's salary is 25% more than B's, then B's salary is less than A's by:",
       ["25%", "22.5%", "18%", "20%"], 3,
       "If B = 100, A = 125. The difference 25 as a share of A is 25/125 = 20%. 25% uses the wrong base (B instead of A).")
P1.mcq(A, "A shopkeeper claims to sell at cost price but uses a weight of 900 g in place of 1 kg. His gain per cent is:",
       ["10%", "9 1/11%", "12.5%", "11 1/9%"], 3,
       "He gains 100 g on every 900 g he actually gives, so the gain is 100/900 = 11 1/9%. 10% wrongly divides by 1,000 g.")
P1.mcq(A, "Two articles are sold for ₹ 990 each, one at a gain of 10% and the other at a loss of 10%. The overall result is:",
       ["No profit, no loss", "A gain of 1%", "A loss of 1%", "A loss of 2%"], 2,
       "Cost prices are 990/1.1 = 900 and 990/0.9 = 1,100, total 2,000; selling price total 1,980, so a loss of 20, i.e. 1%. "
       "'No profit, no loss' assumes equal cost prices.")

A = "Logical Reasoning"
P1.stm(A, "Statements: Some pens are books. All books are papers. No paper is a chair. Which of the following conclusions follow?",
       ["Some pens are papers.", "No book is a chair.", "Some pens are not chairs.", "Some chairs are books."],
       ["A and B only", "A, B and C only", "A and C only", "A, B, C and D"], 1,
       "The pens that are books are papers (A). Books lie inside papers, which exclude chairs (B). Those same pens are "
       "therefore not chairs (C). D contradicts B, so it cannot follow.")
P1.mcq(A, "Which arrangement of circles best represents the relationship among Mothers, Women and Doctors?",
       ["One circle wholly inside a second, with a third circle overlapping both",
        "Three circles, each wholly inside the next",
        "Three separate, non-overlapping circles",
        "Two separate circles, with a third circle overlapping both"], 0,
       "All mothers are women (one circle inside another), and some doctors are mothers, some are women who are not "
       "mothers, and some are men — so the Doctors circle overlaps both. Nesting all three wrongly makes every woman a doctor.")
P1.mcq(A, "Which of the following syllogisms commits the fallacy of the undistributed middle?",
       ["All M are P; all S are M; therefore all S are P.",
        "No M is P; all S are M; therefore no S is P.",
        "All P are M; all S are M; therefore all S are P.",
        "All M are P; some S are M; therefore some S are P."], 2,
       "In 'All P are M; all S are M', M is the predicate of two A propositions and is never distributed. The other "
       "three are the valid moods Barbara, Celarent and Darii.")
P1.stm(A, "Which of the following statements about the distribution of terms in categorical propositions are correct?",
       ["In an A proposition, the subject is distributed.", "In an E proposition, both subject and predicate are distributed.",
        "In an I proposition, neither term is distributed.", "In an O proposition, only the predicate is distributed.",
        "In an A proposition, the predicate is distributed."],
       ["A, B and C only", "A, B, C and D only", "A, B, D and E only", "B, C, D and E only"], 1,
       "A distributes the subject only, E both terms, I neither and O only the predicate. E is false: 'All S are P' says "
       "nothing about all P, so the predicate of an A proposition is undistributed.")
P1.mcq(A, "Statements: Some cups are plates. Some plates are spoons. Conclusions: I. Some cups are spoons. II. No cup is a spoon.",
       ["Only I follows", "Only II follows", "Either I or II follows", "Neither I nor II follows"], 2,
       "Neither conclusion follows on its own (two particular premises), but I and II form a complementary pair — one of "
       "them must be true — so the answer is 'either I or II'.")

A = "Data Interpretation"
P1.mcq(A, "In which year did total exports record the highest percentage increase over the previous year?",
       ["2021", "2022", "2023", "2022 and 2023 equally"], 0,
       "Totals are 250, 284, 315 and 340. Increases: 34/250 = 13.6% (2021), 31/284 ≈ 10.9% (2022), 25/315 ≈ 7.9% (2023).", group="di")
P1.mcq(A, "By what percentage did Pharmaceuticals exports increase from 2020 to 2023?",
       ["26%", "39.4%", "60%", "65%"], 3,
       "(66 − 40)/40 = 65%. 39.4% wrongly divides the increase by the 2023 value (26/66), and 26% is the absolute rise.", group="di")
P1.mcq(A, "The ratio of Textiles exports to Gems & jewellery exports in 2021 is:",
       ["9 : 14", "14 : 9", "3 : 4", "9 : 16"], 0, "54 : 84, dividing both by 6, gives 9 : 14.", group="di")
P1.mcq(A, "What is the average annual value of Engineering goods exports over the four years?",
       ["104", "106", "107", "112"], 2, "(80 + 96 + 120 + 132) / 4 = 428 / 4 = 107.", group="di")
P1.mcq(A, "Which commodity group's exports fell in exactly two of the three year-on-year changes?",
       ["Engineering goods", "Textiles", "Pharmaceuticals", "Gems & jewellery"], 3,
       "Gems & jewellery rose in 2021 (70→84) and then fell twice (84→77→70). Textiles fell only once (60→54); the other "
       "two never fell.", group="di")

A = "ICT"
P1.stm(A, "Which of the following expansions are correct?",
       ["ALU – Arithmetic Logic Unit", "USB – Universal Serial Bus", "SMTP – Simple Mail Transfer Protocol",
        "URL – Universal Resource Link", "ASCII – American Standard Code for Information Interchange"],
       ["A, B and C only", "A, B, C and E only", "A, B, C, D and E", "B, C, D and E only"], 1,
       "URL stands for Uniform Resource Locator, so D is wrong; the other four expansions are correct.")
P1.match(A, "List-I (Language processor / system program)", "List-II (Function)",
         ["Compiler", "Interpreter", "Assembler", "Loader"],
         ["Translates assembly-language mnemonics into machine code",
          "Places an executable program into main memory for execution",
          "Translates an entire high-level program before it is run",
          "Translates and executes a high-level program statement by statement"],
         ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-I, B-IV, C-III, D-II"], 0,
         "A compiler translates the whole program first; an interpreter works line by line; an assembler handles "
         "assembly language; a loader places the program in memory. Compiler and interpreter are the classic swap.")
P1.mcq(A, "In computing, 'firmware' refers to:",
       ["Application software sold on physical media",
        "Software stored in non-volatile memory that provides low-level control of hardware",
        "The physical circuitry of a computer",
        "Temporary files held in RAM while a program runs"], 1,
       "Firmware (e.g. BIOS/UEFI) is software held in ROM or flash memory to control hardware. It is not the hardware "
       "itself, and it is not held in volatile RAM.")
P1.mcq(A, "The computing principle 'GIGO' means that:",
       ["Graphics input produces graphics output",
        "The quality of output depends on the quality of input",
        "Gigabyte input requires gigabyte output",
        "General input gives general output"], 1,
       "GIGO = Garbage In, Garbage Out: a correct program still produces wrong results from faulty input data.")

A = "People, Development & Environment"
P1.mcq(A, "India's National Air Quality Index classifies air quality into how many categories?",
       ["Five", "Six", "Seven", "Eight"], 1,
       "Six: Good, Satisfactory, Moderately polluted, Poor, Very poor and Severe. Eight is the number of pollutants "
       "considered, which is the main trap.")
P1.stm(A, "Which of the following pollutants are among those considered in India's National Air Quality Index?",
       ["Ammonia (NH3)", "Lead (Pb)", "Carbon dioxide (CO2)", "Ozone (O3)", "Methane (CH4)"],
       ["A, B and D only", "A, B, C and D only", "B, D and E only", "A and D only"], 0,
       "The index covers PM10, PM2.5, NO2, SO2, CO, O3, NH3 and Pb. CO2 and methane are greenhouse gases, not AQI pollutants.")
P1.si(A, "PM2.5 refers to particulate matter with an aerodynamic diameter of 2.5 micrometres or less.",
      "The WHO's 2021 Air Quality Guidelines raised the annual mean guideline for PM2.5 from 5 to 10 µg/m³.", SI_TF,
      "Statement I is the definition of PM2.5. Statement II reverses the change: the 2021 guidelines TIGHTENED the "
      "annual PM2.5 guideline from 10 to 5 µg/m³.")
P1.match(A, "List-I (Pollutant)", "List-II (Health effect)",
         ["Cadmium", "Mercury", "Carbon monoxide", "Excess fluoride in drinking water"],
         ["Minamata disease", "Skeletal fluorosis", "Itai-itai disease", "Formation of carboxyhaemoglobin, reducing oxygen transport"],
         ["A-I, B-III, C-IV, D-II", "A-III, B-I, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-III, B-IV, C-I, D-II"], 1,
         "Cadmium causes itai-itai disease and mercury Minamata disease (both first identified in Japan); CO binds "
         "haemoglobin; fluoride causes fluorosis. Swapping cadmium and mercury is the main trap.")
P1.stm(A, "Which of the following statements about smog are correct?",
       ["Classical (London-type) smog is associated with sulphur dioxide and smoke.",
        "Photochemical smog forms through reactions driven by sunlight.",
        "Peroxyacetyl nitrate (PAN) is a component of photochemical smog.",
        "Photochemical smog forms most readily in cold, damp, foggy conditions."],
       ["A, B and C only", "A, B, C and D", "B and C only", "A, C and D only"], 0,
       "Cold, damp, foggy conditions favour classical smog. Photochemical smog needs warm, sunny weather, so D is false.")
P1.mcq(A, "The gas chiefly responsible for the Bhopal disaster of December 1984 was:",
       ["Phosgene", "Hydrogen cyanide", "Methyl isocyanate", "Chlorine"], 2,
       "Methyl isocyanate (MIC) leaked from the Union Carbide plant. Phosgene was used in making MIC but was not the gas released.")

A = "Higher Education System"
P1.stm(A, "Which of the following statements about ancient Indian centres of learning are correct?",
       ["Xuanzang studied at Nalanda under the teacher Shilabhadra.", "Vikramashila was located in present-day Bihar.",
        "Nalanda was founded by Harshavardhana.", "Kautilya (Chanakya) is traditionally associated with Takshashila."],
       ["A, B and D only", "A, B, C and D", "A and D only", "B, C and D only"], 0,
       "Nalanda was founded under the Gupta ruler Kumaragupta I; Harsha was a later patron, not the founder. The "
       "other three statements are correct.")
P1.match(A, "List-I (Centre)", "List-II (Associated with)",
         ["Navadvipa (Nadia)", "Bidar", "Kanchipuram", "Hauz Khas, Delhi"],
         ["Madrasa built by Firuz Shah Tughlaq", "Pallava-era ghatika", "Madrasa of Mahmud Gawan",
          "Centre of Navya-Nyaya learning in Bengal"],
         ["A-IV, B-II, C-III, D-I", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I"], 3,
         "Navadvipa was the great Navya-Nyaya centre; Mahmud Gawan's madrasa stands at Bidar; Kanchi had the Pallava "
         "ghatika; Firuz Shah Tughlaq's madrasa is at Hauz Khas. The two madrasas are the pair most easily swapped.")
P1.mcq(A, "Somapura Mahavihara at Paharpur, a UNESCO World Heritage Site built under the Pala ruler Dharmapala, is located in present-day:",
       ["Bihar", "Odisha", "West Bengal", "Bangladesh"], 3,
       "Paharpur lies in Naogaon district, Bangladesh. Vikramashila, also founded by Dharmapala, is the Bihar site, which is the trap.")
P1.mcq(A, "In the ancient Indian educational tradition, 'samavartana' was the ceremony that marked:",
       ["Initiation of a pupil into Vedic study", "The pupil's completion of study and return home from the gurukula",
        "A child's first introduction to the alphabet", "The annual commencement of the Vedic term"], 1,
       "Samavartana marked the end of studentship. Initiation was upanayana, the alphabet ceremony vidyarambha, and the "
       "annual start of Vedic study upakarma.")
P1.stm(A, "Arrange the following in chronological order of their founding:",
       ["Sanskrit College at Benares", "Nalanda Mahavihara", "Calcutta Madrasa", "Vikramashila Mahavihara", "College of Fort William"],
       ["D, B, C, A, E", "B, D, A, C, E", "B, D, C, A, E", "B, D, C, E, A"], 2,
       "Nalanda (5th century), Vikramashila (c. 800 CE), Calcutta Madrasa (1781, Warren Hastings), Benares Sanskrit "
       "College (1791, Jonathan Duncan), Fort William College (1800, Wellesley).")
P1.mcq(A, "The archaeological site of Nalanda Mahavihara was inscribed on the UNESCO World Heritage List in:",
       ["2010", "2014", "2016", "2018"], 2,
       "It was inscribed in July 2016. The new Nalanda University (established by an Act of 2010) is a separate institution.")


# =====================================================================================
# PAPER II
# =====================================================================================
P2 = Paper()

IR_PASSAGE = {
    "title": "Read the passage carefully and answer the questions that follow.",
    "text": (
        "Classical realism is often caricatured as a doctrine that celebrates power, yet its leading figures wrote as "
        "much about the limits of power as about its pursuit. For Hans Morgenthau, the drive to dominate was rooted in "
        "human nature and could never be abolished, only managed; the statesman's task was to define the national "
        "interest in terms of power and to pursue it with prudence. E. H. Carr, writing on the eve of the Second World "
        "War, aimed his fire at the liberal internationalists of the inter-war years, whose faith in a natural harmony "
        "of interests, he argued, merely disguised the interests of the satisfied powers as universal principles. Yet "
        "Carr did not counsel a cynical realism; a politics without any vision of a better order, he insisted, would be "
        "sterile. Reinhold Niebuhr added a theological note: individuals might be capable of moral restraint, but "
        "collectives such as nations tend to magnify egoism, so that moral aspirations must always be tempered by an "
        "awareness of power. What unites these thinkers is not a crude love of force but a tragic sensibility — an "
        "awareness that good intentions do not guarantee good outcomes and that the pursuit of perfect justice may "
        "itself produce disaster. This is why classical realists were frequently critics of their own governments' "
        "crusades, from Morgenthau's opposition to the Vietnam War to Kennan's warnings about the militarisation of "
        "containment. Later structural realists set aside human nature in favour of the anarchic system, gaining "
        "parsimony but losing much of this moral and historical depth."
    ),
}

A = "IR Theories, Concepts & Approaches"
P2.mcq(A, "The central argument of the passage is that classical realism:",
       ["Celebrates the use of force as the essence of politics",
        "Combines attention to power with a tragic awareness of its limits",
        "Is identical to structural realism in its premises",
        "Rejects any role for moral considerations in politics"], 1,
       "The passage opens by rejecting the caricature that realism celebrates power and stresses its 'tragic sensibility'. "
       "It also says moral aspirations must be tempered, not rejected.", group="irp")
P2.mcq(A, "According to the passage, Carr's objection to the doctrine of a 'harmony of interests' was that it:",
       ["Overestimated the role of military power",
        "Presented the interests of the satisfied powers as universal principles",
        "Ignored the role of human nature",
        "Was too pessimistic about international cooperation"], 1,
       "Carr argued the doctrine 'disguised the interests of the satisfied powers as universal principles'. The human "
       "nature argument belongs to Morgenthau, not Carr.", group="irp")
P2.mcq(A, "Niebuhr's distinctive contribution, as described in the passage, is the claim that:",
       ["Individuals are incapable of moral restraint",
        "Collectives such as nations tend to magnify egoism",
        "The anarchic system determines state behaviour",
        "Prudence is the supreme virtue in politics"], 1,
       "Niebuhr contrasted individuals' capacity for restraint with the magnified egoism of collectives. 'Prudence' is "
       "linked to Morgenthau and 'anarchic system' to structural realism.", group="irp")
P2.mcq(A, "In the passage, the 'tragic sensibility' of classical realists refers to:",
       ["A preference for military solutions",
        "The awareness that good intentions do not guarantee good outcomes",
        "Despair about the possibility of any international order",
        "The belief that justice is irrelevant in world politics"], 1,
       "The passage defines it directly as the awareness that good intentions do not guarantee good outcomes and that "
       "perfect justice may produce disaster — not as despair or indifference to justice.", group="irp")
P2.mcq(A, "According to the passage, structural realists differ from classical realists in that they:",
       ["Place human nature at the centre of explanation",
        "Shift explanation to the anarchic system, gaining parsimony at the cost of depth",
        "Reject the concept of power",
        "Were more critical of their governments' wars"], 1,
       "Structural realists 'set aside human nature in favour of the anarchic system, gaining parsimony but losing ... "
       "depth'. Human nature at the centre describes classical realism, the trap option.", group="irp")
P2.stm(A, "Which of the following are among Hans Morgenthau's six principles of political realism?",
       ["Politics is governed by objective laws that have their roots in human nature.",
        "The key concept of political realism is interest defined in terms of power.",
        "Universal moral principles cannot be applied to the actions of states in their abstract, universal formulation.",
        "The political sphere is autonomous from other spheres such as economics and law.",
        "The national interest is ultimately defined by international institutions."],
       ["A, B and D only", "A, B, C and D only", "A, B, D and E only", "B, C, D and E only"], 1,
       "A–D paraphrase principles one, two, four and six. E is false: Morgenthau saw the national interest as defined "
       "by power, not by international institutions.")
P2.match(A, "List-I (Thinker)", "List-II (Idea or work)",
         ["E. H. Carr", "Arnold Wolfers", "John H. Herz", "Reinhold Niebuhr"],
         ["Coined the term 'security dilemma'", "Critique of the liberal 'harmony of interests'",
          "The Children of Light and the Children of Darkness", "'National Security as an Ambiguous Symbol'"],
         ["A-IV, B-II, C-I, D-III", "A-II, B-IV, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-I, C-IV, D-III"], 1,
         "Carr criticised the harmony of interests; Wolfers wrote 'National Security as an Ambiguous Symbol' (1952); Herz "
         "coined 'security dilemma' (1950); Niebuhr wrote The Children of Light and the Children of Darkness (1944).")
P2.si(A, "E. H. Carr labelled the inter-war liberal internationalists 'utopians'.",
      "Carr argued that sound political thought must rest on realism alone, excluding utopian elements entirely.", SI_TF,
      "Statement I is true (The Twenty Years' Crisis, 1939). Statement II is false: Carr held that sound political "
      "thought must combine realism and utopia, since pure realism is sterile.")
P2.ar(A, "Morgenthau held that the statesman should be guided by the political consequences of action rather than by abstract moral principles.",
      "For Morgenthau, prudence — the weighing of the consequences of alternative political actions — is the supreme virtue in politics.",
      AR_EXPL, "Both are true, and the reason explains the assertion: because prudence is the supreme political virtue, "
      "consequences rather than abstract principles must guide the statesman.")
P2.mcq(A, "In Thucydides' History of the Peloponnesian War, the 'Melian Dialogue' is a debate between envoys of:",
       ["Athens and Sparta", "Sparta and Melos", "Corinth and Corcyra", "Athens and Melos"], 3,
       "The Athenians tell the Melians that the strong do what they can and the weak suffer what they must. Melos was "
       "a Spartan colony, which makes 'Sparta and Melos' the main trap.")
P2.mcq(A, "Which of the following is NOT one of the elements of national power discussed by Morgenthau in Politics Among Nations?",
       ["National morale", "Quality of diplomacy", "Geography", "Membership of international organisations"], 3,
       "Morgenthau's elements include geography, natural resources, industrial capacity, military preparedness, "
       "population, national character, national morale, and the quality of diplomacy and government. Membership of "
       "international organisations is not one of them.")
P2.mcq(A, "Morgenthau argued that all politics seeks to keep, increase or demonstrate power. The three corresponding basic types of policy are:",
       ["Status quo, imperialism and prestige", "Status quo, revisionism and deterrence",
        "Balance of power, imperialism and appeasement", "Containment, imperialism and prestige"], 0,
       "Keeping power = policy of the status quo; increasing it = imperialism; demonstrating it = prestige. "
       "'Revisionism' and 'containment' are later vocabulary, not Morgenthau's triad.")

A = "International History & Chronology"
P2.stm(A, "Arrange the following in chronological order:",
       ["Dual Alliance", "Reinsurance Treaty", "Dreikaiserbund (first League of the Three Emperors)",
        "Franco-Russian Alliance ratified", "Triple Alliance"],
       ["A, C, E, B, D", "C, A, E, B, D", "C, A, B, E, D", "C, A, E, D, B"], 1,
       "Dreikaiserbund 1873, Dual Alliance 1879, Triple Alliance 1882, Reinsurance Treaty 1887, Franco-Russian Alliance 1894.")
P2.stm(A, "Arrange the following in chronological order:",
       ["Congress of Verona", "Treaty of Frankfurt", "Congress of Aix-la-Chapelle", "Congress of Berlin", "Congress of Troppau"],
       ["E, C, A, B, D", "C, A, E, B, D", "C, E, A, D, B", "C, E, A, B, D"], 3,
       "Aix-la-Chapelle 1818, Troppau 1820, Verona 1822, Treaty of Frankfurt 1871, Congress of Berlin 1878.")
P2.match(A, "List-I (Crisis)", "List-II (Year)",
         ["Fashoda Incident", "First Moroccan (Tangier) Crisis", "Bosnian Annexation Crisis", "Agadir Crisis"],
         ["1911", "1898", "1908", "1905"],
         ["A-II, B-IV, C-III, D-I", "A-IV, B-II, C-III, D-I", "A-II, B-III, C-IV, D-I", "A-II, B-IV, C-I, D-III"], 0,
         "Fashoda 1898, Tangier 1905 (resolved at Algeciras 1906), Bosnia 1908, Agadir (Second Moroccan Crisis) 1911.")
P2.stm(A, "Which of the following statements about the Concert of Europe are correct?",
       ["The Quadruple Alliance of 1815 comprised Britain, Austria, Prussia and Russia.",
        "France was brought into the Concert at the Congress of Aix-la-Chapelle in 1818.",
        "Britain was a signatory of the Holy Alliance of 1815.",
        "The Troppau Protocol asserted a right of intervention against revolutionary states."],
       ["A, B, C and D", "A, B and D only", "A and D only", "B, C and D only"], 1,
       "Britain never signed the Holy Alliance; Castlereagh dismissed it as 'sublime mysticism and nonsense'. The other "
       "three statements are correct.")
P2.si(A, "The Reinsurance Treaty of 1887 was concluded between Germany and Russia.",
      "After Bismarck's dismissal, Germany renewed the Reinsurance Treaty in 1890.", SI_TF,
      "Statement I is true. Statement II is false: Caprivi's government let the treaty lapse in 1890, which opened the "
      "way to the Franco-Russian Alliance.")
P2.mcq(A, "The Congress of Berlin (1878) revised the terms of the:",
       ["Treaty of San Stefano", "Treaty of Adrianople", "Treaty of Paris (1856)", "Treaty of Unkiar Skelessi"], 0,
       "The powers revised the Russo-Ottoman Treaty of San Stefano (1878), cutting back the 'Big Bulgaria' it had created.")
P2.mcq(A, "The 'Ems Telegram' of 1870, edited by Bismarck, helped to trigger the:",
       ["Austro-Prussian War", "Second Schleswig War", "Crimean War", "Franco-Prussian War"], 3,
       "Bismarck's edited version of the Ems dispatch provoked France into declaring war in July 1870. The "
       "Austro-Prussian War had ended in 1866.")
P2.mcq(A, "Britain's policy of 'splendid isolation' is generally regarded as having ended with the:",
       ["Anglo-Japanese Alliance (1902)", "Entente Cordiale (1904)", "Anglo-Russian Convention (1907)", "Treaty of London (1839)"], 0,
       "The 1902 alliance with Japan was Britain's first peacetime alliance in decades. The Entente Cordiale came two years later.")
P2.mcq(A, "The secret agreement reached at Plombières in 1858 was between Cavour and:",
       ["Napoleon III", "Franz Joseph", "Bismarck", "Victor Emmanuel II"], 0,
       "Napoleon III promised French help against Austria in return for Nice and Savoy. Victor Emmanuel was Cavour's own king, not a party to the deal.")
P2.mcq(A, "The Treaty of London (1839), the 'scrap of paper' of 1914, guaranteed the neutrality of:",
       ["Switzerland", "Luxembourg", "Belgium", "The Netherlands"], 2,
       "Belgium. Swiss neutrality was recognised in 1815, and Luxembourg's neutrality by a separate London treaty in 1867.")

A = "Strategic Studies, Conflict & Security"
P2.match(A, "List-I (Thinker)", "List-II (Idea)",
         ["Carl von Clausewitz", "Kautilya", "Sun Tzu", "Alfred Thayer Mahan"],
         ["Circle of states (mandala)", "Command of the sea as the basis of national greatness",
          "Friction and the 'fog' of uncertainty in war", "Subduing the enemy without fighting as the acme of skill"],
         ["A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-III, B-I, C-IV, D-II", "A-III, B-IV, C-I, D-II"], 2,
         "Clausewitz: friction; Kautilya: mandala; Sun Tzu: winning without fighting; Mahan: sea power.")
P2.stm(A, "Which of the following pairings from Kautilya's six-fold policy (shadgunya) are correct?",
       ["Sandhi – making peace by treaty", "Vigraha – hostility or war", "Asana – remaining quiet or neutral",
        "Samshraya – seeking the protection of another king", "Dvaidhibhava – marching on an expedition"],
       ["A, B and D only", "A, B, C, D and E", "A, B, C and D only", "B, C, D and E only"], 2,
       "Dvaidhibhava is the 'double policy' (peace with one, war with another); marching on an expedition is yana. "
       "The other four pairings are correct.")
P2.mcq(A, "In Kautilya's mandala theory, the king whose territory lies immediately beyond that of the enemy (ari) is regarded as the:",
       ["Madhyama", "Udasina", "Parshnigraha", "Mitra"], 3,
       "The enemy's neighbour is the natural friend (mitra). The madhyama borders both the conqueror and the enemy, "
       "the udasina is a distant neutral power, and the parshnigraha is the enemy in the rear.")
P2.si(A, "Clausewitz's On War was published posthumously by his widow, Marie von Brühl.",
      "Clausewitz completed the final revision of the whole of On War before his death in 1831.", SI_TF,
      "Statement I is true (published 1832). Statement II is false: the work was unfinished, and Clausewitz regarded "
      "only the first chapter of Book One as complete.")
P2.mcq(A, "In Clausewitz's 'paradoxical trinity', the element of reason — war as an instrument of policy — is mainly associated with:",
       ["The people", "The commander and his army", "The government", "The enemy"], 2,
       "Passion and hatred are linked to the people, chance and probability to the commander and army, and reason to "
       "the government.")
P2.mcq(A, "The Art of War attributed to Sun Tzu is traditionally divided into how many chapters?",
       ["10", "12", "13", "18"], 2, "Thirteen chapters, beginning with 'Laying Plans' and ending with 'The Use of Spies'.")
P2.mcq(A, "The final chapter of Sun Tzu's The Art of War deals with:",
       ["Attack by fire", "The nine situations", "Laying plans", "The use of spies"], 3,
       "Chapter 13 is on the use of spies. 'Attack by fire' is chapter 12, the one immediately before it, which is the main trap.")
P2.mcq(A, "The manuscript of Kautilya's Arthashastra was discovered and first published in the early twentieth century by:",
       ["R. Shamasastry", "R. P. Kangle", "K. P. Jayaswal", "D. D. Kosambi"], 0,
       "R. Shamasastry published the text (1909) and an English translation (1915). Kangle produced the later critical edition in the 1960s.")
P2.mcq(A, "Which of the following is NOT one of Kautilya's four upayas (means of dealing with other states)?",
       ["Sama", "Dana", "Bheda", "Vigraha"], 3,
       "The four upayas are sama (conciliation), dana (gifts), bheda (dissension) and danda (force). Vigraha belongs to "
       "the six-fold policy (shadgunya), not the upayas.")
P2.stm(A, "Which of the following concepts are associated with Clausewitz's On War?",
       ["The culminating point of the attack", "Defence as the stronger form of war", "Centre of gravity",
        "The strategy of the indirect approach"],
       ["A, B and C only", "A, B, C and D", "B and C only", "A, C and D only"], 0,
       "The indirect approach belongs to Basil Liddell Hart, who was a critic of Clausewitz's influence. The other three are Clausewitzian.")

A = "UN, International Organisations & Global Governance"
P2.match(A, "List-I (UN Charter article)", "List-II (Subject)",
         ["Article 19", "Article 41", "Article 92", "Article 108"],
         ["Amendment of the Charter", "Loss of vote in the General Assembly for arrears of contributions",
          "The ICJ as the principal judicial organ of the UN", "Measures not involving the use of armed force"],
         ["A-II, B-IV, C-I, D-III", "A-IV, B-II, C-III, D-I", "A-II, B-III, C-IV, D-I", "A-II, B-IV, C-III, D-I"], 3,
         "Article 19: arrears; Article 41: non-military measures such as sanctions (Article 42 covers armed force); "
         "Article 92: the ICJ; Article 108: amendment.")
P2.stm(A, "Which of the following are principal organs of the United Nations under Article 7 of the Charter?",
       ["Trusteeship Council", "Human Rights Council", "Economic and Social Council", "Secretariat", "UN Development Programme"],
       ["A, B, C and D only", "A, C and D only", "C and D only", "A, C, D and E only"], 1,
       "The six principal organs are the GA, Security Council, ECOSOC, Trusteeship Council, ICJ and Secretariat. The "
       "Human Rights Council is a subsidiary body of the GA, and UNDP is a programme.")
P2.si(A, "Under Article 108, Charter amendments come into force when adopted by two-thirds of the General Assembly and ratified by "
         "two-thirds of members, including all permanent members of the Security Council.",
      "An amendment enlarging the Security Council from 11 to 15 members came into force in 1965.", SI_TT,
      "Both are true. The enlargement amendment to Article 23 was adopted in 1963 and entered into force in 1965.")
P2.mcq(A, "Under Article 97 of the Charter, the Secretary-General is appointed by:",
       ["The Security Council on the recommendation of the General Assembly",
        "The General Assembly by a two-thirds vote without any recommendation",
        "The five permanent members acting jointly",
        "The General Assembly on the recommendation of the Security Council"], 3,
       "The GA appoints on the SC's recommendation, so the veto applies at the recommendation stage. The first option reverses the two organs.")
P2.mcq(A, "The Economic and Social Council currently has how many members?",
       ["18", "27", "47", "54"], 3,
       "54 since the 1973 enlargement (originally 18, then 27 from 1965). 47 is the membership of the Human Rights Council.")
P2.stm(A, "Which of the following pairings of UN Charter chapters and their subjects are correct?",
       ["Chapter VI – Pacific settlement of disputes", "Chapter VII – Action with respect to threats to the peace",
        "Chapter VIII – Regional arrangements", "Chapter XI – Declaration regarding non-self-governing territories",
        "Chapter XII – The Secretariat"],
       ["A, B and C only", "A, B, C, D and E", "A, B, C and D only", "B, C, D and E only"], 2,
       "Chapter XII sets up the international trusteeship system; the Secretariat is Chapter XV. The other four pairings are correct.")
P2.mcq(A, "The UN Charter entered into force on:",
       ["25 April 1945", "26 June 1945", "24 October 1945", "10 January 1946"], 2,
       "24 October 1945, after ratification by the five permanent members and a majority of signatories. 26 June 1945 "
       "is the date of signature at San Francisco.")
P2.ar(A, "General Assembly resolutions on most matters are not legally binding on member states.",
      "The Charter gives the General Assembly mainly the power to discuss and make recommendations (Articles 10–14).", AR_EXPL,
      "Both are true, and the recommendatory character of the GA's powers is exactly why its resolutions are generally "
      "not binding (internal matters such as the budget are an exception).")
P2.mcq(A, "Which of the following names still appears in the text of Article 23 of the UN Charter as a permanent member?",
       ["Russian Federation", "Union of Soviet Socialist Republics", "People's Republic of China", "Federal Republic of Germany"], 1,
       "Article 23 has never been amended to reflect later changes; it still lists the 'Republic of China' and the 'Union "
       "of Soviet Socialist Republics'. Russia holds the seat as the USSR's continuator.")
P2.mcq(A, "Under Article 18, decisions of the General Assembly on 'important questions' require:",
       ["A two-thirds majority of the members present and voting", "A two-thirds majority of the total membership",
        "A simple majority of the members present and voting", "The concurring votes of the permanent members"], 0,
       "Two-thirds of the members present and voting. Other questions need a simple majority. Concurring votes of "
       "permanent members apply in the Security Council, not the GA.")

A = "India's Foreign Policy & Bilateral Relations"
P2.stm(A, "Which of the following are among the five principles of Panchsheel?",
       ["Mutual non-aggression", "Equality and mutual benefit", "Peaceful coexistence", "Collective self-defence",
        "Mutual non-interference in each other's internal affairs"],
       ["A, B and C only", "A, B, C, D and E", "A, B, C and E only", "B, C, D and E only"], 2,
       "The fifth principle is mutual respect for each other's territorial integrity and sovereignty. Collective "
       "self-defence is an alliance concept (Article 51) and is not part of Panchsheel.")
P2.mcq(A, "The Asian Relations Conference convened under Nehru's initiative in March–April 1947 was held in:",
       ["Bandung", "Colombo", "New Delhi", "Rangoon"], 2,
       "New Delhi, months before independence. Bandung hosted the Asian-African Conference of 1955.")
P2.stm(A, "Arrange the following in chronological order:",
       ["Bandung Conference", "India–China agreement setting out Panchsheel", "Belgrade Conference of Non-Aligned countries",
        "Asian Relations Conference", "Korean War armistice"],
       ["D, B, E, A, C", "D, E, B, A, C", "D, E, A, B, C", "E, D, B, A, C"], 1,
       "Asian Relations Conference 1947, Korean armistice 1953, Panchsheel agreement 1954, Bandung 1955, Belgrade 1961.")
P2.match(A, "List-I (Body / agreement / operation)", "List-II (Subject)",
         ["Neutral Nations Repatriation Commission (1953)", "International Commission for Supervision and Control (1954)",
          "Nehru–Liaquat Pact (1950)", "Operation Vijay (1961)"],
         ["Integration of Goa", "Rights and protection of minorities in both countries",
          "Prisoners of war after the Korean armistice", "Implementation of the Geneva Accords in Indochina"],
         ["A-III, B-IV, C-II, D-I", "A-IV, B-III, C-II, D-I", "A-III, B-II, C-IV, D-I", "A-III, B-IV, C-I, D-II"], 0,
         "India chaired both the NNRC in Korea and the ICSC in Indochina; the Nehru–Liaquat Pact concerned minorities; "
         "Operation Vijay (1961) ended Portuguese rule in Goa. Swapping the two commissions is the main trap.")
P2.mcq(A, "The 1956 Brioni meeting, a landmark on the road to the Non-Aligned Movement, brought together Nehru, Tito and:",
       ["Nasser", "Sukarno", "Nkrumah", "Zhou Enlai"], 0,
       "Nehru, Tito and Nasser met at Brioni in July 1956. Sukarno and Nkrumah are counted among NAM's founders but were not at Brioni.")
P2.ar(A, "India's complaint on Kashmir to the UN Security Council (1 January 1948) was brought under Chapter VI of the Charter rather than Chapter VII.",
      "India's complaint invoked Article 35, which lies in Chapter VI (Pacific Settlement of Disputes).", AR_EXPL,
      "Both are true, and R explains A: because India invoked Article 35, a Chapter VI provision, the matter came before the "
      "Council as a dispute for pacific settlement, not as Chapter VII enforcement action.")
P2.mcq(A, "The Colombo Conference of December 1962, which put forward proposals to settle the India–China conflict, was convened by:",
       ["S. W. R. D. Bandaranaike", "Ne Win", "Sukarno", "Sirimavo Bandaranaike"], 3,
       "Ceylon's Prime Minister Sirimavo Bandaranaike convened six non-aligned states. Her husband S. W. R. D. "
       "Bandaranaike had been assassinated in 1959.")
P2.mcq(A, "The first woman to serve as President of the UN General Assembly (1953) was:",
       ["Hansa Mehta", "Vijaya Lakshmi Pandit", "Eleanor Roosevelt", "Angie Brooks"], 1,
       "Vijaya Lakshmi Pandit presided over the eighth session. Angie Brooks of Liberia (1969) was the second woman, and "
       "Hansa Mehta is known for her role in drafting the UDHR.")
P2.stm(A, "Which of the following statements about the Nehru era are correct?",
       ["India signed a Treaty of Peace and Friendship with Nepal in 1950.",
        "The Nehru–Noon Agreement of 1958 dealt with Berubari and the exchange of enclaves.",
        "The Asian Relations Conference was held before India's independence.",
        "India joined SEATO in 1954."],
       ["A, B and C only", "A, B, C and D", "A and C only", "B, C and D only"], 0,
       "Pakistan, not India, joined SEATO in 1954; India opposed military pacts. The other three statements are correct.")
P2.mcq(A, "The second summit of the Non-Aligned Movement (1964) was held at:",
       ["Lusaka", "Cairo", "Algiers", "Colombo"], 1,
       "Cairo, 1964. Lusaka (1970), Algiers (1973) and Colombo (1976) hosted the third, fourth and fifth summits.")
P2.mcq(A, "The Indus Waters Treaty was signed at Karachi in September 1960 by Jawaharlal Nehru and:",
       ["Liaquat Ali Khan", "Iskander Mirza", "Ayub Khan", "Yahya Khan"], 2,
       "Field Marshal Ayub Khan signed for Pakistan (with the World Bank also a signatory). Iskander Mirza had been ousted in 1958.")
P2.si(A, "Nehru's non-alignment meant neutrality and isolation from all international issues.",
      "India remained in the Commonwealth as a republic following the London Declaration of 1949.", SI_FT,
      "Statement I is false: non-alignment meant independent judgement on each issue and active involvement (Korea, "
      "Indochina, decolonisation), not neutrality or isolation. Statement II is true.")

A = "South Asia"
P2.stm(A, "Arrange the following events in Pakistan's history in chronological order:",
       ["Ayub Khan takes power", "Objectives Resolution adopted", "Zia-ul-Haq takes power", "First constitution adopted",
        "Present constitution adopted"],
       ["D, B, A, E, C", "B, D, A, E, C", "B, A, D, E, C", "B, D, A, C, E"], 1,
       "Objectives Resolution 1949, first constitution 1956, Ayub 1958, present constitution 1973, Zia 1977.")
P2.match(A, "List-I (Military ruler)", "List-II (Year of assuming power)",
         ["Ayub Khan", "Yahya Khan", "Zia-ul-Haq", "Pervez Musharraf"],
         ["1958", "1999", "1969", "1977"],
         ["A-III, B-I, C-IV, D-II", "A-I, B-III, C-IV, D-II", "A-I, B-III, C-II, D-IV", "A-I, B-IV, C-III, D-II"], 1,
         "Ayub 1958, Yahya 1969 (succeeding Ayub), Zia 1977, Musharraf 1999.")
P2.stm(A, "Which of the following statements about Pakistan's constitutional history are correct?",
       ["The Eighteenth Amendment (2010) abolished the Concurrent List and devolved powers to the provinces.",
        "The Eighth Amendment (1985) gave the President power to dissolve the National Assembly under Article 58(2)(b).",
        "The Thirteenth Amendment (1997) removed the President's power under Article 58(2)(b).",
        "The 1962 constitution was introduced under Zulfikar Ali Bhutto."],
       ["A, B, C and D", "A and B only", "A, B and C only", "B, C and D only"], 2,
       "The 1962 constitution was Ayub Khan's presidential constitution; Bhutto's government gave Pakistan the 1973 constitution.")
P2.si(A, "The Tashkent Declaration (1966) between India and Pakistan was mediated by Soviet Premier Alexei Kosygin.",
      "Pakistan was represented at Tashkent by President Yahya Khan.", SI_TF,
      "Statement I is true. Statement II is false: Ayub Khan signed for Pakistan with Lal Bahadur Shastri; Yahya Khan took power only in 1969.")
P2.mcq(A, "Pakistan acquired the port town of Gwadar in 1958 from:",
       ["Oman", "Iran", "Britain", "Afghanistan"], 0,
       "Gwadar had belonged to the Sultan of Muscat and Oman and was transferred to Pakistan in 1958.")
P2.mcq(A, "The Federally Administered Tribal Areas (FATA) were merged into Khyber Pakhtunkhwa by Pakistan's:",
       ["Eighteenth Amendment", "Twenty-first Amendment", "Twenty-fifth Amendment", "Thirteenth Amendment"], 2,
       "The Twenty-fifth Amendment (2018). The Eighteenth (2010) renamed NWFP as Khyber Pakhtunkhwa, and the Twenty-first (2015) set up military courts.")
P2.ar(A, "Pakistan joined both SEATO and the Baghdad Pact (later CENTO) in the mid-1950s.",
      "Pakistan sought Western military and economic assistance, largely with an eye on its rivalry with India.", AR_EXPL,
      "Both are true, and the search for Western support against India is the standard explanation for Pakistan's alignment.")
P2.mcq(A, "Pakistan's first Prime Minister was:",
       ["Khawaja Nazimuddin", "Muhammad Ali Bogra", "Huseyn Shaheed Suhrawardy", "Liaquat Ali Khan"], 3,
       "Liaquat Ali Khan (1947–51). Khawaja Nazimuddin succeeded him as the second Prime Minister after Liaquat's assassination.")

A = "Southeast Asia & Indo-Pacific"
P2.stm(A, "Which of the following statements about the ASEAN Charter are correct?",
       ["It conferred legal personality on ASEAN.", "It was signed at the Singapore summit in 2007.",
        "It replaced consultation and consensus with majority voting as the basic principle of decision-making.",
        "It provided for the establishment of an ASEAN human rights body."],
       ["A, B, C and D", "A, B and D only", "A and B only", "B, C and D only"], 1,
       "The Charter retains consultation and consensus as the basic principle of decision-making (Article 20). It "
       "gave ASEAN legal personality and provided for the human rights body later set up as AICHR (2009).")
P2.match(A, "List-I (ASEAN-led mechanism)", "List-II (Feature)",
         ["ASEAN Regional Forum", "ADMM-Plus", "East Asia Summit", "ASEAN Plus Three"],
         ["Leaders-led forum of 18 countries, including the US and Russia",
          "Ministerial security dialogue whose participants include the EU and North Korea",
          "ASEAN with China, Japan and South Korea", "Defence ministers of ASEAN and eight dialogue partners"],
         ["A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-I, B-IV, C-II, D-III"], 2,
         "ARF includes the EU and the DPRK; ADMM-Plus links ASEAN defence ministers with eight partners; the EAS is the "
         "18-member leaders' forum; APT is ASEAN plus China, Japan and South Korea.")
P2.mcq(A, "Under the ASEAN Charter, the Secretary-General of ASEAN serves a term of:",
       ["Three years, renewable once", "Five years, non-renewable", "Four years, renewable", "Six years, non-renewable"], 1,
       "Five years, non-renewable, with the post rotating among member states in alphabetical order.")
P2.si(A, "ASEAN leaders agreed in principle in November 2022 to admit Timor-Leste as the eleventh member.",
      "The ASEAN chairmanship rotates annually in the alphabetical order of member states' English names.", SI_TT,
      "Both are true. The 2022 in-principle decision also gave Timor-Leste observer status, and Article 31 of the "
      "Charter provides for annual alphabetical rotation of the chair.")
P2.mcq(A, "The Association of Southeast Asia (ASA, 1961), a forerunner of ASEAN, comprised Thailand, the Philippines and:",
       ["Malaya", "Indonesia", "Singapore", "Burma"], 0,
       "ASA comprised Malaya, the Philippines and Thailand. Indonesia was part of the separate 1963 'Maphilindo' grouping.")
P2.mcq(A, "The ASEAN Economic Community was formally established on 31 December of:",
       ["2003", "2008", "2015", "2020"], 2,
       "2015. In 2003 the Bali Concord II set the community goal, and 2008 is when the ASEAN Charter entered into force.")
P2.mcq(A, "In 2012, ASEAN foreign ministers for the first time in the grouping's history failed to issue a joint communiqué, "
          "over South China Sea differences, at their meeting in:",
       ["Hanoi", "Jakarta", "Manila", "Phnom Penh"], 3,
       "Phnom Penh, under Cambodia's chairmanship in July 2012. The Philippines and Vietnam wanted references to the "
       "Scarborough Shoal standoff and their EEZ disputes, which the chair would not accept.")
P2.mcq(A, "India–ASEAN relations were elevated to a Comprehensive Strategic Partnership in:",
       ["2012", "2015", "2018", "2022"], 3,
       "In November 2022, at Phnom Penh. The 2012 commemorative summit raised ties to a Strategic Partnership, which is the main trap.")

A = "West Asia"
P2.stm(A, "Arrange the following in chronological order:",
       ["Six-Day War", "First Intifada begins", "Suez Crisis", "Israeli invasion of Lebanon (Operation Peace for Galilee)", "Yom Kippur (October) War"],
       ["A, C, E, D, B", "C, A, D, E, B", "C, A, E, B, D", "C, A, E, D, B"], 3,
       "Suez 1956, Six-Day War 1967, Yom Kippur War 1973, invasion of Lebanon 1982, First Intifada 1987.")
P2.match(A, "List-I (UN resolution)", "List-II (Subject)",
         ["GA Resolution 194", "SC Resolution 338", "GA Resolution 3379", "SC Resolution 2334"],
         ["Ceasefire during the October 1973 war", "Israeli settlements in occupied territory have no legal validity",
          "Return of Palestinian refugees or compensation (1948)", "Determination that Zionism is a form of racism (later revoked)"],
         ["A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-III, B-IV, C-I, D-II", "A-III, B-I, C-IV, D-II"], 3,
         "GA 194 (1948): refugees; SC 338 (1973): ceasefire; GA 3379 (1975): Zionism–racism, revoked in 1991; SC 2334 (2016): settlements.")
P2.stm(A, "Which of the following statements about the Oslo process are correct?",
       ["The Oslo I Declaration of Principles was signed in Washington in 1993.",
        "It was preceded by letters of mutual recognition between Israel and the PLO.",
        "The Oslo II agreement (1995) divided the West Bank into Areas A, B and C.",
        "Yitzhak Rabin was assassinated in 1995.",
        "Oslo I was signed for Israel by Prime Minister Benjamin Netanyahu."],
       ["A, C and D only", "A, B, C, D and E", "A, B, C and D only", "B, C, D and E only"], 2,
       "Rabin was Prime Minister in 1993 (Shimon Peres signed the text, with Rabin and Arafat present); Netanyahu "
       "first became Prime Minister in 1996. The other statements are correct.")
P2.mcq(A, "The Arab Peace Initiative, originally proposed by Saudi Crown Prince Abdullah, was endorsed by the Arab League summit of 2002 held in:",
       ["Riyadh", "Beirut", "Cairo", "Khartoum"], 1,
       "Beirut, March 2002. Riyadh hosted the 2007 summit that re-endorsed it.")
P2.mcq(A, "The Arab League summit of 1967 that adopted the 'three noes' (no peace, no recognition, no negotiations with Israel) was held at:",
       ["Khartoum", "Rabat", "Baghdad", "Cairo"], 0,
       "Khartoum, August–September 1967. Rabat (1974) recognised the PLO as the sole legitimate representative of the Palestinians.")
P2.ar(A, "Egypt's membership of the Arab League was suspended in 1979.",
      "Egypt had signed a peace treaty with Israel that year.", AR_EXPL,
      "Both are true, and the 1979 peace treaty is precisely why the League suspended Egypt and moved its headquarters "
      "from Cairo to Tunis (Egypt was readmitted in 1989).")
P2.mcq(A, "In November 2012, the UN General Assembly accorded Palestine the status of:",
       ["Full member state", "Non-member observer state", "Observer entity", "Associate member"], 1,
       "Resolution 67/19 upgraded Palestine from 'observer entity' to 'non-member observer state'. Full membership needs a Security Council recommendation.")

A = "Africa"
P2.match(A, "List-I (Liberation movement)", "List-II (Country)",
         ["FRELIMO", "MPLA", "PAIGC", "ZANU"],
         ["Guinea-Bissau and Cape Verde", "Mozambique", "Zimbabwe", "Angola"],
         ["A-IV, B-II, C-I, D-III", "A-II, B-IV, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-I, C-IV, D-III"], 1,
         "FRELIMO: Mozambique; MPLA: Angola; PAIGC (Amílcar Cabral): Guinea-Bissau and Cape Verde; ZANU: Zimbabwe. "
         "FRELIMO and MPLA, both fighting Portugal, are the usual swap.")
P2.stm(A, "Which of the following statements about African decolonisation are correct?",
       ["Guinea voted 'No' in de Gaulle's 1958 referendum and became independent that year.",
        "1960 is called the 'Year of Africa' because seventeen African states became independent in it.",
        "Sudan became independent in 1956.",
        "Algeria won independence through the Évian Accords of 1958."],
       ["A, B, C and D", "A, B and C only", "A and B only", "B, C and D only"], 1,
       "The Évian Accords were signed in 1962, the year of Algerian independence. The other three statements are correct.")
P2.mcq(A, "UN General Assembly Resolution 1514 (1960) is known as the:",
       ["Declaration on the Granting of Independence to Colonial Countries and Peoples",
        "Declaration on Friendly Relations among States",
        "Declaration on the Establishment of a New International Economic Order",
        "Declaration on Permanent Sovereignty over Natural Resources"], 0,
       "Resolution 1514 (December 1960). Friendly Relations is Resolution 2625 (1970), the NIEO declaration is 3201 (1974), "
       "and permanent sovereignty is 1803 (1962).")
P2.mcq(A, "The Unilateral Declaration of Independence (1965) in Southern Rhodesia was proclaimed by:",
       ["Ian Smith", "Roy Welensky", "Abel Muzorewa", "Garfield Todd"], 0,
       "Ian Smith's white-minority government declared UDI in November 1965. Welensky had led the Central African Federation.")
P2.mcq(A, "Namibia became independent in 1990 from:",
       ["Germany", "Portugal", "South Africa", "Britain"], 2,
       "South Africa had administered the territory since the League mandate after the First World War. Germany was the "
       "original colonial power, which is the trap.")

A = "Europe, Russia & Former Soviet Region"
P2.stm(A, "Arrange the following in chronological order:",
       ["Merger Treaty signed", "Schuman Declaration", "First enlargement (UK, Ireland, Denmark)", "Treaties of Rome signed",
        "Treaty of Paris establishing the ECSC signed"],
       ["E, B, D, A, C", "B, E, D, A, C", "B, D, E, A, C", "B, E, D, C, A"], 1,
       "Schuman Declaration 1950, ECSC Treaty 1951, Treaties of Rome 1957, Merger Treaty 1965, first enlargement 1973.")
P2.match(A, "List-I (Person)", "List-II (Proposal)",
         ["Robert Schuman", "René Pleven", "Christian Fouchet", "Pierre Werner"],
         ["European Defence Community", "Stages towards economic and monetary union (1970)",
          "Pooling of French and German coal and steel production", "Intergovernmental political union of the Six"],
         ["A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-III, B-I, C-IV, D-II", "A-III, B-IV, C-I, D-II"], 2,
         "Schuman: coal and steel; Pleven: EDC; Fouchet: de Gaulle-era plans for an intergovernmental union; Werner: the EMU report.")
P2.si(A, "The French National Assembly rejected the European Defence Community treaty in 1954.",
      "The 'empty chair' crisis of 1965 was triggered by Britain's boycott of Council meetings.", SI_TF,
      "Statement I is true. Statement II is false: it was France under de Gaulle that boycotted the Council; Britain was "
      "not yet a member. The crisis ended with the Luxembourg Compromise (1966).")
P2.mcq(A, "Which country twice rejected membership of the EC/EU in referendums, in 1972 and 1994?",
       ["Switzerland", "Iceland", "Denmark", "Norway"], 3,
       "Norway. Denmark joined in 1973, Switzerland rejected EEA membership in 1992, and Iceland withdrew its application without a referendum.")
P2.stm(A, "Which of the following statements are correct?",
       ["Danish voters rejected the Maastricht Treaty in a 1992 referendum.", "Irish voters initially rejected the Lisbon Treaty in 2008.",
        "French and Dutch voters rejected the Constitutional Treaty in 2005.", "Greenland left the European Community after a referendum.",
        "Sweden adopted the euro in 2002."],
       ["A, B and C only", "A, B, C, D and E", "A, B, C and D only", "B, C, D and E only"], 2,
       "Sweden has not adopted the euro (voters rejected it in 2003). Greenland voted to leave in 1982 and left in 1985.")
P2.ar(A, "Charles de Gaulle vetoed Britain's application to join the EEC in 1963.",
      "De Gaulle saw Britain as too closely tied to the United States to be a fully committed European partner.", AR_EXPL,
      "Both are true, and de Gaulle's view of Britain as an American 'Trojan horse' was the stated basis of his veto (repeated in 1967).")

A = "Americas"
P2.match(A, "List-I (Doctrine)", "List-II (Core idea)",
         ["Truman Doctrine", "Johnson Doctrine", "Reagan Doctrine", "Bush Doctrine"],
         ["Support for anti-communist insurgencies against Soviet-backed regimes",
          "Supporting free peoples resisting subjugation, first applied to Greece and Turkey",
          "Pre-emptive action against emerging threats, as set out in the 2002 National Security Strategy",
          "Preventing the establishment of communist governments in the Western Hemisphere"],
         ["A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-I, C-IV, D-III", "A-II, B-IV, C-I, D-III"], 3,
         "Truman (1947): Greece and Turkey; Johnson (1965, Dominican Republic): no new communist regimes in the hemisphere; "
         "Reagan: backing anti-communist insurgents; Bush: pre-emption (2002 NSS).")
P2.mcq(A, "The 1932 US doctrine of refusing to recognise territorial changes brought about by force, issued after Japan's seizure of Manchuria, is the:",
       ["Stimson Doctrine", "Drago Doctrine", "Calvo Doctrine", "Monroe Doctrine"], 0,
       "Secretary of State Henry Stimson announced non-recognition in January 1932. The Drago and Calvo doctrines are "
       "Latin American doctrines on debts and foreign investors.")
P2.stm(A, "Which of the following statements are correct?",
       ["The Monroe Doctrine was largely drafted by Secretary of State John Quincy Adams.",
        "The Open Door notes on China were issued by Secretary of State John Hay.",
        "Woodrow Wilson announced the Fourteen Points in January 1918.",
        "The Truman Doctrine was announced in response to crises in Greece and Turkey.",
        "The Marshall Plan was announced in a speech at Yale University."],
       ["A, B, C, D and E", "B, C and D only", "A, B, C and D only", "A, C, D and E only"], 2,
       "George Marshall announced the plan at Harvard in June 1947, not Yale. The other four statements are correct.")
P2.mcq(A, "NSC-68 (1950), which called for a massive build-up of US military power, was drafted principally under:",
       ["George Kennan", "Paul Nitze", "Dean Acheson", "John Foster Dulles"], 1,
       "Paul Nitze, who succeeded Kennan as head of Policy Planning. Kennan, the author of containment, criticised the "
       "document's militarised reading of it.")

A = "Thinkers, Books & Authors"
P2.match(A, "List-I (Author)", "List-II (Work)",
         ["George F. Kennan", "Henry Kissinger", "Stephen Walt", "Fareed Zakaria"],
         ["A World Restored", "American Diplomacy, 1900–1950", "From Wealth to Power", "The Origins of Alliances"],
         ["A-I, B-II, C-IV, D-III", "A-II, B-I, C-III, D-IV", "A-II, B-I, C-IV, D-III", "A-II, B-IV, C-I, D-III"], 2,
         "Kennan: American Diplomacy (1951); Kissinger: A World Restored (1957); Walt: The Origins of Alliances (1987); "
         "Zakaria: From Wealth to Power (1998).")
P2.mcq(A, "The 'X Article', 'The Sources of Soviet Conduct' (Foreign Affairs, 1947), was written by:",
       ["Walter Lippmann", "Paul Nitze", "George F. Kennan", "Dean Acheson"], 2,
       "George Kennan. Walter Lippmann replied with a critique published as The Cold War (1947), which is why he is a tempting distractor.")
P2.mcq(A, "The term 'Thucydides Trap', developed in the book 'Destined for War' (2017), is associated with:",
       ["John Mearsheimer", "G. John Ikenberry", "Francis Fukuyama", "Graham Allison"], 3,
       "Graham Allison. Mearsheimer also predicts US–China rivalry, but through offensive realism, not this historical analogy.")
P2.si(A, "Randall Schweller proposed a 'balance of interests' theory and the idea of 'bandwagoning for profit'.",
      "Randall Schweller is the author of the book 'Diplomacy' (1994).", SI_TF,
      "Statement I is true (International Security, 1994). Statement II is false: Diplomacy (1994) was written by Henry Kissinger.")

A = "Contemporary International Developments"
P2.mcq(A, "Who became President of the BRICS New Development Bank in 2023?",
       ["K. V. Kamath", "Marcos Troyjo", "Dilma Rousseff", "Luiz Inácio Lula da Silva"], 2,
       "Former Brazilian President Dilma Rousseff, succeeding Marcos Troyjo. K. V. Kamath was the bank's first president.")
P2.stm(A, "Which of the following statements about recent G20 presidencies are correct?",
       ["India's 2023 presidency produced the New Delhi Leaders' Declaration, adopted by consensus.",
        "Brazil hosted the G20 Leaders' Summit in Rio de Janeiro in November 2024.",
        "Brazil's presidency launched a Global Alliance against Hunger and Poverty.",
        "South Africa, holding the presidency in 2025, became the first African country to lead the G20.",
        "Indonesia's 2022 G20 summit was held in Jakarta."],
       ["A, B and D only", "A, B, C, D and E", "A, B, C and D only", "B, C, D and E only"], 2,
       "Indonesia hosted the 2022 summit in Bali, not Jakarta. The other four statements are correct.")
P2.mcq(A, "The Global Biofuels Alliance was launched in September 2023 on the sidelines of the:",
       ["COP28 summit in Dubai", "G20 Leaders' Summit in New Delhi", "BRICS summit in Johannesburg",
        "International Solar Alliance Assembly"], 1,
       "It was launched at the New Delhi G20 summit with India, the US and Brazil among its founding members. COP28 "
       "came later, in November–December 2023.")
P2.mcq(A, "The 16th BRICS summit (October 2024), the first after the grouping's expansion, was held in:",
       ["Kazan", "Moscow", "St Petersburg", "Sochi"], 0,
       "Kazan, Russia, which adopted the Kazan Declaration and created a 'partner country' category. Johannesburg (2023) was where the expansion was decided.")

GROUPS1 = {"reading": READING, "di": DI}
GROUPS2 = {"irp": IR_PASSAGE}
