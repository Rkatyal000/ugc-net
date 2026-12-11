"""UGC-NET December 2025 cycle · 2026-01-03 · Shift 1 — real UGC-NET Politics incl. IR (090) paper, transcribed verbatim."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyqformat import PYQPaper

META = {"exam": "UGC-NET December 2025 cycle", "date": "2026-01-03", "shift": "Shift 1",
        "source_pdf": "UGC NET Politics Including International Relation 2025.pdf", "key": "data/pyq/pyq-2026-01-03.key.json"}
P1 = PYQPaper("paper1")
P2 = PYQPaper("paper2")

AR = ["Both (A) and (R) are correct and (R) is the correct explanation of (A)",
      "Both (A) and (R) are correct but (R) is not the correct explanation of (A)",
      "(A) is correct but (R) is not correct",
      "(A) is not correct but (R) is correct"]
AR_Q = ("Given below are two statements : one is labelled as Assertion (A) and the other is labelled as Reason (R).\n"
        "In the light of the above statements, choose the most appropriate answer from the options given below :")
SI = ["Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect",
      "Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct"]
SI_Q = "Given below are two statements :\nIn the light of the above statements, choose the most appropriate answer from the options given below :"
MATCH = "Match List - I with List - II.\nChoose the correct answer from the options given below :"
CHOOSE = "Choose the correct answer from the options given below :"


def L(h1, h2, left, right):
    return {"heads": [h1, h2], "left": left, "right": right}


GROUPS1 = {
    "g1": {"title": "Study carefully the table given below and answer the question asked here under.",
           "text": "A college has four programs B.A., B.Sc., B.Com. and B.B.A. The results of the mid-semester and "
                   "end-semester tests are shown in the table given below.",
           "table": {"headers": ["Results", "B.A.", "B.Sc.", "B.Com.", "B.B.A."],
                     "rows": [["Failed in both tests", "28", "23", "17", "27"],
                              ["Failed in mid-semester test but passed in end-semester test", "14", "12", "8", "13"],
                              ["passed in mid-semester test but failed in end-semester test", "6", "17", "9", "15"],
                              ["Passed in both tests", "64", "55", "46", "76"]]}},
    "g2": {"title": "Read the following passage and answer the questions :",
           "text": ("Organized endeavors directed by people responsible for planning, organizing, leading and controlling "
                    "activities have existed for thousands of years. The Egyptian pyramids and the Great Wall of China, for "
                    "instance, are tangible evidence that projects of tremendous scope, employing tens of thousands of people, "
                    "were undertaken well before modern times. The pyramids are a particularly interesting example. The "
                    "construction of a single pyramid occupied more than 100,000 workers for 20 years. Who told each worker "
                    "what to do ? Who ensured that there would be enough stones at the site to keep workers busy ? The answer "
                    "to such questions is managers. Regardless of what managers were called at the time, someone had to plan "
                    "what was to be done, organize people and materials to do it, lead and direct the workers, and impose some "
                    "controls to ensure that everything was done as planned.\n"
                    "Another example of early management can be seen during the 1400s in the city of Venice, Italy, a major "
                    "economic and trade center. The Venetians developed an early form of business enterprise and engaged in many "
                    "activities common to today's organizations. For instance, at the arsenal of Venice, warships were floated "
                    "along the canals, and at each stop materials and riggings were added to the ship. Doesn't that sound a lot "
                    "like a car \"floating\" along an automobile assembly line while components are added to it ? In addition to "
                    "this assembly line, the Venetians also used warehouse and inventory systems to keep track of materials, "
                    "human resource management systems to manage the labor force, and an accounting system to keep track of "
                    "revenues and costs.")},
}
GROUPS2 = {
    "g3": {"title": "Read the following passage and answer the questions :",
           "text": ("While ascendance of India is positively perceived by several countries, it is true that a few major and medium powers "
                    "view this development with a degree of unease. Some of the South Asian neighbours apparently are concerned about the "
                    "unwelcome consequences of the \"big brother\" becoming bigger for the already complicated geopolitical realities. Many "
                    "of them are already looking for ways to balance India's rise by establishing close military and economic ties with "
                    "powers outside the region. Pakistan, Bangladesh, Nepal and even Maldives are said to be exploring such policy options. "
                    "India's northern neighbour China, perceives India's move an attempt to counter latter's pre-eminence in the region by "
                    "entering into strategic relationship with the United States, Vietnam, Japan, Australia, etc. with a sense of unease. "
                    "Conversely India too perceives the Chinese initiatives in the region as inauspicious to its interests. There is also "
                    "emerging China-Russia partnership aimed at countering the hegemonic role of the United States. At the same time, "
                    "India's desire to secure enhanced presence in key economic and security decision making bodies of the world is stuck "
                    "because of objections from one quarter or the other.\n"
                    "India's ascendance is equally, if not more, pronounced in the domain of its soft power. On the diplomatic front, the "
                    "soft power is showcased by the numerous visits of foreign dignitaries to the country, its entry into global regulatory "
                    "mechanisms like G-20, BRICS, Missile Technology Control Regime, and the increasingly assertive role in the World Trade "
                    "Organization either individually or as part of the group of emerging economies. Further, India has always stood out "
                    "for rule-based world order and is acknowledged as a law-abiding country.")},
    "g4": {"title": "Read the following passage and answer the questions :",
           "text": ("The geopolitics of energy supply route dominates the energy security complex across regions. Most of the oil and LNG "
                    "projects are dependent on the maritime route, which causes new geopolitical issues directly linked with energy "
                    "transport, logistics, and storage and chokepoints for energy transits routes.\n"
                    "The Strait of Hormuz is highly linked with India's energy supply. This Strait is a 21-mile wide passage, connecting "
                    "the Persian Gulf, the Gulf of Oman, and the Arabian Sea, and predominantly used for oil and LNG exports from Iraq, "
                    "Kuwait, Qatar, UAE and Saudi Arabia. The Strait of Malacca is considered as the second most crucial oil trading "
                    "chokepoint. This Strait is of China's vital interest since 90 per cent of crude oil volumes flowing through the South "
                    "China Sea is transited through the Strait of Malacca. The Suez Canal, combined with the SUMED pipeline, is a strategic "
                    "trade route that connects the Mediterranean to the Red Sea for petroleum products shipments to Europe and North "
                    "America. The Strait of Bab el-Mandeb is increasingly becoming a geostrategic chokepoint for the U.S. and China. "
                    "China's first overseas military base is a significant power projection capability in the Horn of Africa and the "
                    "Indian Ocean.")},
}

# =====================================================================================
# PAPER I (Q1-50)
# =====================================================================================
DI = "Data Interpretation"
P1.q(1, "4324494006", DI, "How many students are there in the four programs ?", ["420", "430", "320", "330"], 2,
     "Totals: B.A. 28+14+6+64 = 112, B.Sc. 23+12+17+55 = 107, B.Com. 17+8+9+46 = 80, B.B.A. 27+13+15+76 = 131; "
     "112+107+80+131 = 430.", group="g1")
P1.q(2, "4324494007", DI, "Which program has the highest failure rate in the mid-semester test ?",
     ["B.A.", "B.Sc.", "B.Com.", "B.B.A."], 1,
     "Failed mid-semester = failed both + failed mid only: B.A. 42/112 = 37.5%, B.Sc. 35/107 = 32.7%, "
     "B.Com. 25/80 = 31.25%, B.B.A. 40/131 = 30.5%. B.A. is highest.", group="g1")
P1.q(3, "4324494008", DI, "Which program has the lowest passing percentage in end-semester test ?",
     ["B.A.", "B.Sc.", "B.Com.", "B.B.A."], 2,
     "Passed end-semester = failed mid but passed end + passed both: B.A. 78/112 = 69.6%, B.Sc. 67/107 = 62.6%, "
     "B.Com. 54/80 = 67.5%, B.B.A. 89/131 = 67.9%. B.Sc. is lowest.", group="g1")
P1.q(4, "4324494009", DI, "What is the ratio of number of students in B.Sc. program to the number of students in B.Com. program ?",
     ["80:107", "107:131", "107:80", "80:131"], 3,
     "B.Sc. has 23+12+17+55 = 107 students and B.Com. has 17+8+9+46 = 80, so the ratio is 107:80.", group="g1")
P1.q(5, "4324494010", DI, "If the number of students passing a test be considered a criterion for comparison of difficulty level "
     "of two tests, then mid-semester test of which of the following programs was the least difficult ?",
     ["B.A.", "B.Sc.", "B.Com.", "B.B.A."], 4,
     "Passed mid-semester = passed mid but failed end + passed both: B.A. 70, B.Sc. 72, B.Com. 55, B.B.A. 91. "
     "B.B.A. has the most passes (also the highest pass rate, 69.5%), so its test was least difficult.", group="g1")
P1.q(6, "4324494011", "Teaching Aptitude", AR_Q, AR, 2,
     "Both statements are correct: projective techniques assess personality indirectly, unlike self-descriptive inventories "
     "in which subjects describe themselves. NTA accepted both option 1 and option 2, since the contrast with self-report "
     "can be read either as explaining the difference or as merely a parallel true statement.",
     items=[["Assertion (A)", "The projective techniques offer an approach to the measurement of the personality, which is "
                              "different from the self-descriptive inventories."],
            ["Reason (R)", "Self-descriptive inventories require the subject to describe himself/herself while assessing personality."]])
P1.q(7, "4324494012", "Teaching Aptitude", "Arrange the steps of creative thinking process in correct sequence :\n" + CHOOSE,
     ["A, B, C, D, E", "E, D, C, B, A", "D, C, B, E, A", "A, E, C, B, D"], 4,
     "Wallas-type model: Preparation, Incubation, Illumination, then Evaluation (verification) and finally Revision, i.e. A, E, C, B, D.",
     items=[["A", "Preparation"], ["B", "Evaluation"], ["C", "Illumination"], ["D", "Revision"], ["E", "Incubation"]])
P1.q(8, "4324494013", "Teaching Aptitude", MATCH,
     ["A-II, B-III, C-I, D-IV", "A-III, B-I, C-IV, D-II", "A-I, B-IV, C-II, D-III", "A-II, B-I, C-III, D-IV"], 4,
     "Freud's psycho-sexual stages include the anal stage; Erikson's psycho-social stages include identity vs. role confusion; "
     "Piaget's formal operations bring hypothetical-deductive reasoning; Kohlberg's moral development concerns resolving ethical dilemmas.",
     lists=L("List - I (Type of Development)", "List - II (Related with)",
             ["Psycho-sexual Development", "Psycho-social Development", "Cognitive Development", "Moral Development"],
             ["Identity vs. Role Confusion", "Anal Stage", "Hypothetical-deductive reasoning", "Resolving ethical dilemma"]))
P1.q(9, "4324494014", "Teaching Aptitude", "Which among the following is the most liberal Open Education Resource license ?",
     ["CC-BY", "CC-BY-SA", "CC-BY-ND", "CC-BY-NC"], 1,
     "CC-BY only requires attribution; the SA, ND and NC variants add share-alike, no-derivatives or non-commercial restrictions.")
P1.q(10, "4324494015", "Teaching Aptitude", "Which of the following is an example of biological motive ?",
     ["Achievement", "Hunger", "Power", "Affiliation"], 2,
     "Hunger is a physiological (biological) drive; achievement, power and affiliation are learned social motives.")
P1.q(11, "4324494016", "Research Aptitude",
     "Arrange the following pairs of standard deviation (σ) and total number of samples (n) pertaining to different sampling "
     "distributions in the decreasing order of their standard error.\n" + CHOOSE,
     ["A, B, C, D", "A, B, D, C", "D, C, B, A", "C, B, D, A"], 2,
     "SE = σ/√n: A = 1.6/4 = 0.4, B = 1.5/5 = 0.3, C = 0.6/6 = 0.1, D = 1.4/7 = 0.2. Decreasing: A, B, D, C.",
     items=[["A", "σ=1.6, n=16"], ["B", "σ=1.5, n=25"], ["C", "σ=0.6, n=36"], ["D", "σ=1.4, n=49"]])
P1.q(12, "4324494017", "Research Aptitude", "Identify the advantages of closed ended questions in survey research :\n" + CHOOSE,
     ["A and B only", "A and C only", "A, B and C only", "B, C and D only"], 2,
     "Closed questions are easy to process and easy for respondents to complete; answering in one's own terms and eliciting "
     "unusual responses are advantages of open questions.",
     items=[["A", "It is easy to process answers."], ["B", "Respondents can answer in their own terms."],
            ["C", "They are easy for the respondents to complete."], ["D", "They allow unusual responses to be derived."]])
P1.q(13, "4324494018", "Research Aptitude", MATCH,
     ["A-IV, B-III, C-II, D-I", "A-II, B-I, C-IV, D-III", "A-I, B-II, C-III, D-IV", "A-II, B-III, C-IV, D-I"], 2,
     "In a true experiment the independent variable is the one the researcher manipulates and controls; the dependent variable is the "
     "outcome; an intervening variable stands between the two; a confounding variable produces a spurious relationship.",
     lists=L("List - I", "List - II",
             ["Independent variable in true experimental design", "Dependent variable", "Intervening variable", "Confounding variable"],
             ["Outcome variable", "Control variable", "Spurious variable",
              "Stands between independent variable and dependent variable"]))
P1.q(14, "4324494019", "Research Aptitude", "Measurement validity primarily relates to :",
     ["Qualitative research", "Quantitative research", "Interpretivism", "Constructionism"], 2,
     "Measurement validity (whether a measure really measures the concept) is a criterion of quantitative research (Bryman).")
P1.q(15, "4324494020", "Research Aptitude", "Which of the following represents the ontological orientation of qualitative research strategies ?",
     ["Deductive", "Positivism", "Objectivism", "Constructionism"], 4,
     "Qualitative research is typically inductive, interpretivist and constructionist in ontology; objectivism is the quantitative ontology.")
P1.q(16, "4324494021", "Communication",
     "The theory that argues that media can have a strong influence in deciding the small number of public problems or issues that "
     "people will think about at any given point in time, is :",
     ["Agenda-Setting Theory", "Knowledge-Gap Theory", "Limited Effects Theory", "Personal Influence Theory"], 1,
     "Agenda-setting (McCombs and Shaw): the media tell people not what to think but what to think about.")
P1.q(17, "4324494022", "Communication", "Active Audience Theories focus on assessing what",
     ["people do with media", "media does with people", "administration does with media", "regulations impact media"], 1,
     "Active audience approaches such as uses and gratifications ask what people do with media rather than what media do to people.")
P1.q(18, "4324494023", "Communication", MATCH,
     ["A-III, B-IV, C-II, D-I", "A-II, B-IV, C-III, D-I", "A-I, B-IV, C-II, D-III", "A-III, B-II, C-IV, D-I"], 1,
     "Craig's traditions: rhetorical = communication as practical art; semiotic = intersubjective mediation by signs; "
     "phenomenological = experience of otherness through dialogue; critical = discursive reflection on hegemonic ideology.",
     lists=L("List - I", "List - II", ["Rhetorical", "Semiotic", "Phenomenological", "Critical"],
             ["Considering communication to be discursive reflection on hegemonic ideological forces",
              "Considering communication to be the capacity of experiencing otherness through authentic dialogue",
              "Considering communication to be Practical Art",
              "Considering communication to be Intersubjective Mediation via Signs"]))
P1.q(19, "4324494024", "Communication",
     "Arrange the following in the ascending order of adoption in terms of Diffusion of Innovation among the masses :\n" + CHOOSE,
     ["A, D, C, B, E", "D, C, B, A, E", "C, D, B, A, E", "A, B, C, D, E"], 2,
     "The key follows the flow of an innovation: change agents introduce it, early adopters take it up, opinion leaders spread it, "
     "opinion followers adopt it next and laggards adopt last (D, C, B, A, E).",
     items=[["A", "Opinion Followers"], ["B", "Opinion Leaders"], ["C", "Early Adopters"], ["D", "Change Agents"], ["E", "Laggards"]])
P1.q(20, "4324494025", "Communication", AR_Q, AR, 1,
     "This is Noelle-Neumann's spiral of silence: people holding minority views stay silent because they fear social isolation, so (R) explains (A).",
     items=[["Assertion (A)", "People, who hold views contrary to those dominant in the media, keep those views to themselves."],
            ["Reason (R)", "Such people fear isolation or separation from those around them."]])
P1.q(21, "4324494026", "Mathematical Reasoning", MATCH,
     ["A-I, B-II, C-IV, D-III", "A-II, B-III, C-I, D-IV", "A-III, B-IV, C-I, D-II", "A-IV, B-I, C-II, D-III"], 3,
     "Equivalent discount = 1 - (1-a)(1-b): 10%,15% gives 1-0.9x0.85 = 23.5%; 20%,30% gives 1-0.8x0.7 = 44%; "
     "10%,20% gives 28%; 10%,25% gives 1-0.9x0.75 = 32.5%.",
     lists=L("List - I (Successive discounts)", "List - II (Equivalent discount)",
             ["10% and 15%", "20% and 30%", "10% and 20%", "10% and 25%"], ["28%", "32.5%", "23.5%", "44%"]))
P1.q(22, "4324494027", "Mathematical Reasoning", "Identify the correct mathematical statements :\n" + CHOOSE,
     ["A and B only", "A, C and D only", "C and D only", "C, E and D only"], 2,
     "A: 30/120 + 6/120 + 1/120 = 37/120, true. B: 1+1/3 = 4/3, 2÷4/3 = 3/2, 1+3/2 = 5/2, 2÷5/2 = 4/5, 1+4/5 = 9/5, so false. "
     "C: (42-15)/3 = 9, true. D: 0.75x+75 = x gives x = 300, true. E: 4/11 is the largest, false.",
     items=[["A", "The value of 1/4 + 1/(4×5) + 1/(4×5×6) is equal to 37/120."],
            ["B", "1+2÷{1+2÷(1+1/3)} is equal to 4/5."],
            ["C", "If the average of 6 numbers is 7, the average of 3 numbers of them is 5, then the average of remaining numbers is 9."],
            ["D", "If 75% of a number is added to 75, then the result is number itself. Then the number is 300"],
            ["E", "Largest fraction from 9/31, 6/23, 3/17, 4/11 is 9/31."]])
P1.q(23, "4324494028", "Mathematical Reasoning", "Arrange the following fractions in ascending order :\n" + CHOOSE,
     ["B, A, E, C, D", "B, E, A, D, C", "A, B, C, D, E", "B, C, A, E, D"], 1,
     "7/19 = 0.37 < 2/3 = 0.67 < 7/9 = 0.78 < 9/11 = 0.82 < 8/9 = 0.89, i.e. B, A, E, C, D.",
     items=[["A", "2/3"], ["B", "7/19"], ["C", "9/11"], ["D", "8/9"], ["E", "7/9"]])
P1.q(24, "4324494029", "Mathematical Reasoning", "Complete the following series :\nN7V, K9T, H12R, ?, B21N",
     ["E14R", "E13Q", "E16P", "F16R"], 3,
     "First letters N, K, H, E, B fall by 3; numbers 7, 9, 12, 16, 21 rise by 2, 3, 4, 5; last letters V, T, R, P, N fall by 2. So E16P.")
P1.q(25, "4324494030", "Mathematical Reasoning",
     "Two cyclists cover the same distance at 15 km/hr and 16 km/hr, respectively. If one cyclist takes 16 minutes longer than the "
     "other, then the distance travelled by each cyclist is :", ["64 km", "16 km", "68 km", "12 km"], 1,
     "d/15 - d/16 = 16/60 hr, so d/240 = 4/15 and d = 64 km.")
P1.q(26, "4324494031", "Logical Reasoning", "Which of the following explains the fallacy (hetvābhāsa) of satpratipakṣa correctly ?",
     ["A fallacy where an inference is contradicted by perception or some other non-inferential pramāṇa.",
      "A fallacy where one inference is contradicted by another inference.",
      "A fallacy that disproves the very proposition which it is meant to prove.",
      "A fallacy of the irregular middle"], 2,
     "Satpratipakṣa (counterbalanced reason) occurs when the inference is opposed by another equally strong inference proving the contrary; "
     "contradiction by perception is bādhita, self-defeating is viruddha, irregular middle is savyabhicāra.")
P1.q(27, "4324494032", "Logical Reasoning", MATCH,
     ["A-II, B-I, C-IV, D-III", "A-III, B-I, C-IV, D-II", "A-I, B-II, C-III, D-IV", "A-IV, B-III, C-II, D-I"], 2,
     "A distributes only its subject, E distributes both terms, I distributes neither, O distributes only its predicate.",
     lists=L("List - I (Types Categorical propositions)", "List - II (Explanation)",
             ["A proposition", "E proposition", "I proposition", "O proposition"],
             ["Distributes both subject and predicate terms", "Distributes only predicate term",
              "Distributes only subject term", "Distributes neither subject nor predicate term"]))
P1.q(28, "4324494033", "Logical Reasoning", AR_Q, AR, 3,
     "The key holds both correct with (R) explaining (A): because an inductive conclusion is never conclusively grounded in its "
     "premises, inductive arguments are judged stronger or weaker rather than valid or invalid.",
     items=[["Assertion (A)", "The terms validity and invalidity do not apply to inductive arguments."],
            ["Reason (R)", "In an inductive argument, the conclusion does not have sufficient ground in the premises."]])
P1.q(29, "4324494034", "Logical Reasoning", "Which of the following is/are true :\n" + CHOOSE,
     ["A and D only", "A and B only", "C only", "D only"], 4,
     "Conversion of O is invalid; A converts only by limitation into an I; E converts simply into an E; conversion of I is valid. Only D is true.",
     items=[["A", "The conversion of an O proposition is valid"], ["B", "The conversion of an A proposition is an A proposition."],
            ["C", "The conversion of an E proposition is conversion by limitation."], ["D", "The conversion of an I proposition is valid."]])
P1.q(30, "4324494035", "Logical Reasoning", "Which of the following are not true?\n" + CHOOSE,
     ["A, B and C only", "A, B and D only", "B and C only", "A and D only"], 3,
     "B describes the fallacy of accident (hasty generalisation goes from a few cases to a general rule), and C describes false cause, "
     "not begging the question; A and D are correct.",
     items=[["A", "In the argument from ignorance fallacy, something is accepted as true because it is not proven false."],
            ["B", "In Hasty generalisation fallacy, a general truth is applied to a particular case ignoring its uniqueness."],
            ["C", "In Begging the question fallacy, an event is wrongly accepted as the cause of some other event."],
            ["D", "The fallacy of Amphiboly occurs in arguing from premises whose formulations are ambiguous because of their grammatical construction."]])
P1.q(31, "4324494036", "ICT", "The smallest unit of information, a computer can understand and process is known as :",
     ["Digit", "Byte", "Nibble", "Bit"], 4, "A bit (binary digit, 0 or 1) is the smallest unit of data; a nibble is 4 bits and a byte 8 bits.")
P1.q(32, "4324494037", "ICT", "Which term is NOT related to computer hardware ?", ["Bus", "Switch", "Windows", "Mouse"], 3,
     "Windows is an operating system (software); bus, switch and mouse are hardware.")
P1.q(33, "4324494038", "ICT", MATCH,
     ["A-II, B-III, C-IV, D-I", "A-IV, B-I, C-III, D-II", "A-IV, B-I, C-II, D-III", "A-I, B-IV, C-II, D-III"], 3,
     "Phishing uses legitimate-looking emails; hacking is gaining unauthorized access; spam is unsolicited bulk email; "
     "cookies are small files stored on the user's computer.",
     lists=L("List - I", "List - II", ["Phishing", "Hacking", "Spam", "Cookies"],
             ["Act of gaining unauthorized access", "Unsolicited email sent over the internet to a recipient on a mailing list",
              "Small file or code stored on user's computer", "The creator sends out legitimate-looking emails to target users"]))
P1.q(34, "4324494039", "ICT", "Which of the following are application software ?\n" + CHOOSE,
     ["A, C and D only", "B, C and E only", "A, D and E only", "A, B and D only"], 4,
     "Spreadsheets, word processors and databases are application software; operating systems and compilers are system software.",
     items=[["A", "Spreadsheet"], ["B", "Word Processor"], ["C", "Operating system"], ["D", "Database"], ["E", "Compiler"]])
P1.q(35, "4324494040", "ICT", "Arrange the following in increasing order in terms of their coverage :\n" + CHOOSE,
     ["D, B, A, C", "A, B, D, C", "A, D, C, B", "B, A, D, C"], 1,
     "NTA dropped this question; the correct order PAN < LAN < MAN < WAN (A, D, B, C) is not among the options.",
     items=[["A", "PAN"], ["B", "MAN"], ["C", "WAN"], ["D", "LAN"]])
P1.q(36, "4324494041", "People, Development & Environment", AR_Q, AR, 1,
     "Wind speed generally increases with height because surface friction falls, and that is why a windmill placed higher is more effective.",
     items=[["Assertion (A)", "A wind mill will be more effective if it is placed at a higher elevation above the ground than a lower one."],
            ["Reason (R)", "Generally, the wind speed increases with altitude above the earth's surface."]])
P1.q(37, "4324494042", "People, Development & Environment",
     "Arrange the following greenhouse gases in the increasing order of their life time in the earth's atmosphere :\n" + CHOOSE,
     ["C, D, B, A", "C, D, A, B", "A, B, C, D", "B, A, D, C"], 1,
     "Water vapour lasts days, methane about 12 years, nitrous oxide about 110-120 years and SF6 about 3,200 years.",
     items=[["A", "SF6"], ["B", "N2O"], ["C", "H2O vapor"], ["D", "CH4"]])
P1.q(38, "4324494043", "People, Development & Environment", MATCH,
     ["A-I, B-II, C-III, D-IV", "A-II, B-I, C-IV, D-III", "A-I, B-II, C-IV, D-III", "A-II, B-I, C-III, D-IV"], 2,
     "Carbon monoxide is emitted directly (primary); peroxyacyl nitrate forms photochemically (secondary); CFCs deplete ozone; "
     "aerosols act as cloud condensation nuclei.",
     lists=L("List - I", "List - II",
             ["Primary Air pollutant", "Secondary Air pollutant", "Ozone depleting substance", "Cloud Condensation Nuclei"],
             ["Peroxyacyl nitrate", "Carbon monoxide", "Aerosols", "Chlorofluorocarbons"]))
P1.q(39, "4324494044", "People, Development & Environment",
     "The oxygen consumed in the oxidation of an organic compound by microorganisms in the aquatic ecosystem is called",
     ["Dissolved oxygen", "Chemical oxygen demand", "Theoretical oxygen demand", "Biochemical oxygen demand"], 4,
     "BOD is the oxygen used by microorganisms to decompose organic matter; COD uses a chemical oxidant.")
P1.q(40, "4324494045", "People, Development & Environment",
     "The issue related to 'traditional knowledge societies and their livelihood' is addressed in the National Mission for",
     ["Enhanced Energy Efficiency", "Sustaining the Himalayan Eco-system", "Sustainable Habitat", "A Green India"], 2,
     "Under the NAPCC, the National Mission for Sustaining the Himalayan Ecosystem covers traditional knowledge societies and their livelihood.")
P1.q(41, "4324494046", "Higher Education System",
     "As per the recommendations of National Education Policy, 2020, all stand alone teacher education institutions will be required "
     "to convert into multidisciplinary institutions by :", ["2025", "2030", "2035", "2040"], 2,
     "NEP 2020 requires all stand-alone teacher education institutions to become multidisciplinary institutions by 2030.")
P1.q(42, "4324494047", "Research Aptitude",
     "Journals that prioritize self-interest at the expense of scholarship and are characterized by false or misleading information, "
     "deviation from best editorial/publication practices, lack of transparency and and/or use of aggressive and indiscriminate "
     "solicitation practices, are known as :",
     ["Open access journals", "Proprietary journals", "Professional journals", "Predatory journals"], 4,
     "This is the consensus (Grudniewicz et al., 2019) definition of predatory journals.")
P1.q(43, "4324494048", "Higher Education System", AR_Q, AR, 1,
     "NEP 2020 envisages Research-Intensive Universities that place equal emphasis on teaching and research, so (R) explains (A).",
     items=[["Assertion (A)", "National Education Policy, 2020 (NEP-2020) visualized 'Research-Intensive Universities'."],
            ["Reason (R)", "NEP-2020 envisioned university as a place which lays equal emphasis on teaching and research."]])
P1.q(44, "4324494049", "Higher Education System",
     "Arrange the following senior functionaries of a central university in the correct hierarchal order :\n" + CHOOSE,
     ["A, C, E, D, B", "C, A, E, D, B", "A, C, E, B, D", "B, D, E, C, A"], 3,
     "In a central university the President is Visitor, followed by the Chancellor, the Vice-Chancellor, the Dean of a faculty and the Head of Department.",
     items=[["A", "Visitor"], ["B", "Dean of the faculty"], ["C", "Chancellor"], ["D", "Head of Department"], ["E", "Vice-Chancellor"]])
P1.q(45, "4324494050", "Higher Education System", MATCH,
     ["A-II, B-IV, C-III, D-I", "A-I, B-III, C-II, D-IV", "A-III, B-II, C-IV, D-I", "A-I, B-II, C-III, D-IV"], 3,
     "In the ancient ashram scheme the key follows: Vishnu Sthana taught politics, Vivasta (sun) Sthana taught Jyotish, "
     "Garun Sthana taught travel and transport, and Mahendra (Indra) Sthana taught military education.",
     lists=L("List - I (Department of Ashram)", "List - II (Subject)",
             ["Vishnu Sthana", "Vivasta Sthana", "Garun Sthana", "Mahendra Sthana"],
             ["Military Education", "Jyotish", "Politics", "Travel and Transport"]))
CM = "Comprehension"
P1.q(46, "4324494052", CM, "According to the passage, the ancient equivalent of the assembly line was used in :",
     ["Egypt", "China", "Venice", "Giza"], 3,
     "The passage compares warships floated along Venice's canals, with materials added at each stop, to an assembly line.", group="g2")
P1.q(47, "4324494053", CM, "The passage documents that Egyptions involved in the construction of pyramids had :",
     ["An inventary system to keep record of the stones.", "A plan for what was to be done.",
      "An accounting system to keep the record of money.", "A warehouse system to manage materials."], 2,
     "For the pyramids the passage says someone had to plan what was to be done; inventory, warehouse and accounting systems are attributed to the Venetians.",
     group="g2")
P1.q(48, "4324494054", CM, "According to the passage, persons responsible for the control, organisation and planning have been "
     "directing organised endeavors :", ["Since 1400's", "For 100,000 years", "For Twenty years", "For Thousands of years"], 4,
     "The opening sentence says such organized endeavors have existed for thousands of years.", group="g2")
P1.q(49, "4324494055", CM, "According to the passage, the role of a manager includes all of the following, except :",
     ["Stacking stones for the pyramids", "Planning what is to be done", "Organising people for the pyramids site",
      "Directing the pyramid work force"], 1,
     "Managers planned, organized, led and controlled; stacking stones was the workers' job.", group="g2")
P1.q(50, "4324494056", CM, "The reader learns from the given passage that :",
     ["Management is a recent creation.", "The title of manager is an ancient one.",
      "People directing organised endeavors can be seen down the ages.",
      "The assembly line system was prevalent in China, Egypt and Italy."], 3,
     "The passage shows managers at work from the pyramids to 15th-century Venice, while noting that the title itself may not have existed.",
     group="g2")

# =====================================================================================
# PAPER II (Q51-150)
# =====================================================================================
IRT = "IR Theories, Concepts & Approaches"
HIST = "International History & Chronology"
SEC = "Strategic Studies, Conflict & Security"
UN = "UN, International Organisations & Global Governance"
IFP = "India's Foreign Policy & Bilateral Relations"
SA = "South Asia"
SEA = "Southeast Asia & Indo-Pacific"
WA = "West Asia"
AF = "Africa"
EU = "Europe, Russia & Former Soviet Region"
AM = "Americas"
TB = "Thinkers, Books & Authors"
CID = "Contemporary International Developments"
PT = "Political Theory & Thought"
CP = "Comparative Politics & Political Analysis"

P2.q(51, "4324494057", SA, "What is the name of the military operation conducted by India in Maldives?",
     ["Madad", "Malay", "Cactus", "Vijay"], 3,
     "Operation Cactus (November 1988) was India's military intervention that foiled the coup attempt against President Gayoom in Maldives.")
P2.q(52, "4324494058", SEA, "Which country can you associate with the term 'AUTARKY' ?",
     ["Japan", "Vietnam", "Hong Kong", "North Korea"], 4,
     "North Korea's Juche ideology of self-reliance makes it the classic example of an autarkic (economically self-sufficient, closed) state.")
P2.q(53, "4324494059", IFP,
     "Which of the following think tanks of India hosts the India-Africa Strategic Dialogue (IASD) to serve as a premier platform for "
     "scholars, policy makers, and experts to discuss issues of mutual importance for India and African nations ?",
     ["Centre for Policy Research (CPR)", "India Council of World Affairs (ICWA)",
      "Manohar Parrikar Institute for Defense Studies and Analyses (MP-IDSA)", "Observer Research Foundation (ORF)"], 3,
     "The India-Africa Strategic Dialogue is an annual conference organised by MP-IDSA, New Delhi.")
P2.q(54, "4324494060", CID,
     "Which of the following major aerospace firm has recently agreed to partner with India to jointly design and manufacture "
     "Fifth-Generation fighter jet engines for the indigenous AMCA programme ?",
     ["Airbus", "Dassault Aviation", "Thales", "Safran"], 4,
     "France's Safran is to co-develop the 120 kN engine for the AMCA with DRDO's GTRE.")
P2.q(55, "4324494061", IRT,
     "In terms of scope, how does Area Studies enhance the study of International Relations regarding conflict resolution ?",
     ["By providing universal model applicable to all regions",
      "By prioritizing quantitative economic model over qualitative insights",
      "As a means to justify imperial intervention",
      "Through localised understanding of cultural, historical and social factors influencing global conflicts"], 4,
     "Area studies adds context-specific knowledge of a region's culture, history and society, which universal models miss.")
P2.q(56, "4324494062", IRT, "The core concept of 'Democratic Peace Theory' is :",
     ["Democracies rarely fight with each other", "Democracies always prefer to fight with each other",
      "Democracies fight against military regimes", "Democracies promote capitalism only for the economic development"], 1,
     "Democratic peace theory (Doyle, Russett) holds that liberal democracies rarely, if ever, go to war with one another.")
P2.q(57, "4324494063", WA, "The 'Arab Spring' that began in Tunisia in 2010 was triggered by :",
     ["Military coup", "Assassination of a political leader", "Self immolation of Mohamad Bouazizi", "Direct foreign influence"], 3,
     "The self-immolation of street vendor Mohamed Bouazizi in Sidi Bouzid (December 2010) sparked the Tunisian uprising.")
P2.q(58, "4324494064", TB, "Who among the following is known for his/her contribution in the field of the ethics of war?",
     ["Graham Allison", "Michael Walzer", "Anthony Giddens", "David Held"], 2,
     "Michael Walzer's Just and Unjust Wars (1977) is the leading modern work on the ethics of war.")
P2.q(59, "4324494065", IFP, "Who described the Indian Ocean as \"the Key to the Seven Seas in the 21st Century\" ?",
     ["A.P.J. Abdul Kalam", "Alfred Thayer Mahan", "Jawaharlal Nehru", "Narendra Modi"], 2,
     "The key credits A.P.J. Abdul Kalam, who used this line about the Indian Ocean. The quotation is often attributed to Mahan, "
     "but it is apocryphal and not found in his writings.")
P2.q(60, "4324494066", HIST,
     "The term \"Fifth Column\" was coined by which one of the following persons during the Spanish Civil War (1936-39) ?",
     ["Adolf Hitler", "Emilio Mola", "Franscisco Franco", "Englebert Dolfuss"], 2,
     "Nationalist General Emilio Mola said four columns were marching on Madrid and a 'fifth column' of sympathisers was inside the city.")
P2.q(61, "4324494067", PT, "Kautilya's emphasis on the Mandala Theory relates to :",
     ["Diplomatic economic ties and importance of trade", "Religious tolerance as a tool of foreign policy",
      "Diplomatic alliance based on concentric circle of power", "Maritime Supremacy"], 3,
     "Kautilya's Rajamandala arranges states in concentric circles of enemies and allies around the vijigishu (would-be conqueror).")
P2.q(62, "4324494068", AM, "Which of the following wars is regarded as USA's longest war in the post-WW-II phase ?",
     ["The Vietnam War", "The Gulf War", "The Afghanistan War", "The Cuban Crisis"], 3,
     "The US war in Afghanistan lasted from October 2001 to August 2021, about twenty years.")
P2.q(63, "4324494069", EU, "'The Colour Revolutions' are mostly associated with promoting democracy in :",
     ["East Asia", "Middle East", "Post-Soviet Space", "Africa"], 3,
     "The Rose (Georgia 2003), Orange (Ukraine 2004) and Tulip (Kyrgyzstan 2005) revolutions took place in the post-Soviet space.")
P2.q(64, "4324494070", AM,
     "The 'Dirty War' (1976-1983), involving disappearances and state terrerism took place in which of the following country ?",
     ["Chile", "Mexico", "Argentina", "Colombia"], 3,
     "Argentina's military junta waged the 'Dirty War' from 1976 to 1983, during which thousands of people 'disappeared'.")
P2.q(65, "4324494071", EU, "What does 'Near Abroad' refers to in the context of Russian Foreign Policy ?",
     ["Indo - Russian ties", "Former Soviet Republics and neighboring countries with historical ties",
      "All countries of European Union", "Countries dependent on Russia economically"], 2,
     "'Near abroad' (blizhneye zarubezhye) means the former Soviet republics that Russia treats as its sphere of special interest.")
P2.q(66, "4324494072", SEA, "Which among the following became the first new Sovereign State of the 21st century?",
     ["Tuvalu", "East Timor", "Benin", "Guam"], 2,
     "Timor-Leste (East Timor) became independent on 20 May 2002, the first new sovereign state of the 21st century.")
P2.q(67, "4324494073", CID,
     "As per the Statistical Review of World Energy Report 2025, what is India's rank in global biofuel consumption as of 2024 ?",
     ["First", "Second", "Third", "Fourth"], 3,
     "The key gives Fourth: India's biofuel use has risen fast with ethanol blending, but it ranks behind the US, Brazil and Indonesia.")
P2.q(68, "4324494074", AM, "Who was the US President during 'Iran Hostage Crisis' ?",
     ["Lyndon B. Johnson", "Jimmy Carter", "Ronald Reagan", "Gerald Ford"], 2,
     "The 444-day hostage crisis (Nov 1979 - Jan 1981) occurred under Jimmy Carter; the hostages were freed minutes after Reagan's inauguration.")
P2.q(69, "4324494075", IRT, "Raymond Aron is widely regarded as the exponent of which of the following theories?",
     ["Post - structuralist theory", "Classical realist theory", "Neo-classical realist theory", "Critical theory"], 2,
     "Raymond Aron (Peace and War, 1962) is a leading figure of classical realism.")
P2.q(70, "4324494076", AM, "In which year the US replaced NAFTA with United States - Maxico - Canada Agreement (USMCA) ?",
     ["2018", "2019", "2020", "2021"], 3,
     "The USMCA was signed in 2018 but replaced NAFTA when it entered into force on 1 July 2020.")
P2.q(71, "4324494077", CP, "The term 'Third Wave of Democratization' was coined by :",
     ["Samuel Huntington", "Robert Keohane", "Joseph Nye", "John Mearsheimer"], 1,
     "Samuel Huntington, The Third Wave: Democratization in the Late Twentieth Century (1991).")
P2.q(72, "4324494078", CID, "Which one of the following countries co-chaired with France the third Global AI Summit held in February 2025 ?",
     ["Germany", "Japan", "China", "India"], 4,
     "The AI Action Summit in Paris (February 2025) was co-chaired by France and India.")
P2.q(73, "4324494079", SEA, "The word 'Stolen Generations' in the context of indigenous politics is used for which countries' indigenous people ?",
     ["Myanmar", "Australia", "Nigeria", "Canada"], 2,
     "'Stolen Generations' refers to Aboriginal and Torres Strait Islander children forcibly removed from their families in Australia.")
P2.q(74, "4324494080", IFP, "India's Multi-Model Transit Project (Kaladan) is associated to which one of the following countries?",
     ["Bangladesh", "Myanmar", "China", "Bhutan"], 2,
     "The Kaladan Multi-Modal Transit Transport Project links Kolkata to Sittwe port and Mizoram via Myanmar.")
P2.q(75, "4324494081", IFP, "In which of the following countries India engaged itself with the construction of parliament building?",
     ["Sri Lanka", "South Sudan", "Iraq", "Afghanistan"], 4,
     "India built Afghanistan's new Parliament building in Kabul, inaugurated in December 2015.")
P2.q(76, "4324494082", IFP,
     "Which one of the operations launched by India in June 2025 evacuated over 4,400 Indian nationals from Iran and Israel due to the "
     "conflict in the West Asia ?", ["Operation Ganga", "Operation Sindhu", "Operation Ajay", "Operation Brahma"], 2,
     "Operation Sindhu (June 2025) evacuated Indians from Iran and Israel; Ganga was Ukraine (2022) and Ajay was Israel (2023).")
P2.q(77, "4324494083", SEC,
     "Carl Von Clausewitz developed two trinities to describe the nature of war. A primary one includes passion, chance and reason while "
     "the secondary includes :",
     ["Political leadership, armed forces and people", "Civil Society, NGOs and MNCs", "Anger, rivalry and power",
      "Ethnic conflict, terrorism and violence"], 1,
     "Clausewitz's secondary trinity maps the primary one onto the people (passion), the army and commander (chance) and the government (reason).")
P2.q(78, "4324494084", IRT, "Robert Cox's paradigm of production in critical theory examines :",
     ["Rationality in human communication", "Economic patterns and social-political relationships",
      "Gender and racial recognition struggles", "Military deterrence strategy"], 2,
     "Cox (Production, Power and World Order) studies how social relations of production shape state forms and world order.")
P2.q(79, "4324494085", IFP, "What is the primary objective of India's Connect Central Asia policy launched in 2012 ?",
     ["Energy security and regional connectivity", "Establishing free trade agreements only", "Military alliance",
      "Space co-operation only"], 1,
     "The Connect Central Asia policy (Bishkek, 2012) aimed at closer political, economic, energy and connectivity ties with Central Asia.")
P2.q(80, "4324494086", SEC, "The idea 'securitize the environment' is associated with which of the following set of scholars ?",
     ["C.J. Aurther and Andrew Gamble", "Gayatri Spivak and Geeta Chawdhry", "Anthony Giddens and Robert Cox",
      "Barry Burzan, Ole Weaver and Jap de Wilde"], 4,
     "Securitization theory, including the environmental sector, comes from the Copenhagen School: Buzan, Waever and de Wilde (1998).")
P2.q(81, "4324494087", SEC, "'Golden Dome' is a proposed missile defence programme of which country ?",
     ["Japan", "United States of America", "India", "Iran"], 2,
     "Golden Dome is the US missile defence shield announced by President Trump in 2025.")
P2.q(82, "4324494088", HIST, "The idea of 'limited sovereignty' was associated with which of the following doctrines of the Cold War?",
     ["Molotov Doctrine", "Truman Doctrine", "Brezhnev Doctrine", "Gorbachev Doctrine"], 3,
     "The Brezhnev Doctrine (1968, after Czechoslovakia) asserted the limited sovereignty of socialist states.")
P2.q(83, "4324494089", SEC, "'Jus ad bellum' and 'Jus in bello' refer to :",
     ["The social construction of the reality", "Theory of economic aid", "The laws of war", "Theory of social Justice"], 3,
     "Jus ad bellum covers the right to go to war and jus in bello the conduct of war; both are part of just war theory and the law of war.")
P2.q(84, "4324494090", AM, "China's Belt and Road Initiative (BRI) was joined by which South American country in May 2025?",
     ["Colombia", "Chile", "Brazil", "Argentina"], 1,
     "Colombia signed up to the BRI during President Petro's visit to Beijing in May 2025.")
P2.q(85, "4324494091", AF, "Arab Maghreb Union (UMA) is a regional organization of :",
     ["Asia", "Africa", "Asia-Pacific", "Latin America"], 2,
     "The Arab Maghreb Union (1989) groups Algeria, Libya, Mauritania, Morocco and Tunisia in North Africa.")
P2.q(86, "4324494092", TB, "The psychological consequences of racism on the colonized were deeply studied by whom ?",
     ["Frantz Fanon", "Kwame Nkruma", "Howard Handelman", "Joseph Conrad"], 1,
     "Frantz Fanon, a psychiatrist, analysed the psychology of colonial racism in Black Skin, White Masks and The Wretched of the Earth.")
P2.q(87, "4324494093", IRT, "'Thucydides Trap' refers to a heightened sense of conflict between which of the two countries named below?",
     ["Vietnam and China", "Philippines and China", "Greece and Italy", "The USA and China"], 4,
     "Graham Allison used the 'Thucydides Trap' for the danger of war between a rising China and the established USA.")
P2.q(88, "4324494094", EU, "Which of the following pipelines connects Russia to the Western Europe ?",
     ["Blue Stream", "Druzba", "White Stream", "Nord Stream"], 4,
     "Nord Stream runs under the Baltic Sea from Russia to Germany; Blue Stream goes to Turkey and Druzba is an oil pipeline to Central Europe.")
P2.q(89, "4324494095", SA, "Who among the following made to present original Lahore Resolution 1940 (later known as Pakistan Resolution) ?",
     ["Muhammad Ali Jinnah", "Liaquat Ali", "A. K. Fazlul Haque", "Mohammad Iqbal"], 3,
     "A.K. Fazlul Haq, Premier of Bengal, moved the Lahore Resolution at the Muslim League session on 23 March 1940.")
P2.q(90, "4324494096", IFP, "What is the official status of Indian Government on Indus Water Treaty after the Pahalgam Attack as on November 2025 ?",
     ["The treaty is suspended", "The treaty is terminated", "The treaty is held in abeyance", "The treaty is functional"], 3,
     "After the April 2025 Pahalgam attack India officially placed the Indus Waters Treaty 'in abeyance'.")
P2.q(91, "4324494097", IRT, AR_Q, AR, 2,
     "Both are correct. But the Assertion concerns non-Western IR's own aim of drawing on local histories, which the Reason, about constructivism "
     "acting as a bridge, does not explain.",
     items=[["Assertion (A)", "Non-Western approaches seek to integrate local histories and philosophies into International Relations theory to "
                              "challenge Western parochialism."],
            ["Reason (R)", "Constructivism provides a bridge for Non-Western perspectives by emphasizing culture and identity, though it remains "
                           "largely West centric."]])
P2.q(92, "4324494098", IFP, AR_Q, AR, 4,
     "The key holds (A) false and (R) true. INDRA aims to improve interoperability against common maritime threats, but the phases described "
     "are wrong: recent INDRA Navy editions held the harbour phase at Chennai or Visakhapatnam, not Mumbai.",
     items=[["Assertion (A)", "India - Russia bilateral naval exercise INDRA was held in two phases-Harbour phase at Mumbai and Sea Phase in the Bay of Bengal."],
            ["Reason (R)", "Exercise INDRA was done to enhance inter-operability towards countering common maritime threats."]])
P2.q(93, "4324494099", HIST, AR_Q, AR, 1,
     "The League's failure to stop Axis aggression (Manchuria, Abyssinia, Rhineland) discredited interwar idealism, so (R) explains (A).",
     items=[["Assertion (A)", "The Inter War Period (1919-1939) is often called the failure of idealism."],
            ["Reason (R)", "The League of Nations could not prevent aggression by 'Axis Powers'."]])
P2.q(94, "4324494100", IRT, AR_Q, AR, 3,
     "Liberal theory (e.g. Moravcsik) does centre domestic actors and preferences, but liberals do not hold that the international structure is "
     "irrelevant; neoliberal institutionalists in particular stress it.",
     items=[["Assertion (A)", "Liberal theory foregrounds the role of domestic actors and institutions in shaping state preference."],
            ["Reason (R)", "Liberals argue that the structure of international system is irrelevant for understanding state behaviour."]])
P2.q(95, "4324494101", SA, AR_Q, AR, 3,
     "Nasheed was ousted from the presidency in February 2012. He led the secular, pro-democracy MDP and was not linked to religious "
     "extremists; Islamist groups opposed him.",
     items=[["Assertion (A)", "Md. Nasheed, the former President of Maldives, was dismissed from his position in 2012."],
            ["Reason (R)", "Md. Nasheed was associated with religious extremist groups in Maldives."]])
P2.q(96, "4324494102", EU, AR_Q, AR, 3,
     "Economic globalization is widely linked to the populist backlash in Europe. But the Reason is false: globalization is associated with "
     "widening inequality and sharper class tensions, which fuel populism.",
     items=[["Assertion (A)", "Economic globalization led to the rise of populism in parts of Europe."],
            ["Reason (R)", "Economic globalization has narrowed inequalities in the developing world and busted the frictious relations between social classes."]])
P2.q(97, "4324494103", IFP, AR_Q, AR, 3,
     "India does follow multi-alignment while keeping strategic autonomy. But this continues the core aim of non-alignment (autonomy of "
     "decision) rather than departing from it, so (R) is not correct.",
     items=[["Assertion (A)", "India has adopted an independent and multi-aligned foreign policy, while maintaining its strategic autonomy."],
            ["Reason (R)", "This is a departure from India's Non-Alignment Policy."]])
P2.q(98, "4324494104", PT, AR_Q, AR, 3,
     "Hobbes describes humans driven by appetites and a 'perpetual and restless desire of power after power'. But private property does not "
     "exist in his state of nature (there is 'no mine and thine'), and protecting property is Locke's argument.",
     items=[["Assertion (A)", "Thomas Hobbes argued that in the state of nature, human beings seek out pleasure and human nature is seeks 'power after power'."],
            ["Reason (R)", "Hobbes introduced the concept of private property in the state of nature and asserts that the state is created to safeguard "
                           "the private property of individuals."]])
P2.q(99, "4324494105", SEC, AR_Q, AR, 3,
     "The key accepts both and treats (R) as the explanation: India's 2003 doctrine pairs No First Use with deterrence through assured, "
     "credible retaliation, so NFU rests on the threat of retaliation.",
     items=[["Assertion (A)", "India's nuclear doctrine is based on \"No First Use\" policy."],
            ["Reason (R)", "India aims to deter adversaries by threatening Credible Minimum Retaliation."]])
P2.q(100, "4324494106", UN, AR_Q, AR, 1,
     "The key treats both as correct but (R) as not the explanation: UNCLOS's gaps on ecosystem-based conservation are one example, "
     "not the reason why global-commons governance as a whole is fragmented.",
     items=[["Assertion (A)", "The governance frameworks for global commons are complex and fractured, posing challenges to the environmental sustainability."],
            ["Reason (R)", "Conventions like UNCLOS do not fully incorporate modern conservation principles such as the ecosystem approach and marine protected areas."]])
P2.q(101, "4324494107", HIST,
     "Arrange the following nuclear tests chronologically in an ascending order (from oldest to latest).\n" + CHOOSE,
     ["A, B, E, D, C", "D, C, A, B, E", "D, A, E, B, C", "D, C, B, A, E"], 4,
     "US atomic test 1945, Soviet thermonuclear 1953/55, UK thermonuclear 1957, French atomic 1960, Chinese atomic 1964.",
     items=[["A", "France conducted its first atomic test"], ["B", "UK conducted its first thermonuclear test"],
            ["C", "The Soviet Union conducted it first thermonuclear test"], ["D", "The US conducted it first atomic test"],
            ["E", "China conducted its first atomic test"]])
P2.q(102, "4324494108", TB,
     "Arrange the following books written by Hans J. Morgenthau in the ascending chronology (from oldest to latest) of their publication.\n" + CHOOSE,
     ["C, B, A, D", "B, C, D, A", "A, B, C, D", "D, C, B, A"], 2,
     "Scientific Man Versus Power Politics (1946), Politics among Nations (1948), In Defense of the National Interest (1951), "
     "The Decline of Democratic Politics (1962).",
     items=[["A", "The Decline of Democratic Politics"], ["B", "Scientific Man Versus Power Politics"],
            ["C", "Politics among Nations : The Struggle for Power and Peace"], ["D", "In Defense of the National Interest"]])
P2.q(103, "4324494109", SEC,
     "Starting from lower to higher, arrange the following countries in terms of their annual military expenditure.\n" + CHOOSE,
     ["A, B, C, D, E", "E, D, C, B, A", "B, A, D, C, E", "C, B, D, A, E"], 1,
     "SIPRI 2024 estimates: Brazil about $21 bn, Australia about $34 bn, Japan about $55 bn, Saudi Arabia about $80 bn, India about $86 bn.",
     items=[["A", "Brazil"], ["B", "Australia"], ["C", "Japan"], ["D", "Saudi Arabia"], ["E", "India"]])
P2.q(104, "4324494110", HIST, "Arrange the following major events in the correct ascending sequences :\n" + CHOOSE,
     ["A, B, D, C, E", "B, C, D, A, E", "B, C, D, E, A", "C, D, E, B, A"], 2,
     "End of the Cold War (1989-91), Maastricht Treaty (1992), China joins WTO (2001), US invasion of Iraq (2003), Arab Spring (2010-11).",
     items=[["A", "The US second invasion of Iraq"], ["B", "End of the Cold War"], ["C", "Maastricht Treaty"],
            ["D", "China's admission to WTO"], ["E", "Arab Spring"]])
P2.q(105, "4324494111", SA, "Arrange the following languages in ascending order of their speakers in Pakistan :\n" + CHOOSE,
     ["A, C, D, E, B", "D, C, E, A, B", "C, D, A, B, E", "D, C, A, E, B"], 2,
     "NTA dropped this question. The ascending order (Hindko, Balochi, Saraiki, Sindhi, Pashto = B, A, E, C, D) is not among the options; "
     "option 2 gives the descending order.",
     items=[["A", "Balochi"], ["B", "Hindko"], ["C", "Sindhi"], ["D", "Pashto"], ["E", "Siraiki"]])
P2.q(106, "4324494112", SEC, "Arrange the following disarmament treaties/conventions in ascending order :\n" + CHOOSE,
     ["D, A, C, E, B", "C, D, B, E, A", "A, C, E, D, B", "E, C, B, D, A"], 4,
     "BWC (1972), CCW (1980), CWC (1993), Ottawa Mine Ban Convention (1997), Arms Trade Treaty (2013).",
     items=[["A", "Arms Trade Treaty"], ["B", "Chemical Weapon Conventions"], ["C", "Certain Conventional Weapon"],
            ["D", "Anti - Personal Landmine Convention"], ["E", "Biological Weapon Convention"]])
P2.q(107, "4324494113", IFP, "Arrange the following US pacts/deals with India in a descending order of their comencement :\n" + CHOOSE,
     ["E, C, D, B, A", "B, D, C, E, A", "B, C, D, A, E", "D, B, C, A, E"], 2,
     "Latest first: COMPACT (2025), BECA (2020), ISA (2019), COMCASA (2018), LEMOA (2016).",
     items=[["A", "Logistics Exchange Memorandum of Agreement (LEMOA)"],
            ["B", "US-India Catalyzing-opportunities for Military Partnership, Accelerated Commerce and Technology (COMPACT)"],
            ["C", "Industrial Security Agreement (ISA)"], ["D", "Basic Exchange and Cooperation Agreement (BECA)"],
            ["E", "Communications Compatibility and Security Agreement (COMCASA)"]])
P2.q(108, "4324494114", TB, "Arrange the following books in an ascending order of their years of publication.\n" + CHOOSE,
     ["E, A, C, D, B", "A, E, B, D, C", "B, C, D, E, A", "E, A, B, D, C"], 4,
     "The Prince (1513/1532), Leviathan (1651), Two Treatises (1689), Discourse on Inequality (1755), On Liberty (1859).",
     items=[["A", "Leviathan"], ["B", "Two Treatise on Government"], ["C", "On Liberty"],
            ["D", "Discourse on the Origin of Inequality of Mankind"], ["E", "The Prince"]])
P2.q(109, "4324494115", UN, "Arrange the following developments related to the UN in ascending order :\n" + CHOOSE,
     ["E, C, A, B, D", "E, C, B, D, A", "C, E, D, B, A", "C, E, B, D, A"], 3,
     "Mexico City women's conference (1975), World Summit for Children (1990), ICC established (2002), Peacebuilding Commission (2005), SDGs (2015).",
     items=[["A", "General Assembly adopts the Sustainable Development Goals (SDG)"], ["B", "UN Peacekeeping Commission is established"],
            ["C", "First UN Conference on Women in Mexico City"], ["D", "Establishment of International Criminal Court (ICC)"],
            ["E", "UNICEF convenes the World Summit for Children"]])
P2.q(110, "4324494116", IRT,
     "Arrange the following concepts in an ascending order as they attained prominance in International Relations :\n" + CHOOSE,
     ["A, B, C, E, D", "A, C, B, D, E", "E, A, D, B, C", "D, E, A, B, C"], 2,
     "Power politics (classical realism), then hard power, soft power (Nye, 1990), smart power (2000s) and fast power (Modi, 2014).",
     items=[["A", "Power Politics"], ["B", "Soft Power"], ["C", "Hard Power"], ["D", "Smart Power"], ["E", "Fast Power"]])
P2.q(111, "4324494117", HIST,
     "Arrange in an ascending order the following key events related to the emergence of modern state system:\n" + CHOOSE,
     ["A, B, E, D, C", "B, A, D, C, E", "D, C, A, B, E", "A, D, B, E, C"], 2,
     "Thirty Years War (1618-48), Peace of Westphalia (1648), Napoleonic Wars (1803-15), Congress of Vienna (1814-15), Great Depression (1929).",
     items=[["A", "Treaty of Westphalia"], ["B", "Thirty Years War"], ["C", "Congress of Vienna"], ["D", "Napoleonic War"], ["E", "Great Depression"]])
P2.q(112, "4324494118", AF, "Arrange the following economic grouping in an ascending order of their formation.\n" + CHOOSE,
     ["A, B, C, D, E", "B, A, D, E, C", "E, B, A, D, C", "D, C, B, A, E"], 1,
     "OAU (1963), ECOWAS (1975), Sirte Declaration (1999), NEPAD (2001), AfCFTA agreement (2018).",
     items=[["A", "OAU formation"], ["B", "ECOWAS"], ["C", "The Sirte Declaration"], ["D", "NEPAD Initiative"], ["E", "Continental Free Trade Area (CFTA)"]])
P2.q(113, "4324494119", WA, "Arrange the West Asian events chronologically in ascending order :\n" + CHOOSE,
     ["A, B, E, D, C", "C, D, A, B, E", "E, B, A, D, C", "D, C, B, A, E"], 4,
     "Balfour Declaration (1917), State of Israel (1948), Camp David Accords (1978), Oslo Accord (1993), Abraham Accords (2020).",
     items=[["A", "OSLO Accord"], ["B", "Camp David Accord"], ["C", "Establishment of the State of Israel"], ["D", "Balfour Declaration"], ["E", "Abraham Accord"]])
P2.q(114, "4324494120", AM,
     "Arrange the following US trade partners in a descending order of their total trade in goods in US billion Dollar in the Year 2024.\n" + CHOOSE,
     ["B, A, C, D, E", "A, B, C, D, E", "A, C, D, E, B", "E, D, C, B, A"], 3,
     "The key ranks the EU first and China last (A, C, D, E, B): in 2024 the EU was the largest goods partner, while China fell behind "
     "Mexico and Canada as US-China trade declined.",
     items=[["A", "EU"], ["B", "China"], ["C", "ASEAN"], ["D", "Mexico"], ["E", "Canada"]])
P2.q(115, "4324494121", EU,
     "Arrange the following Eurasian organizations from year of establishment in an ascending order :\n" + CHOOSE,
     ["A, B, C, D, E", "C, B, D, E, A", "C, A, E, B, D", "E, D, C, B, A"], 3,
     "CIS (1991), Eurasian Economic Community (2000), SCO (2001), Eurasian Customs Union (2010), Eurasian Economic Union (2015).",
     items=[["A", "Eurasian Economic Community"], ["B", "Eurasian Custom Union"], ["C", "Commonwealth of Independent States"],
            ["D", "Eurasian Economic Union"], ["E", "Shanghai Cooperation Organization"]])
P2.q(116, "4324494122", TB, "Which of the following combinations are correct?\n" + CHOOSE,
     ["A, B, C Only", "A, C, D Only", "B, D, E Only", "A, C, E Only"], 2,
     "Marx (class struggle), Carr (power politics) and Wilson (Fourteen Points) are correct. The behavioural revolution was not led by "
     "Colin Powell, and Kant is linked to liberal and democratic peace ideas, not neo-liberalism.",
     items=[["A", "Karl Marx argued that history evolved through class struggle."], ["B", "Behavioural Revolution was pioneered by Colin Powell."],
            ["C", "E.H. Carr emphasized on power politics."], ["D", "Woodrow Wilson was the author of the 'Fourteen Points'."],
            ["E", "Immanuel Kant is associated with Neo-liberalism."]])
P2.q(117, "4324494123", UN, "Which of the following are the elements of global governance ?\n" + CHOOSE,
     ["A, B, C Only", "A, C, D Only", "B, C, D, E Only", "A, B, C, D Only"], 4,
     "Global governance combines international organizations and law, transnational frameworks, global civil society and shared norms; "
     "unilateral US programmes are not an element.",
     items=[["A", "International Organization and Law"], ["B", "Transnational Organization and Framework"], ["C", "Global Civil Society"],
            ["D", "Shared Normative Principles"], ["E", "US Programms for democracy and humanitarian interventions"]])
P2.q(118, "4324494124", SEA, "Shinzo Abe, the former Japanese Prime Minister launched the Policy of 'Free and Open Indo-Pacific (FOIP)' for :\n" + CHOOSE,
     ["C, D Only", "A, B Only", "B, C Only", "D, E Only"], 2,
     "Abe's FOIP (2016) stresses peace and stability, the rule of law, freedom of navigation and free trade; it was not framed as countering the USA.",
     items=[["A", "Keeping commitment to peace and stability."], ["B", "Promotion and establishment of the rule of law, freedom of navigation and free trade."],
            ["C", "Enhancing its economic supremacy in the Indo-Pacific Region."], ["D", "Countering the USA."],
            ["E", "Strengthening its defense cooperation with the Indo-Pacific nations."]])
P2.q(119, "4324494125", UN, "Which of the following statements are correct about the New International Economic Order (NIEO) ?\n" + CHOOSE,
     ["A, B, C Only", "A, C, D, E Only", "B, C, D, E Only", "B, C, D Only"], 1,
     "The NIEO Declaration came at the UNGA Sixth Special Session (1974), pushed by NAM and the G-77, to restructure the economy for the Third World. "
     "It was adopted by the General Assembly but was opposed by the major economic powers.",
     items=[["A", "It was a twenty five points menifesto presented to a special session of the UN General Assembly in 1974"],
            ["B", "It was presented by NAM (Non-Aligned Movement) and G-77"],
            ["C", "It aimed to restructure the global economy in favour of the Third World countries"],
            ["D", "It was not adopted by the UN General Assembly"], ["E", "It was backed by the major economic powers"]])
P2.q(120, "4324494126", IRT, "Alexander Wendt's constructivist conception of social structure is :\n" + CHOOSE,
     ["A, B, C Only", "A, C, D Only", "B, C, D Only", "A, B, C, D"], 1,
     "Wendt: social structures have three elements (shared knowledge, material resources, practices) and are partly defined by shared "
     "understandings that make relations cooperative or conflictual. A security dilemma is a structure of shared knowledge in which states "
     "DISTRUST each other, so D is wrong.",
     items=[["A", "Social structures have three elements : shared knowledge, material resources and practices."],
            ["B", "Social structures are defined, in part, by shared understanding, expectations, or knowledge."],
            ["C", "Shared knowledge, expectations and practices constitute the nature of states' relationship, whether cooperative or conflictuals."],
            ["D", "A 'security dilemma' is a social structure not composed of shared knowledge in which states trust one another."]])
P2.q(121, "4324494127", SEC, "Consider the following statements about non-traditional security threats :\n" + CHOOSE,
     ["A and C Only", "A and E Only", "B and D Only", "A and B Only"], 1,
     "Food, health and cyber security are non-traditional concerns. Nuclear doctrine and territorial security are traditional, and gender "
     "security does fall under non-traditional security.",
     items=[["A", "Food and health security is a part of non-traditional security concern."],
            ["B", "Nuclear doctrine is about a non-traditional security concern."],
            ["C", "Cyber security is characterized as a non-traditional security threats."],
            ["D", "Gender security does not fall under non-traditional security threats."],
            ["E", "Territorial security is a non traditional security threats."]])
P2.q(122, "4324494128", SEC, "Which among the following are methods of conflict resolution ?\n" + CHOOSE,
     ["A, B, C, E Only", "B, C, D Only", "A, B, D Only", "A, B, C, D, E"], 3,
     "Negotiation, mediation and arbitration resolve conflicts; escalation and isolation do not.",
     items=[["A", "Negotiation"], ["B", "Mediation"], ["C", "Escalation"], ["D", "Arbitration"], ["E", "Isolation"]])
P2.q(123, "4324494129", SA, "Which of the following statements are correct :\n" + CHOOSE,
     ["A, C, D Only", "C, D, E Only", "A, B, E Only", "A, B, C, E only"], 4,
     "The 1956 Constitution created an Islamic Republic with a repugnancy clause and a Muslim head of state. The 1962 Ayub text changed the "
     "Quran-and-Sunnah wording, and Bhutto's 1974 amendment declared Ahmadis non-Muslim. Islam became the state religion only in 1973, not "
     "by Ayub's First Amendment.",
     items=[["A", "First Constitution of Pakistan declared the State to be an Islamic republic where no law repugnant to Quran and Sunnah would not be enacted."],
            ["B", "According to this Constitution, Head of the State has to be a Muslim but the Speaker of the Assembly need not be a Muslim."],
            ["C", "Under Ayub Khan, the words \"in accordance with the Holy Quran and Sunnah were substituted with in accordance with the "
                  "fundamental principles and basic concepts of Islam."],
            ["D", "In the First Amendment of the Constitution under Ayub Khan, Islam was declared the official religion of the State."],
            ["E", "Z.A. Bhutto declared the Ahmedi Sect of Islam Non - Muslim."]])
P2.q(124, "4324494130", IRT, "The Neo-Marxist view of globalization is :\n" + CHOOSE,
     ["A, B, E Only", "A, B, C, E Only", "A, C, D, E Only", "A, B, C, D Only"], 4,
     "Neo-Marxists see globalization as intensified interdependence that builds a global economy unevenly and hierarchically, with power "
     "concentrated in the leading industrial states, which remain important regulators.",
     items=[["A", "Economic globalization is both 'intensified interdependence' and the creation of a global economy."],
            ["B", "Nation states remain important regulators of globalization."],
            ["C", "Economic globalization is an uneven, hierarchical process ."],
            ["D", "Economic power is increasingly concentrated in leading industrialised countries."],
            ["E", "Nation states are not loosing power over the economy."]])
P2.q(125, "4324494131", EU, "Consider the following correct statement regarding Political Parties of Europe :\n" + CHOOSE,
     ["C and D Only", "A and B Only", "B and D Only", "A and D Only"], 1,
     "The SNP is active in the UK, and Attlee's Labour government granted Indian independence in 1947. Starmer leads Labour, and Sinn Féin is Irish.",
     items=[["A", "Keir Starmer, the British PM, is associated with the Conservative Party."], ["B", "Sinn Fein is a political party of Spain."],
            ["C", "Scottish National Party is active in the U.K."], ["D", "The Labour Party Government in Britain granted independence to India."]])
P2.q(126, "4324494132", WA, MATCH,
     ["A-I, B-II, C-III, D-IV", "A-II, B-III, C-IV, D-I", "A-I, B-III, C-II, D-IV", "A-III, B-IV, C-I, D-II"], 1,
     "Mahdi Army (Muqtada al-Sadr) in Iraq; Hezbollah in Lebanon; Jamaat-ul-Mujahideen Bangladesh (JMB); Arakan Army in Myanmar.",
     lists=L("List - I (Origin / Country)", "List - II (Radical Group)", ["Iraq", "Lebanon", "Bangladesh", "Myanmar"],
             ["Mahdi Army", "Hezbollah", "JMB", "Arakan Army"]))
P2.q(127, "4324494133", SEC, MATCH,
     ["A-III, B-I, C-II, D-IV", "A-I, B-II, C-III, D-IV", "A-IV, B-III, C-I, D-II", "A-II, B-I, C-IV, D-III"], 1,
     "Flexible response means a proportional, varied response; massive retaliation threatens an overwhelming counter-strike; SDI was a "
     "space-based missile defence plan; deterrence prevents war through fear of retaliation.",
     lists=L("List - I (Doctrine)", "List - II (Feature)",
             ["Flexible Response", "Massive Retaliation", "Strategic Defense Initiative (SDI)", "Deterrance"],
             ["Threat of overwhelming counter strike", "Space - based missile defense plan", "Proportional and varried response",
              "Prevention of war by fear of retaliation"]))
P2.q(128, "4324494134", HIST, MATCH,
     ["A-II, B-III, C-I, D-IV", "A-II, B-III, C-IV, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-IV, C-III, D-I"], 3,
     "Great Depression 1929, Asian Financial Crisis 1997, dot-com crash 2000, US sub-prime crisis 2007.",
     lists=L("List - I (Economic Crisis)", "List - II (Year of Beginning)",
             ["Great Depression", "The Asian Financial Crisis", "The Dot-Com Crisis", "The US Sub-prime Crisis"],
             ["2000", "1929", "2007", "1997"]))
P2.q(129, "4324494135", UN, MATCH,
     ["A-III, B-II, C-I, D-IV", "A-II, B-I, C-III, D-IV", "A-I, B-IV, C-II, D-III", "A-IV, B-III, C-I, D-II"], 1,
     "ASEAN 1967, SAARC 1985, BIMSTEC 1997, Mekong-Ganga Cooperation 2000.",
     lists=L("List - I (Organization)", "List - II (Year of Establishment)",
             ["ASEAN", "SAARC", "BIMSTEC", "Mekong - Ganga Cooperation"], ["1997", "1985", "1967", "2000"]))
P2.q(130, "4324494136", IRT, MATCH,
     ["A-II, B-III, C-I, D-IV", "A-III, B-II, C-IV, D-I", "A-I, B-IV, C-II, D-III", "A-IV, B-I, C-III, D-II"], 1,
     "Realism - Morgenthau; liberalism - Keohane; Marxist world-systems theory - Wallerstein; critical theory - Habermas (Frankfurt School).",
     lists=L("List - I (Theory of IR)", "List - II (Thinkers)",
             ["Realism", "Liberalism", "Marxist Theory of IR", "Critical Theory"],
             ["Immanuel Wallerstein", "Hans. J. Morgenthau", "Robert Keohane", "Jurgen Habermas"]))
P2.q(131, "4324494137", IRT, MATCH,
     ["A-III, B-II, C-I, D-IV", "A-IV, B-III, C-II, D-I", "A-III, B-I, C-II, D-IV", "A-I, B-II, C-III, D-IV"], 2,
     "Jackson and Sørensen's four strands: sociological (cross-border flows, common values), interdependence (transactions stimulate "
     "co-operation), institutional (institutions and regimes), republican (liberal democracies at peace with each other).",
     lists=L("List - I (Model/Concept)", "List - II (Ideas)",
             ["Sociological Liberalism", "Interdependence Liberalism", "Institutional Liberalism", "Republican Liberalism"],
             ["Liberal democracies living in peace with each other", "International institutions, regimes",
              "Transactions stimulate co-operation", "Cross-border flows, common values"]))
P2.q(132, "4324494138", EU, MATCH,
     ["A-I, B-II, C-III, D-IV", "A-II, B-I, C-III, D-IV", "A-II, B-I, C-IV, D-III", "A-IV, B-III, C-II, D-I"], 2,
     "Tito died in 1980; Milosevic revoked Kosovo's autonomy in 1989; Kosovo declared independence in 2008; Tito broke with Stalin in 1948.",
     lists=L("List - I (Events)", "List - II (Year)",
             ["Death of Josip Broz Tito", "Milosevic ends Kosovo's antonomy", "Kosovo declares independence", "Tito breaks with the Soviet Union"],
             ["1989", "1980", "2008", "1948"]))
P2.q(133, "4324494139", TB, MATCH,
     ["A-III, B-I, C-IV, D-II", "A-III, B-II, C-IV, D-I", "A-I, B-III, C-II, D-IV", "A-IV, B-I, C-III, D-II"], 1,
     "Time-space compression - David Harvey; deterritorialization - J.A. Scholte; McDonaldization - George Ritzer; McWorld - Benjamin Barber.",
     lists=L("List - I (Terms)", "List - II (Coined by)",
             ["Time/Space Compression", "Deterritorialization", "Mc Donaldization", "Mc World"],
             ["J. A. Scholte", "Benjamin Barber", "David Harvey", "George Ritzer"]))
P2.q(134, "4324494140", SA, MATCH,
     ["A-IV, B-I, C-II, D-III", "A-I, B-II, C-IV, D-III", "A-IV, B-I, C-III, D-II", "A-I, B-IV, C-III, D-II"], 3,
     "Hambantota (Sri Lanka) is on the Indian Ocean, Gwadar on the Arabian Sea, Sittwe on the Bay of Bengal and Odesa on the Black Sea.",
     lists=L("List - I (Port)", "List - II (Sea)", ["Hambantota", "Gwadar", "Sittwe", "Odesa"],
             ["Arabian Sea", "Black Sea", "Bay of Bengal", "Indian Ocean"]))
P2.q(135, "4324494141", IRT, MATCH,
     ["A-IV, B-I, C-II, D-III", "A-I, B-IV, C-II, D-III", "A-IV, B-I, C-III, D-II", "A-I, B-II, C-IV, D-III"], 1,
     "First debate: utopian liberalism vs realism; second: traditionalism vs behaviouralism; third: neo-realism, neo-liberalism and "
     "neo-Marxism (inter-paradigm); fourth: established traditions vs post-positivist alternatives.",
     lists=L("List - I (Major Debates)", "List - II (IR Theory)",
             ["The First debate of IR", "The Second debate of IR", "The Third debate of IR", "The Fourth debate of IR"],
             ["Traditional approaches and Behaviouralism", "Neo-realism/Neo - liberalism/Neo-Marxism",
              "Established tradition and post positivist alternatives", "Utopian liberalism and realism"]))
P2.q(136, "4324494142", IRT, MATCH,
     ["A-I, B-II, C-III, D-IV", "A-IV, B-III, C-II, D-I", "A-II, B-I, C-IV, D-III", "A-III, B-I, C-IV, D-II"], 4,
     "Billiard-ball model - Arnold Wolfers; three-dimensional chess board - Joseph Nye; cobweb model - John Burton; "
     "hegemonic stability theory - Charles Kindleberger.",
     lists=L("List - I (World Order Model/Theory)", "List - II (Propounder)",
             ["Billiard Ball Model", "3D Chess Board", "Cobweb Model", "Hegemonic Stability Theory"],
             ["Joseph Nye", "Charles Kindleberger", "Arnold Wolfer", "John Burton"]))
P2.q(137, "4324494143", TB, MATCH,
     ["A-I, B-II, C-III, D-IV", "A-II, B-III, C-I, D-IV", "A-IV, B-I, C-II, D-III", "A-III, B-I, C-II, D-IV"], 4,
     "Keohane - After Hegemony (1984); Friedman - The World is Flat (2005); Bellamy - Kosovo and International Society (2002); "
     "Mearsheimer - The Great Delusion (2018).",
     lists=L("List - I (Author)", "List - II (Book)",
             ["Robert O Keohane", "Thomas Friedman", "Alex J. Bellamy", "John Mearsheimer"],
             ["The World is Flat", "Kosovo and International Society",
              "After Hegomony : Cooperation and Discord in the World Political Economy", "The Great Delusion"]))
P2.q(138, "4324494144", SA, MATCH,
     ["A-I, B-II, C-III, D-IV", "A-III, B-I, C-IV, D-II", "A-IV, B-I, C-II, D-III", "A-IV, B-III, C-II, D-I"], 1,
     "SAARC Agriculture Centre - Dhaka; Energy Centre - Islamabad; Disaster Management Centre - India; TB and HIV/AIDS Centre - Kathmandu.",
     lists=L("List - I (SAARC Centres)", "List - II (Host Country)",
             ["SAARC Agriculture Centre", "SAARC Energy Centre", "SAARC Disaster Management Centre", "SAARC Tuberculosis and HIV/AIDS Centre"],
             ["Bangladesh", "Pakistan", "India", "Nepal"]))
P2.q(139, "4324494145", HIST, MATCH,
     ["A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-I, B-II, C-III, D-IV", "A-IV, B-II, C-III, D-I"], 1,
     "Inter-war - idealism and the failure of collective security; Cold War - bipolarity; post-Cold War - unipolarity and globalization; "
     "decolonization - rise of the Third World / Global South.",
     lists=L("List - I (Period)", "List - II (Feature)",
             ["Inter War Period", "Cold War Period", "Post-Cold War Period", "Decolonization Phase"],
             ["Rise of Third World/Global South", "Bipolar World Order", "Idealism and failure of collective security", "Unipolarity and globalization"]))
P2.q(140, "4324494146", UN, MATCH,
     ["A-III, B-II, C-I, D-IV", "A-III, B-I, C-IV, D-II", "A-IV, B-II, C-I, D-III", "A-III, B-I, C-II, D-IV"], 4,
     "Basel Convention 1989; OILPOL (1954) entered into force in 1958; Whaling Convention 1946; Vienna Ozone Convention 1985.",
     lists=L("List - I (Events)", "List - II (Year)",
             ["Basel Convention on the Transboundary Movement of Hazardous Wastes",
              "International Convention for the Prevention of Pollution of the Sea by Oil",
              "International Convention for the Regulation of Whaling",
              "Vienna Convention for the Protection of the Ozone Layer"],
             ["1958", "1946", "1989", "1985"]))
P2.q(141, "4324494148", EU,
     "In order to balance growing NATO and the USA's pressure over Ukraine War, Russia has developed a 'No Limit Partnership' with :",
     ["India", "China", "Iran", "North Korea"], 2,
     "Russia and China declared a 'no limits' partnership in February 2022, which the passage describes as aimed at countering US hegemony.",
     group="g3")
P2.q(142, "4324494149", IFP, "India's Soft power emanates out of its :\n" + CHOOSE,
     ["A, B, C, D Only", "A, B, C Only", "A, D, E Only", "B, D, E Only"], 2,
     "The key counts A, B, C and D: the passage cites the rule-based order and law-abiding conduct, Bollywood is a classic soft-power "
     "asset, and the emerging economy and technology add to India's attraction. Strategic partnership is a hard-power or diplomatic tool.",
     items=[["A", "Quest for a rule based world order"], ["B", "Law abiding dispositions"], ["C", "Bollywood art and music"],
            ["D", "Emerging economy and leveraging technologies"], ["E", "Developing strategic partnership"]], group="g3")
P2.q(143, "4324494150", IFP, "Recent years India has been successful in :\n" + CHOOSE,
     ["A, E Only", "A, B Only", "A, B, C, D Only", "A, D, E Only"], 1,
     "India has adopted multi-alignment and become a voice of the Global South. The passage says neighbours remain uneasy and India's "
     "bids for bodies like the UNSC are stuck, and the IMF quota has not been revised in its favour.",
     items=[["A", "Adopting a multi-aligned foreign policy"], ["B", "Winning the Confidence of the neighbours"],
            ["C", "Getting closer to its efforts to get the permanent seat in the UNSC"], ["D", "Getting IMF quota revised to its favour"],
            ["E", "Emerging as a voice of the Global South"]], group="g3")
P2.q(144, "4324494151", IFP,
     "Against which of the following organizations, India's candidature has objections from one quarter or the other ?\n" + CHOOSE,
     ["A and C Only", "A, C, E Only", "B, D, E Only", "C and D Only"], 1,
     "India's entry into the Nuclear Suppliers Group and its bid for a permanent UNSC seat have both been blocked, chiefly by China; "
     "India is already a member of the SCO, the Quad and IORA.",
     items=[["A", "Nuclear Supplier Group"], ["B", "Shanghai Cooperation Organizations"],
            ["C", "Permanent membership in the UN Security Council"], ["D", "QUAD"],
            ["E", "Indian Ocean Rim Association of Regional Cooperation"]], group="g3")
P2.q(145, "4324494152", SA,
     "India's ascendency is the South Asia has been received with a suspicion, how have some of the South Asian neighbours responded to it :\n"
     "Choose the correct answer from the options below :",
     ["A, B, C, D", "A, B, D Only", "B, C, D Only", "B, C Only"], 4,
     "The passage says some neighbours seek close military and economic ties with powers outside the region. It does not say they are "
     "uniting against India, or that all neighbours are uneasy.",
     items=[["A", "By coming together vis-a vis India"], ["B", "By forming economic alliance with the extra regional powers"],
            ["C", "By entering into military agreements with the major powers"], ["D", "Expressing their unease by all the neighbours"]],
     group="g3")
P2.q(146, "4324494154", WA, "The Strait of Hormuz is a 21-mile wide passage between which of the following countries?",
     ["Iran and Kuwait", "Iraq and Kuwait", "Bahrain and Qatar", "Oman and Iran"], 4,
     "The Strait of Hormuz separates Iran to the north from Oman's Musandam peninsula to the south.", group="g4")
P2.q(147, "4324494155", SEA, "The Strait of Malacca is situated between which of the following countries?",
     ["Singapore and Thailand", "Indonesia and Thailand", "Indonesia and Singapore", "Indonesia and Malaysia"], 4,
     "The Strait of Malacca runs between Peninsular Malaysia and the Indonesian island of Sumatra.", group="g4")
P2.q(148, "4324494156", AF, "Which of these is a China's first overseas military base in Africa ?",
     ["Djibouti", "Yemen", "Egypt", "Horn of Africa"], 1,
     "China opened its first overseas military base, the PLA Support Base in Djibouti, in 2017.", group="g4")
P2.q(149, "4324494157", CID, "Geo-politics of energy determines :\n" + CHOOSE,
     ["A and B Only", "A, B, C Only", "B, C, D Only", "A, B, C, D"], 2,
     "The geopolitics of energy shapes how resources are distributed, the routes they travel and the power play among stakeholders; "
     "non-conventional energy strategy is a policy choice, not something it determines.",
     items=[["A", "The distribution of common resources"], ["B", "The routes through which the resources are transported"],
            ["C", "Power play between the stake holders"], ["D", "Non-conventional energy strategies"]], group="g4")
P2.q(150, "4324494158", WA, "The Strait located between Horn of Africa and the Middle East is :",
     ["Strait of Malacca", "Strait of Bab-el-Mandeb", "Suez Canal", "Strait of Hormuz"], 2,
     "Bab-el-Mandeb lies between Djibouti/Eritrea in the Horn of Africa and Yemen on the Arabian Peninsula.", group="g4")
