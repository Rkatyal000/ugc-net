"""UGC-NET June 2023 · 2023-06-22 · Shift 2 — real UGC-NET Politics incl. IR (090) paper, transcribed verbatim.

Source is a "PREVIEW QUESTION BANK(Dual)" HTML export: each row carries the question number and the client question id,
which is the Question Id used by the official key.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyqformat import PYQPaper

META = {"exam": "UGC-NET June 2023", "date": "2023-06-22", "shift": "Shift 2",
        "source_pdf": "ugc-net-2023-politics-including-international-relations-question-paper-pdf-jun-22-2023-shift-2-1779088047.pdf",
        "key": "data/pyq/pyq-2023-06-22.key.json"}
P1 = PYQPaper("paper1")
P2 = PYQPaper("paper2")

SC = "Choose the correct answer from the options given below:"
SMA = "Choose the most appropriate answer from the options given below:"
TWO = "Given below are two statements:"
TAIL_C = "In the light of the above statements, choose the correct answer from the options given below:"
TAIL_MA = "In the light of the above statements, choose the most appropriate answer from the options given below:"
ST = ["Both Statement I and Statement II are true.", "Both Statement I and Statement II are false.",
      "Statement I is true but Statement II is false.", "Statement I is false but Statement II is true."]
SCOR = ["Both Statement I and Statement II are correct.", "Both Statement I and Statement II are incorrect.",
        "Statement I is correct but Statement II is incorrect.", "Statement I is incorrect but Statement II is correct."]
SCOR2 = ["Both Statement I and Statement II are correct", "Both Statement and Statement II are incorrect",
         "Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct"]
AR = ["Both A and R are true and R is the correct explanation of A",
      "Both A and R are true but R is not the correct explanation of A",
      "A is true but R is false", "A is false but R is true"]


def L(*texts):
    return [[chr(65 + i), t] for i, t in enumerate(texts)]


def SI(a, b):
    return [["Statement I", a], ["Statement II", b]]


GROUPS1 = {
    "g1": {"title": "The following table shows the average speed (in km per hour) of five different trains A-E during six days of a week from Monday through Saturday. Some data is missing in the table ( indicated as '-') that you are expected to calculate, if required. Based on the data in the table, answer the question that follows:",
           "text": "Train - wise speed (in km/hour) on different Days",
           "table": {"headers": ["Train", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                     "rows": [["A", "72", "80", "-", "64", "54", "-"],
                              ["B", "88", "-", "80", "84", "72", "90"],
                              ["C", "54", "70", "72", "-", "64", "60"],
                              ["D", "-", "120", "95", "-", "90", "110"],
                              ["E", "72", "80", "84", "75", "-", "-"]]}},
    "g2": {"title": "Read the following passage and answer the question:",
           "text": (
               "Protection and conservation of forests and wildlife are essential to maintain the earth's health and environment. "
               "Forests play a key role in the maintenance of climate, rain-patterns, water and soil conservation.\n"
               "India has 16 percent of the world's population with only 2.4 percent of its land area. There is much pressure on our "
               "natural resources including forests. Due to increasing consumerism and nature- hostile activities, the forest-cover is "
               "finishing very fast.\n"
               "Thousands of snails, frogs, rats, earthworms, cockroaches and other animals are killed for dissection in schools, "
               "colleges and laboratories for experiments. This disturbs the ecological balance.\n"
               "There is mindless destruction of forests for timber, firewood and fuel. Every year there is a loss of about 1.3 lakh "
               "hectares of forest area in India because of indiscriminate clearing of forests for cultivation, quarrying and large "
               "dams and irrigation projects. Over-grazing has also taken its toll. The result is serious ecological imbalance and "
               "environment degradation.\n"
               "Conservation of forests and wildlife is also important as they make life beautiful and colourful. Their proper "
               "protection and conservation also means a continuous and adequate supply of food, fodder, medicines, timber etc.")},
}
GROUPS2 = {
    "k1": {"title": "Read the Passage given below and answer the question.",
           "text": (
               "VICTORY CELEBRATIONS - JANUARY 1924\n"
               "More than 30,000 people joined the victory celebrations held in Borsad on 12 January 1924. People came from Ahmedabad "
               "and Mumbai also. The presence of women electrified the atmosphere. Men added colour of their own: \"Patidars confident "
               "of their achievements and of their importance; well-built Baraiyas and patanwadias with their long sticks and their "
               "hubble-bubbles and Garasias with their large turbans\". Addressing them, Patel said: \"During this short struggle, you "
               "have made great sacrifices. You have exhibited great courage, maintained unity, and shown great enthusiasm. We have "
               "gained this victory because we walked along the path shown by the great saint who is now in jail.\" Gandhiji wrote in "
               "'Young India', \"These achievements in Kheda and Borsad are a great tribute to Vallabh Bhai's magnificent organizing "
               "and administrative ability. The Borsad satyagraha is a magnificent example of public activity governed by public "
               "consideration\".")},
    "k2": {"title": "Read the passage given below and answer the questions from.",
           "text": (
               "PRINCIPLES OF EXTREME IDEALISM\n"
               "State is the highest development of man's personality. It is march of God on earth. Therefore, whatever is done by the "
               "state is moral and justifiable. State is the end and individuals are the means. Without state, individuals have no "
               "value. Whatever is good for state is good for individuals. Therefore, individual should obey the orders of the state. "
               "He should consider it his duty to carry out the orders of the state. The state is the embodiment of real will of the "
               "individuals. Real freedom of a man consists in obeying all orders of the state. State is representative of highest "
               "virtue. It possesses its own personality distinct to individuals of which it is constituted. A man carrying out its "
               "order thinks that he is carrying out his own real will and feels real freedom. Extreme idealists sacrifice individual "
               "at the alter of state.")},
}

# ---------------------------------------------------------------- Paper I
DI = "Data Interpretation"
P1.q(1, "2251", DI, "For train A, if the average speed on Saturday is 20% more than that on Wednesday and the mean of the average speeds over all the six days is 67 km/hour then what is the average speed on Saturday?",
     ["70 km/hour", "72 km/hour", "74 km/hour", "75 km/hour"], 2,
     "Let Wednesday = x, Saturday = 1.2x. Total = 6 x 67 = 402 = 72+80+64+54 + 2.2x = 270 + 2.2x, so x = 60 and Saturday = 72 km/hour.", group="g1")
P1.q(2, "2252", DI, "If the mean of the average speeds of train C during all the six days is 25% less than the average speed of train B on Saturday, then the average speed of train D on Tuesday is approximately ___% more than that of train C on Thursday?",
     ["41", "35", "38", "32"], 1,
     "Mean for C = 0.75 x 90 = 67.5, total 405; known days sum to 320, so C on Thursday = 85. D on Tuesday = 120: (120-85)/85 = 41.2%, about 41.", group="g1")
P1.q(3, "2253", DI, "Train D runs 150 km more on Monday than that on Thursday and times taken by the train on Monday and Thursday are 5 hour and 4 hours, respectively. If the average speed of this train on Monday is 15 km/hour more than that on Thursday, then the mean of the distance travelled by the train on Monday and Thursday is",
     ["365 km", "357 km", "370 km", "375 km"], 4,
     "Thursday speed v, Monday v+15: 5(v+15) - 4v = 150 gives v = 75. Distances 450 km and 300 km; mean = 375 km.", group="g1")
P1.q(4, "2254", DI, "If train B covers a total distance of 3400 km during all the six days by taking a total time of 40 hours, then the average speed of this train during all the six days together is ___% less than the average speed of this train on Monday. (Rounded-off to two digits after decimal)",
     ["6.33", "4.67", "3.41", "5.25"], 3,
     "Overall average = 3400/40 = 85 km/h; Monday = 88. (88-85)/88 x 100 = 3.41% less.", group="g1")
P1.q(5, "2255", DI, "For train E, if the ratio of average speed on Saturday and Friday is 5:3, then the average speed on Saturday is ___% more than that on Friday.",
     ["66 2/3", "33 2/3", "55 2/3", "77 2/3"], 1,
     "Saturday : Friday = 5 : 3, so Saturday is (5-3)/3 = 2/3 = 66 2/3% more than Friday.", group="g1")

TA = "Teaching Aptitude"
P1.q(6, "2256", TA, "A Social Studies teacher assigns an online collaborative learning project to her students on ancient civilizations. The students are divided into groups of four. One student finds difficulty in exploring relevant information online. What would be the most effective way the student needs to adopt?",
     ["Ask the teacher to provide the required information.", "Rely solely on his own efforts to find the information.",
      "Seek assistance from his group members and discuss possible research sources.", "Abandon the project since he cannot find the information online."], 3,
     "Collaborative learning works through peer support: the student should seek help from group members and discuss sources together.")
P1.q(7, "2257", TA, "Which of the following can be used for virtual field trips?\n" + SMA,
     ["C, D and E only", "C and E only", "A, B, D and E only", "A, and B only"], 2,
     "Virbela and Second Life are immersive 3D virtual worlds in which learners can take virtual field trips; Prezi, Kahoot and Flipgrid are presentation, quiz and video-discussion tools.",
     items=L("Prezi", "Kahoot", "Virbela", "Flipgrid", "Second life"))
P1.q(8, "2258", TA, TWO + "\nIn the light of the above statements, choose the correct answer the from the options given below:",
     ["Both Statements I and Statement II are true.", "Both Statements I and Statement II are false.",
      "Statement I is true but Statement II is false.", "Statement I is false but Statement II is true."], 1,
     "Situated cognition locates thinking in social and physical contexts, and a schema is a mental framework for organising and interpreting information; both statements are true.",
     items=SI("Situated cognition is the idea that thinking is located in social and physical contexts, not within an individual's mind.",
              "Schema is a concept or frame work that exists in a person's mind to organize and interpret information."))
P1.q(9, "2259", TA, TWO + "\n" + TAIL_C,
     ["Both Statement I and Statement II are true.", "Both Statement I and Statement II are false.",
      "Statement I is true but Statement II is false.", "Statement I is false but Statement II is true."], 2,
     "The definitions are swapped: conscious, effortful transfer is high-road transfer, while automatic, often unconscious transfer is low-road transfer. Both statements are false.",
     items=SI("The transfer of learning from one situation to another that is conscious and effortful is low-road transfer.",
              "The automatic, often unconscious, transfer of learning to another situation is high-road transfer."))
P1.q(10, "2260", TA, "Which of the following are the examples of Authentic assessement?\n" + SC,
     ["A, B and C Only", "B and D Only", "C and D Only", "A and C Only"], 3,
     "The key accepts student self-assessment and exhibitions: both require learners to perform or judge real tasks, whereas grading is a reporting device; NTA did not count portfolios here, though they are often listed as authentic assessment.",
     items=L("Grading", "Student's self-assessment", "Portfolios", "Exhibitions"))

RA = "Research Aptitude"
P1.q(11, "2261", RA, "As compared to quantitative researchers, qualitative researchers lay more emphasis on",
     ["measurement", "causality", "context", "generalization"], 3,
     "Qualitative research studies phenomena in their natural setting and stresses context, whereas measurement, causality and generalization are quantitative concerns.")
P1.q(12, "2262", RA, "The criterion of 'transferability' in qualitative research is equivalent to which of the following criteria in quantitative research?",
     ["internal validity", "external validity", "reliability", "objectivity"], 2,
     "In Lincoln and Guba's trustworthiness criteria, transferability parallels external validity (credibility = internal validity, dependability = reliability, confirmability = objectivity).")
P1.q(13, "2263", RA, TWO + "\n" + TAIL_C,
     ["Both Statement I and Statement II are true.", "Both Statement I and Statement II are false.",
      "Statement I is true but Statement II is false.", "Statement I is true but Statement II is true."], 4,
     "NTA dropped this question; the intended answer (Statement I false, Statement II true) was misprinted in option 4 as 'Statement I is true but Statement II is true'.",
     items=SI("Content analysis cannot be applied to visual materials.",
              "It is difficult to ascertain answers to 'why?' questions through content analysis."))
P1.q(14, "2264", RA, "In conducting One way analysis of Variance, which of the following test statistics would be used?",
     ["Z", "t", "X² (chi square)", "F"], 4,
     "One-way ANOVA compares between-group and within-group variance using the F ratio.")
P1.q(15, "2265", RA, "In the text of a research article, if a reference is cited by writing the author name followed by \"et al.\", which among the following could represent the mumber of authors involved in the cited study?\n" + SMA,
     ["A and B Only", "B and C Only", "C and D Only", "B, C and D Only"], 3,
     "'et al.' is used for works with three or more authors (APA 7th edition); one or two authors are always named in full, so 3 and 4 are possible.",
     items=L("1", "2", "3", "4"))

CO = "Communication"
P1.q(16, "2266", CO, "In the ritualistic view of communication, individuals exchange understanding for",
     ["Accumulation of information", "Promotion of self-interest", "Communion and fraternity", "Logocentric presence"], 3,
     "James Carey's ritual view treats communication as sharing and participation that maintains community, i.e. communion and fellowship, not transmission of information.")
P1.q(17, "2267", CO, "Another term commonly used to refer to the medium of communication is",
     ["Carrier", "Transporter", "Vehicle", "Channel"], 4,
     "In communication models the medium through which a message travels is called the channel.")
P1.q(18, "2268", CO, "Which of the following, according to Aristotle, will contribute for a communication's credibility?\n" + SC,
     ["A, B, C Only", "B, C, D Only", "C, D, E Only", "A, B, D Only"], 3,
     "Aristotle's ethos rests on practical wisdom (phronesis), virtue/trustworthiness (arete) and goodwill (eunoia).",
     items=L("Personal appearance", "Peculiar mannerisms", "Goodwill", "Trustworthiness", "Wisdom"))
P1.q(19, "2269", CO, TWO + "\n" + TAIL_MA, SCOR, 1,
     "Much non-verbal behaviour (gestures, emblems) is culturally arbitrary, yet a large part (facial expressions of emotion, iconic gestures) is iconic and broadly universal; both statements are accepted as correct.",
     items=SI("Much of non-verbal communication is based on arbitrary use of symbols by different cultures.",
              "A great amount of non-verbal communication is iconic and possibly understood universally."))
P1.q(20, "2270", CO, TWO + "\n" + TAIL_MA,
     ["Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect",
      "Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct"], 3,
     "New media have fostered an 'ideology of limitless communication', and they promote, not oppose, electronically extended interactivity; so Statement I is correct and II incorrect.",
     items=SI("The new means of communication has promoted an 'ideology of limitless' communication.",
              "The new means of communication are against electronically extended interactivity among individuals."))

MR = "Mathematical Reasoning"
P1.q(21, "2271", MR, "A takes 2 hours more than B to walk P km, but if A doubles his speed, then he can make it in one hour less than B. How much time does B require for walking P km?",
     ["4 hours", "3 hours", "5 hours", "3.5 hours"], 1,
     "If B takes t hours, A takes t+2; at double speed A takes (t+2)/2 = t-1, so t+2 = 2t-2 and t = 4 hours.")
P1.q(22, "2272", MR, "Average score of a class of 60 students in an examination is 43. If the average score of the students who have passed is 52 and that of who have failed is 16, then what is the percentage of failed students?",
     ["25 %", "28 %", "30 %", "20 %"], 1,
     "Total = 2580. With p passed: 52p + 16(60-p) = 2580, so 36p = 1620, p = 45; failed = 15 = 25%.")
P1.q(23, "2273", MR, "If (a-b) : (b-c) : (c-d) = 1 : 2 : 3 then what is the value of (a + d) : c ?",
     ["1:2", "2:1", "4:1", "3:1"], 2,
     "Take d = 0: c = 3k, b = 5k, a = 6k. Then (a+d) : c = 6k : 3k = 2 : 1.")
P1.q(24, "2274", MR, "In a certain language code, DIAMOND is coded as VQYMKLV. How is CRUELTY coded?",
     ["WHFVMFB", "XIFVMFB", "WHEUNFA", "WIEUNGA"], 3,
     "Each letter is replaced by its opposite letter (A-Z, B-Y...) moved one step back: D-W-V, I-R-Q, A-Z-Y. So C-X-W, R-I-H, U-F-E, E-V-U, L-O-N, T-G-F, Y-B-A: WHEUNFA.")
P1.q(25, "2275", MR, "A dealer marks his goods 25% above the cost price and then allows 10% discount on it. What is the cost price of an article on which he gains ₹50 ?",
     ["₹350", "₹380", "₹400", "₹425"], 3,
     "SP = 1.25 x 0.9 = 1.125 CP, so gain = 0.125 CP = 50 and CP = ₹400.")

LR = "Logical Reasoning"
P1.q(26, "2276", LR, "Arrange the following terms in order of increasing intension.\n" + SC,
     ["D, A, B, C", "D, B, A, C", "C, A, B, D", "A, C, B, D"], 2,
     "Intension (connotation) increases as terms become more specific: athlete, ball player, baseball player, fielder = D, B, A, C.",
     items=L("Baseball player", "Ball player", "Fielder", "Athlete"))
P1.q(27, "2277", LR, "\"I admit that there are people for whom even the existence of God is a big question. My answer is that I do not address them, but that I presuppose a minimum of reason in my readers.\" Identify the informal fallacy committed in the above statement.",
     ["Slippery slope", "Begging the question", "Straw Man", "Complex question"], 2,
     "The key treats it as a straw man: instead of engaging the doubters' actual position, the speaker recasts them as people lacking a minimum of reason and dismisses that weaker caricature.")
P1.q(28, "2278", LR, TWO + "\n" + TAIL_MA, SCOR, 4,
     "Inductive arguments are strong or weak, not valid or invalid (that is for deductive ones), so Statement I is incorrect; a strong inductive argument with all true premises is cogent, so II is correct.",
     items=SI("Inductive arguments can be invalid or valid.",
              "A strong inductive argument that has all true premises is called a \"cogent\" argument."))
P1.q(29, "2279", LR, "\"If the plane takes off from the airstrip B then it is south bound. The plane did not take off from the airstrip B, therefore it is not southbound.\" Identify the formal fallacy in the above argument.",
     ["Exclusive premises", "Fallacy of four terms", "Affirming the consequent", "Denying the antecedent"], 4,
     "The form 'If p then q; not p; therefore not q' is the fallacy of denying the antecedent.")
P1.q(30, "2280", LR, "In which of the following arguments the middle term is always positively related to the major term only, there being no negative instances of their agreement in absence?",
     ["All knowable objects are nameable. The pot is a knowable object. Therefore, pot is nameable.",
      "No non-fiery things have smoke. This hill has smoke. Therefore this hill is not non-fiery.",
      "All things which have smoke have fire. This hill has smoke. Therefore, this hill has fire.",
      "What is not different-from-other-elements has no smell. The earth has smell. Therefore, earth is different from other elements."], 1,
     "This is the Nyaya kevalanvayi (purely affirmative) inference: 'knowable' and 'nameable' apply to everything, so no negative instance exists.")

ICT = "ICT"
P1.q(31, "2281", ICT, TWO + "\n" + TAIL_C,
     ["Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
      "Statement I is true but Statement II is false", "Statement I false but Statement II is true"], 4,
     "Microsoft Windows is an operating system, not a web browser, so Statement I is false; Google, Yahoo and Bing are search engines, so II is true.",
     items=SI("Google Chrome, Microsoft Windows, and Apple Safari are examples of Web Browsers.",
              "Google, Yahoo, and Bing are examples of Web Search Engines."))
P1.q(32, "2282", ICT, "Consider the following computer memory hierarchy diagram:\nProcessor\nRegisters\nCache Memory\nRandom Access Memory\nSolid State Storage\nMagnetic Hard Disk\nOptical Disk Storage\nMagnetic Tape\nAs you travel down the memory hierarchy diagram shown above, then which of the following is true?",
     ["decreasing cost per bit and decreasing access time", "increasing cost per bit and increasing access time",
      "increasing cost per bit and decreasing access time", "decreasing cost per bit and increasing access time"], 4,
     "Moving down from registers to tape, memory becomes cheaper per bit and larger but slower, i.e. access time increases.")
P1.q(33, "2283", ICT, "Match List I with List II\n" + SC,
     ["A- IV, B- II, C- I, D-III", "A- I, B- IV, C- III, D-II", "A- IV, B- I, C-II, D-III", "A- III, B- I, C- II, D-IV"], 3,
     "Service of Internet = World Wide Web, web browser = Microsoft Edge, e-mail client = Microsoft Outlook, search engine = Microsoft Bing: A-IV, B-I, C-II, D-III.",
     lists={"heads": ["List-I (Internet Related Terms)", "List-II (Context)"],
            "left": ["Service of Internet", "Web Browser", "E-mail Client Software", "Web Search Engine"],
            "right": ["Microsoft Edge", "Microsoft Outlook", "Microsoft Bing", "World Wide Web"]})
P1.q(34, "2284", ICT, "Given below are two statements regarding MS-Excel:\n" + TAIL_C, ST, 2,
     "Filling 4, 8 continues the step of 4 giving 12, 16, 20, so Statement I is false; in =A3*$A$1 the A1 reference is absolute and A3 is relative, so II is false too.",
     items=SI("Cell E9 contains the value 4 and E10 contains the value 8. You select both the cells and drag the fill handle down to E13. The contents of cells E11, E12 and E13 will be 9, 10 and 11, respectively.",
              "The formula =A3*$A$1 has the reference to cell A1 set as a relative reference while the reference to cell A3 is an absolute reference."))
P1.q(35, "2285", ICT, "Given below are two statements with reference to different number systems:\n" + TAIL_C, ST, 1,
     "D6C1 hex = 13x4096 + 6x256 + 12x16 + 1 = 54977; A35B hex = 10x4096 + 3x256 + 5x16 + 11 = 41819. Both are true.",
     items=SI("(D6C1)₁₆ = (54977)₁₀", "(41819)₁₀ = (A35B)₁₆"))

PDE = "People, Development & Environment"
P1.q(36, "2286", PDE, "Photovoltaic cells are made up of",
     ["p-type of semiconductor only", "n-type of semiconductor only", "a combination of p and n type of semiconductor",
      "Neither p nor n type of semiconductor"], 3,
     "A solar cell is a p-n junction: light creates electron-hole pairs that the junction field separates to give current.")
P1.q(37, "2287", PDE, "What is the correct sequence of processes involved in particle removal from largest to smallest in waste water treatment?\n" + SC,
     ["C, A, B", "A, B, C", "B, A, C", "A, C, B"], 1,
     "Screening removes the largest solids, sedimentation then settles suspended particles, and flocculation aggregates the finest colloidal particles: C, A, B.",
     items=L("Sedimentation", "Flocculation", "Screening"))
P1.q(38, "2288", PDE, "Which of the following are used as disinfectant during water treatment.\n" + SMA,
     ["A, B, C Only", "A, B, D Only", "A, C, E Only", "B, D, E Only"], 3,
     "Chlorine, ozone and ultraviolet radiation are the standard disinfectants in water treatment; phosphorus and nitrogen are nutrients, not disinfectants.",
     items=L("Chlorine", "Phosphorous", "Ozone", "Nitrogen", "Ultraviolet Rays"))
P1.q(39, "2289", PDE, "Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R\nIn the light of the above statements, choose the correct answer from the options given below:",
     ["Both A and R are true and R is the correct explanation of A.", "Both A and R are true and R is NOT the correct explanation of A.",
      "A is true but R is false.", "A is false but R is true."], 3,
     "VOCs are reported as non-methane hydrocarbons precisely because methane is relatively unreactive in photochemical smog; so A is true and R is false.",
     items=[["Assertion A", "Volatile Organic compounds (VOCs) often are measured in the atmosphere as non-methane hydrocarbons."],
            ["Reason R", "Methane is highly reactive in photochemical smog formation."]])
P1.q(40, "2290", PDE, TWO + "\nIn the light of the above statement, choose the correct answer from the options given below:",
     ["Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
      "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"], 2,
     "The definitions are swapped: the floodway is the lowest part reserved for flood flows, and the flood fringe is where regulated development may be permitted. Both are false.",
     items=SI("Flood fringe is the lowest part of the flood plain, where no development is permitted and which is reserved for the passage of flood flows.",
              "Floodway is an area of floodplain land where filling and development may be permitted subject to land use and building code regulations designed to minimize damage."))

HE = "Higher Education System"
P1.q(41, "2291", HE, "The Sadler commission (1717-19) recommended the establishment of ____ in Indian universities.",
     ["The senate", "The court", "Counselling centres", "Grievance cells"], 2,
     "The Sadler (Calcutta University) Commission, 1917-19, proposed replacing the senate with a large, representative Court, alongside an Executive Council and an Academic Council.")
P1.q(42, "2292", HE, "The Ram Murti Review committee recommended that admission to higher education must be",
     ["Universal", "Reservation-based", "Selective", "Free from payment"], 3,
     "The Ramamurti Committee (1990) reviewing NPE 1986 held that admission to higher education should be selective.")
P1.q(43, "2293", HE, "Which of the following were suggestions of Kothari Commission regarding university education?\nChoose the correct answer form the options given below:",
     ["A, B, C Only", "B, C, D Only", "C, D, E Only", "B, D, E Only"], 2,
     "The Kothari Commission (1964-66) asked for a reorganised UGC, more university autonomy and student representation in academic bodies; it did not ask to close the UGC.",
     items=L("Closure of the University Grants Commission.", "Re-organisation of the University Grants Commission.",
             "More autonomy to universities for reforms in teaching and research.",
             "Students representation in the academic councils of the universities.", "Non-expansion of Inter-university council."))
P1.q(44, "2294", HE, "Write the correct chronological order of the following commissions and committees on Higher Education in India.\n" + SC,
     ["B, E, D, C, A", "E, A, B, C, D", "C, D, A, E, B", "D, E, C, B, A"], 4,
     "Hunter Commission 1882, Indian Universities Commission 1902, Calcutta University (Sadler) Commission 1917, Hartog Committee 1929, Sargent Plan 1944: D, E, C, B, A.",
     items=L("Sargent Plan", "Hartog committee", "Calcutta university commission", "Hunter commission", "Indian university commission"))
P1.q(45, "2295", HE, TWO + "\nIn the light of the above statements, choose the most appropriate answer form the options given below:", SCOR, 3,
     "The early universities did neglect modern Indian languages (Statement I correct); Sir Alexander Grant's 1862 proposal to drop them from examinations was in fact accepted at Bombay, so Statement II is incorrect.",
     items=SI("In the early days, the pioneer Indian universities neglected the teaching of modern Indian languages.",
              "In 1862, Alexander Grant, Director of public Instruction, suggested the abolition of all modern Indian languages from all university examinations but the suggestion was not accepted."))

CM = "Comprehension"
P1.q(46, "2296", CM, "Our natural resources are under pressure because",
     ["Other nations are using our natural resources.", "Animals are killed for dissection.",
      "India has 16 percent of the world's population and only 2.4 percent of its land area.", "The government does not care."], 3,
     "The passage links the pressure on natural resources directly to India having 16% of the world's population on 2.4% of its land.", group="g2")
P1.q(47, "2297", CM, "There is a loss of 1.3 lakh hectares of forest land",
     ["Annualy", "Monthly", "Bi-annualy", "Every ten years"], 1,
     "The passage says 'Every year there is a loss of about 1.3 lakh hectares of forest area'.", group="g2")
P1.q(48, "2298", CM, "Mindless destruction of forests\n" + SMA,
     ["B, C and D Only", "A and C Only", "B and D Only", "A, B and C Only"], 2,
     "The passage says the result of mindless destruction is serious ecological imbalance and environment degradation: A and C.",
     items=L("Causes Ecological imbalance", "Leads to maintenance of water and soil conservation", "Causes Environmental Degradation",
             "Leads to increased productivity for villagers."), group="g2")
P1.q(49, "2299", CM, "The forest cover is depleting fast due to\nChoose the correct answer form the option given below:",
     ["B and C Only", "A, C, D and E Only", "B, C and D Only", "A, D and E Only"], 2,
     "The passage cites over-grazing, indiscriminate clearing of forests, increasing consumerism and nature-hostile activities; earthquakes are not mentioned: A, C, D and E.",
     items=L("Over-grazing", "Earthquakes", "Indiscriminate clearing of forests for various purposes", "Increasing consumerism",
             "Nature-hostile activities"), group="g2")
P1.q(50, "2300", CM, TWO + "\n" + TAIL_MA, SCOR, 4,
     "Killing animals for dissection 'disturbs the ecological balance', so Statement I is incorrect; conservation ensures an adequate supply of food and medicines, so II is correct.",
     items=SI("Killing of frogs and rats does not disturb the ecological balance.",
              "Maintenance of forests and wildlife leads to an adequate supply of food and medicines."), group="g2")

# ---------------------------------------------------------------- Paper II
PT = "Political Theory & Thought"
CP = "Comparative Politics & Political Analysis"
IGP = "Indian Government & Politics"
IRT = "IR Theories, Concepts & Approaches"
HIS = "International History & Chronology"
SS = "Strategic Studies, Conflict & Security"
UN = "UN, International Organisations & Global Governance"
IFP = "India's Foreign Policy & Bilateral Relations"
SEA = "Southeast Asia & Indo-Pacific"
WA = "West Asia"
AF = "Africa"
EUR = "Europe, Russia & Former Soviet Region"
AM = "Americas"
TBA = "Thinkers, Books & Authors"
CID = "Contemporary International Developments"

P2.q(51, "90001", IRT, "The First 'Great Debate' in international relations took place between:-",
     ["Behaviouralists and Traditionalists", "Realists and Feminists", "Liberal Internationalists and Realists", "Positivists and Post-Positivists"], 3,
     "The first great debate (1930s-40s) pitted liberal internationalists/idealists against realists such as E.H. Carr and Morgenthau.")
P2.q(52, "90002", IRT, "Which of the following assumptions is not associated with Realism?",
     ["States are the key global actors", "Human beings are rational and moral creatures", "States prioritize security above all other factors",
      "Human beings are selfish and greedy in nature."], 2,
     "Realism sees human nature as selfish and power-seeking; the view of humans as rational and moral belongs to liberalism.")
P2.q(53, "90003", IRT, "Which of the following is not a critical theory of international relations?",
     ["Feminism", "Neo-Marxism", "Post Colonialism", "Liberalism"], 4,
     "Feminism, neo-Marxism and post-colonialism are critical approaches; liberalism is a mainstream (problem-solving) theory.")
P2.q(54, "90004", IRT, "The concept of 'Collective Security' comes under:-",
     ["Liberal Theory", "Realist Theory", "Marxist Theory", "None of the above"], 1,
     "Collective security, embodied in the League of Nations and the UN, is a liberal-idealist idea of peace through institutions and common action.")
P2.q(55, "90005", HIS, "Identify the main cause behind the outbreak of World War - I :-",
     ["The Eastern question", "The German problem", "Imperialism", "All of the above"], 4,
     "The Eastern Question in the Balkans, German ambitions and imperial rivalry all fed into the outbreak of the First World War.")
P2.q(56, "90006", HIS, "Japan occupied Manchuria in:-", ["1925", "1931", "1927", "1940"], 2,
     "After the Mukden incident of September 1931 Japan occupied Manchuria and set up Manchukuo in 1932.")
P2.q(57, "90007", TBA, "The term 'Super Power' was first used by:-", ["Robert Cox", "E.H. Carr", "William Fox", "Hans Morgenthau"], 3,
     "William T.R. Fox coined 'superpower' in his 1944 book The Super-Powers.")
P2.q(58, "90008", HIS, "The pre-World War II world order was:", ["Multipolar", "Bipolar", "Unipolar", "None of the above"], 1,
     "Before 1939 power was spread among several great powers (Britain, France, Germany, the USSR, the US, Japan, Italy), so the order was multipolar.")
P2.q(59, "90009", TBA, "The term 'Washington Consensus' was coined by:-", ["Milton Friedman", "Adam Smith", "John Williamson", "John Major"], 3,
     "Economist John Williamson coined 'Washington Consensus' in 1989 for a ten-point package of market reforms.")
P2.q(60, "90010", CID, "Which of the following restricts Global Interconnectedness?",
     ["International Trade", "Transnational Production", "Globalized financial system", "Russia-Ukraine War"], 4,
     "Trade, transnational production and global finance deepen interconnectedness; the Russia-Ukraine war, with sanctions and disrupted supply chains, restricts it.")
P2.q(61, "90011", HIS, "Who advocated policy of containment of Soviet expansion during Cold War?",
     ["George F. Kennan", "Kenneth Waltz", "Nelson Mandela", "Atal Bihari Bajpai"], 1,
     "George F. Kennan's Long Telegram (1946) and 'X' article (1947) set out containment of Soviet expansion.")
P2.q(62, "90012", TBA, "Name the book written by Immanuel Wallerstein.",
     ["Capitalism and Freedom", "The Modern World System", "The Wealth of Nations", "The Communist Manifesto"], 2,
     "Wallerstein wrote The Modern World-System (1974 onwards), the basis of world-systems theory.")
P2.q(63, "90013", TBA, "Who wrote the book, 'Bananas, Beaches and Bases' making Feminist Sense of International Politics'?",
     ["J.N. Tickner", "Michelle Obama", "Cynthia Enloe", "Hillary Clinton"], 3,
     "Cynthia Enloe wrote Bananas, Beaches and Bases: Making Feminist Sense of International Politics (1989).")
P2.q(64, "90014", IFP, "In January 2023, Prime Minister Narendra Modi announced to set up which one of the following ?",
     ["Global North Centre for Environment", "Global South Centre of Excellence", "Global East Centre for Wildlife",
      "Global West Centre for Space Security"], 2,
     "At the Voice of Global South Summit in January 2023 Modi announced a 'Global South Centre of Excellence'.")
P2.q(65, "90015", SS, "Which country recently suspended 'NEW START'?", ["Russia", "US", "China", "France"], 1,
     "In February 2023 Russia suspended its participation in the New START arms-control treaty with the US.")
P2.q(66, "90016", IFP, "Indian National Committee for Space Research was set up in the year:", ["1960", "1965", "1962", "1959"], 3,
     "INCOSPAR was set up in 1962 under Vikram Sarabhai; it was the forerunner of ISRO (1969).")
P2.q(67, "90017", SS, "Strategic Defense Initiative was announced by the US in:", ["1983", "1962", "1979", "1986"], 1,
     "President Reagan announced the Strategic Defense Initiative ('Star Wars') in March 1983.")
P2.q(68, "90018", SS, "Which one of the following is associated with 'Massive Retaliation' due to his speech given in 1954?",
     ["Zbigniew Brzezinski", "Mao Zedong", "Kim Il-Sung", "John Foster Dulles"], 4,
     "US Secretary of State John Foster Dulles set out the doctrine of massive retaliation in a January 1954 speech.")
P2.q(69, "90019", SS, "Which one of the following is not a Disarmament Treaty ?",
     ["Pelindaba Treaty", "Partial Test Ban Treaty", "Kyoto Protocol", "1925 Geneva Protocol"], 3,
     "The Kyoto Protocol is a climate-change treaty; Pelindaba, the PTBT and the 1925 Geneva Protocol are arms-control/disarmament instruments.")
P2.q(70, "90020", SS, "A.T. Mahan highlighted importance of:", ["Land Power", "Sea Power", "Eurasia", "None of the above"], 2,
     "Alfred Thayer Mahan's The Influence of Sea Power upon History (1890) stressed naval power.")
P2.q(71, "90021", UN, "Which one of the following countries is not a G20 member?", ["Vietnam", "Mexico", "Saudi Arabia", "Argentina"], 1,
     "Mexico, Saudi Arabia and Argentina are G20 members; Vietnam is not.")
P2.q(72, "90022", UN, "Chapter IV of the UN Charter deals with:",
     ["Membership of the UN", "The Security Council", "The General Assembly", "Preamble"], 3,
     "Chapter IV (Articles 9-22) of the UN Charter deals with the General Assembly; Chapter II covers membership and Chapter V the Security Council.")
P2.q(73, "90023", EUR, "Which of the following is not a member of NATO?", ["Finland", "Kazakhstan", "Latvia", "Lithuania"], 2,
     "Finland joined NATO in April 2023 and Latvia and Lithuania in 2004; Kazakhstan is not a member.")
P2.q(74, "90024", UN, "OSCE stands for:",
     ["Organization for Sustainable Climate in Europe", "Organization for Security and Climate in Europe",
      "Organization for Sustainable Cooperation in Europe", "Organization for Security and Cooperation in Europe"], 4,
     "OSCE is the Organization for Security and Co-operation in Europe, successor to the CSCE.")
P2.q(75, "90025", IFP, "Queen Heo Hwang - Ok of South Korea is believed to have her roots in:", ["Ayodhya", "Kurukshetra", "Chennai", "Kolkatta"], 1,
     "Korean tradition holds that Queen Heo Hwang-ok of Gaya came from Ayuta, identified with Ayodhya.")
P2.q(76, "90026", CID, "Which country recently announced its feminist foreign policy in March 2023?", ["Saudi Arabia", "Indonesia", "Germany", "Poland"], 3,
     "Germany released its Feminist Foreign Policy guidelines on 1 March 2023.")
P2.q(77, "90027", SEA, "First East Asia Summit meeting was convened in :", ["2002", "2005", "2009", "2008"], 2,
     "The first East Asia Summit was held in Kuala Lumpur in December 2005.")
P2.q(78, "90028", SEA, "A' in ADMM+ stands for :", ["Atomic", "Arctic", "Australia", "ASEAN"], 4,
     "ADMM-Plus is the ASEAN Defence Ministers' Meeting-Plus.")
P2.q(79, "90029", HIS, "At the International Military Tribunal for the Far East, also called Tokyo Trials, the only dissenting judge was",
     ["Radhabinod Pal", "Nagendra Singh", "Sir Benegal Narsing Rau", "None of the above"], 1,
     "India's Justice Radhabinod Pal wrote the famous dissent that found all accused not guilty at the Tokyo Trials.")
P2.q(80, "90030", HIS, "\"Fourteen Point Programme\" was formulated by:",
     ["E.H. Carr", "Woodrow Wilson", "Winston Churchill", "Franklin D Roosevelt"], 2,
     "US President Woodrow Wilson announced the Fourteen Points in January 1918.")
P2.q(81, "90031", EUR, "In Central Asia, which two countries have been having frequent border clashes in last one year?",
     ["Kazakhstan - Afghanistan", "Tajkistan - Kyrgyzstan", "Uzbekistan - Russia", "Afghanistan - Kyrgyzstan"], 2,
     "Tajikistan and Kyrgyzstan fought repeated border clashes, notably in 2021 and September 2022.")
P2.q(82, "90032", UN, "Which country has recently become 'Dialogue Partner' in the SCO?", ["Nepal", "Saudi Arabia", "Sri Lanka", "Iran"], 2,
     "Saudi Arabia was approved as an SCO dialogue partner in March 2023; Nepal and Sri Lanka had been dialogue partners since 2015 and Iran was becoming a full member.")
P2.q(83, "90033", WA, "In March 2023, China brokered a deal between:",
     ["Saudi Arabia - UAE", "Israel-Iran", "Saudi Arabia - Iran", "Saudi Arabia - Israel"], 3,
     "On 10 March 2023 China brokered the restoration of diplomatic relations between Saudi Arabia and Iran.")
P2.q(84, "90034", EUR, "European Union was created by which treaty?",
     ["Treaty of Lisbon", "Schengen Agreement", "Treaty of Amsterdam", "Maastricht Treaty"], 4,
     "The Maastricht Treaty (1992, in force 1993) created the European Union.")
P2.q(85, "90035", SS, "\"Five Eyes Network\" focuses on :",
     ["Intelligence Sharing", "Food Security", "Climate Change", "Military Exercises"], 1,
     "Five Eyes is the intelligence-sharing alliance of the US, UK, Canada, Australia and New Zealand.")
P2.q(86, "90036", IFP, "Swami Vivekananda delivered his famous speech in 1893 in:", ["California", "Chicago", "Washington", "Ottawa"], 2,
     "Vivekananda spoke at the Parliament of the World's Religions in Chicago in September 1893.")
P2.q(87, "90037", EUR, "Which of the following is not a member of Eurasian Economic Union?", ["Armenia", "Turkmenistan", "Belarus", "Kyrgyzstan"], 2,
     "The EAEU members are Russia, Kazakhstan, Belarus, Armenia and Kyrgyzstan; Turkmenistan is not a member.")
P2.q(88, "90038", UN, "India-Brazil-South Africa (IBSA) dialogue forum is an example of:",
     ["North-South Cooperation", "North-North cooperation", "Global South Cooperation", "None of the above"], 3,
     "IBSA (2003) links three developing democracies of three continents, a case of South-South (Global South) cooperation.")
P2.q(89, "90039", IFP, "India is an observer in:", ["SCO", "SAARC", "OIC", "Djibuti Code of Conduct"], 4,
     "India is a full member of SCO and SAARC and is not part of the OIC, but joined the Djibouti Code of Conduct (Jeddah Amendment) as an observer in 2020.")
P2.q(90, "90040", IFP, "The theme of Sardar Patel's letter to J.L. Nehru, written on 7th November, 1950 was:",
     ["Tibet and China", "India's permanent seat in the UNSC", "India's nuclear policy", "India's Latin America Policy"], 1,
     "Patel's letter of 7 November 1950 warned Nehru about China's takeover of Tibet and the threat it posed.")
P2.q(91, "90041", IFP, "India's engagement with ASEAN includes:\n" + SC,
     ["A, C, D, E only", "B, C, E only", "A, B, C only", "A, E, C, D, E Only"], 3,
     "Act East was announced in 2014, India takes part in the East Asia Summits and all ten ASEAN leaders attended Republic Day 2018; strategic partnership came in 2012 (not 2004) and the AIBC was set up in 2005 (not 1995).",
     items=L("Formal enunciation of Act East Policy in 2014", "Active participation in East Asia Summits",
             "Participation of all AESAN leaders in 69th Republic Day Parade 2018", "India became strategic partner of ASEAN in 2004",
             "ASEAN-India Business council was set up in 1995."))
P2.q(92, "90042", SS, "According to Clausewitz, War has three dominating tendencies. They are :\n" + SC,
     ["A, B, C only", "A, B, E only", "B, C, D only", "C, D, E only"], 2,
     "Clausewitz's 'remarkable trinity' is primordial violence/passion, chance and probability, and subordination to reason (policy).",
     items=L("Reason", "Passion", "Abstract", "Treasury", "Chance"))
P2.q(93, "90043", WA, "Kurdish region in the Middle East includes territories from:\n" + SC,
     ["B, C, D and E only", "A, B, C, D only", "A, B, D, E only", "B, C, E only"], 3,
     "Kurdistan spans south-east Turkey, northern Syria, north-west Iran and northern Iraq; Uzbekistan is not part of it.",
     items=L("Turkey", "Syria", "Uzbekistan", "Iran", "Iraq"))
P2.q(94, "90044", HIS, "Which of the following are correct about China during the Cold War ?\n" + SC,
     ["A, B, C, D only", "B, C, D, E only", "B, D, E only", "A, C, D only"], 4,
     "Mao's guerrilla theory inspired Third World struggles, Mao criticised Khrushchev's peaceful co-existence and China attacked Vietnam in 1979; China and Russia did not fight in Korea and China did not invade Burma in 1965.",
     items=L("Mao Zedong's theory of guerilla warfare helped inspire revolutionary struggle across the third world",
             "There was large scale fighting between China and Russia during the Korean war.",
             "Mao Zedong was critical of Khrushchev's aim of co-existence with the west", "China attacked communist Vietnam in 1979",
             "China invaded Burma in 1965."))
P2.q(95, "90045", WA, "Countries engaged in Six-day war in 1967 included:\n" + SC,
     ["A, B, C, D only", "B, C, D, E only", "B, C, D only", "A, B, C, E only"], 4,
     "The June 1967 war was fought between Israel and Egypt, Jordan and Syria; Iran was not involved.",
     items=L("Israel", "Egypt", "Jordon", "Iran", "Syria"))
P2.q(96, "90046", HIS, "Failure of League of Nations was reflected in:\n" + SMA,
     ["A, B, C, D only", "B, C, D, E only", "A, B, E only", "B, D, E only"], 3,
     "The League failed over Japan in Manchuria (1931), Italy in Abyssinia (1935) and foreign intervention in the Spanish Civil War; the USSR-Egypt and Spain-Argentina events never happened.",
     items=L("Japan's aggression against Manchuria, 1931.", "Italy's invasion of Abyssinia in 1935.", "USSR's aggression against Egypt in 1937.",
             "Spain's attack on Argentina in 1932.", "Germany's involvement in Spanish civil was during 1936-39."))
P2.q(97, "90047", WA, "Who supported Israel in its confliet against Egypt in 1956?\n" + SMA,
     ["A, C, E only", "B, C, E only", "C, D only", "A, C only"], 3,
     "In the 1956 Suez crisis Britain and France colluded with Israel against Egypt; the US and USSR opposed the attack and India condemned it.",
     items=L("USA", "USSR", "Britain", "France", "India"))
P2.q(98, "90048", EUR, "Which of the following were part of Yugoslavia before its disintegration?\n" + SC,
     ["A, C, D, E only", "A, B, C, D, E only", "B, C, D, E only", "A, C, D, E only"], 1,
     "Slovenia, Macedonia, Croatia and Bosnia were Yugoslav republics; Sudetenland was in Czechoslovakia. Options 1 and 4 are printed identically (A, C, D, E only); the official key gives option 1.",
     items=L("Slovenia", "Sudetenland", "Macedonia", "Croatia", "Bosnia"))
P2.q(99, "90049", IRT, "What are the possible ways to prevent war as per 'Constructivist' approach?\n" + SC,
     ["A, B, C, D only", "A, D, E only", "B, C, E only", "B, C, D, E only"], 3,
     "Constructivists see peace coming from socialisation to cooperative norms, changed identities and norms that delegitimise war; balancing and deterrence are realist tools.",
     items=L("Power Balancing", "Socialization to Cooperative norms", "Changing Identities", "Deterrence", "Spread of norms delegitimizing war"))
P2.q(100, "90050", HIS, "Who were the communist countries during the Cold War?\n" + SC,
     ["A, B, C, D only", "A, C, D, E only", "B, C, D, E only", "A, B, C, E only"], 4,
     "Bulgaria, Czechoslovakia, Romania and Hungary were Warsaw Pact communist states; Finland was a neutral democracy.",
     items=L("Bulgaria", "Czechoslovakia", "Romania", "Finland", "Hungary"))
P2.q(101, "90051", IRT, "Three ways of looking at the relations of States as per M. Wight are:-\n" + SC,
     ["A, B, C only", "A, B, E only", "A, C, E only", "B, D, E only"], 3,
     "Martin Wight's 'three traditions' are Realism (Machiavellian), Rationalism (Grotian) and Revolutionism (Kantian).",
     items=L("Realism", "Relativism", "Rationalism", "Romanticism", "Revolutionism"))
P2.q(102, "90052", HIS, "'Anti-Comintern Pact' comprised of.-\n" + SC,
     ["A, B, C only", "B, C, D only", "A, C, D, E only", "C, D, E only"], 4,
     "The Anti-Comintern Pact was signed by Germany and Japan in 1936 and joined by Italy in 1937; Britain and France were not parties.",
     items=L("Britain", "France", "Japan", "Germany", "Italy."))
P2.q(103, "90053", IGP, "Forts captured by Chhatrapati Shivaji Maharaj are:\n" + SC,
     ["A, B, C, D only", "A, B, C, E only", "B, C, D, E only", "A, B, C, D, E only"], 2,
     "Shivaji took Torna (his first fort), Raigad, Satara and Parli (Sajjangad); he never captured Delhi.",
     items=L("Satara", "Raigad", "Parli", "Delhi", "Torna"))
P2.q(104, "90054", WA, "Oslo Accord of 1993 included following points to form Palestinian state:\n" + SC,
     ["A, B, C, D only", "A, C, D, E only", "B, C, D, E only", "A, B, C, D, E only"], 1,
     "Oslo I left Jerusalem, borders, refugees and settlements as 'permanent status' issues for later talks; US intervention in the USSR has nothing to do with it.",
     items=L("Jerusalem's status", "Borders of Israel and Palestine state", "Arrangements for Refugees", "Jewish settlement", "US Intervention in USSR."))
P2.q(105, "90055", EUR, "Which of the following facts are correct about Soviet Union during Cold War?\n" + SC,
     ["A, B C only", "B, C, D, E only", "A, C, D only", "B, D, E only"], 3,
     "The first Soviet atomic test was in 1949, Hungary was invaded in 1956 and Afghanistan in 1979; the Cuban Missile Crisis was in 1962 and there was no 1982 invasion of Iran.",
     items=L("Soviet Atomic Bomb Explosion in 1949", "Cuban Missile crisis in 1957", "Soviet Invasion of Hungary in 1956",
             "Soviet Invasion of Afghanistan in 1979", "Soviet Invasion of Iran in 1982."))
P2.q(106, "90056", UN, "Which UN bodies have been awarded Nobel Peace Prize?\n" + SC,
     ["A, B, C only", "B, C, D, E only", "A, C, D, E only", "A, B, C, D, E only"], 4,
     "UNICEF (1965), ILO (1969), UN Peacekeeping Forces (1988), IAEA (2005) and UNHCR (1954, 1981) have all won the Nobel Peace Prize.",
     items=L("United Nation's Children's fund", "International Labour Organization", "United Nations Peacekeeping Forces",
             "International Atomic Energy Agency", "Office of the UN High Commissioner for Refugees."))
P2.q(107, "90057", AF, "Which of the following colonies gained independence from Portugal?\n" + SC,
     ["A, B only", "B, C, D only", "C, D, E only", "C, D only"], 4,
     "Angola and Mozambique won independence from Portugal in 1975; Uganda and Sri Lanka were British and Indonesia was Dutch.",
     items=L("Uganda", "Indonesia", "Angola", "Mozambique", "Sri Lanka"))
P2.q(108, "90058", AM, "North American Free Trade Agreement (NAFTA) includes:-\n" + SC,
     ["A, B, C only", "A, C, E only", "C, D, E only", "A, C, D only"], 4,
     "NAFTA (1994) linked the USA, Canada and Mexico.",
     items=L("USA", "Brazil", "Mexico", "Canada", "Panama"))
P2.q(109, "90059", WA, "Countries that witnessed protests during 'Arab Spring' included:\n" + SMA,
     ["A, C, D, E only", "A, C, D only", "C, D, E only", "A, B, C, D only"], 4,
     "The 2010-12 Arab Spring saw uprisings in Egypt, Libya, Yemen and Bahrain among others; Israel was not part of it.",
     items=L("Egypt", "Libya", "Yemen", "Bahrain", "Israel"))
P2.q(110, "90060", SEA, "French Indochina included :\n" + SMA,
     ["A, B, C, D only", "B, C, D, E only", "A, C, D, E only", "A, C, D only"], 4,
     "French Indochina comprised Cambodia, Laos and Vietnam (Tonkin, Annam, Cochinchina); Estonia and Ethiopia were never part of it.",
     items=L("Cambodia", "Estonia", "Laos", "Vietnam", "Ethiopia"))
P2.q(111, "90061", PT, "Which of the following are 'Ashramas' as per Indian Social order ?\n" + SC,
     ["A, B, C, D only", "A, C, D, E only", "B, C, D, E only", "A, B, C, D, E only"], 1,
     "The four ashramas are Brahmacharya, Grihastha, Vanaprastha and Sannyasa; 'Kulvaad' is not an ashrama.",
     items=L("Bhrahmacharya", "Grihasta", "Vana Prastha", "Sanyas", "Kulvaad"))
P2.q(112, "90062", IFP, "Who are known as founding fathers of Non-Aligned Movement (NAM)?\n" + SC,
     ["A, B, C, D only", "A, B, D, E only", "B, C, D, E only", "C, D, E only"], 2,
     "NAM's founders were Tito, Nehru, Nasser, Sukarno and Nkrumah; Brezhnev led the Soviet Union.",
     items=L("Marshall Tito", "J.L. Nehru", "Leonid Brezhnov", "Gamel Abdel Nasser", "Sukarno"))
P2.q(113, "90063", HIS, "In twentieth century, Great Britain decolonized\n" + SMA,
     ["A, B, C only", "A, B, C, D only", "A, D, E only", "B, C, D only"], 3,
     "Britain gave up Burma (1948), Malaya (1957) and Nigeria (1960); Indonesia was Dutch and Algeria French.",
     items=L("Burma", "Indonesia", "Algeria", "Nigeria", "Malaya"))
P2.q(114, "90064", PT, "Kautilya specified duties of 'Examiner of Coins' that included:-\nChoose the correct answer from the options given below :",
     ["A, B, C, D only", "A, C, D, E only", "B, C, D, E only", "A, B, C, D, E only"], 1,
     "In the Arthashastra the Rupadarshaka (examiner of coins) certifies coins and their genuineness as legal tender for trade and for the treasury and levies the coin fees (rupika, vyaji, parikshika) on coins paid out of or received into the treasury; the key accepts all five, A, B, C, D and E.",
     items=L("Certification of coins", "Coin fee for issuing new coins", "Coins paid out from or received into treasury",
             "Coins received into the treasury only", "Certification of genuinity of coins"))
P2.q(115, "90065", UN, "Which of the following are regional organization of Asia ?\n" + SC,
     ["A, B, C only", "B, D, E only", "B, C, D only", "A, C, E only"], 2,
     "ASEAN, the SCO and SAARC are Asian regional bodies; CARICOM is Caribbean and Benelux is European.",
     items=L("CARICOM", "ASEAN", "Benelux Economic Union", "Shanghai Cooperation Organization", "SAARC"))
P2.q(116, "90066", TBA, "Match List I with List II\n" + SC,
     ["A-IV, B-I, C-II, D-III", "A-IV, B-I, C-III, D-II", "A-I, B-II, C-III, D-IV", "A-I, B-IV, C-III, D-II"], 1,
     "Raja Mohan wrote Crossing the Rubicon, Huntington The Clash of Civilizations, Mandela Long Walk to Freedom and Anthony D. Smith The Concept of Social Change: A-IV, B-I, C-II, D-III.",
     lists={"heads": ["List-I", "List-II"], "left": ["Raja Mohan", "Samuel P. Huntington", "Nelson Mandela", "Smith A"],
            "right": ["The Clash of Civilizations and the Remaking of World Order", "The Long Walk to Freedom", "The Concept of Social Change",
                      "Crossing the Rubicon : The Shaping of India's Foreign Policy"]})
P2.q(117, "90067", UN, SC,
     ["A-II, B-I, C-III, D-IV", "A-II, B-I, C-IV, D-III", "A-II, B-IV, C-III, D-I", "A-IV, B-III, C-II, D-I"], 2,
     "World Bank: Washington D.C.; SAARC: Kathmandu; ASEAN: Jakarta; World Tourism Organization: Madrid. A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Organization)", "List-II (HQ)"], "left": ["World Bank", "SAARC", "ASEAN", "World Tourism Organization"],
            "right": ["Kathmandu", "Washington D.C.", "Madrid", "Jakarta"]})
P2.q(118, "90068", CID, SC,
     ["A-I, B-II, C-III, D-IV", "A-III, B-I, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-I, B-III, C-II, D-IV"], 3,
     "Tsai Ing-wen: Taiwan; Zelensky: Ukraine; Rishi Sunak: United Kingdom; Sheikh Hasina: Bangladesh. A-III, B-I, C-II, D-IV.",
     lists={"heads": ["List-I (Leaders)", "List-II (Country)"], "left": ["Tsai Ing-Wan", "Valdimir Zelensiki", "Rishi Sunak", "Sheikh Hasina"],
            "right": ["Ukraine", "United Kingdom", "Taiwan", "Bangladesh"]})
P2.q(119, "90069", SS, SC,
     ["A-I, B-II, C-III, D-IV", "A-I, B-III, C-II, D-IV", "A-II, B-I, C-III, D-IV", "A-II, B-I, C-IV, D-III"], 4,
     "BrahMos is Indian (with Russia), PL-8 is a Chinese air-to-air missile, AS-15 is a French anti-ship missile and Dezful is an Iranian MRBM: A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Missile)", "List-II (List of Origin)"], "left": ["Brahmos", "PL-8AAM", "AS-15", "Dezful MRBM"],
            "right": ["China", "India", "Iran", "France"]})
P2.q(120, "90070", SS, SC,
     ["A-II, B-I, C-IV, D-III", "A-II, B-IV, C-I, D-II", "A-I, B-II, C-III, D-IV", "A-IV, B-III, C-II, D-I"], 1,
     "Pokhran: India; Lop Nor: China; Chagai: Pakistan; Semipalatinsk: Soviet Union. A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Nuclear Test sites)", "List-II (Country)"], "left": ["Pokhran", "Lop Nor", "Chagai", "Semipalatinsk, CIS"],
            "right": ["China", "India", "Soviet Union", "Pakistan"]})
P2.q(121, "90071", UN, SC,
     ["A-IV, B-II, C-I, D-III", "A-IV, B-I, C-II, D-III", "A-IV, B-I, C-III, D-II", "A-II, B-I, C-IV, D-III"], 2,
     "NATO: Brussels; Asian Development Bank: Manila; Arab League: Cairo; BIMSTEC: Dhaka. A-IV, B-I, C-II, D-III.",
     lists={"heads": ["List-I (Organization)", "List-II (HQ)"], "left": ["NATO", "Asian Development Bank", "Arab League", "BIMSTEC"],
            "right": ["Manila", "Cairo", "Dhaka", "Brussels"]})
P2.q(122, "90072", PT, SC,
     ["A-I, B-II, C-III, D-IV", "A-IV, B-III, C-II, D-I", "A-IV, B-I, C-II, D-III", "A-IV, B-III, C-I, D-II"], 4,
     "Mahabharata: Lord Krishna; Meghdoot: Kalidasa; Kamasutra: Vatsyayana; Ramayana: Lord Rama. A-IV, B-III, C-I, D-II.",
     lists={"heads": ["List-I (Historical Books)", "List-II (Authors/Lead Characters)"], "left": ["Mahabharta", "Meghdoot", "Kamsutra", "Ramayana"],
            "right": ["Vatsayana", "Lord Rama", "Kalidasa", "Lord Krishna"]})
P2.q(123, "90073", SS, SC,
     ["A-II, B-I, C-III, D-IV", "A-II, B-I, C-IV, D-III", "A-II, B-III, C-IV, D-I", "A-I, B-II, C-III, D-IV"], 2,
     "Rafale: France; F-16: USA; Tejas: India; Airco DH.1: UK. A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Fighter plans)", "List-II (Country of Origin)"], "left": ["Rafael", "F-16", "Tejas", "Airco DH.1"],
            "right": ["USA", "France", "UK", "India"]})
P2.q(124, "90074", SS, SC,
     ["A-II, B-IV, C-I, D-III", "A-II, B-III, C-IV, D-I", "A-II, B-I, C-IV, D-III", "A-I, B-II, C-III, D-IV"], 3,
     "Arihant: India; Type 094 (Jin class): China; Ohio class: USA; Borei class: Russia. A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Submarine)", "List-II (Country)"], "left": ["Arihant", "Type 094 Submarine", "Ohio Class", "Borei Class"],
            "right": ["China", "India", "Russia", "USA"]})
P2.q(125, "90075", SS, SC,
     ["A-III, B-II, C-IV, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-I, C-II, D-IV", "A-IV, B-III, C-II, D-I"], 2,
     "Panzer: Germany; T-72: Soviet Union; Firtina: Turkey; M60A3: USA. A-III, B-IV, C-I, D-II.",
     lists={"heads": ["List-I (Tank)", "List-II (Country)"], "left": ["Panzer", "T-72", "FIRTINA", "M 60 A3"],
            "right": ["Turkey", "USA", "Germany", "Soviet Union"]})
P2.q(126, "90076", HIS, "Arrange the following events in the order of their occurrence :\n" + SC,
     ["A, B, D, C, E", "A, D, B, E, C", "A, B, C, D, E", "B, C, D, A, E"], 2,
     "World War I 1914, ASEAN 1967, Shimla Agreement 1972, SAARC 1985, Indo-US nuclear agreement 2005-08: A, D, B, E, C.",
     items=L("World War I", "Shimla Agreement (Indo-Pak)", "Indo-US Nuclear Agreement", "Formation of ASEAN", "Formation of SAARC"))
P2.q(127, "90077", HIS, "Arrange the following events in Chronological order\n" + SC,
     ["B, A, C, D, E", "B, C, A, E, D", "B, C, A, D, E", "A, B, C, D, E"], 3,
     "Treaty of Heiligen (811), Treaty of Lodose (medieval Scandinavia, before 1648), Westphalia (1648), Munich Pact (1938), Lahore Declaration (1999): B, C, A, D, E.",
     items=L("Treaty of Westphalia", "Treaty of Heliligen", "Treaty of Lodose", "Munich Pact", "Lahore Declaration (Indo-Pak)"))
P2.q(128, "90078", HIS, "Arrange the following elements in chronological order :\n" + SC,
     ["A, E, B, C, D", "A, B, C, D, E", "A, E, D, C, B", "E, D, C, B, A"], 3,
     "Durand Line 1893, 38th Parallel 1945, Radcliffe Line 1947, Paris Agreement 2015, NATO withdrawal from Afghanistan 2021: A, E, D, C, B.",
     items=L("Demarcation of Durand Line", "Withdrawal of NATO forces from Afghanistan(after Taliban take over)", "Paris Climate Agreement",
             "Demarcation of Redcliff Line", "38th Parallel demarcation."))
P2.q(129, "90079", HIS, "Arrange the following in chronological order:\n" + SC,
     ["B, A, D, E, C", "A, B, C, D, E", "B, C, A, E, D", "B, C, D, E, A"], 4,
     "Arthashastra (c. 4th century BCE), Magna Carta 1215, Babur's rule from 1526, death of Udai Singh 1572, Westphalia 1648: B, C, D, E, A.",
     items=L("Treaty of Westphalia", "Arthashastra", "Magna Carta", "Rule of Babur over India", "Death of Maharana Udai Singh of Mewar"))
P2.q(130, "90080", IGP, "Arrange the Indian Army Chief's in chronological order:\n" + SC,
     ["E, D, B, C, A", "E, A, D, B, C", "E, A, B, C, D", "A, B, C, D, E"], 1,
     "P.N. Thapar (1961-62), K. Sundarji (1986-88), B.C. Joshi (1993-94), J.J. Singh (2005-07), V.K. Singh (2010-12): E, D, B, C, A.",
     items=L("General V.K. Singh", "General B.C. Joshi", "General J.J. Singh", "General K. Sundarjee", "General Pran Nath Thapor"))
P2.q(131, "90081", IFP, "Arrange the following facts regarding India's Foreign Policy in chronological order:\n" + SC,
     ["B, A, C, E, D", "B, A, C, D, E", "A, B, C, D, E", "A, C, B, E, D"], 1,
     "Sino-Indian War 1962, Kargil 1999, Indo-US 2+2 dialogue 2018, Galwan clash 2020, India's G20 presidency from December 2022: B, A, C, E, D.",
     items=L("Kargil War", "Sino-Indian War", "Indo-US 2+2 arrangement", "G-20 Presidency to India", "Galwan Conflict"))
P2.q(132, "90082", IGP, "Arrange following Indian heroes in chronological sequence ?\n" + SC,
     ["C, B, A, D, E", "A, B, C, D, E", "B, C, D, E, A", "A, E, B, C, D"], 1,
     "Maharana Pratap (16th c.), Shivaji (17th c.) and Laxmi Bai (1857) come first; the key places Bhagat Singh before Sardar Patel (by their prominence, not birth), giving C, B, A, D, E, the only option that starts with C.",
     items=L("Laxmi Bai", "Shivaji Maharaj", "Maharana Pratap", "Bhagat Singh", "Sardar Vallabh Bhai Patel."))
P2.q(133, "90083", HIS, "Arrange the following events chronologically\n" + SC,
     ["A, B, C, D, E", "D, A, B, C, E", "D, E, C, A, B", "D, E, B, A, C"], 3,
     "Spanish Succession 1701-14, Polish Succession 1733-35, Russo-Japanese War 1904-05, Sino-Vietnamese War 1979, Falklands War 1982: D, E, C, A, B.",
     items=L("Sino-Vietnamese war", "Falkland war", "Japan-Russia War", "War of Spanish Successions", "War of Polish Succession"))
P2.q(134, "90084", AM, "Arrange the tenures of President's of United States of America chronologically\n" + SC,
     ["A, E, B, C, D", "A, B, C, D, E", "A, C, B, D, E", "A, C, E, D, B"], 4,
     "Jefferson 1801-09, Andrew Johnson 1865-69, Truman 1945-53, Reagan 1981-89, Clinton 1993-2001: A, C, E, D, B.",
     items=L("Thomas Jefferson", "Bill Clinton", "Andrew Johnson", "Ronald Reagan", "Harry S. Truman"))
P2.q(135, "90085", HIS, "Arrange following wars chronologically:\n" + SC,
     ["C, D, E, A, B", "C, D, A, E, B", "C, A, D, B, E", "A, B, C, D, E"], 1,
     "Sino-French War 1884-85, Philippine-American War 1899-1902, Russo-Japanese War 1904-05, Bangladesh Liberation War 1971, Iran-Iraq War 1980-88: C, D, E, A, B.",
     items=L("Bangladesh Liberation war", "Iran-Iraq war", "Sino-French war", "Philippine-American war", "Russia-Japan war"))
P2.q(136, "90086", IGP, "Given below are two statements: One is labeled as (Assertion A) and the other is labelled as (Reason R).\nIn the light of the above statements, choose the correct answer from the options given below.",
     AR, 1,
     "Krishnadeva Raya is Vijayanagara's most celebrated ruler, and his fame rests on the expansion and consolidation described in R; R explains A.",
     items=[["Assertion A", "Krishnadeva Raya was one of the most famous ruler of Vijayanagara."],
            ["Reason R", "Krishnadeva Raya's rule was characterized by expansion and consolidation. During this period the Raichur Doab was acquired, Orissa was subdued and Sultan of Bijapur was defeated."]])
P2.q(137, "90087", IRT, "Given below are two statements: One is labelled as (Assertion A) and the other is labelled as (Reason R):\nIn the light of the above statements, choose the correct answer from the options given below:",
     AR, 3,
     "Waltz's Theory of International Politics (1979) made neo-realism dominant, so A is true; but for Waltz the ordering principles anarchy and hierarchy are exactly what explain politics, so R is false.",
     items=[["Assertion A", "Kenneth Waltz's theory of International Politics established structural realism or neo-realism as a dominant theory of world politics."],
            ["Reason R", "Waltz identifies two different organizing principles: Anarchy and Hierarchy. However, both these principles do not explain world politics."]])
P2.q(138, "90088", PT, TWO + "\n" + TAIL_MA, SCOR2, 3,
     "The Rig Veda is the oldest of the four Vedas; the Atharva Veda is the latest, so Statement I is correct and II incorrect.",
     items=SI("Rig Veda is the oldest of four Vedas.", "Atharveda is the oldest of four Vedas."))
P2.q(139, "90089", PT, TWO + "\nIn the light of the above statements, choose the most appropriate answer from the options given below.", SCOR2, 1,
     "Both describe Gandhi's thought: man is shaped by environment yet capable of self-direction, and his exacting conception of Truth, practised by few, is the path to the Absolute Truth. Both are correct.",
     items=SI("Gandhi recognized that in spite of the greatest effort to be detached, no man can altogether undo the effect of his enviroment on his upbringing. But he believed that man is essentially capable of self-direction.",
              "Gandhi recognized that his highly exalted and exacting conception of truth could be comprehended and practiced by only few. It is the only way in which men can reach towards Summum Bonum, the Absolute Truth which is beyond space and time, which is unconditional and eternal."))
P2.q(140, "90090", SS, TWO + "\n" + TAIL_MA, SCOR2, 2,
     "INS Delhi and INS Rajput are Indian Navy guided-missile destroyers, neither Coast Guard ships nor aircraft carriers, so both statements are incorrect.",
     items=SI("INS Delhi and INS Rajput are Indian Coast Guard Ships.", "INS Delhi and INS Rajput are Indian Naval Aircraft Carrier ships."))
P2.q(141, "90091", IGP, "People who joined Borsad victory celebrations came from:-",
     ["Ahmedabad and Mumbai", "Ahmedabad and Chennai", "Mumbai and Coimbatore", "Chennai and Coimbatore"], 1,
     "The passage says 'People came from Ahmedabad and Mumbai also'.", group="k1")
P2.q(142, "90092", IGP, "Which of the following is incorrect regarding men adding colours of their own during victory celebrations:",
     ["Patidars confident of their achievements and importance.", "Baraiya's and Patanwadias of their long sticks",
      "Garasias with their long turbans", "Sikhs with their swords and guns in support of British rule."], 4,
     "The passage mentions Patidars, Baraiyas and Patanwadias with long sticks and Garasias with large turbans; Sikhs with swords and guns are not mentioned.", group="k1")
P2.q(143, "90093", IGP, "During Borsad victory celebrations, who said, \"During this short struggle you have made great sacrifices\".",
     ["Mahatma Gandhi", "Sardar Vallabh Bhai Patel", "Jawaharlal Nehru", "Aruna Asif Ali"], 2,
     "The passage says 'Addressing them, Patel said: During this short struggle, you have made great sacrifices'.", group="k1")
P2.q(144, "90094", IGP, "Who wrote in, Young India, \"These achievements in Kheda and Borsad are a great tribute to Vallabh Bhai's organizing and administrative ability.\"",
     ["Sardar Vallabh Bhai Patel", "JL Nehru", "Mahatma Gandhi", "Dr. B.R. Ambedkar"], 3,
     "The passage says 'Gandhiji wrote in Young India' these words.", group="k1")
P2.q(145, "90095", IGP, "When was the victory celebration held at Borsad?",
     ["11th January 1924", "12th January 1924", "13th January 1924", "None of the above"], 2,
     "The passage says the celebrations were held in Borsad on 12 January 1924.", group="k1")
P2.q(146, "90096", PT, "Which of the following is incorrect?",
     ["State is the march of God on earth", "Individual is superior to state as per idealist theory.",
      "State is embodiment of real will of individuals", "State is representative of highest virtue"], 2,
     "In extreme idealism the state is the end and individuals the means, so 'individual is superior to state' is incorrect.", group="k2")
P2.q(147, "90097", PT, "'Whatever is good for state is good for individuals'. This statement refers to:",
     ["Extreme Idealism", "Realism", "Liberalism", "None of the above"], 1,
     "The passage on extreme idealism states 'Whatever is good for state is good for individuals'.", group="k2")
P2.q(148, "90098", PT, "Which of the following according to 'Extreme Idealism' is not correct?",
     ["State is the end and individuals are the means", "State is representative of highest virtue", "State is subordinate to individuals",
      "State possesses its own personality"], 3,
     "Extreme idealism places the state above individuals, so 'state is subordinate to individuals' is not correct.", group="k2")
P2.q(149, "90099", PT, "'Extreme Idealism does not include:",
     ["Sacrificing individual at the alter of state", "A man carying out orders of the state thinks he is carrying out his own real will",
      "Real freedom of a man consists in obeying all orders of the state", "Real will of individual is known by his struggle against the state."], 4,
     "The passage says real will and real freedom lie in obeying the state; struggle against the state is not part of extreme idealism.", group="k2")
P2.q(150, "90100", PT, "Which of the following is false?",
     ["Whatever a state does is moral and justifiable", "Whatever a state does is not moral and justifiable",
      "Without state, individuals have no value.", "Individual should consider it his duty to carry out orders of the state."], 2,
     "The passage holds that whatever is done by the state is moral and justifiable, so the statement that it is not is false.", group="k2")
