"""UGC-NET June 2025 · 2025-06-27 · Shift 2 — real UGC-NET Politics incl. IR (090) paper, transcribed verbatim."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyqformat import PYQPaper

META = {"exam": "UGC-NET June 2025", "date": "2025-06-27", "shift": "Shift 2",
        "source_pdf": "UGC_NET_2025_Politics_Question_Paper_PDF_Jun_27_2025_Shift_2__efb5fb8514a75f4e7ccc80f72b14a392.pdf",
        "key": "data/pyq/pyq-2025-06-27.key.json"}
P1 = PYQPaper("paper1")
P2 = PYQPaper("paper2")

CA = "Choose the correct answer from the options given below :"
MA = "Choose the most appropriate answer from the options given below :"


def L(h1, h2):
    return [h1, h2]


GROUPS1 = {
    "books": {
        "title": "Study the table carefully and answer the questions : The given data is regarding the number of paperback and hardbound books sold by four different book shops A, B, C and D :",
        "table": {"headers": ["Shops", "Number of Hardbound books sold", "Number of Paperback books sold"],
                  "rows": [["A", "3500", "2000"], ["B", "3900", "5200"], ["C", "4400", "5500"], ["D", "5500", "6600"]]},
    },
    "truth": {
        "title": "Read the following passage and answer the questions :",
        "text": ("A person who takes the trouble to form his own opinions and beliefs, will feel that he owes no responsibility to the "
                 "majority for his conclusions. If he is a genuine lover of truth, if he is inspired by a passion for seeing things as they "
                 "are and an abhorrence of holding ideas which do not conform to facts, he will be wholly independent of the assent of those "
                 "around him. When he proceeds to apply his beliefs in the practical conduct of life, the position is different. There are "
                 "then good reasons why his attitude should be less inflexible. The society in which he is placed is an ancient and composite "
                 "growth. The people from whom he dissents have not come by their opinions, customs and by a process of mere haphazard.\n\n"
                 "These opinions and customs all had their origin in a certain real supposed fitness. They have certain depth of root in the "
                 "lives of a proportion of the existing generation. Their congruity with one another may have come to an end. That is only one "
                 "side of the truth. The most zealous propagandism cannot penetrate to them. In common language, we speak of a generation as "
                 "something possessed of a kind of exact unity, with all its parts and members homogenous. Yet, plainly it is not this. It is "
                 "a whole but a whole in a state of constant flux, its factors and elements are eternally shifting. It is not one but many "
                 "generations."),
    },
}

GROUPS2 = {
    "sindoor": {
        "title": "Read the passage and answer the questions : Operation Sindoor",
        "text": ("On April 22, 2025, terror struck Pahalgam. Pakistan-backed attackers stormed a village, asked people their religion, and "
                 "killed them, resulting in 26 deaths. In response, on May 07, the Indian Armed Forces launched 'Operation Sindoor', hitting "
                 "terrorist infrastructure in Pakistan and Pakistan-occupied Jammu and Kashmir from where terrorist attacks against India have "
                 "been planned and directed. Altogether, nine sites were targeted. India's actions were focused, measured and non-escalatory in "
                 "nature. No Pakistani military facilities were targeted. Instead of supporting India's actions on terror infrastructure, "
                 "Pakistan decided to attack India with drones and missiles. India's strong air defence systems neutralized the incoming "
                 "Pakistani projectiles. India responded to drone and missile attacks by hitting Pakistan air bases. On May 10, after a call "
                 "from Pakistan, both countries agreed to stop all firing and military actions with effect from 5 PM on the same date. On May "
                 "12th, Prime Minister Modi addressed the nation and articulated India's three-fold policy on terrorism. First, India will "
                 "respond to any future terror attack on it. Second, India will not tolerate any nuclear blackmail while responding to a terror "
                 "attack. Third, India will not distinguish between terrorists and their backers."),
    },
    "nato": {
        "title": "Read the passage and answer the questions : NATO Without America",
        "text": ("During its 76-year history, NATO has faced its share of crises, but none have been as grave as what it confronts today. "
                 "Since returning to office, US President Trump has questioned the two core principles of the alliance's collective defence "
                 "commitment: that there is a shared understanding of the threats to NATO members and that security among all those members "
                 "is indivisible. The US sided with Russia and against every other NATO member in February 2025 when it opposed a UN "
                 "resolution condemning Russia's invasion of Ukraine. Moreover, Trump has repeatedly called into question NATO's collective "
                 "defensive provision by declaring that the US will not defend allies who \"don't pay\"—despite the fact that nearly all NATO "
                 "members have dramatically increased their defence spending since 2014. Given Trump's low regard for the alliance and its "
                 "collective defence commitment, it would be no surprise if his administration decided to withdraw from NATO. In late 2023, "
                 "Congress passed a law prohibiting the president from doing this without congressional assent—a bill that, ironically, was "
                 "cosponsored by then Senator Marco Rubio, who is now Trump's secretary of state. But if the administration were to decide to "
                 "flout the law, it is unlikely that the Supreme Court would do anything to stop it."),
    },
}

# =====================================================================================
# PAPER I (Q1–50)
# =====================================================================================
DI = "Data Interpretation"
P1.q(1, "42558911346", DI, "Number of total books (hardbound and paperback together) sold by the highest selling shop is what percent higher than the lowest selling shop ?",
     ["50%", "100%", "120%", "150%"], 3,
     "Totals: A 5500, B 9100, C 9900, D 12100. Highest D (12100) vs lowest A (5500): (12100 - 5500)/5500 = 6600/5500 = 120%.", group="books")
P1.q(2, "42558911347", DI, "Number of hardbound books sold by shop A is approximately what percent less than the number of paperback books sold by shop C ?",
     ["32", "36", "38", "42"], 2,
     "Hardbound A = 3500, paperback C = 5500; (5500 - 3500)/5500 = 2000/5500 = 36.4%, i.e. about 36%.", group="books")
P1.q(3, "42558911348", DI, "What is the ratio between total number of hard bound books sold by shop C and D together and number of paperback books sold by shop D ?",
     ["2:1", "5:4", "3:2", "9:7"], 3,
     "Hardbound C + D = 4400 + 5500 = 9900; paperback D = 6600; 9900 : 6600 = 3 : 2.", group="books")
P1.q(4, "42558911349", DI, "What is the ratio between total sale by shops A and C together to the total sale by shops B and D ?",
     ["77:106", "73:102", "17:33", "21:27"], 1,
     "A + C = 5500 + 9900 = 15400; B + D = 9100 + 12100 = 21200; 15400 : 21200 = 77 : 106.", group="books")
P1.q(5, "42558911350", DI, "What is the difference between the average number of hardbound books sold by shops A, B and D and the average number of paper back books sold by shops C and D ?",
     ["267", "400", "1570", "1750"], 4,
     "Average hardbound of A, B, D = (3500 + 3900 + 5500)/3 = 4300; average paperback of C, D = (5500 + 6600)/2 = 6050; difference = 1750.", group="books")

RA = "Research Aptitude"
P1.q(6, "42558911351", RA, "Which of the following statements is false in the context of research ?",
     ["Inductive and deductive reasoning are applied in the research process.", "Verifiable findings are derived by the research process.",
      "Research is conducted to find answers of meaningful questions scientifically.",
      "It necessarily improves quality of functioning of the area in which it is conducted."], 4,
     "Research generates verifiable knowledge through inductive and deductive reasoning, but it does not necessarily improve the functioning of the area studied, so statement 4 is false.")
P1.q(7, "42558911352", RA, "Select correct order of finalising a research problem :\n" + CA,
     ["B, C, D, A, E", "D, B, C, E, A", "B, D, C, E, A", "D, B, A, C, E"], 3,
     "First select the broad area (B), study literature and previous research (D), find the gap (C), identify the problem (E) and finally define it (A).",
     items=[["A", "Defining the research problem"], ["B", "Selecting the area of research"], ["C", "Finding the research gap"],
            ["D", "Study of reference material and reports of previous researches"], ["E", "Identifying a research problem"]])
P1.q(8, "42558911353", RA, "Which are the characteristics of research ?\n" + MA,
     ["B, C and D Only", "A, B and C Only", "B, C and E Only", "C, D and E Only"], 3,
     "Research is a scientific process that uses logical reasoning and derives findings from collected evidence (B, C, E). It does not always aim at new theory, and not every study tests hypotheses.",
     items=[["A", "It always aims to develop new theory."], ["B", "It is a scientific process."],
            ["C", "Logical reasoning is used in decision making during research process."],
            ["D", "Hypothesis testing is done in every kind of research."], ["E", "It collects and analyses evidences to derive findings."]])
P1.q(9, "42558911354", RA, "In which conditions, Karl Pearson's correlation coefficient can be calculated ?\n" + MA,
     ["C and D Only", "C, D and E Only", "B, D and E Only", "A, C and E Only"], 1,
     "Pearson's r requires a linear relationship (C) and both variables measured on interval or ratio scales (D). Equal means or a known direction are not requirements.",
     items=[["A", "If means of both the variables are equal"],
            ["B", "If one variable is measured in interval scale and another is measured in ordinal scale"],
            ["C", "If there is linear relationship between two variables"],
            ["D", "If data are obtained in interval or ratio scale for both the variables"],
            ["E", "If direction of relationship between two variables is known"]])
P1.q(10, "42558911355", RA, "Match List - I with List - II :\n" + CA,
     ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II"], 3,
     "Collecting and analysing until saturation is grounded theory (IV); change with time is developmental (III); effect of a variable under control is experimental (II); social problems of working women suit a survey (I).",
     lists={"heads": L("List - I (Context of Research)", "List - II (Method)"),
            "left": ["Researcher continues data collection and analyses till the satisfactory findings are derived",
                     "Study of change in emotional maturity of the students with passage of time",
                     "Study of the effect of one variable on other variable in controlled situation",
                     "Study of social problems faced by working women"],
            "right": ["Survey", "Experimental", "Developmental", "Grounded theory"]})

HE = "Higher Education System"
P1.q(11, "42558911356", HE, "Under which section of the UGC Act, Inter-University Centres (IUCs) were established ?",
     ["12 (ccc)", "12 (B)", "12 (a)", "12 (h)"], 1,
     "Section 12(ccc) of the UGC Act, 1956 empowers the UGC to establish institutions providing common facilities, under which the Inter-University Centres were set up.")
P1.q(12, "42558911357", HE, "The Rigveda comprises __________ hymns.",
     ["1028", "10600", "1064", "11300"], 1,
     "The Rigveda contains 1028 hymns (suktas, including the 11 Valakhilya hymns) arranged in ten mandalas, with about 10,600 verses.")
P1.q(13, "42558911358", HE, "Arrange chronologically the establishment of given digital initiatives :\n" + CA,
     ["C, D, B, A", "D, B, C, A", "B, D, A, C", "B, C, A, D"], 3,
     "Shodhganga (2011), DIKSHA (2017), National Digital Library of India (formally launched 2018), Academic Bank of Credit (2021): B, D, A, C.",
     items=[["A", "National Digital Library (N.D.L.)"], ["B", "Shodhganga"], ["C", "Academic Bank of Credit (A.B.C.)"], ["D", "DIKSHA"]])
P1.q(14, "42558911359", HE, "Major thrusts of National Policy on Education (NPE), 1986, were :\n" + MA,
     ["A, C and D Only", "C, D and E Only", "A, B and D Only", "B, C, D and E Only"], 3,
     "NPE 1986 proposed State Councils for Higher Education, expansion of open and distance learning, and autonomous colleges. PARAKH and MERUs are NEP 2020 ideas.",
     items=[["A", "State level planning and coordination through state council for higher education"],
            ["B", "Expansion of open universities and distance education system"],
            ["C", "Establishment of National Assessment Centre PARAKH"],
            ["D", "Conferring autonomous status on selected colleges"],
            ["E", "Establishment of two multidisciplinary education and research universities (MERU) in each state"]])
P1.q(15, "42558911360", HE, "Match List - I with List - II :\n" + CA,
     ["A-III, B-I, C-IV, D-II", "A-II, B-III, C-IV, D-I", "A-IV, B-I, C-II, D-III", "A-II, B-IV, C-I, D-III"], 1,
     "NIT Act 2007 (III), IIM Act 2017 (I), IIIT Act 2014 (IV), Institutes of Technology Act 1961 (II).",
     lists={"heads": L("List - I (Institutions of National Importance (INI) Acts)", "List - II (Year of Enactment)"),
            "left": ["National Institute of Technology Act", "Indian Institute of Management Act",
                     "Indian Institutes of Information Technology Act", "Institutes of Technology Act"],
            "right": ["2017", "1961", "2007", "2014"]})

P1.q(16, "42558911361", "ICT", "What is the full form of ARPANET ?",
     ["Advanced Research Project Agency Network", "Advanced Resource Project Agency Network",
      "Applied Research Project Agency Network", "American Research Project Agency Network"], 1,
     "ARPANET, the forerunner of the Internet, was the Advanced Research Projects Agency Network of the US Department of Defense.")
CO = "Communication"
P1.q(17, "42558911362", CO, "Which of the following is not an element of communication within the communication process cycle ?",
     ["Channel", "Receiver", "Sender", "Time"], 4,
     "The communication cycle consists of sender, message, channel (medium), receiver and feedback; time is not one of its elements.")
P1.q(18, "42558911363", CO, "Arrange the following steps in model of listening in sequence :\n" + CA,
     ["E, C, A, B, D", "D, E, C, A, B", "D, A, B, C, E", "A, B, D, E, C"], 2,
     "The HURIER-type listening sequence runs Hearing, Understanding, Remembering, Interpreting and Responding: D, E, C, A, B.",
     items=[["A", "Interpreting"], ["B", "Responding"], ["C", "Remembering"], ["D", "Hearing"], ["E", "Understanding"]])
P1.q(19, "42558911364", CO, "What are the factors to be considered while selecting a communication media ?\n" + MA,
     ["A, B and C Only", "B, C and D Only", "C, D and E Only", "B, D and E Only"], 4,
     "Reliability, confidentiality and availability matter when choosing a medium; the receiver must always be considered and cost is not a virtue.",
     items=[["A", "No need to think about receiver"], ["B", "Reliability"], ["C", "It should be costly"], ["D", "Confidentiality"], ["E", "Availability"]])
P1.q(20, "42558911365", CO, "Match List - I with List - II :\n" + CA,
     ["A-IV, B-III, C-II, D-I", "A-IV, B-I, C-III, D-II", "A-II, B-I, C-IV, D-III", "A-III, B-II, C-I, D-IV"], 1,
     "Geographical distance is a physical barrier (IV); attitudes and prejudice are psychological (III); faulty expression and translation are linguistic (II); poor audio-video signals are technical (I).",
     lists={"heads": L("List - I", "List - II"),
            "left": ["The source is not visible to the receiver because of Geographical distance",
                     "The people are having individual differences, motivation and attitude and anxiety and prejudice",
                     "With faulty expression, poor translation, ambiguous words",
                     "With poor quality of audio and video signals, the message may not be sent to target group"],
            "right": ["Technical Barriers to Communication", "Linguistic Barriers to Communication",
                      "Psychological Barriers to Communication", "Physical Barriers to Communication"]})

MR = "Mathematical Reasoning"
P1.q(21, "42558911366", MR, "What is the sum of the first 15 terms of the following series ?\n2², 3², 4², 5², ........",
     ["1261", "1240", "1239", "1259"], 1,
     "NTA dropped this question; the sum 2² + ... + 16² = (16 x 17 x 33)/6 - 1 = 1496 - 1 = 1495, which matches none of the options.")
P1.q(22, "42558911367", MR, "A sum of Rs. 10,000 is invested for a term of 2½ years at an interest rate of 8% compounded annually. The amount on maturity will be :",
     ["Rs. 12520.50", "Rs. 12024.62", "Rs. 12130.56", "Rs. 11664.48"], 3,
     "Two full years: 10000 x 1.08² = 11664; the remaining half year at 4%: 11664 x 1.04 = 12130.56.")
P1.q(23, "42558911368", MR, "Arrange the areas for following shapes in descending order of their values :\n" + CA,
     ["D, B, C, A", "A, B, C, D", "B, A, C, D", "C, A, B, D"], 2,
     "A = 2π(0.1)(3.5) ≈ 2.20 cm²; B = 4π(0.35)² ≈ 1.54 cm²; C = (1.5 x 1.8)/2 = 1.35 cm²; D = π(0.35)² ≈ 0.385 cm². Descending: A, B, C, D.",
     items=[["A", "The area of the curved surface of a cylindrical wire of radius 1.0 mm and length 3.5 cm"],
            ["B", "The surface of a spherical ball of radius 3.5 mm"],
            ["C", "The area of a rhombus having diagonals 1.5 cm and 1.8 cm"],
            ["D", "The area of a circle of diameter 7.0 mm"]])
P1.q(24, "42558911369", MR, "Identify the correct statement :\n" + CA,
     ["A, B and C Only", "B, C and D Only", "A, B and D Only", "A and B Only"], 4,
     "A: 256/√2 = 2^7.5, so x = 15/2 (true). B: 1/3 of 75 = 25 > √576 = 24 (true). C: rank from bottom = 20 - 5 + 1 = 16th (false). D: (900 + 400)/30 = 43.33 kg (false).",
     items=[["A", "If 2^x = 256/√2 ; then x = 15/2"], ["B", "1/3 of 50% of 150 is greater than √576"],
            ["C", "In the merit list of an examination result, the rank of a student is 5th from the top among 20 students. His rank from the bottom of the list is at 15th position"],
            ["D", "In a class of 30 students, the average of weights of 20 students is 45 kg and the rest of students have an average weight of 40 kg. The average weight of the class is 42.5 kg"]])
P1.q(25, "42558911370", MR, "Match List - I with List - II :\n" + CA,
     ["A-II, B-III, C-IV, D-I", "A-III, B-II, C-IV, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I"], 4,
     "A: (1.25x)/(1.5y) = 5/3 gives x/y = 2/1 (IV). B: 13/3 - 7/2 = 5/6 (III). C: 40% = 2/5 (II). D: 0.064/(3.20 x 0.20) = 0.064/0.64 = 1/10 (I).",
     lists={"heads": L("List - I", "List - II"),
            "left": ["The numerator of a fraction is increased by 25% and the denominator is increased by 50% leading to a value of 5/3. The original fraction is __________.",
                     "4 1/3 − 3 1/2 = __________.",
                     "The fraction equivalent to 40% is __________.",
                     "0.064 / (3.25 × 3.20 − 3.20 × 3.05)"],
            "right": ["1/10", "2/5", "5/6", "2/1"]})

LR = "Logical Reasoning"
P1.q(26, "42558911371", LR, "Vyapti in Indian Logic refers to :",
     ["Logical contradiction", "Direct perception", "Invariable concomitance", "Verbal testimony"], 3,
     "Vyapti is the relation of invariable concomitance between the middle term (hetu) and the major term (sadhya), e.g. wherever there is smoke there is fire.")
P1.q(27, "42558911372", LR, "In a categorical proposition, the subject and predicate are connected by :",
     ["A question", "A fallacy", "A copula", "A mood"], 3,
     "A standard-form categorical proposition has quantifier, subject term, copula (is/are) and predicate term; the copula links subject and predicate.")
P1.q(28, "42558911373", LR, "Arrange the steps of evaluating a deductive argument :\n" + CA,
     ["A, B, C, D", "A, C, B, D", "B, C, A, D", "D, B, A, C"], 3,
     "Identify premises and conclusion, test the logical structure (validity), assess the truth of the premises, and then judge soundness: B, C, A, D.",
     items=[["A", "Assess the truth of premises"], ["B", "Identify premises and conclusion"], ["C", "Test logical structure"], ["D", "Determine soundness"]])
P1.q(29, "42558911374", LR, "Which of the following are considered as fallacies of relevance ?\n" + MA,
     ["A and D Only", "B and C Only", "A, C and D Only", "A, B, and C Only"], 3,
     "Ad hominem, straw man and red herring rely on irrelevant premises; false cause is a fallacy of weak induction (presumption), not of relevance.",
     items=[["A", "Ad hominem"], ["B", "False cause"], ["C", "Straw man"], ["D", "Red herring"]])
P1.q(30, "42558911375", LR, "Match List - I with List - II :\n" + CA,
     ["A-I, B-II, C-III, D-IV", "A-II, B-IV, C-III, D-I", "A-II, B-III, C-I, D-IV", "A-III, B-IV, C-II, D-I"], 2,
     "Among the hetvabhasas, asiddha is the unproven middle (II), badhita the contradicted middle (IV), viruddha the contrary middle (III) and savyabhichara the irregular/irrelevant middle (I).",
     lists={"heads": L("List - I", "List - II"),
            "left": ["Asiddha", "Badhita", "Viruddha", "Savyabhicharra"],
            "right": ["Irrelevant middle term", "Unproven middle term", "Contrary middle term", "Contradicted middle term"]})

TA = "Teaching Aptitude"
P1.q(31, "42558911376", TA, "To experience the educational value, one must extract its net meaning through :",
     ["Reflections", "Communication", "Consequences", "Decisions"], 1,
     "Following Dewey, experience becomes educative only when its meaning is drawn out through reflection on it.")
P1.q(32, "42558911377", TA, "The study of how the mind creates knowledge has resulted in what are currently referred to as __________ view of Education.",
     ["Pragmatic", "Idealistic", "Metacognitive", "Constructive"], 4,
     "Research on how learners build knowledge in the mind gave rise to the constructive (constructivist) view of education.")
P1.q(33, "42558911378", TA, "Arrange the following in sequence as they are introduced in increasing order of age of the students :\n" + CA,
     ["A, D, B, C", "B, A, D, C", "C, A, D, B", "C, D, A, B"], 2,
     "The key's sequence is Team Teaching (1950s), Bloom's Taxonomy of Educational Objectives (1956), the interaction model of teaching (Flanders, 1960s) and Keller's Personalised System of Instruction (1968): B, A, D, C.",
     items=[["A", "Taxonomy of Educational Objectives"], ["B", "Team Teaching"], ["C", "Personalised system of Instructions"],
            ["D", "Concept of Interaction model of Teaching"]])
P1.q(34, "42558911379", TA, "Find out the 'RIGHT' combinations below :\n" + CA,
     ["A and D Only", "B and C Only", "A and B Only", "C and D Only"], 1,
     "It is a myth that a second language takes little time and effort (A), and a myth that all bilinguals easily maintain both languages (D).",
     items=[["A", "Learning a second language takes little time and efforts - Myth"], ["B", "All bilinguals easily maintain both languages - True"],
            ["C", "Learning a second language takes little time and efforts - True"], ["D", "All bilinguals easily maintain both languages - Myth"]])
P1.q(35, "42558911380", TA, "Match List - I with List - II :\n" + CA,
     ["A-IV, B-II, C-I, D-III", "A-IV, B-III, C-I, D-II", "A-II, B-I, C-IV, D-III", "A-III, B-I, C-IV, D-II"], 2,
     "Goals set by national needs belong to educational technology (IV); local feedback to instructional technology (III); team teaching is modern teaching technology (I); the same time for all students marks traditional teaching (II).",
     lists={"heads": L("List - I", "List - II"),
            "left": ["Goals are decided in the context of the needs of a nation", "Feedback is obtained at local level", "Team Teaching",
                     "Time for completion of a task is same for all students"],
            "right": ["Modern Teaching Technology", "Traditional Teaching Technology", "Instructional Technology", "Educational Technology"]})

P1.q(36, "42558911381", "ICT", "An IP address consists of a :",
     ["16 - bit integer", "32 - bit integer", "64 - bit integer", "96 - bit integer"], 2,
     "An IPv4 address is a 32-bit number, usually written as four 8-bit octets in dotted decimal notation.")
P1.q(37, "42558911382", "ICT", "CD - ROM stands for :",
     ["Compressed Disk Read Only Memory", "Compact Device for Reading out Messages", "Compact Device for Read/Write Over Mobiles",
      "Compact Disk Read Only Memory"], 4,
     "CD-ROM is Compact Disc Read-Only Memory.")
P1.q(38, "42558911383", "ICT", "Choose the 'WRONG' statement :\n" + CA,
     ["A and B Only", "B and C Only", "A and C Only", "C and D Only"], 4,
     "Machine language is low level and FORTRAN is high level; C is a high/middle-level language and SQL a high-level query language, so C and D are wrong.",
     items=[["A", "Machine Language is a low level language"], ["B", "'FORTRAN' is a high level language"], ["C", "'C' is a low level language"],
            ["D", "'SQL' is a low level language"]])
P1.q(39, "42558911384", "ICT", "Choose the correct statements :\n" + CA,
     ["A and B Only", "A and C Only", "C and D Only", "A and D Only"], 2,
     "MS-Word saves files in .doc format (.docx in newer versions) and MATLAB is mathematical software. SQL Server is a database server, and a bootstrap loader is system software.",
     items=[["A", "MS-Word saves the files in '.doc' format"], ["B", "SQL server is a local network server"], ["C", "'MATLAB' is a mathematical software"],
            ["D", "Bootstrap loader is an example of entertainment software"]])
P1.q(40, "42558911385", "ICT", "Match List - I with List - II :\n" + CA,
     ["A-III, B-IV, C-II, D-I", "A-II, B-III, C-I, D-IV", "A-I, B-II, C-IV, D-III", "A-IV, B-I, C-II, D-III"], 1,
     "Harvard Mark I was developed 1937-44 (III), IBM 701 in 1952 (IV), IBM 650 in 1953 (II) and UNIVAC I in 1951 (I).",
     lists={"heads": L("List - I (System Name)", "List - II (Year/Time period)"),
            "left": ["The Mark I computer", "IBM - 701", "IBM - 650", "The Universal Automatic Computer One (UNIVAC - I)"],
            "right": ["1951", "1953", "1937-44", "1952"]})

PDE = "People, Development & Environment"
P1.q(41, "42558911386", PDE, "When was the Paris agreement adopted ?",
     ["5 October 2020", "12 December 2015", "7 November 2018", "8 July 1998"], 2,
     "The Paris Agreement was adopted at COP21 on 12 December 2015 and entered into force on 4 November 2016.")
P1.q(42, "42558911387", PDE, "How many Millenium Development Goals (MDG) were adopted by United Nations ?",
     ["8", "7", "5", "10"], 1,
     "The Millennium Declaration (2000) led to eight MDGs, to be achieved by 2015; they were followed by the 17 SDGs.")
P1.q(43, "42558911388", PDE, "Arrange the phases of life cycle analysis for information on environmental effects of products (from first to last) :\n" + CA,
     ["A, B, D, C", "C, D, A, B", "D, C, B, A", "B, A, C, D"], 4,
     "The classic SETAC life cycle assessment runs initiation (goal and scope), inventory analysis, impact assessment and improvement analysis: B, A, C, D.",
     items=[["A", "Inventory"], ["B", "Initiation"], ["C", "Impact"], ["D", "Improvement"]])
P1.q(44, "42558911389", PDE, "For disaster management, following processes must be adopted :\n" + CA,
     ["B and C Only", "B and E Only", "A, B and C Only", "A, C, D and E Only"], 4,
     "Training, mitigation, response and detection (early warning) are parts of the disaster management cycle; migration is not a prescribed process.",
     items=[["A", "Training"], ["B", "Migration"], ["C", "Mitigation"], ["D", "Response"], ["E", "Detection"]])
P1.q(45, "42558911390", PDE, "Match List - I with List - II :\n" + CA,
     ["A-II, B-IV, C-III, D-I", "A-II, B-I, C-III, D-IV", "A-III, B-IV, C-I, D-II", "A-II, B-III, C-IV, D-I"], 1,
     "Eurasia is Palearctic (II), South and South East Asia Oriental (IV), North America Nearctic (III) and South America Neotropical (I).",
     lists={"heads": L("List - I (Ecosystem)", "List - II (Biogeographic Realms)"),
            "left": ["Eurasia", "South and South East Asia", "North America", "South America"],
            "right": ["Neotropical realm", "Palearctic realms", "Nearctic realm", "Oriental realm"]})

RC = "Comprehension"
P1.q(46, "42558911392", RC, "A genuine lover of truth will :",
     ["appreciate the quality of food", "make compromise with situation", "criticise what he does not like",
      "be wholly independent of the assent of those around him"], 4,
     "The passage says a genuine lover of truth will be wholly independent of the assent of those around him.", group="truth")
P1.q(47, "42558911393", RC, "According to the passage, customs and traditions originate from :",
     ["Conflicts of life", "Ignorance", "The old generation", "Beliefs"], 3,
     "The key takes customs to come down from the old generation: the passage says they are not haphazard but rooted in the lives of earlier and existing generations.", group="truth")
P1.q(48, "42558911394", RC, "According to the author, a generation is a whole but it is always :",
     ["Constant", "Growing", "Homogeneous", "Heterogeneous"], 4,
     "Both 2 and 4 were accepted: a generation is a whole in constant flux, its elements eternally shifting (so always growing/changing), and it is not homogenous but many generations (heterogeneous).", group="truth")
P1.q(49, "42558911395", RC, "One's position is usually different when a person __________.",
     ["turns a deaf ear to what others say", "pays attention to what people say", "proceeds to apply his beliefs in the practical conduct of life",
      "remains ignorant of happenings around him"], 3,
     "The passage states that when he proceeds to apply his beliefs in the practical conduct of life, the position is different.", group="truth")
P1.q(50, "42558911396", RC, "According to the author, the attitude of self - opinionated person in the practical social life should be :",
     ["flexible", "rigid", "indifferent", "proactive"], 1,
     "The author says there are good reasons why his attitude should be less inflexible, i.e. flexible, in practical life.", group="truth")

# =====================================================================================
# PAPER II (Q51–150)
# =====================================================================================
IRT = "IR Theories, Concepts & Approaches"
HIS = "International History & Chronology"
SEC = "Strategic Studies, Conflict & Security"
UN = "UN, International Organisations & Global Governance"
IFP = "India's Foreign Policy & Bilateral Relations"
SA = "South Asia"
SEA = "Southeast Asia & Indo-Pacific"
WA = "West Asia"
AF = "Africa"
EUR = "Europe, Russia & Former Soviet Region"
AM = "Americas"
TBA = "Thinkers, Books & Authors"
CID = "Contemporary International Developments"
CP = "Comparative Politics & Political Analysis"
PT = "Political Theory & Thought"

P2.q(51, "42558911397", IRT, "Who is associated with Offensive Realism?",
     ["Kenneth Waltz", "John Mearsheimer", "Robert Gilpin", "Johan Galtung"], 2,
     "John Mearsheimer developed offensive realism in The Tragedy of Great Power Politics (2001); Waltz is the founder of defensive/structural realism.")
P2.q(52, "42558911398", IRT, "Who is associated with Constructivism in IR?",
     ["Karl Deutsch", "Alexander Wendt", "Morton Kaplan", "Paul Baran"], 2,
     "Alexander Wendt ('Anarchy is What States Make of It', 1992; Social Theory of International Politics, 1999) is the leading constructivist.")
P2.q(53, "42558911399", IRT, "Who among the following is NOT a scholar of 'Dependency Theory'?",
     ["Andre Gunder Frank", "Milton Friedman", "Raul Prebish", "Fernando Henrique Cardoso"], 2,
     "Milton Friedman was a monetarist free-market economist; Frank, Prebisch and Cardoso are dependency theorists.")
P2.q(54, "42558911400", IRT, "Who has given the concept of 'Complex Interdependency?",
     ["Joseph Stiglitz", "Noam Chomsky", "Robert Keohane", "Rosenstein"], 3,
     "Robert Keohane, with Joseph Nye, set out complex interdependence in Power and Interdependence (1977).")
P2.q(55, "42558911401", PT, "Who is associated with the concept of 'Creative Destruction'?",
     ["Joseph Schumpeter", "Vilfredo Pareto", "Donald Trump", "C. Wright Mills"], 1,
     "Joseph Schumpeter popularised 'creative destruction' in Capitalism, Socialism and Democracy (1942).")
P2.q(56, "42558911402", SEC, "Brahmos missile is named after:",
     ["Two Indian sages", "Two rivers", "Two nuclear scientists", "Two mountains"], 2,
     "BrahMos combines the names of the Brahmaputra (India) and the Moskva (Russia) rivers.")
P2.q(57, "42558911403", SEC, "Bayraktar TB2 is a :",
     ["Surface-to-air missile", "Cruise missile", "Unmanned aerial vehicle", "Tank"], 3,
     "The Bayraktar TB2 is a Turkish medium-altitude long-endurance combat drone (UAV) made by Baykar.")
P2.q(58, "42558911404", CID, "Elon Musk does not own :",
     ["X", "X AI", "Starlink", "Palantir"], 4,
     "Musk owns X, xAI and SpaceX's Starlink; Palantir was co-founded by Peter Thiel and is led by Alex Karp.")
P2.q(59, "42558911405", SEA, "Stilwell Road connects which two places?",
     ["Ledo-Kunming", "Kolkata-Kunming", "Kohima-Kunming", "Aizwal-Kunming"], 1,
     "The WWII Stilwell (Ledo) Road ran from Ledo in Assam through Myanmar to Kunming in China.")
P2.q(60, "42558911406", IFP, "Moreh-Tamu border trading point is between which two countries?",
     ["India-Myanmar", "Bangladesh-Myanmar", "India-Bangladesh", "Bhutan-Bangladesh"], 1,
     "Moreh (Manipur, India) and Tamu (Sagaing, Myanmar) form the main India-Myanmar border trade point.")
P2.q(61, "42558911407", TBA, "Which of the following books is NOT written by Henry Kissinger?",
     ["Diplomacy", "World Order", "White House Years", "War by Other Means"], 4,
     "War by Other Means: Geoeconomics and Statecraft is by Robert Blackwill and Jennifer Harris; the other three are Kissinger's.")
P2.q(62, "42558911408", HIS, "'Concert of Europe' included :",
     ["Austria, Britain, France, Prussia and Russia", "United Kingdom, France, Germany, Spain and Poland",
      "Italy, Britain, Portugal, France and Ireland", "European Union, United Kingdom, European Economic Community and NATO"], 1,
     "The post-1815 Concert of Europe was led by Austria, Britain, Prussia and Russia, joined by France in 1818.")
P2.q(63, "42558911409", UN, "Which Article of the UN Charter permits countries to use force for self-defence?",
     ["Article 2", "Article 13", "Article 51", "Article 41"], 3,
     "Article 51 preserves the inherent right of individual or collective self-defence if an armed attack occurs.")
P2.q(64, "42558911410", WA, "Which among these countries is NOT a member of GCC?",
     ["Saudi Arabia", "Kuwait", "Qatar", "Yemen"], 4,
     "The GCC (1981) comprises Saudi Arabia, Kuwait, Qatar, UAE, Bahrain and Oman; Yemen is not a member.")
P2.q(65, "42558911411", AF, "When was the African Union (AU) launched?",
     ["1963", "1976", "1999", "2002"], 4,
     "The AU was launched in Durban in July 2002, replacing the OAU (founded 1963); the 1999 Sirte Declaration called for it.")
P2.q(66, "42558911412", SA, "Which of the following countries is NOT a member of BIMSTEC ?",
     ["Bangladesh", "Myanmar", "Bhutan", "Maldives"], 4,
     "BIMSTEC members are Bangladesh, Bhutan, India, Myanmar, Nepal, Sri Lanka and Thailand; Maldives is not a member.")
P2.q(67, "42558911413", SA, "When did Nepal become Federal Democratic Republic ?",
     ["2004", "2006", "2008", "2010"], 3,
     "Nepal's first Constituent Assembly abolished the monarchy and declared a federal democratic republic on 28 May 2008.")
P2.q(68, "42558911414", IFP, "Indus Water Treaty of 1960 gives rights to Pakistan over which rivers ?",
     ["Indus, Jhelum and Chenab", "Ravi, Indus and Sutlej", "Jhelum, Sutlej and Beas", "Beas, Indus and Ravi"], 1,
     "The treaty gives Pakistan the western rivers (Indus, Jhelum, Chenab) and India the eastern rivers (Ravi, Beas, Sutlej).")
P2.q(69, "42558911415", SA, "Who was the first Field Marshal of Pakistan ?",
     ["Ayub Khan", "Yahya Khan", "Pervez Musharraf", "Asim Munir"], 1,
     "Ayub Khan made himself Field Marshal in 1959; Asim Munir became the second in May 2025.")
P2.q(70, "42558911416", SA, "Yarlung Tsangpo river originates from :",
     ["Bhutan", "Myanmar", "Tibet", "Nepal"], 3,
     "The Yarlung Tsangpo (Brahmaputra) rises from the Angsi glacier near Mansarovar in Tibet.")
P2.q(71, "42558911417", WA, "Which country is NOT part of I2U2?",
     ["Indonesia", "India", "United States", "UAE"], 1,
     "I2U2 (2021-22) groups India, Israel, the UAE and the US; Indonesia is not part of it.")
P2.q(72, "42558911418", IFP, "When was Indo-Nepal Treaty of Peace and Friendship signed ?",
     ["1947", "1948", "1950", "1952"], 3,
     "The India-Nepal Treaty of Peace and Friendship was signed on 31 July 1950.")
P2.q(73, "42558911419", IRT, "Who is the main proponent of the 'World Systems Theory' ?",
     ["Barry Buzan", "Kenneth Waltz", "Immanuel Wallerstein", "E.H.Carr"], 3,
     "Immanuel Wallerstein developed world-systems theory (core, semi-periphery, periphery) in The Modern World-System (1974).")
P2.q(74, "42558911420", SA, "When did Bhutan hold its first democratic election to its National Assembly ?",
     ["2007", "2008", "2011", "2015"], 2,
     "Bhutan's first National Assembly election was held on 24 March 2008, won by the Druk Phuensum Tshogpa.")
P2.q(75, "42558911421", HIS, "Where was the first Afro-Asian Conference held ?",
     ["Bandung", "Belgrade", "Cairo", "New Delhi"], 1,
     "The first Afro-Asian Conference was held at Bandung, Indonesia, in April 1955.")
P2.q(76, "42558911422", TBA, "Who is the author of Neo-colonialism: The Last Stage of Imperialism ?",
     ["Lenin", "Kwame Nkrumah", "Che Guevara", "Fidel Castro"], 2,
     "Kwame Nkrumah of Ghana wrote Neo-Colonialism: The Last Stage of Imperialism (1965), echoing Lenin's title.")
P2.q(77, "42558911423", EUR, "Under which treaty the European Union was established ?",
     ["Maastricht Treaty", "Copenhagen Treaty", "Paris Treaty", "Stockholm Treaty"], 1,
     "The Maastricht Treaty (signed 1992, in force 1993) established the European Union.")
P2.q(78, "42558911424", EUR, "Which country is the newest member of NATO?",
     ["Sweden", "Bulgaria", "Ukraine", "Finland"], 1,
     "Sweden joined NATO on 7 March 2024, after Finland (April 2023); Ukraine is not a member.")
P2.q(79, "42558911425", SA, "Which is NOT true of China-Pakistan Economic Corridor (CPEC) ?",
     ["CPEC was launched in 2013", "CPEC connects Xinxiang province of China with Gwadar port of Pakistan", "CPEC is part of BRI",
      "India has opposed CPEC"], 1,
     "The key treats the launch date as wrong: CPEC was proposed in 2013 but formally launched in April 2015 during Xi Jinping's visit to Pakistan.")
P2.q(80, "42558911426", IRT, "Who is the proponent of 'Heartland Theory'?",
     ["A.T. Mahan", "Halford Mackinder", "Henry Kissinger", "Carl Von Clausewitz"], 2,
     "Halford Mackinder put forward the Heartland theory in 'The Geographical Pivot of History' (1904); Mahan stressed sea power.")
P2.q(81, "42558911427", UN, "Which are the two multilateral financial institutions that emerged out of the Bretton Woods Conference ?",
     ["UNCTAD and World Bank", "IMF and WTO", "IMF and World Bank", "IMF and ADB"], 3,
     "The 1944 Bretton Woods Conference created the IMF and the IBRD (World Bank).")
P2.q(82, "42558911428", AM, "The 'Monroe Doctrine' is concerned with :",
     ["U.S. preeminence in the Western Hemisphere", "Hollywood's domination in the world cinema",
      "Domination of U.S. dollar in the world economy", "A war doctrine of U.S. in the Pacific Theatre during the Second World War"], 1,
     "The Monroe Doctrine (1823) warned European powers against intervening in the Americas, asserting US preeminence in the Western Hemisphere.")
P2.q(83, "42558911429", HIS, "Westphalian World Order principally emphasizes :",
     ["State sovereignty", "Western supremacy", "European dominance", "Role of Church"], 1,
     "The Peace of Westphalia (1648) is associated with sovereign, territorial states and non-interference in internal affairs.")
P2.q(84, "42558911430", WA, "Balfour Declaration is concerned with :",
     ["National home for the Palestinians", "National home for the Jewish people", "Nationalization of Suez Canal", "National home for the Irish people"], 2,
     "The Balfour Declaration (1917) declared British support for a national home for the Jewish people in Palestine.")
P2.q(85, "42558911431", IFP, "When did India announce 'Connect Central Asia' Policy ?",
     ["2010", "2012", "2014", "2016"], 2,
     "India's Connect Central Asia policy was announced in June 2012 at Bishkek, Kyrgyzstan.")
P2.q(86, "42558911432", EUR, "Which countries are part of South Caucasus ?",
     ["Azerbaijan, Armenia, Georgia", "Ukraine, Belarus, Turkey", "Azerbaijan, Uzbekistan, Turkmenistan", "Armenia, Uzbekistan, Tajikistan"], 1,
     "The South Caucasus comprises Armenia, Azerbaijan and Georgia.")
P2.q(87, "42558911433", SEA, "ASEAN-Plus countries include :",
     ["Laos, Japan, North Korea", "India, US, Australia", "Myanmar, Laos, China", "China, Japan, South Korea"], 4,
     "ASEAN Plus Three adds China, Japan and South Korea to the ten ASEAN members.")
P2.q(88, "42558911434", UN, "Which of the following countries is not a member of SCO :",
     ["Kazakhstan", "China", "India", "Turkey"], 4,
     "Turkey is only a dialogue partner of the SCO; Kazakhstan, China and India are full members.")
P2.q(89, "42558911435", SA, "Which amendment of the Bangladesh Constitution scrapped the caretaker government?",
     ["14th Amendment", "5th Amendment", "15th Amendment", "16th Amendment"], 3,
     "The Fifteenth Amendment (2011) abolished the non-party caretaker government system.")
P2.q(90, "42558911436", SEC, "Which country is NOT in the FATF's 'black list' ?",
     ["North Korea", "Iran", "Myanmar", "Pakistan"], 4,
     "The FATF black list (high-risk jurisdictions subject to a call for action) has North Korea, Iran and Myanmar; Pakistan left the grey list in 2022.")

P2.q(91, "42558911437", UN, "Arrange the following on the basis of their year of establishment :\n" + CA,
     ["B, C, A, D", "B, A, C, D", "A, D, B, C", "B, D, A, C"], 4,
     "ASEAN 1967, GCC 1981, SAARC 1985, SCO 2001: B, D, A, C.",
     items=[["A", "SAARC"], ["B", "ASEAN"], ["C", "SCO"], ["D", "GCC"]])
P2.q(92, "42558911438", SEC, "Chronologically arrange the following treaties based on the year of signing.\n" + CA,
     ["B, C, A, D", "A, B, D, C", "A, D, B, C", "B, D, A, C"], 2,
     "Outer Space Treaty 1967, NPT 1968, INF Treaty 1987, CTBT 1996: A, B, D, C.",
     items=[["A", "Outer Space Treaty"], ["B", "NPT"], ["C", "CTBT"], ["D", "INF Treaty"]])
P2.q(93, "42558911439", HIS, "Chronologically arrange the following treaties.\n" + CA,
     ["B, C, A, D", "A, B, D, C", "A, D, B, C", "C, A, B, D"], 4,
     "NATO 1949, ANZUS 1951, SEATO 1954, Warsaw Pact 1955: C, A, B, D.",
     items=[["A", "ANZUS"], ["B", "SEATO"], ["C", "NATO"], ["D", "Warsaw"]])
P2.q(94, "42558911440", UN, "Chronologically arrange the following :\n" + CA,
     ["B, C, A, D", "A, B, C, D", "A, D, B, C", "C, A, B, D"], 2,
     "Montreal Protocol 1987, Rio Conference 1992, Kyoto Protocol 1997, COP 29 (Baku) 2024: A, B, C, D.",
     items=[["A", "Montreal Protocol"], ["B", "Rio Conference"], ["C", "Kyoto Protocol"], ["D", "COP 29"]])
P2.q(95, "42558911441", UN, "Chronologically arrange the following :\n" + CA,
     ["A, B, D, C", "A, B, C, D", "B, D, A, C", "C, A, B, D"], 1,
     "UDHR 1948, ICCPR 1966, CEDAW 1979, CRC 1989: A, B, D, C.",
     items=[["A", "Universal Declaration of Human Rights"], ["B", "International Covenant of Civil and Political Rights"],
            ["C", "Convention on the Rights of Child"], ["D", "Convention on Elimination of Discrimination against Women"]])
P2.q(96, "42558911442", HIS, "Chronologically arrange the following countries based on their year of independence.\n" + CA,
     ["D, A, C, B", "A, B, C, D", "B, D, A, C", "C, A, B, D"], 1,
     "Syria 1946, Burma 1948, Guinea 1958, Zimbabwe 1980: D, A, C, B.",
     items=[["A", "Burma"], ["B", "Zimbabwe"], ["C", "Guinea"], ["D", "Syria"]])
P2.q(97, "42558911443", EUR, "Chronologially arrange the following French presidents based on their presidencies :\n" + CA,
     ["A, D, C, B", "A, B, D, C", "B, D, A, C", "C, A, B, D"], 2,
     "Pompidou (1969-74), Giscard d'Estaing (1974-81), Chirac (1995-2007), Sarkozy (2007-12): A, B, D, C.",
     items=[["A", "Georges Pompidou"], ["B", "Valery d'Estaing"], ["C", "Nicholas Sarkozy"], ["D", "Jacques Chirac"]])
P2.q(98, "42558911444", HIS, "Chronologially arrange the following wars :\n" + CA,
     ["A, D, B, C", "A, B, D, C", "B, C, A, D", "C, A, B, D"], 1,
     "Russo-Japanese War 1904-05, Italo-Ethiopian War 1935-36, Yom Kippur War 1973, Falklands War 1982: A, D, B, C.",
     items=[["A", "Russo-Japanese War"], ["B", "Yom Kippur War"], ["C", "Falklands War"], ["D", "Italo-Ethiopian War"]])
P2.q(99, "42558911445", HIS, "Chronologially arrange the following canals based on the year of their opening :\n" + CA,
     ["B, D, C, A", "A, B, D, C", "B, C, A, D", "C, A, B, D"], 1,
     "Suez 1869, Corinth 1893, Kiel 1895, Panama 1914: B, D, C, A.",
     items=[["A", "Panama Canal"], ["B", "Suez Canal"], ["C", "Kiel Canal"], ["D", "Corinth Canal"]])
P2.q(100, "42558911446", UN, "Chronologially arrange the following former UN Secretary Generals :\n" + CA,
     ["B, D, C, A", "A, B, C, D", "B, C, A, D", "C, A, B, D"], 2,
     "Trygve Lie (1946-52), Dag Hammarskjold (1953-61), U Thant (1961-71), Javier Perez de Cuellar (1982-91): A, B, C, D.",
     items=[["A", "Trygve Lie"], ["B", "Dag Hammarskjold"], ["C", "U Thant"], ["D", "Javier Perez de Cuellar"]])
P2.q(101, "42558911447", IFP, "Chronologically arrange the following persons in the order of their service as external affairs ministers :\n" + CA,
     ["A, B, C, D", "A, C, B, D", "D, A, B, C", "B, C, D, A"], 1,
     "M.C. Chagla (1966-67), Y.B. Chavan (1974-77), Bali Ram Bhagat (1985-86), Madhav Singh Solanki (1991-92): A, B, C, D.",
     items=[["A", "M.C. Chagla"], ["B", "Y.B. Chavan"], ["C", "Bali Ram Bhagat"], ["D", "Madhav Singh Solanki"]])
P2.q(102, "42558911448", HIS, "Chronologically arrange the following NAM Summits :\n" + CA,
     ["A, C, D, B", "B, A, C, D", "D, A, B, C", "C, D, A, B"], 2,
     "Cairo 1964, Lusaka 1970, Colombo 1976, Havana 1979: B, A, C, D.",
     items=[["A", "Lusaka Summit"], ["B", "Cairo Summit"], ["C", "Colombo Summit"], ["D", "Havana Summit"]])
P2.q(103, "42558911449", AM, "Chronologically arrange the following U.S. Presidencies :\n" + CA,
     ["A, C, D, B", "B, A, C, D", "D, A, B, C", "A, D, C, B"], 4,
     "James Monroe (1817-25), Abraham Lincoln (1861-65), William Howard Taft (1909-13), Herbert Hoover (1929-33): A, D, C, B.",
     items=[["A", "James Monroe"], ["B", "Herbert Hoover"], ["C", "William Howard Taft"], ["D", "Abraham Lincoln"]])
P2.q(104, "42558911450", HIS, "Chronologically arrange the following treaties/agreements/pacts:\n" + CA,
     ["B, A, D, C", "C, A, B, D", "D, C, B, D", "A, D, C, B"], 1,
     "Sykes-Picot 1916, Versailles 1919, Lausanne 1923, Kellogg-Briand 1928: B, A, D, C.",
     items=[["A", "Treaty of Versailles"], ["B", "Sykes-Picot Agreement"], ["C", "Kellogg-Briand Pact"], ["D", "Treaty of Lausanne"]])
P2.q(105, "42558911451", SEC, "Chronologically arrange the following countries based on the year of their first nuclear test :\n" + CA,
     ["C, D, A, B", "C, B, D, A", "C, A, B, D", "C, B, A, D"], 4,
     "USSR 1949, UK 1952, France 1960, China 1964: C, B, A, D.",
     items=[["A", "France"], ["B", "UK"], ["C", "USSR"], ["D", "China"]])

P2.q(106, "42558911452", IRT, "Which among the following are true?\n" + MA,
     ["A and B Only", "B and D Only", "A, B and C Only", "B, C and D Only"], 3,
     "The Woodrow Wilson Chair at Aberystwyth (University of Wales), founded 1919, was first held by Alfred Zimmern; the second holder was C.K. Webster, not Morgenthau.",
     items=[["A", "First chair of international politics was founded at the University of Wales in 1919"],
            ["B", "The chair of international politics is named after Woodrow Wilson"],
            ["C", "The first occupant of the Woodrow Wilson chair was Alfred Zimmern"],
            ["D", "The second occupant of the Woodrow Wilson chair was Hans J. Morgenthou"]])
P2.q(107, "42558911453", IFP, "Which among the following are true about India's first area studies programme?\n" + MA,
     ["A, B and C Only", "A, B and D Only", "B, C and D Only", "B and C Only"], 2,
     "India's first area studies programme was the Department of African Studies at Delhi University, set up in 1955 to promote research on Africa.",
     items=[["A", "The programme was established in 1955"], ["B", "The programme was established in Delhi University"],
            ["C", "The programme's objective was to promote research on South Asia"],
            ["D", "The programme's objective was to promote research on Africa"]])
P2.q(108, "42558911454", SEA, "Which of the following are true of Asia Pacific Economic Cooperation (APEC) ?\n" + MA,
     ["A and B Only", "B and C Only", "A, B and C Only", "A, B, C, D"], 3,
     "APEC was set up in 1989, has its secretariat in Singapore and includes the US; it has 21 member economies, not 15.",
     items=[["A", "APEC was established in 1989"], ["B", "APEC is headquartered in Singapore"], ["C", "US is a member of APEC"], ["D", "APEC has 15 members"]])
P2.q(109, "42558911455", SEC, "Which of the following are true of Chemical Weapons Convention (CWC) ?\n" + MA,
     ["A and B Only", "B and C Only", "A, B and C Only", "B, C and D Only"], 4,
     "The CWC was signed in 1993 (in force 1997), so A is false; it has a preamble, 24 articles and three annexes, challenge inspections and a verification regime for scheduled chemicals.",
     items=[["A", "CWC was signed in 2003"], ["B", "CWC comprises a preamble, 24 articles and three annexes"],
            ["C", "CWC has 'challenge inspection' provision whereby any State Party in doubt about another State Party's compliance can request a surprise inspection"],
            ["D", "CWC has a verification regime for certain toxic chemicals and their precursors"]])
P2.q(110, "42558911456", IRT, "Which of the following are true of Morton Kaplan's models of international system ?\n" + MA,
     ["A, B and C Only", "A, B and D Only", "B, C and D Only", "A, B, C, D"], 2,
     "Kaplan's six models are balance of power, loose bipolar, tight bipolar, universal, hierarchical and unit veto; 'multipolar system' is not one of his named models.",
     items=[["A", "Universal International System"], ["B", "Hierarchical International System"], ["C", "Multipolar system"], ["D", "The Unit Veto system"]])
P2.q(111, "42558911457", IRT, "Which of the following are true ?\n" + MA,
     ["A and B Only", "B and C Only", "C and D Only", "A, B and C only"], 1,
     "Karl Deutsch developed the communication approach and Richard Snyder the decision-making approach; E.H. Carr was a classical realist and Niebuhr a Christian realist.",
     items=[["A", "Communication approach in international relations was developed by Karl Deutsch"],
            ["B", "Richard Snyder is associated with decision making approach in international relations"],
            ["C", "E. H. Carr is a leading expert of neo liberal approach in international relations"],
            ["D", "Reinhold Niebuhr is associated with Marxist approach in international relations"]])
P2.q(112, "42558911458", IRT, "Who among the following scholars are associated with post-structuralist approach to international relations?\n" + MA,
     ["A and B Only", "B and C Only", "C and D Only", "A, B, C and D"], 1,
     "Richard Ashley and James Der Derian are leading post-structuralists; Organski (power transition) and Weber (classical sociology) are not.",
     items=[["A", "Richard Ashley"], ["B", "James Der Derian"], ["C", "AFK Organski"], ["D", "Max Weber"]])
P2.q(113, "42558911459", IRT, "Who among the following are the scholars on neo-functionalism in international relations?\n" + MA,
     ["A, B and C Only", "B, C and D Only", "A and B Only", "C and D Only"], 3,
     "Ernst B. Haas and Leon Lindberg developed neo-functionalism (spillover in European integration); Kennan and Thompson were realists.",
     items=[["A", "Ernst B Hass"], ["B", "Leon Lindberg"], ["C", "George Kennan"], ["D", "Keneth W Thompson"]])
P2.q(114, "42558911460", SEC, "Which of the following groups have been declared as terrorist organisations by the Indian Ministry of Home Affairs?\n" + MA,
     ["A, B and C Only", "B, C and D Only", "A, C and D Only", "A, B, C and D"], 4,
     "All four (Al-Umar-Mujahideen, Khalistan Commando Force, Kangleipak Communist Party and Akhil Bharat Nepali Ekta Samaj) are on the MHA's list of banned terrorist organisations under UAPA.",
     items=[["A", "Al-Umar-Mujaheedin"], ["B", "Khalistan Commando Force"], ["C", "Kangleipak Communist Party"], ["D", "Akhil Bharat Nepali Ekta Samaj"]])
P2.q(115, "42558911461", IFP, "Which of the following states of India share border with Myanmar?\n" + MA,
     ["A and B Only", "B and C Only", "A, B and C Only", "A, B and D Only"], 1,
     "Arunachal Pradesh, Nagaland, Manipur and Mizoram border Myanmar; Meghalaya and Tripura do not.",
     items=[["A", "Arunachal Pradesh"], ["B", "Mizoram"], ["C", "Meghalaya"], ["D", "Tripura"]])
P2.q(116, "42558911462", UN, "Which of the following are true of IMF?\n" + MA,
     ["A and B Only", "B and D Only", "A, B and C Only", "A, B, C and D"], 2,
     "The IMF is headquartered in Washington DC and Camille Gutt was its first Managing Director; it came into being in December 1945 out of the Bretton Woods (not Paris) conference.",
     items=[["A", "IMF was established in 1946"], ["B", "The headquarter of IMF is in Washington DC"], ["C", "Paris Conference led to establishment of IMF"],
            ["D", "Camille Gutt is the first Managing Director of IMF"]])
P2.q(117, "42558911463", UN, "Which of the following are true of G-20?\n" + MA,
     ["A and B Only", "B and C Only", "A, B and C Only", "B, C and D Only"], 3,
     "The G20 was set up in 1999, has no permanent secretariat and held its first leaders' summit in 2008; the 15th summit (2020) was hosted virtually by Saudi Arabia, not the UAE.",
     items=[["A", "G-20 was established in 1999"], ["B", "G-20 does not have a secretariat"], ["C", "First G-20 summit was held 2008"],
            ["D", "15th G-20 summit was held in UAE"]])
P2.q(118, "42558911464", UN, "Which of the following are true of Trusteeship Council (TC) ?\n" + MA,
     ["A and B Only", "B and C Only", "C and D Only", "A, B, C and D"], 1,
     "NTA dropped this question; A (suspension in 1994) and B (Palau as the last trust territory) are true and East Timor was never a trust territory, but D is ambiguous because the TC's membership by 1994 was reduced to the five permanent members.",
     items=[["A", "Trusteeship Council suspended its operations in 1994"], ["B", "Palau was the last UN Trust territory to gain independence"],
            ["C", "East Timor was part of UN Trust Territory"], ["D", "Trusteeship Council consisted of five permanent members of the UN Security Council"]])
P2.q(119, "42558911465", HIS, "Which of the following are true of World War II?\n" + MA,
     ["A and B Only", "A, B and C Only", "C, B and D Only", "A, B, C and D"], 1,
     "WWII ended in 1945 and the Axis was Germany, Japan and Italy; Spain stayed out of the Allies and Franklin D. Roosevelt (not Wilson) was the US President.",
     items=[["A", "World War II ended in 1945"], ["B", "Axis Power consisted of Germany, Japan and Italy"],
            ["C", "France, Great Britain, US, Soviet Union and Spain were part of the Allied Force"],
            ["D", "Woodrow Wilson was the president of the US during World War II"]])
P2.q(120, "42558911466", HIS, "Which of the following are true of Cuban Missile Crisis?\n" + MA,
     ["A and B Only", "A, B and C Only", "C, B and D Only", "A, B and D Only"], 4,
     "The crisis of October 1962 under President Kennedy followed the failed Bay of Pigs invasion (1961); the Soviet leader was Khrushchev, not Brezhnev.",
     items=[["A", "Cuban Missile crisis occurred in 1962"], ["B", "Kennedy was the US President during the crisis"],
            ["C", "Brezhnev was the leader of the USSR during the crisis"], ["D", "Cuban Missile crisis followed the Bay of Pigs invasion"]])
P2.q(121, "42558911467", SEC, "Which of the following are true of India's nuclear doctrine?\n" + MA,
     ["A, B, C and D", "A, B and C Only", "B, C and D Only", "A, B and D Only"], 1,
     "The key accepts B, C and D: non-use against non-nuclear weapon states, authorisation of retaliation by the civilian political leadership through the NCA, and massive retaliation causing unacceptable damage; it treats A as not matching the 2003 wording ('building and maintaining a credible minimum deterrent').",
     items=[["A", "Building and maintaining a minimum credible nuclear deterrence"], ["B", "Non-use of nuclear weapons against non-nuclear weapons states"],
            ["C", "Nuclear retaliation attacks can be authorized by the civilian political leadership through the Nuclear Command Authority"],
            ["D", "Nuclear retaliation to a 1st strike will be massive and designed to inflict unacceptable damage"]])
P2.q(122, "42558911468", WA, "Which of the following are true of OPEC?\n" + MA,
     ["A, B, C Only", "A, B and D Only", "B, C and D Only", "A, B, C and D"], 1,
     "OPEC was founded in 1960 (Baghdad) by five oil producers and moved its headquarters from Geneva to Vienna in 1965; Russia has never been a member (it joined OPEC+ in 2016).",
     items=[["A", "OPEC was formed in 1960"], ["B", "OPEC was formed by five oil-producing countries"], ["C", "OPEC headquarter moved to Vienna in 1965"],
            ["D", "Russia became a member of OPEC in 1992"]])
P2.q(123, "42558911469", SEC, "Which of the following are related to cyber security threats?\n" + MA,
     ["A, B, C Only", "A, B and D Only", "B, C and D Only", "A, B, C and D"], 3,
     "Malware, phishing and ransomware are recognised cyber security threats; 'cyberware' is not a threat category.",
     items=[["A", "Cyberware"], ["B", "Malware"], ["C", "Phishing"], ["D", "Ransomware"]])
P2.q(124, "42558911470", CID, "Which of the following are true of ISRO's 101st launch mission?\n" + MA,
     ["A and C Only", "A, B and C Only", "B, C and D Only", "A, B, C and D"], 2,
     "PSLV-C61 carrying EOS-09 was launched on 18 May 2025 and failed; the problem arose in the third stage, not the fourth, so D is false.",
     items=[["A", "The mission was launched on 18 May 2025"], ["B", "The mission involved launch of EOS-09 satellite aboard the PSLV-61"],
            ["C", "The mission was not successful"], ["D", "After the launch, problem was observed in the 4th stage of the flight"]])
P2.q(125, "42558911471", SEA, "Which of the following are true about Quad?\n" + MA,
     ["A and C Only", "C and D Only", "B, C and D Only", "A, C and D Only"], 4,
     "The Quad is India, US, Japan and Australia; the first in-person leaders' summit was in Washington in September 2021 and India is the 2025 host. Countering China is not its stated objective.",
     items=[["A", "Quad is a grouping of four countries, namely, India, US, Japan and Australia"],
            ["B", "The stated objective of Quad is to counter the Chinese influence in the Indo-Pacific"],
            ["C", "The first in-person Quad Leaders' Summit was held in 2021 in Washington DC"],
            ["D", "India is the host country for Quad Leaders' Summit in 2025"]])

P2.q(126, "42558911472", SEC, "Match List-I with List-II :\n" + CA,
     ["A-IV, B-III, C-I, D-II", "A-II, B-III, C-IV, D-I", "A-III, B-IV, C-II, D-I", "A-I, B-III, C-II, D-IV"], 2,
     "North Korea's Reconnaissance General Bureau (II), UK's MI6 (III), Germany's BND (IV), Afghanistan's GDI (I).",
     lists={"heads": L("List-I (Country)", "List-II (External Intelligence Agency)"),
            "left": ["North Korea", "UK", "Germany", "Afghanistan"], "right": ["GDI", "RGB", "MI6", "BND"]})
P2.q(127, "42558911473", TBA, "Match List-I with List-II :\n" + CA,
     ["A-III, B-IV, C-I, D-II", "A-II, B-I, C-IV, D-III", "A-I, B-III, C-II, D-IV", "A-IV, B-III, C-I, D-II"], 4,
     "Said wrote Orientalism (IV), Chomsky Hegemony or Survival (III), Foucault Power (I) and Samir Amin Only People Make Their Own History (II).",
     lists={"heads": L("List-I (Author)", "List-II (Books)"),
            "left": ["Edward Said", "Noam Chomsky", "Michel Foucault", "Samir Amin"],
            "right": ["Power", "Only People Make Their Own History", "Hegemony or Survival: America's Quest for Global Dominance", "Orientalism"]})
P2.q(128, "42558911474", TBA, "Match List-I with List-II :\n" + CA,
     ["A-II, B-III, C-IV, D-I", "A-I, B-II, C-III, D-IV", "A-IV, B-III, C-II, D-I", "A-III, B-I, C-IV, D-II"], 1,
     "Beauvoir wrote The Second Sex (II), Enloe Bananas, Beaches and Bases (III), Mahasweta Devi Aranyer Adhikar (IV) and Spivak Outside in the Teaching Machine (I).",
     lists={"heads": L("List-I (Author)", "List-II (Books)"),
            "left": ["Simone de Beauvoir", "Cynthia Enloe", "Mahasweta Devi", "Gayatri Chakravorty Spivak"],
            "right": ["Outside in the Teaching Machine", "The Second Sex", "Bananas, Beaches and Bases: Making Feminist Sense of International Politics",
                      "Aranyar Adhikar (The Right of Forest)"]})
P2.q(129, "42558911475", UN, "Match List-I with List-II :\n" + CA,
     ["A-II, B-III, C-IV, D-I", "A-III, B-I, C-IV, D-II", "A-IV, B-II, C-III, D-I", "A-I, B-II, C-III, D-IV"], 2,
     "SAARC secretariat is in Kathmandu, Nepal (III); BIMSTEC in Dhaka, Bangladesh (I); SCO in Beijing, China (IV); ASEAN in Jakarta, Indonesia (II).",
     lists={"heads": L("List-I (Regional Organisation/Association)", "List-II (Location of the Secretariat)"),
            "left": ["SAARC", "BIMSTEC", "SCO", "ASEAN"], "right": ["Bangladesh", "Indonesia", "Nepal", "China"]})
P2.q(130, "42558911476", CID, "Match List-I with List-II :\n" + CA,
     ["A-II, B-III, C-IV, D-I", "A-III, B-I, C-IV, D-II", "A-IV, B-III, C-II, D-I", "A-I, B-II, C-III, D-IV"], 3,
     "The Karun rises in Iran (IV), the Amazon in Peru (III), the Volga in Russia (II) and the Mahaweli in Sri Lanka (I).",
     lists={"heads": L("List-I (River)", "List-II (Country of Origin)"),
            "left": ["Karun", "Amazon", "Volga", "Mahaweli"], "right": ["Sri Lanka", "Russia", "Peru", "Iran"]})
P2.q(131, "42558911477", SEC, "Match List-I with List-II :\n" + CA,
     ["A-IV, B-III, C-II, D-I", "A-I, B-IV, C-II, D-III", "A-III, B-I, C-IV, D-II", "A-IV, B-I, C-II, D-III"], 1,
     "Prithvi is Indian (IV), Harpoon American (III), Pongae North Korean (II) and Dongfeng Chinese (I).",
     lists={"heads": L("List-I (Missile)", "List-II (Country of Manufacture)"),
            "left": ["Prithvi", "Harpoon", "Pongae", "Dongfeng"], "right": ["China", "North Korea", "United States", "India"]})
P2.q(132, "42558911478", CP, "Match List-I with List-II :\n" + CA,
     ["A-III, B-I, C-II, D-IV", "A-II, B-III, C-IV, D-I", "A-III, B-II, C-I, D-IV", "A-IV, B-III, C-I, D-II"], 2,
     "Tahrir Square is in Cairo, Egypt (II); Pearl Square in Manama, Bahrain (III); Tiananmen Square in Beijing, China (IV); Revolution Square in Bucharest, Romania (I).",
     lists={"heads": L("List-I (Place of Protest)", "List-II (Country)"),
            "left": ["Tahrir Square", "Pearl Square", "Tiananmen Square", "Revolution Square"], "right": ["Romania", "Egypt", "Bahrain", "China"]})
P2.q(133, "42558911479", CID, "Match List-I with List-II :\n" + CA,
     ["A-IV, B-I, C-II, D-III", "A-IV, B-III, C-I, D-II", "A-III, B-II, C-IV, D-I", "A-I, B-III, C-IV, D-II"], 1,
     "Narges Mohammadi is Iranian (IV), Nihon Hidankyo Japanese (I), Linus Pauling American (II) and Albert Luthuli South African (III).",
     lists={"heads": L("List-I (Nobel Laureate)", "List-II (Country)"),
            "left": ["Narges Mohammadi", "Nihon Hidankyo", "Linus Carl Pauling", "Albert Luthuli"],
            "right": ["Japan", "United States", "South Africa", "Iran"]})
P2.q(134, "42558911480", PT, "Match List-I with List-II :\n" + CA,
     ["A-II, B-III, C-IV, D-I", "A-III, B-II, C-IV, D-I", "A-IV, B-III, C-I, D-II", "A-I, B-III, C-IV, D-II"], 1,
     "Gramsci: hegemony (II); Marx: historical materialism (III); Kant: perpetual peace (IV); Spykman: Rimland theory (I).",
     lists={"heads": L("List-I (Thinker)", "List-II (Concept/Ideas)"),
            "left": ["Antonio Gramsci", "Karl Marx", "Immanuel Kant", "Nicholas Spykman"],
            "right": ["Rimland Theory", "Hegemony", "Historical Materialism", "Perpetual Peace"]})
P2.q(135, "42558911481", SEC, "Match List-I with List-II :\n" + CA,
     ["A-IV, B-II, C-III, D-I", "A-IV, B-III, C-II, D-I", "A-I, B-II, C-III, D-IV", "A-I, B-III, C-IV, D-II"], 2,
     "Hezbollah is based in Lebanon (IV), Hamas in Gaza (III), Boko Haram in Nigeria (II) and Al Shabaab in Somalia (I).",
     lists={"heads": L("List-I (Radical Group)", "List-II (Primary Base)"),
            "left": ["Hezbollah", "Hamas", "Boko Haram", "Al Shabaab"], "right": ["Somalia", "Nigeria", "Gaza", "Lebanon"]})
P2.q(136, "42558911482", SEC, "Match List-I with List-II :\n" + CA,
     ["A-I, B-III, C-II, D-IV", "A-II, B-III, C-I, D-IV", "A-III, B-I, C-II, D-IV", "A-I, B-II, C-III, D-IV"], 4,
     "SALT-I limited strategic nuclear weapons (I); START-I limited warheads and delivery systems (II); the PTBT banned tests in the atmosphere, underwater and outer space (III); the NPT bars acquisition by non-nuclear states (IV).",
     lists={"heads": L("List-I (Nuclear Arms Control Agreement)", "List-II (Purpose)"),
            "left": ["SALT – I", "START – I", "PTBT", "NPT"],
            "right": ["Limits strategic nuclear weapons", "Limits the number of nuclear warheads and delivery systems",
                      "Bans atmospheric, underwater and outer-space nuclear tests", "Prohibits acquisition of nuclear weapons by non-nuclear states"]})
P2.q(137, "42558911483", CP, "Match List-I with List-II :\n" + CA,
     ["A-I, B-III, C-II, D-IV", "A-IV, B-III, C-I, D-II", "A-III, B-II, C-I, D-IV", "A-II, B-III, C-IV, D-I"], 4,
     "The US House of Representatives has a 2-year term (II), Canada's House of Commons up to 5 years (III), Argentina's Chamber of Deputies 4 years (IV) and Mexico's Chamber of Deputies 3 years (I).",
     lists={"heads": L("List-I (Country)", "List-II (Term of Lower House)"),
            "left": ["United States", "Canada", "Argentina", "Mexico"], "right": ["3 years", "2years", "5 years", "4 years"]})
P2.q(138, "42558911484", CID, "Match List-I with List-II :\n" + CA,
     ["A-II, B-IV, C-I, D-III", "A-II, B-III, C-I, D-IV", "A-I, B-II, C-III, D-IV", "A-IV, B-II, C-III, D-I"], 1,
     "Mauritius is in the Indian Ocean (II), Fiji in the Pacific (IV), the Bahamas in the Atlantic (I) and Cyprus in the Mediterranean (III).",
     lists={"heads": L("List-I (Island Country)", "List-II (Location)"),
            "left": ["Mauritius", "Fiji", "Bahamas", "Cyprus"], "right": ["Atlantic Ocean", "Indian Ocean", "Mediterranean", "Pacific Ocean"]})
P2.q(139, "42558911485", EUR, "Match List-I with List-II :\n" + CA,
     ["A-IV, B-I, C-II, D-III", "A-II, B-III, C-I, D-IV", "A-III, B-I, C-II, D-IV", "A-II, B-IV, C-III, D-I"], 1,
     "Kyrgyzstan: Bishkek (IV); Uzbekistan: Tashkent (I); Turkmenistan: Ashgabat (II); Tajikistan: Dushanbe (III).",
     lists={"heads": L("List-I (Country)", "List-II (Capital)"),
            "left": ["Kyrgyzstan", "Uzbekistan", "Turkmenistan", "Tajikistan"], "right": ["Tashkent", "Ashgabat", "Dushanbe", "Bishkek"]})
P2.q(140, "42558911486", AM, "Match List-I with List-II :\n" + CA,
     ["A-IV, B-III, C-II, D-I", "A-III, B-II, C-IV, D-I", "A-II, B-IV, C-III, D-I", "A-IV, B-II, C-III, D-I"], 1,
     "Lincoln: abolition of slavery (IV); Wilson: Fourteen Points (III); F.D. Roosevelt: the New Deal (II); Trump: Make America Great Again (I).",
     lists={"heads": L("List-I (Leader)", "List-II (Noted Policy/ Slogan)"),
            "left": ["Abraham Lincoln", "Woodrow Wilson", "Franklin D. Roosevelt", "Donald Trump"],
            "right": ["Making America Great Again", "The New Deal", "The Fourteen Points", "Abolition of Slavery"]})

P2.q(141, "42558911488", IFP, "Which of the following is not true about Operation Sindoor?",
     ["Operation Sindoor is a military action on Pakistan terror hideouts in response to the terror attacks in Pahalgam",
      "India attacked nine terror sites, all located in Pakistan-occupied Jammu and Kashmir",
      "Pakistan responded to India's May 07 attack with drone and missile attacks",
      "India responded to Pakistan's retaliation with attacks on Pakistan's air bases"], 2,
     "The passage says the nine sites were in Pakistan and Pakistan-occupied Jammu and Kashmir, not all in PoJK.", group="sindoor")
P2.q(142, "42558911489", IFP, "How did Pakistan respond to India's May 07 military action?",
     ["Pakistan reluctantly supported India's military action", "Pakistan appealed to the UN Security Council to intervene",
      "Pakistan attacked India with drones and missiles", "Pakistan called President Trump to put pressure on India to stop further attack"], 3,
     "Instead of supporting India's action, Pakistan decided to attack India with drones and missiles.", group="sindoor")
P2.q(143, "42558911490", IFP, "On which date India and Pakistan agreed to a ceasefire?",
     ["May 8", "May 10", "May 11", "May 12"], 2,
     "On May 10, after a call from Pakistan, both countries agreed to stop firing from 5 PM that day.", group="sindoor")
P2.q(144, "42558911491", IFP, "Which of the following is not part of India's policy on terrorism announced by PM Modi on May 12?",
     ["India reserves the right to respond to any future terror attack on India", "India will not tolerate nuclear blackmail",
      "India will not distinguish between terrorist and their backers",
      "India will send all-party delegation to foreign capitals each time after a terror attack to expose Pakistan's role"], 4,
     "The three-fold policy covered responding to attacks, rejecting nuclear blackmail and not distinguishing terrorists from backers; all-party delegations are not part of it.", group="sindoor")
P2.q(145, "42558911492", IFP, "Which of the following is true about India's attack on terror sites on May 07?",
     ["Some of the sites were Pakistani military installations", "One of the sites was a civilian entity",
      "The attack was focused, measured and escalatory in nature", "The attack was focused, measured and non-escalatory in nature"], 4,
     "The passage describes India's actions as focused, measured and non-escalatory, with no Pakistani military facilities targeted.", group="sindoor")

P2.q(146, "42558911494", EUR, "When was NATO established?",
     ["In late 1930s", "In late 1940s", "In early 1950s", "In late 1950s"], 2,
     "The passage's 76-year history (2025) points to 1949, when the North Atlantic Treaty was signed: the late 1940s.", group="nato")
P2.q(147, "42558911495", EUR, "What has been Trump's stand on NATO since his return to office?",
     ["Trump has stood by NATO's core principles", "Trump has stopped US's financial contribution to NATO",
      "Trump has raised questions on NATO's core principles", "Trump has advocated for relocating NATO headquarter to the US"], 3,
     "Since returning to office Trump has questioned the two core principles of NATO's collective defence commitment.", group="nato")
P2.q(148, "42558911496", EUR, "Which of the following is incorrect?",
     ["The US Congress has passed a law that prohibits the President from withdrawing US from NATO without the former's consent",
      "It won't be a surprise if the Trump administration withdraws US from NATO",
      "The US Supreme Court is unlikely to do anything if Trump withdraws US from NATO",
      "Marco Rubio did not support US's association with NATO when he was a senator"], 4,
     "As a senator, Rubio cosponsored the 2023 bill barring withdrawal from NATO without congressional assent, so statement 4 is incorrect.", group="nato")
P2.q(149, "42558911497", EUR, "Which of the following is true of NATO?",
     ["NATO's collective defence commitment remains strong",
      "All NATO members are now spending more than 3% of GDP on their defence due to pressure from Trump",
      "Trump has threatened not to defend any NATO member irrespective of their defence spending",
      "NATO faces its history's gravest crisis in the second Trump administration"], 4,
     "The passage opens by saying none of NATO's past crises has been as grave as what it confronts today under Trump.", group="nato")
P2.q(150, "42558911498", EUR, "Which of the following is not true.",
     ["Trump has high respect for NATO",
      "All European members of NATO supported the UN resolution of February 2025 that condemned Russia's invasion of Ukraine",
      "US was the only NATO member which opposed the February 2025 UN resolution that condemned Russian invasion of Ukraine",
      "Many NATO members have significantly increased their defence spending since 2014"], 1,
     "The passage speaks of Trump's low regard for the alliance, so 'high respect' is not true; the other statements follow from the passage.", group="nato")
