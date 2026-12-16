"""UGC-NET December 2023 · 2023-12-13 · Shift 2 — real UGC-NET Politics incl. IR (090) paper, transcribed verbatim."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyqformat import PYQPaper

META = {"exam": "UGC-NET December 2023", "date": "2023-12-13", "shift": "Shift 2",
        "source_pdf": "Politics_including_International_Relations_and_Studies_815c860c2078d6c8fa85b6f387a3d9fc.pdf",
        "key": "data/pyq/pyq-2023-12-13.key.json"}
P1 = PYQPaper("paper1")
P2 = PYQPaper("paper2")

SC = "Choose the correct answer from the options given below:"
MA = "Choose the most appropriate answer from the given below:"
SI_STEM = "Given below are two statements:"
SI_TAIL = "In light of the above statements, choose the most appropriate answer from the options given below."
SI_C = ["Both Statement (I) and Statement (II) are correct.", "Both Statement (I) and Statement (II) are incorrect.",
        "Statement (I) is correct but Statement (II) is incorrect.", "Statement (I) is incorrect but Statement (II) is correct."]
SI_T = ["Both Statement (I) and Statement (II) are true.", "Both Statement (I) and Statement (II) are false.",
        "Statement (I) is true but Statement (II) is false.", "Statement (I) is false but Statement (II) is true."]
SI = SI_STEM + "\n" + SI_TAIL
AR_P2_STEM = "Given below are two statement one is labelled as Assertion A and the other is labelled as reason R"
AR_P2_TAIL = "In the light of the above statements, choose the most appropriate answer from the options given below."
AR_P2 = ["Both A and R are correct and R is the correct explanation of A.",
         "Both A and R are correct but R is Not the correct explanation of A.",
         "A is correct but R is not correct.", "A is not correct but R is correct."]
MATCH = "Match list I with List II\n" + SC


def L(*texts):
    return [[chr(65 + i), t] for i, t in enumerate(texts)]


def ST(a, b):
    return [["Statement I", a], ["Statement II", b]]


GROUPS1 = {
    "g1": {"title": ("The following table shows the details about money invested (principal) in a bank at a certain rate of interest "
                     "for a given period of time by six different male persons A-F, alongwith with the amount received (in ₹). Some "
                     "values are missing in the table (indicated as '_') that you are expected to calculate if required. Based on the "
                     "data in the table, answer the questions that follow."),
           "text": "Person-wise Details of Money Invested\nNote: Calculate simple Interest unless specified.",
           "table": {"headers": ["Person", "Rate of Interest (%)", "Time (in years)", "Principal (in ₹)", "Amount Received (in ₹)"],
                     "rows": [["A", "6%", "-", "18000", "-"], ["B", "6%", "-", "30000", "-"], ["C", "-", "5", "-", "29000"],
                              ["D", "-", "3", "45000", "-"], ["E", "8%", "-", "20000", "-"], ["F", "-", "2", "60000", "-"]]}},
    "g2": {"title": "Read the following passage carefully and answer the questions given below:",
           "text": (
               "Saving energy means saving money. Homeowners and renters know this basic fact, but they often don't know what kinds of "
               "adjustments they can make in their homes and apartments that will result in savings.\n"
               "For those willing to spend some time and money to reap long-term energy savings, an energy audit is the way to go. An "
               "energy auditor will come into your home and assess its energy efficiency. The auditor will pinpoint areas of your home "
               "that use the most energy and offer solutions to lower your energy use and costs. Trained energy auditor know what to "
               "look for and can locate a variety of flaws that may be resulting in energy inefficiency, including inadequate "
               "insulation, construction flaws, and uneven heat distribution.\n"
               "There are quicker and less costly measures that can be taken as well. One way to save money is to replace incandescent "
               "lights with fluorescents. This can result in a savings of more than 50% on your monthly lighting costs. When it's time "
               "to replace old appliances, it's wise to spend a bit more for an energy-efficient model, and be sure that you are taking "
               "advantage of energy-saving settings already on your current refrigerator, dishwasher, washing machine, or dryer.\n"
               "Windows provide another opportunity to cut your energy costs. Caulk old windows that might be leaky to prevent drafts, "
               "and choose double-paned windows if you're building an addition or replacing old windows.\n"
               "Most areas of your home or apartment offer opportunities to save energy and money. The results are significant and "
               "are well worth the effort.")},
}
GROUPS2 = {
    "s1": {"title": "Read the following Passage and answer the questions",
           "text": (
               "Annexation of Indian States by British Empire\n"
               "Indian states gradually became part of British Empire in India with sanads being granted to the rulers. The next five "
               "decades were occupied with the task of evolving a machinery for controlling the States. A Political Department was set "
               "up under the direct charge of the Governor General. It had at its disposal a service called the 'Indian Political "
               "Services' manned by officers taken from Indian Civil Service and the Army. It had a police force which was maintained "
               "partly by the revenues of the central Government and partly by contributions made by the States. The Political "
               "Department had Residents and Political Agents in all important States and Groups of States. The Secretary of State kept "
               "a close control over the activities of the Political Department, mainly because of the interest of the Crown in matters "
               "affecting the rights and privileges of the rulers.")},
    "t1": {"title": "Read the following Passage and answer the questions",
           "text": (
               "G-20 Declaration countering Terrorism\n"
               "We condemn terrorism in all its form and manifestations, including those on the basis of xenophobia, racism and other "
               "forms of intolerance, or in the name of religion or belief recognizing the commitment of all religions to peace. It "
               "constitutes one of the most serious threats to international peace and security.\n"
               "We strongly condemn all terrorist acts against critical infrastructure, including critical energy facilities and against "
               "all vulnerable targets. All acts of terrorism are criminal and unjustifiable, regardless of their motivation. Effective "
               "counter-terrorism measures, support for the victims of terrorism and protection of human rights are not conflicting "
               "goals, but complementary and are/ mutually reinforcing.\n"
               "A holistic approach on the basis of international law can effectively counter the terrorism. Efforts to increase the "
               "effectiveness of international cooperation should be strengthened to deny terrorists groups safe haven, deny freedom of "
               "operations, movement and recruitment as well as financial, material or political support.")},
}

# =====================================================================================
# PAPER I (General Paper on Teaching & Research Aptitude)
# =====================================================================================
DI = "Data Interpretation"
P1.q(1, "22742724154", DI,
     "If the rate of interest received by A and C is in the ratio of 2:3, then the money invested by C will get doubled in _________ years.",
     ["12 1/7", "15 1/2", "13 1/3", "11 1/9"], 4,
     "A's rate is 6%, so C's rate = 6 x 3/2 = 9%. Money doubles when SI = principal: time = 100/9 = 11 1/9 years.", group="g1")
P1.q(2, "22742724155", DI,
     "If the difference between the interest received by E and B is ₹ 4200 and E invested his money for double the time period for which B invested his money, then the amount received by E is",
     ["₹ 30,000", "₹ 28,600", "₹ 29,600", "₹ 35,400"], 3,
     "Let B's time be t: E's interest = 20000 x 8% x 2t = 3200t, B's = 30000 x 6% x t = 1800t; 1400t = 4200 gives t = 3. E's interest = 9600, amount = 20000 + 9600 = ₹ 29,600.",
     group="g1")
P1.q(3, "22742724156", DI,
     "If the amount received by C is twice the money invested by him, then the amount he will receive after 2 years if he invests the same sum of money in compound interest for 2 years compounded half yearly, is",
     ["₹ 21,229.45", "₹ 21,929.45", "₹ 21,292.45", "₹ 21,992.45"], 1,
     "Principal = 29000/2 = 14500 and SI = 14500 in 5 years, so rate = 20%. Half-yearly: 10% for 4 periods: 14500 x 1.1^4 = 14500 x 1.4641 = ₹ 21,229.45.",
     group="g1")
P1.q(4, "22742724157", DI,
     "If the interest received by F is 20% of the sum invested by him then how much more money as interest he would have earned if he had invested the money in compound interest?",
     ["₹ 700", "₹ 600", "₹ 300", "₹ 400"], 2,
     "SI = 20% of 60000 in 2 years, so rate = 10% and SI = 12000. CI = 60000 x (1.21 - 1) = 12600; difference = ₹ 600.",
     group="g1")
P1.q(5, "22742724158", DI,
     "If the interest received by F is ₹ 7,575 more than the interest received by D and the rate of interest received by F is 2% more than the rate of interest recieved by A, then the interest rate received by D is",
     ["8%", "1.3%", "1.4%", "1.5%"], 4,
     "F's rate = 6% + 2% = 8%, so F's interest = 60000 x 8% x 2 = 9600. D's interest = 9600 - 7575 = 2025 = 45000 x r x 3, so r = 1.5%.",
     group="g1")

TA = "Teaching Aptitude"
P1.q(6, "22742724159", TA, "Which element of cooperative learning talks about 'sink and swim' together?",
     ["Individual accountability", "Promotive Interaction", "Positive interdependence", "Group processing"], 3,
     "In Johnson and Johnson's model, positive interdependence means group members 'sink or swim together': each succeeds only if all succeed.")
P1.q(7, "22742724160", TA, SI, SI_C, 1,
     "Canva is an online design tool for posters, infographics and presentations, and Edpuzzle lets teachers build interactive video lessons. Both statements are correct.",
     items=ST("Canva is an online tool used to prepare creative content in the form of poster, infographics, presentations etc.",
              "Edpuzzle is an online tool used for creating interactive videos."))
P1.q(8, "22742724161", TA, "Which of the following are the charactertistics of mental development of Adolescents?\n" + SC,
     ["(C), (D) and (E) only.", "(A), (B) and (E) only.", "(A), (C) and (D).", "(C) and (D) only."], 2,
     "Adolescents show increased ability to generalise, growth of memory and imagination, and better problem solving; abstraction and understanding increase rather than decrease.",
     items=L("Increased ability to generalise the facts", "Development of memory and imagination",
             "Decreased ability to deal with abstraction", "Decreased ability to understand", "Increased ability to solve problems"))
P1.q(9, "22742724162", TA,
     "In which approach the teacher presents a puzzling situation and students solve the problem by gathering data and testing their conclusions?",
     ["Discovery learning", "Latent learning", "Situated learning", "Inquiry learning"], 4,
     "Suchman's inquiry training begins with a puzzling (discrepant) event; students gather data, form hypotheses and test their conclusions.")
P1.q(10, "22742724163", TA, SI, SI_T, 2,
     "Memory tied to a particular time and place is episodic memory (not implicit), and knowledge that influences behaviour without conscious recall is implicit memory (not episodic). The labels are swapped, so both statements are false.",
     items=ST("The long-term memory for information tied to a particular time and place, especially memory of the events in a person's life is called as Implicit Memory.",
              "The knowledge that we are not concious of recalling but that influences our behaviour or thought without our awareness is called as Episodic Memory."))

RA = "Research Aptitude"
P1.q(11, "22742724164", RA, SI, SI_T, 4,
     "Studying the same population over time is longitudinal research; cross-sectional research observes different groups at one point in time. A retrospective study does rely on recollections of the past, so only Statement II is true.",
     items=ST("In Cross-Sectional research, a researcher studies the same population over time.",
              "In retrospective study, a researcher relies on people's memories and recollections of the past."))
P1.q(12, "22742724165", RA,
     "In naturalistic observation, the practice of dichotomous recording whether a behaviour occurs or not, constitutes",
     ["Cluster sampling", "Time-interval sampling", "One/zero sampling", "Continuous real-time sampling"], 3,
     "One/zero sampling records only whether a behaviour occurred (1) or not (0) in each interval, i.e. a dichotomous record.")
P1.q(13, "22742724166", RA, SI, SI_C, 4,
     "The UGC (Promotion of Academic Integrity and Prevention of Plagiarism) Regulations 2018 allow institutional authorities to take suo motu notice of plagiarism, so Statement I is incorrect; Statement II correctly defines plagiarism.",
     items=ST("According to UGC Regulations 2018 on plagiarism, the authorities of a higher education institute cannot take suo moto notice of an act of plagiarism.",
              "Plagiarism means the practice of taking someone else's work or idea and passing them as one's own."))
P1.q(14, "22742724167", RA,
     "For a perfect normal distribution, the median would be equal to which of the following measures?\n" + SC,
     ["(A), (B) and (C) only.", "(A), (B) and (D) only.", "(A), (B), (C) and (D).", "(A), (B), (C) (D) and (E)."], 4,
     "The median is by definition Q2, the 50th percentile and the 5th decile, and in a perfectly normal (symmetric, unimodal) distribution mean = median = mode, so all five are equal.",
     items=L("Second quartile", "Mean", "50th percentile", "Mode", "5th decile"))
P1.q(15, "22742724168", RA,
     "For which of the following p-value of a test statistic, a null hypothesis is likely to be rejected?\n" + SC,
     ["(A) and (B) only.", "(A) and (C) only.", "(B) and (C) only.", "(B) and (D) only."], 2,
     "At the usual 0.05 level, H0 is rejected when p < 0.05: 0.38 of 2% = 0.0076 and 2% = 0.02 qualify, while 38% and 0.46 do not.",
     items=L("0.38 of 2%", "38%", "2%", "0.46"))

CO = "Communication"
P1.q(16, "22742724169", CO,
     "From the communication viewpoint, the Indian rhetoric, in its Hindu and Buddhist forms, has a/an",
     ["Materialist basis", "Ethical basis", "Euro-centric basis", "Non-religious basis"], 2,
     "Indian rhetoric in both Hindu and Buddhist traditions is grounded in dharma and right speech, i.e. it has an ethical basis.")
P1.q(17, "22742724170", CO, "The paradoxical relationship between body and mind in a communication environment results in",
     ["Mindfulness", "Self-importance", "Obedience", "Humour"], 4,
     "Humour arises from the incongruity between body and mind (Bergson: we laugh when the body intrudes on the spirit), so the paradoxical body-mind relationship results in humour.")
P1.q(18, "22742724171", CO,
     "Which of the following are essential components of dialogic communication, according to Richard Johannesen?\n" + SC,
     ["(A), (B) and (C) only.", "(B) (C) and (D) only.", "(C) (D) and (E).", "(A), (D) and (E) only."], 3,
     "Johannesen lists genuineness, accurate empathic understanding, unconditional positive regard, presentness, a spirit of mutual equality and a supportive climate; a facade and possessive warmth are monologic.",
     items=L("A facade of pleasant greeting", "possessive warmth for others", "Empathic understanding", "Spirit of mutual equality",
             "Positive regard for others"))
P1.q(19, "22742724172", CO, "The non-verbal communication is studied across which of the following disciplines?\n" + SC,
     ["(A), (B) and (C) only.", "(B) (C) and (D) only.", "(C), (D), and (E).", "(A), (B) and (E) only."], 3,
     "Non-verbal communication is a subject of linguistics (paralanguage), social psychology and anthropology (proxemics, kinesics), not physics or chemistry.",
     items=L("Physics", "Chemistry", "Linguistics", "Social psychology", "Anthropology"))
P1.q(20, "22742724173", CO, SI, SI_T, 1,
     "Watzlawick's axiom holds that every communication has a content and a relationship aspect, and eye behaviour (gaze) gives metacommunicative cues about how a message is to be taken. Both are true.",
     items=ST("Every communication contains elements of both content and relationships.",
              "Eye behaviour provides metacommunicative cues."))

MR = "Mathematical Reasoning"
P1.q(21, "22742724174", MR,
     "Find the correct sequence of five (5) missing letters which will complete the following letter series:\ndaa_bc_cda_a_c_c",
     ["a, b, a, c, b", "a, c, b, a, c", "a, c, a, b, c", "a, c, a, c, b"], 3,
     "Filling a, c, a, b, c gives daaa bccc daaa bccc, a repeating block.")
P1.q(22, "22742724175", MR, "If in a scheme, the word 'FATHER' is coded as '104', how the word 'MOTHER' will be coded in the same scheme?",
     ["104", "83", "87", "102"], 2,
     "Reverse alphabet values: F21 + A26 + T7 + H19 + E22 + R9 = 104. MOTHER = M14 + O12 + T7 + H19 + E22 + R9 = 83.")
P1.q(23, "22742724176", MR,
     "A circle has the diameter same as the length of the side of an equilatral triangle. What is the ratio of their respective areas?",
     ["11 : 7√3", "22 : 7√3", "11 : 14/√3", "11 : 7/√3"], 2,
     "Circle area = (22/7)(a/2)² = 11a²/14; triangle area = √3a²/4. Ratio = (11/14) : (√3/4) = 22 : 7√3.")
P1.q(24, "22742724177", MR,
     "An article is sold at a gain of 10%. Had it been sold for Rs. 26 more, the profit would have been 15%. The cost price of the article is",
     ["Rs.480/-", "Rs.500/-", "Rs.510/-", "Rs.520/-"], 4,
     "The extra 5% of cost price equals Rs. 26, so cost price = 26 x 100/5 = Rs. 520.")
P1.q(25, "22742724178", MR,
     "The difference between the compound interest and simple interest on ₹10,000/- for 3 years at 10% per annum is",
     ["₹ 310", "₹ 300", "₹ 200", "₹ 430"], 1,
     "CI = 10000(1.331 - 1) = 3310; SI = 3000; difference = ₹ 310 (or P r²(3 + r) = 10000 x 0.01 x 3.1).")

LR = "Logical Reasoning"
P1.q(26, "22742724179", LR, "Arrange the following group of terms in order of increasing extension.\n" + SC,
     ["(B), (C), (A), (E), (D).", "(D), (E), (A), (C), (B).", "(D), (A), (E), (B), (C).", "(C), (B), (E), (A), (D)."], 1,
     "Extension (the class covered) grows from wildcat to feline to mammal to vertebrate to animal: B, C, A, E, D.",
     items=L("Mammal", "Wildcat", "Feline", "Animal", "Vertebrate"))
P1.q(27, "22742724180", LR,
     "\"If you like ketchup and you also like icecream, then you would sure like ketchup icecream.\" Which fallacy is committed in this argument?",
     ["Ad Hominem", "Hasty Generalisation", "Slippery Slope", "Fallacy of composition"], 4,
     "It infers that a whole (ketchup icecream) has a property because its parts have it, which is the fallacy of composition.")
P1.q(28, "22742724181", LR,
     "Which formal fallacy is committed in the following argument: \"No politicians are idiots. Some voters are not idiots. Therefore, some voters are not politicians.\"?",
     ["Exclusive Premises", "Existential fallacy", "Affirming the consequent", "Denying the antecedent"], 1,
     "Both premises are negative (E and O), and a categorical syllogism with two negative premises commits the fallacy of exclusive premises.")
P1.q(29, "22742724182", LR, SI, SI_C, 1,
     "Inductive arguments are assessed as stronger or weaker (never valid/invalid), while deductive arguments are either valid or invalid. Both statements are correct.",
     items=ST("Inductive arguments can only be stronger or weaker.", "Deductive arguments are either invalid or valid."))
P1.q(30, "22742724183", LR,
     "In which of the following arguments the reason is counterbalanced by another reason as per classical Indian school of logic (Nyāy)?\n" + SC,
     ["(B) and (C) only.", "(A) and (D) only.", "(C) and (D).", "(B) and (D) only."], 3,
     "NTA dropped this question; none of the examples is a clean case of satpratipaksa (a reason counterbalanced by an equally strong counter-reason): B is a sublated (badhita) reason, C a contradictory (viruddha) one and D an unproved (asiddha) one.",
     items=L("All things are non-eternal, because they are knowable.", "Fire is cold because it is a substance.",
             "Sound is eternal because it is produced.", "Sound is a quality, because it is visible."))

ICT = "ICT"
P1.q(31, "22742724184", ICT, SI, SI_T, 3,
     "MyGov is the Government of India's citizen-engagement platform for participatory governance; a cashless payment app built by former Flipkart executives describes PhonePe, not MyGov. Statement I is true, Statement II false.",
     items=ST("MyGov. is a platform through which Government of India aims to encourage citizen participation towards good governance by seeking their ideas and suggestions.",
              "MyGov platform is developed by three of the former Flipkart executives to provide a cashless and seamless payment experience."))
P1.q(32, "22742724185", ICT, SI, SI_T, 4,
     "Dropbox is a cloud file-storage and sharing service, not an e-mail service; Google Docs is an online word processor. Only Statement II is true.",
     items=ST("Dropbox is an example of e-mail service on the Internet.", "Google Docs is an online word processor."))
P1.q(33, "22742724186", ICT, SI, SI_T, 1,
     "DRAM is the common main-memory technology while faster SRAM is used where speed matters most, notably for the processor's cache. Both statements are true.",
     items=ST("Dynamic RAM (DRAM) is the most common type of RAM used in computers, but where absolute speed is essential, Static RAM (SRAM) is the preferred technology.",
              "The Processor's Memory Cache is the high speed portion of the memory and SRAM is the effective technology for the same."))
P1.q(34, "22742724187", ICT, "Which of the following statements A-D about Internet Cookies is/are true?\n" + SC,
     ["(A) only.", "(A) and (B) only.", "(C) only.", "(C) and (D) only."], 3,
     "Cookies are small text files that store state and track browsing; they are not spyware or viruses and are used for logins and preferences, not only advertising.",
     items=L("They are form of spyware.", "They are used only in advertising.", "They are used to track browser use.",
             "They act in the same way as a virus."))
P1.q(35, "22742724188", ICT,
     "Which of the following statements are correct with reference to Organic Light-Emitting Diodes (OLEDs)?\n" + SC,
     ["(A), (B) and (C) only.", "(B), (C) and (E) only.", "(C), (D) and (E) only.", "(B) and (C) only."], 4,
     "OLEDs are self-emissive, so they are thinner and lighter, need no backlight and use less power; they give brighter, more vivid colours and a wider viewing angle. Only B and C are correct.",
     items=L("Because of plastic organic layers, OLEDs are much thicker and heavier than conventional LCD/LED formats.",
             "OLEDs give a brighter light than LEDs leading to more vivid colours.",
             "OLEDs produce a much larger field of view than LCD/LED formats.",
             "OLEDs require some form of back-lighting so that the screen can be lit up.",
             "OLEDs consume more power than LCD/LED formats and thus produce more heat."))

PDE = "People, Development & Environment"
P1.q(36, "22742724189", PDE,
     "Concept of salt gradient is utilized to store the heat energy in which of the following solar energy collecting systems?",
     ["Solar thermal collectors", "Solar cells", "Solar ponds", "Solar kilns"], 3,
     "A solar pond uses a salinity gradient: dense brine at the bottom traps solar heat because convection is suppressed.")
P1.q(37, "22742724190", PDE, "Full form of PAN, a type of air pollutant, is",
     ["Polycyclic Aromatic Nitrate", "Polycyclic Acetyl Nitrate", "Peroxy Aromatic Nitrate", "Peroxy Acetyl Nitrate"], 4,
     "PAN, a secondary pollutant of photochemical smog, is peroxyacetyl nitrate.")
P1.q(38, "22742724191", PDE, SI, SI_C, 3,
     "Ozone-depleting substances are grouped as Class I (CFCs, halons etc.) and Class II (HCFCs). Class I production was phased out around 1996-2000, but Class II (HCFC) phase-out runs to 2030, so Statement II is incorrect.",
     items=ST("Two categories of Ozone Depleting Substances (ODS) were class I and class II",
              "Production of class II ODS ceased in 2000."))
P1.q(39, "22742724192", PDE,
     "Given below are two statements, one is labelled as Assertion (A) and other one labelled as Reason (R).\n" + SI_TAIL,
     ["Both (A) and (R) are correct and (R) is the correct explanation of (A).",
      "Both (A) and (R) are correct but (R) is NOT the correct explanation of (A).",
      "(A) is correct but (R) is not correct", "(A) is not correct but (R) is correct."], 1,
     "Formaldehyde is indeed a common indoor allergen/sensitiser, and allergens are substances that trigger an immune response; but R is only a general definition and does not explain why formaldehyde in particular is a serious allergen, so the key treats R as not the explanation.",
     items=[["Assertion (A)", "Formaldehyde, widely used in plastics, wood products, insulating materials, glue and fabrics, is a serious allergen."],
            ["Reason (R)", "Allergens are substances that activate the immune system."]])
P1.q(40, "22742724193", PDE, "During which one of the following the Convention on Biodiversity was opened for signature?",
     ["Rio Summit", "Stockholm conference", "Ramsar convention", "Montreal Protocol"], 1,
     "The Convention on Biological Diversity was opened for signature at the Rio Earth Summit (UNCED) in June 1992.")

HE = "Higher Education System"
P1.q(41, "22742724194", HE, "The Hindu college of Calcutta was later renamed as",
     ["Surendranath college", "Ram Mohan Roy college", "University College", "Presidency college"], 4,
     "Hindu College, Calcutta (1817) was reorganised and renamed Presidency College in 1855 (now Presidency University).")
P1.q(42, "22742724195", HE, "Dr. B. R. Ambedkar was associated with\n" + SC,
     ["(A), (B) and (C) only.", "(B), (C) and (D) only.", "(C), (D) and (E) only.", "(A), (D) and (E) only."], 2,
     "Ambedkar studied at Elphinstone College, encouraged the founding of Khalsa College, Mumbai, and founded Milind College, Aurangabad, through his People's Education Society; the key accepts A, B and C (Siddharth College was also his, but no option pairs it with A).",
     items=L("Elphinstone college, Mumbai", "Khalsa college, Mumbai", "Milind college, Aurangabad", "Siddharth college, Mumbai",
             "Fergusson college, Pune"))
P1.q(43, "22742724196", HE, SI, SI_T, 3,
     "NPE 1986 sought to encourage inter-disciplinary research in the social sciences, and it backed rural universities on Gandhian lines (to be consolidated and developed), so Statement II is false.",
     items=ST("The National Policy on Education (1986) intended to encourage inter-disciplinary research in social science",
              "According to the National Policy on Education (1986) the idea of rural universities was untenable."))
P1.q(44, "22742724197", HE,
     "Which of the following fundamental principles of education are highlighted under New National Education Policy (2020)?\n" + SC,
     ["(A), (B) and (C) only.", "(B), (C) and (D) only.", "(C), (D) and (E) only.", "(A), (D) and (E) only."], 2,
     "NEP 2020's fundamental principles include multidisciplinarity and holistic education, outstanding research, and promoting multilingualism; it neither makes higher education a fundamental right nor sets up a knowledge commission.",
     items=L("Higher education as a fundamental right.", "Multi-disciplinarity and holistic education.",
             "Outstanding research as part of higher education.", "Promotion of multilingualism in teaching and learning.",
             "Setting up of another knowledge commission."))
P1.q(45, "22742724198", HE, "Environmental education is needed for:\n" + SC,
     ["(A), (B) and (C) only.", "(B), (C) and (D) only.", "(C), (D) and (E).", "(A), (D) and (E) only."], 1,
     "Environmental education aims at conserving natural resources and knowing the causes of and preventive measures against pollution, not extensive extraction of resources.",
     items=L("Conservation of natural resources.", "Knowledge of causes of pollution.", "Knowledge of measures to prevent pollution.",
             "Extensive extraction of natural resources.", "Economising on scientific invention."))

CM = "Comprehension"
P1.q(46, "22742724200", CM, "The passage indicates that old appliances",
     ["Consume more energy.", "Consume less energy.", "Work well.", "Have long life."], 1,
     "The passage advises replacing old appliances with energy-efficient models, implying that old appliances consume more energy.",
     group="g2")
P1.q(47, "22742724201", CM, "With reference to the fourth paragraph of the passage, the meaning of the word 'Caulk' is",
     ["to shut", "to make more attractive", "to fill the holes", "to find the cause of a problem"], 3,
     "To caulk is to seal gaps or holes (here in leaky windows) to prevent drafts.", group="g2")
P1.q(48, "22742724202", CM, "According to the passage, double-paned windows",
     ["should never be used as replacement windows or in new additions to homes.", "can't be repaired",
      "will lower your heating costs by 50%", "are energy efficient"], 4,
     "The passage recommends double-paned windows as a way to cut energy costs, i.e. they are energy efficient.", group="g2")
P1.q(49, "22742724203", CM, "According to the passage, which of the following would an energy auditor do?\n" + SC,
     ["A only.", "B and C only.", "C and D only", "B, C and D only."], 4,
     "The auditor locates flaws such as construction flaws and uneven heat distribution and offers solutions; the passage does not say the auditor fixes the flaws, so A is excluded.",
     items=L("Locate a variety of flaws that may result in energy inefficiency and fix them.", "Check for construction flaws",
             "Look for problems with heat distribution", "Offer solutions to lower your energy costs"), group="g2")
P1.q(50, "22742724204", CM, "Which of the following ideas is not included in the passage?",
     ["You can reduce your monthly lighting costs by more than 50% by using fluorescent bulbs instead of incandescent.",
      "Double-paned windows can cut energy costs.", "Energy audit for every home and apartment should be mandatory in India.",
      "Some appliances have energy-saving settings."], 3,
     "The passage never says energy audits should be mandatory (nor mentions India); the other three ideas are stated.", group="g2")

# =====================================================================================
# PAPER II (Politics including International Relations)
# =====================================================================================
PT = "Political Theory & Thought"
IGP = "Indian Government & Politics"
IRT = "IR Theories, Concepts & Approaches"
HIS = "International History & Chronology"
SEC = "Strategic Studies, Conflict & Security"
UN = "UN, International Organisations & Global Governance"
IFP = "India's Foreign Policy & Bilateral Relations"
SA = "South Asia"
SEA = "Southeast Asia & Indo-Pacific"
WA = "West Asia"
EUR = "Europe, Russia & Former Soviet Region"
AME = "Americas"
BK = "Thinkers, Books & Authors"
CON = "Contemporary International Developments"

P2.q(51, "22742724205", IRT, "Hans Morganthau considered international politics as:-",
     ["Struggle for Human Welfare", "Struggle for peace", "Struggle for power", "Struggle to maintain cultural relation"], 3,
     "Morgenthau's Politics among Nations defines international politics, like all politics, as a struggle for power.")
P2.q(52, "22742724206", IRT,
     "According to Robert Cox, powerful country establishes hegemony not only by power but also by:-",
     ["Cultural conflict", "Generate broad consent for the 'World Order'", "Arms race", "Nomadic differences"], 2,
     "Following Gramsci, Cox argues hegemony rests on coercion plus broad consent for a world order presented as universal.")
P2.q(53, "22742724207", IRT, "The great debate between positivism and post-positivism reflects the growing influence of:-",
     ["Liberalism", "Anti-Marxism", "Critical Perspectives", "Realism"], 3,
     "The 'third/fourth debate' between positivists and post-positivists reflects the rise of critical perspectives (critical theory, post-structuralism, feminism, constructivism).")
P2.q(54, "22742724208", IRT, "Who advanced the notion of 'anarchical society'?",
     ["Robert Cox", "Hedley Bull", "Cohen and Niye", "Tim Dunne"], 2,
     "Hedley Bull's The Anarchical Society (1977) is the classic English School text.")
P2.q(55, "22742724209", IFP, "P.M. Atal Bihari Vajpayee visited China in:-", ["1997", "1993", "2003", "2005"], 3,
     "Vajpayee visited China as Prime Minister in June 2003, signing the Declaration on Principles for Relations and Comprehensive Cooperation.")
P2.q(56, "22742724210", HIS,
     "In which year China signed a convention with Britain recognising Sikkim as a British protectorate and delineate the Sikkim-Tibet Boundary?",
     ["1887", "1890", "1883", "1894"], 2,
     "The Anglo-Chinese Convention of Calcutta (1890) recognised British protectorate over Sikkim and defined the Sikkim-Tibet boundary.")
P2.q(57, "22742724211", IRT, "The World System Theory Focuses On:-",
     ["North and West relations", "North and East relations", "Core and Periphery", "South -South cooperation"], 3,
     "Wallerstein's world-system theory analyses the capitalist world economy as core, semi-periphery and periphery.")
P2.q(58, "22742724212", IRT, "Global power is becoming fragmented and pluralised due to the growing importance of -:",
     ["NGOs and international organisations", "US", "NATO", "North Korea"], 1,
     "Pluralist/globalisation accounts see power dispersed by the rise of non-state actors such as NGOs and international organisations.")
P2.q(59, "22742724213", SEC, "Who was the Chief of Indian Army during the Kargil War?",
     ["Gen Anil Chauhan", "Gen Ved Malik", "Gen Manoj Pande", "Gen Manekshaw"], 2,
     "General V. P. (Ved Prakash) Malik was Chief of the Army Staff during the 1999 Kargil War.")
P2.q(60, "22742724214", IFP, "India and China signed 'Panchsheel Agreement' in the year:-", ["1953", "1954", "1955", "1956"], 2,
     "The Panchsheel principles were set out in the India-China Agreement on Tibet signed on 29 April 1954.")
P2.q(61, "22742724215", SEC, "India responded to Pak sponsored terrorist attack in Uri in 2016 by:-",
     ["Open Warfare", "Surgical Strike", "Trade Promotion", "Conventional warfare"], 2,
     "India carried out surgical strikes across the LoC on 29 September 2016 after the Uri attack.")
P2.q(62, "22742724216", IFP, "India adopted 'Act East Policy' to develop strong economic and strategic relation with:-",
     ["African nations", "Indo-Pacific nations", "East European nations", "Central Asian nations"], 2,
     "The Act East Policy (2014) upgraded Look East to deepen ties with Southeast Asia and the wider Indo-Pacific.")
P2.q(63, "22742724217", UN, "G-4 nations include:-",
     ["India, Japan, Germany and Brazil", "India, China, Russia and South Africa", "Mexico, Canada, Pakistan and Brazil",
      "Spain, Italy, U.K. and Turkey"], 1,
     "The G4 (Brazil, Germany, India, Japan) jointly seek permanent UN Security Council seats.")
P2.q(64, "22742724218", IFP, "Who was the first Prime Minister of India to visit Israel?",
     ["Indira Gandhi", "Dr. Manmohan Singh", "Rajiv Gandhi", "Narendra Modi"], 4,
     "Narendra Modi made the first visit by an Indian Prime Minister to Israel in July 2017.")
P2.q(65, "22742724219", BK, "Who wrote 'China: Fragile Superpower'?",
     ["Jack Snyder", "Robert Cox", "David Singer", "Shrik Susan"], 4,
     "China: Fragile Superpower (2007) was written by Susan Shirk (printed as 'Shrik Susan').")
P2.q(66, "22742724220", WA, "In which year, the Islamic revolution occurred in Iran?", ["1977", "1979", "1974", "1981"], 2,
     "The Iranian Islamic Revolution overthrew the Shah in 1979.")
P2.q(67, "22742724221", UN, "In which year the Dumbarton Oaks conference was held to determine the future structure of UN?",
     ["1943", "1944", "1945", "1949"], 2,
     "The Dumbarton Oaks Conference (August-October 1944) drafted the proposals for the UN.")
P2.q(68, "22742724222", AME, "When did the Mexican Economic crisis erupt?",
     ["1990-1991", "1994-1995", "1996-1997", "1997-1998"], 2,
     "The Mexican peso ('Tequila') crisis broke out in December 1994 and ran into 1995.")
P2.q(69, "22742724223", SEC, "Indian Nuclear policy refer to:",
     ["Anti Deterrence", "Creditable minimum deterrence with no first use", "Nuclear apartheid", "First strike policy"], 2,
     "India's 2003 nuclear doctrine rests on credible minimum deterrence and no first use.")
P2.q(70, "22742724224", SEC, "Intra-state war refers to:",
     ["War between two countries", "War within a State", "War with neighbouring country", "Maritime warfare"], 2,
     "An intra-state war is armed conflict within a state, such as a civil war.")
P2.q(71, "22742724225", IFP, "In which year, India and US announced the launch of Civil Nuclear Co-operation Initiative?",
     ["1999", "2005", "2014", "2023"], 2,
     "The India-US Civil Nuclear Cooperation Initiative was announced in the Singh-Bush joint statement of 18 July 2005.")
P2.q(72, "22742724226", IFP, "India has joined QUAD to-",
     ["Join Russian Camp.", "Counter Chinese hegemony in Indo- Pacific region.",
      "To promote friendly relations with Scandinavian countries", "To open diplomatic channels with China."], 2,
     "The Quad (India, US, Japan, Australia) aims at a free and open Indo-Pacific, widely seen as balancing Chinese assertiveness.")
P2.q(73, "22742724227", IFP, "India's 'Look West Policy' is related to:-",
     ["West Europe", "North East Asia", "Central Asia", "The Middle East"], 4,
     "The Look (Think/Link) West Policy concerns the Gulf and the wider Middle East.")
P2.q(74, "22742724228", IFP, "India seeks permanent membership of UN Security Council with an aim to:-",
     ["Enhance its credibility and legitimacy", "Promote armament", "Increase poverty", "Reduce population"], 1,
     "A permanent seat would enhance India's credibility, voice and legitimacy in global decision-making.")
P2.q(75, "22742724229", UN,
     "An individual who flees from his country of nationality because of fear of persecution on the ground of race and ethnicity is referred to as:-",
     ["Legal tourist", "Refugee", "Permanent residence", "Visitor"], 2,
     "Under the 1951 Refugee Convention a refugee is a person outside his country owing to well-founded fear of persecution for race, religion, nationality, social group or political opinion.")
P2.q(76, "22742724230", SEA, "When did India become the member of ASEAN Regional Forum (ARF)?", ["1993", "1996", "2013", "2017"], 2,
     "India joined the ASEAN Regional Forum in 1996, the year it became a full ASEAN dialogue partner.")
P2.q(77, "22742724231", CON, "China's Belt and Road Initiative is widely criticised for:-",
     ["A debt- trap project.", "Issues related to consumerism", "Issues related to navigation.", "Issue related to migration"], 1,
     "BRI is criticised for 'debt-trap diplomacy', e.g. Sri Lanka's Hambantota port lease.")
P2.q(78, "22742724232", IFP, "Which one of the following countries is not the 'Strategic Partner' of India?",
     ["France", "Russia", "Brazil", "Turkey"], 4,
     "India has strategic partnerships with France (1998), Russia (2000) and Brazil (2006), but not with Turkey.")
P2.q(79, "22742724233", IFP, "Which one of the following is not a pillar of India's soft power diplomacy?",
     ["Dialogue", "Shared prosperity", "To accelerate global conflict", "Cultural and civilizational links"], 3,
     "India's soft power (Panchamrit: samman, samvad, samriddhi, suraksha, sanskriti-sabhyata) rests on dignity, dialogue, shared prosperity, security and civilisational links, not on accelerating conflict.")
P2.q(80, "22742724234", UN, "By which resolution, the United Nations proclaimed the International day of Yoga in 2014?",
     ["Resolution No. 79/131", "Resolution No. 89/139", "Resolution No. 69/131", "Resolution No. 79/139"], 3,
     "UNGA resolution 69/131 of 11 December 2014 proclaimed 21 June as the International Day of Yoga.")
P2.q(81, "22742724235", UN, "Which country was elected as the first chair of UN Decolonization Committee?",
     ["South Africa", "India", "Egypt", "Cuba"], 2,
     "India (C. S. Jha) was elected first chair of the UN Special Committee on Decolonization (Committee of 24) in 1962.")
P2.q(82, "22742724236", UN, "Which one of the following countries is not the member of Shanghai Co-operation Organization?",
     ["China", "India", "Iran", "Iraq"], 4,
     "China and India are SCO members and Iran joined in July 2023; Iraq is not a member.")
P2.q(83, "22742724237", IFP, "Which one of the following is not the principle of Panchsheel?",
     ["Mutual Interference", "Mutual Non-aggression", "Peaceful co-existence", "Equality and mutual-benefit"], 1,
     "Panchsheel includes mutual NON-interference in internal affairs, not mutual interference.")
P2.q(84, "22742724238", SEA, "Min Aung Hlaing is associated with-", ["Indonesia", "Thailand", "Myanmar", "Taiwan"], 3,
     "Senior General Min Aung Hlaing is Myanmar's military chief who led the February 2021 coup.")
P2.q(85, "22742724239", EUR, "The term 'Coloured Revolution' is used to describe a series of non-violent protests that took place in:",
     ["Newly independent African States.", "Post-Soviet Union States.", "Scandinavian Countries", "Nordic Countries"], 2,
     "Colour revolutions (Georgia's Rose 2003, Ukraine's Orange 2004, Kyrgyzstan's Tulip 2005) occurred in post-Soviet states.")
P2.q(86, "22742724240", CON, "In which G-20 summit, African Union (AU) has been inducted as a member?",
     ["New Delhi Summit 2023", "Jakarta Summit 2022", "Beijing Summit 2017", "Rome Summit 2020"], 1,
     "The African Union became a permanent G20 member at the New Delhi Summit in September 2023.")
P2.q(87, "22742724241", AME, "'Quebec' seeks independence from which of the following countries?",
     ["Argentina", "Turkey", "Ukraine", "Canada"], 4,
     "The francophone province of Quebec has a sovereignty movement seeking separation from Canada.")
P2.q(88, "22742724242", HIS, "Helsinki Accord of 1975 is associated with:-",
     ["Nuclear non-proliferation", "Reduce tension between US and USSR during the Cold War.", "OPEC cartel", "Expansion of NATO"], 2,
     "The 1975 Helsinki Final Act of the CSCE was a detente agreement easing East-West Cold War tensions.")
P2.q(89, "22742724243", SA, "'Chakma' refugees who have taken shelter in India, came from:",
     ["Nepal", "Bangladesh", "Bhutan", "Srilanka"], 2,
     "The Chakmas fled the Chittagong Hill Tracts of East Pakistan/Bangladesh, largely after the Kaptai dam displacement.")
P2.q(90, "22742724244", PT, "Which one of the following statement is not attributed to Kautilya?",
     ["A king may use a peace treaty to strengthen alliances.",
      "A king shall also behave in a just manner towards a king whom he has subjugated",
      "The success of a king depends only on military power.",
      "The king should encourage trade and commerce, as it results in the prosperity of the Kingdom."], 3,
     "Kautilya stresses diplomacy, treaties, economy and the four upayas, not military power alone.")

P2.q(91, "22742724245", IRT, "The tools of foreign policy as per concept of Realism include:-\n" + MA,
     ["A,B,C,D only", "A,B,D,E only", "B,C,D,E only", "B,D,E only"], 2,
     "Realists list diplomacy, economic incentives, sanctions and armed force as instruments of national power; promotion of global peace is a liberal goal, not a realist tool.",
     items=L("Diplomacy", "Economic Incentives", "Promotion of Global peace", "Sanctions", "Armed forces"))
P2.q(92, "22742724246", UN, "Regional organisation of Asia include:-\n" + MA,
     ["A,B,C,D only", "B,C,D,E only", "B,C,E only", "A,B,D,E only"], 3,
     "ASEAN, the Gulf Cooperation Council and SAARC are Asian bodies; Mercosur is South American and the Nordic Council European.",
     items=L("Mercosur", "ASEAN", "Gulf Cooperation Council", "Nordic Council", "SAARC"))
P2.q(93, "22742724247", IRT, "Post World War-II, Liberalism can be divided into four main strands of thinking :-\n" + MA,
     ["A,B,C,D only", "B,C,D,E only", "A,C,D,E only", "A,B,D,E only"], 3,
     "Jackson and Sorensen identify sociological, interdependence, institutional and republican liberalism; 'colonial liberalism' is not one of them.",
     items=L("Sociological Liberalism", "Colonial Liberalism", "Interdependent Liberalism", "Institutional Liberalism",
             "Republican Liberalism"))
P2.q(94, "22742724248", BK,
     "In his book 'The Origins of Political Order', Francis Fukuyama presents following European state-building outcomes:\n" + MA,
     ["A,B,D,E only", "A,B,C,D only", "B,C,D,E only", "B,C,D only"], 1,
     "Fukuyama contrasts weak absolutism (France, Spain), successful absolutism (Russia), failed oligarchy (Hungary, Poland) and accountable government (England, Denmark); 'successful oligarchy - Scotland and Swaziland' is not his category.",
     items=L("Weak absolutism- French and Spanish monarchies", "Successful absolutism- Russian monarchy",
             "Successful oligarchy- Scotland and Swaziland", "Failed oligarchy- Hungary and Poland",
             "Accountable government-England and Denmark"))
P2.q(95, "22742724249", HIS, "Atlantic Charter signed in August 1941, included following points-\n" + MA,
     ["A,C,D,E only", "A,B,C,D only", "B,C,D,E only", "A, C,D only"], 1,
     "The Charter renounced territorial aggrandisement and endorsed territorial changes only by the wishes of the peoples, self-determination, freedom of the seas and disarmament of aggressor nations; it did not let the US and UK seek gains.",
     items=L("Territorial adjustments must be in accordance with the wishes of the people concerned.",
             "Only USA and UK would seek territorial gains.", "People had a right to self-determination", "Freedom of the seas",
             "Disarmament of aggressor nations"))
P2.q(96, "22742724250", HIS, "Identify the empires of Indian sub-continent that impacted regional geopolitics of their time.\n" + MA,
     ["A,B,C,D only", "B,C,D,E only", "C,D,E only", "B,D,E only"], 1,
     "The Mauryan, Gupta, Vijayanagara and Chola empires were Indian powers; the Maya were a Mesoamerican civilisation.",
     items=L("Mauryan Empire", "Gupta Empire", "Vijaynagar Empire", "Chola Empire", "Maya Empire"))
P2.q(97, "22742724251", SEC, "Identify the correct abbreviations:-\n" + MA,
     ["A,B,C,D only", "B,C,D,E only", "C,D,E only", "A,B,C only"], 4,
     "IDSA, IISS and GNSS are correctly expanded; ISRO is the Indian Space Research Organisation and DRDO the Defence Research and Development Organisation.",
     items=L("IDSA- Institute for Defense Studies and Analysis", "IISS- International Institute for Strategic Study",
             "GNSS- Global Navigation Satellite System", "ISRO- Indian Science Reserve Organisation",
             "DRDO- Data Research and Data Organisation"))
P2.q(98, "22742724252", SEC, "C4I includes:-\n" + MA,
     ["A,B,C,D only", "B,C,D,E only", "C,D,E only", "A,B,C,D,E only"], 1,
     "C4I stands for Command, Control, Communications, Computers and Intelligence; 'Cultural' is not part of it.",
     items=L("Command", "Control", "Intelligence", "Communication", "Cultural"))
P2.q(99, "22742724253", EUR, "Scandinavian countries consists of\n" + MA,
     ["A,B,C,E only", "A,C,D,E only", "B,C,D,E only", "A,B,C,D,E only"], 1,
     "Scandinavia (in the broad usage) covers Norway, Sweden, Denmark and Finland; Greece is in southern Europe.",
     items=L("Norway", "Sweden", "Finland", "Greece", "Denmark"))
P2.q(100, "22742724254", WA, "Countries defeated by Israel during the six-day war in 1967 included:-\n" + MA,
     ["A,B,C only", "B,C,D only", "C,D,E only", "B,D,E only"], 4,
     "In June 1967 Israel defeated Egypt, Jordan and Syria, taking Sinai/Gaza, the West Bank/East Jerusalem and the Golan Heights.",
     items=L("Saudi Arabia", "Egypt", "Iraq", "Jordan", "Syria"))
P2.q(101, "22742724255", EUR, "Presidents/Prime Ministers of France since 1959 include:-\n" + MA,
     ["A,B,C,D only", "B,C,D,E only", "C,D,E only", "A,B,D,E only"], 4,
     "De Gaulle, Mitterrand, Sarkozy and Hollande were French Presidents; Giorgia Meloni is Prime Minister of Italy.",
     items=L("Charles de Gaulle", "Francois Mitterrand", "Giorgia Meloni", "Nicolas Sarkozy", "Francois Hollande"))
P2.q(102, "22742724256", HIS,
     "On 14 August 1945, Russian leader Stalin signed the Sino-Soviet Treaty of Friendship and Alliance with Chinese leader Chiang Kai- Shek. It contained following provisions:-\n" + MA,
     ["A,B,C,D only", "A,B,E only", "B,C,D only", "B,C,D,E only"], 2,
     "Under the 1945 treaty Chiang accepted Outer Mongolia's independence and Soviet use of Port Arthur, while Stalin recognised the Nationalist government; C and D are fictitious.",
     items=L("Chiang acknowledged the independence of Outer Mangolia.", "Stalin recognised Chiang as China's leader.",
             "Stalin refused to recognise China's sovereignty of former Chinese provinces conquered by Malaysia.",
             "Chiang recognised Brezhnev as Stalin's successor.", "Chiang acknowledged Soviet military occupation of Port Arthur"))
P2.q(103, "22742724257", HIS, "Agreements made at the Yalta Conference of February 1945 included:-\n" + MA,
     ["A, B,C only", "B,C,D only", "B,D,E only", "A,D,E only"], 4,
     "Yalta fixed Soviet entry into the Pacific war three months after Germany's surrender and the five permanent Security Council members; Germany was to be divided into four zones, so B is wrong. The key takes A, D, E (war-criminal trials were agreed in principle, though held at Nuremberg).",
     items=L("USSR would enter the war against Japan three months after Germany had surrendered.",
             "Germany would be divided into seven zones.",
             "An Axis Control Council would be set upto administer national policies for France.",
             "Nazi war criminals would be tried in the International Court of Justice.",
             "China, France, UK, USA, and USSR would be permanent members of new United Nations Organisation' Security Council"))
P2.q(104, "22742724258", SEC, "Thomas Scheeling's Nuclear state craft contains the following features:-\n" + MA,
     ["A , B,C only", "B,C,D E only", "A,B,D,E only", "A,C,D,E only"], 3,
     "Schelling's nuclear strategy (Arms and Influence) is strategic realism built on the art of coercion, security and survival, and a value-neutral bargaining logic; civic virtue is a republican idea, not his.",
     items=L("Strategic realism", "Art of coercion", "Civic virtue", "Security and survival", "Value-Natural"))
P2.q(105, "22742724259", SEA,
     "The circumstances under which China would consider the use of force, against Taiwan include the following :-\n" + MA,
     ["A,D,E only", "A,C,D,E only", "C,D,E only", "B,C,D,E only"], 2,
     "China's stated red lines include a formal declaration of independence, internal unrest in Taiwan, Taiwan acquiring nuclear weapons and foreign intervention; promoting China-Japan relations is irrelevant.",
     items=L("Formal declaration of Taiwan independence", "To promote China- Japan relations.", "Internal unrest in Taiwan",
             "Taiwan's acquisition of nuclear weapons", "Foreign military intervention in Taiwan's internal affairs."))
P2.q(106, "22742724260", IFP, "The proposed TAPI gas pipeline project links-\n" + MA,
     ["A,B,C,D only", "B,C,D,E only", "A,B,D,E only", "A,C,D,E only"], 2,
     "TAPI stands for Turkmenistan-Afghanistan-Pakistan-India; Tajikistan is not part of it.",
     items=L("Tazikistan", "Afghanistan", "Pakistan", "India", "Turkmenistan"))
P2.q(107, "22742724261", CON, "Which of the following countries have been invited to become members of BRICS?\n" + MA,
     ["A,B,C,D only", "A,B,C,E only", "B,C,D,E only", "A,B,D,E only"], 2,
     "The 2023 Johannesburg summit invited Argentina, Egypt, Ethiopia, Iran, Saudi Arabia and the UAE; Indonesia was not invited then.",
     items=L("Ethiopia", "Argentina", "UAE", "Indonesia", "Iran"))
P2.q(108, "22742724262", AME, "Which of the following are Central American countries?\n" + MA,
     ["A,B,C only", "B,C,D only", "C,D,E only", "B,D,E only"], 2,
     "Guatemala, Nicaragua and Panama are in Central America; Gabon and Cameroon are in Central Africa.",
     items=L("Gabon", "Guatemala", "Nicaragua", "Panama", "Cameroon"))
P2.q(109, "22742724263", BK, "Books Authored by M.S. Rajan include:-\n" + MA,
     ["A,B,C,D only", "B,C,E,D only", "A,B,D,E only", "A,C,D,E only"], 1,
     "The key takes A, B, C and D: Rajan wrote on nonalignment and the NAM, essays on India and international affairs, world order and the UN, and India and the Commonwealth.",
     items=L("Nonalignment and Nonaligned Movement: Retrospects and Prospects", "India and International Affairs: A Collection of Essays",
             "World Order and United Nations", "India and Commonwealth",
             "India and the United Nations: Interplay of Interests and Principles"))
P2.q(110, "22742724264", HIS, "Which of the developments in medical sciences were proved useful during the second world war?\n" + MA,
     ["A,B,C,D only", "A,C,D,E only", "A,B,D,E only", "B,C,D,E only"], 3,
     "Penicillin, blood plasma, DDT (against typhus and malaria) and the morphine syrette were wartime advances; stem-cell treatment came decades later.",
     items=L("Penicillin", "Blood Plasma", "Stem Cell treatment", "DDT", "Morphine Syrette"))
P2.q(111, "22742724265", UN, "Identify instruments adopted by the United Nations to counter the Terrorism.\n" + MA,
     ["A,B,C,D only", "B,C,D,E only", "A,C,D,E only", "A,B,D,E only"], 3,
     "UN instruments include the 1994 Declaration on Measures to Eliminate International Terrorism and the conventions on terrorist bombings (1997), terrorist financing (1999) and nuclear terrorism (2005); there is no Asian insurgency convention.",
     items=L("Anti- Terrorism Declaration 1994", "International Asian Convention on Insurgency", "Terrorist Bombing convention",
             "Terrorist Financing convention", "Terrorist nuclear convention"))
P2.q(112, "22742724266", UN, "Which of the following are fundamental principles of the United Nations-\n" + MA,
     ["A,B,C,E only", "A,B,C,D Only", "B,C,E,D only", "A,C,D,E only"], 4,
     "Articles 1-2 of the Charter set out sovereign equality, non-intervention in domestic jurisdiction, peaceful settlement of disputes and maintenance of peace and security; the UN has no permanent force within NATO.",
     items=L("Sovereign equality of all member states.", "To raise a permanent UN armed force as part of NATO",
             "Non-intervention in domestic jurisdiction.", "Peaceful settlement of disputes.",
             "To maintain international peace and security"))
P2.q(113, "22742724267", UN, "India participated in following UN peace keeping missions:-\n" + MA,
     ["A,B,C,D only", "A,B,D,E only", "B,C,D,E only", "A,B,C,E only"], 2,
     "India served in UNEF I (Gaza/Sinai), ONUC (Congo), the UN missions in Haiti and UNMIK (Kosovo); there was no UN peace mission in Australia.",
     items=L("UN Emergency Force I", "UN Operation in Congo", "UN Peace mission in Australia.", "UN Mission for Justice in Haiti",
             "UN Mission in Kosovo."))
P2.q(114, "22742724268", SEC, "Which principles are part of India's Nuclear Doctrine?\n" + MA,
     ["A,C,D,E only", "A,B,C,D only", "B,C,D,E only", "A,B,D,E only"], 1,
     "The 2003 doctrine: credible minimum deterrence, no first use, no use against non-nuclear-weapon states, and retaliation authorised only by the civilian political leadership; it bars transfer of nuclear weapons and technology.",
     items=L("Credible minimum Deterrence", "Sell and transfer of Nuclear weapons and technology.",
             "Attacks can only be authorised by the civilian political leadership.", "No first use",
             "No use against non-nuclear weapon states."))
P2.q(115, "22742724269", BK, "Following statements about Sun Tzu- are correct:-\n" + MA,
     ["B,C,D,E only", "A,C,D,E only", "A,B,D,E only", "A,B,C,D only"], 4,
     "Sun Tzu was a Chinese strategist, author of The Art of War, often read as a realist, and differed from the Confucian view of war; there is no record of his becoming a priest.",
     items=L("He was a Chinese thinker", "He authored book 'The Art of War'", "He is regarded as a realist.",
             "He refuted Confucius's perspective on war.", "In the last days of his life, he become a Priest."))

P2.q(116, "22742724270", BK, MATCH,
     ["A-II, B-III, C-I, D-IV", "A-III, B-IV, C-II, D-I", "A-I, B-IV, C-III, D-II", "A-IV, B-I, C-II, D-III"], 4,
     "Morgenthau: Politics among Nations; Chris Ogden: Indian Foreign Policy: Ambition and Transition; Modelski: Principles of World Politics; John Wilson Lewis: Leadership in Communist China.",
     lists={"heads": ["List I (Author)", "List II (Book)"],
            "left": ["Hans Morgenthau", "Cheris Ogden", "George Modelski", "John Wilson Lewis"],
            "right": ["Indian Foreign Policy Ambition and Transition", "Principles of World Politics",
                      "Leadership in Communist China", "Politics among Nations: The Struggle for Power and Peace"]})
P2.q(117, "22742724271", BK, MATCH,
     ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I", "A-II, B-I, C-IV, D-III", "A-I, B-II, C-III, D-IV"], 3,
     "Bhagwati: In Defense of Globalization; Susan George: A Fate Worse than Debt; Jeffrey Sachs: The End of Poverty; Amartya Sen: Development as Freedom.",
     lists={"heads": ["List I (Author)", "List II (Book)"],
            "left": ["Jagdish Bhagwati", "Susan George", "Jaffrey Sachs", "Amartya Sen"],
            "right": ["A Fate Worse than Debt", "In Defense of Globalisation", "Development as Freedom", "The End of Poverty"]})
P2.q(118, "22742724272", UN, MATCH,
     ["A-I, B-IV, C-III, D-II", "A-IV, B-I, C-II, D-III", "A-II, B-III, C-I, D-IV", "A-III, B-II, C-IV, D-I"], 2,
     "UDHR 1948; European Convention on Human Rights 1950; the International Covenants 1966; CEDAW adopted 1979 and in force 1981.",
     lists={"heads": ["List I (Major International Human Rights Documents)", "List II (Enactment year)"],
            "left": ["Universal Declaration of Human Rights", "European Convention on Human Rights",
                     "International Covenants on Civil and Political Rights",
                     "Convention on the Elimination of all Forms of Discrimination against Women."],
            "right": ["1950", "1966", "1981", "1948"]})
P2.q(119, "22742724273", CON, MATCH,
     ["A-II, B-I, C-IV, D-III", "A-I, B-II, C-III, D-IV", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I"], 1,
     "El-Sisi: Egypt; Sheikh Hasina: Bangladesh; Bongbong Marcos: the Philippines; Petteri Orpo: Finland.",
     lists={"heads": ["List I (Leaders)", "List II (Country)"],
            "left": ["Abdel Fattah El-Sisi", "Sheikh Hasina", "Bongbong Marcos", "Petteri Orgo"],
            "right": ["Bangladesh", "Egypt", "Finland", "The Phillippines"]})
P2.q(120, "22742724274", UN, MATCH,
     ["A-II, B-IV, C-I, D-III", "A-IV, B-II, C-III, D-I", "A-III, B-I, C-IV, D-II", "A-I, B-III, C-II, D-IV"], 3,
     "African Union 2002; Arab Maghreb Union 1988-89 (the list's 1988); SADC 1992; NAFTA in force 1994.",
     lists={"heads": ["List I (Regional organization)", "List II (Year of Establishment)"],
            "left": ["African Union", "Arab Maghreb Union", "South African Development Community", "North American Free Trade Agreement"],
            "right": ["1988", "1994", "2002", "1992"]})
P2.q(121, "22742724275", HIS, MATCH,
     ["A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-II, B-IV, C-I, D-III", "A-IV, B-II, C-III, D-I"], 3,
     "Germany invaded Belgium in 1914, Nazi Germany invaded Poland in 1939, Japan invaded China in 1937 and the USSR invaded Afghanistan in 1979.",
     lists={"heads": ["List I (International Aggression)", "List II (Year)"],
            "left": ["Germany's invasion of Belgium", "Nazi Germany's invasion of Poland", "Japan invasion of China",
                     "The Soviet invasion of Afghanistan"],
            "right": ["1937", "1914", "1979", "1939"]})
P2.q(122, "22742724276", SEC, MATCH,
     ["A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-IV, B-II, C-III, D-I", "A-II, B-IV, C-I, D-III"], 4,
     "First nuclear tests: China 1964, India 1974, Pakistan 1998, France 1960.",
     lists={"heads": ["List I (Nuclear Blasts)", "List II (Year)"],
            "left": ["China", "India", "Pakistan", "France"], "right": ["1998", "1964", "1960", "1974"]})
P2.q(123, "22742724277", UN, MATCH,
     ["A-II, B-I, C-IV, D-III", "A-I, B-II, C-III, D-IV", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I"], 1,
     "WHO 1948; FAO 1945; ILO 1919; IAEA 1957.",
     lists={"heads": ["List I (UN Specialized Agencies)", "List II (Year of Establishment)"],
            "left": ["World Health Organization", "Food and Agriculture Organisation", "International Labour Organisation",
                     "International Atomic Energy Agency"],
            "right": ["1945", "1948", "1957", "1919"]})
P2.q(124, "22742724278", UN, MATCH,
     ["A-I, B-III, C-II, D-IV", "A-III, B-I, C-IV, D-II", "A-II, B-IV, C-I, D-III", "A-IV, B-II, C-III, D-I"], 3,
     "World Bank 1944 (Bretton Woods); EBRD 1991; Asian Development Bank 1966; WTO 1995.",
     lists={"heads": ["List I (Organisation)", "List II (Year of Establishment)"],
            "left": ["World Bank", "The European Bank for the Reconstruction and Development", "Asian Development Bank",
                     "World Trade Organisation"],
            "right": ["1966", "1944", "1995", "1991"]})
P2.q(125, "22742724279", HIS, MATCH,
     ["A-II, B-IV, C-I, D-III", "A-IV, B-II, C-III, D-I", "A-III, B-I, C-II, D-IV", "A-I, B-III, C-IV, D-II"], 3,
     "Cuban Missile Crisis 1962; first Soviet atomic test 1949; large-scale US intervention in Vietnam 1965; German reunification 1990.",
     lists={"heads": ["List I (Cold War Event)", "List II (Year)"],
            "left": ["Cuban Missile Crisis", "Soviets test Atomic Bomb", "United States begins large-scale intervention in Vietnam",
                     "Germany reunified"],
            "right": ["1949", "1965", "1962", "1990"]})

P2.q(126, "22742724280", WA, "Arrange the following events related to the Arab-Israeli conflict in chronological order:-\n" + MA,
     ["A,B,C,D,E", "B,A,C,E,D", "A,C,B,D,E", "B,C,A,E,D"], 1,
     "Balfour Declaration 1917, UN partition plan 1947, Yom Kippur War 1973, Gulf War 1991, Second Intifada 2000.",
     items=L("The Balfour Declaration",
             "The UN partition plan proposes the creation of Arab and Jewish States in Palestine rejected by the Arabs",
             "Israel defeats Egypt and Syria in the Yom Kipper War, after a surprise joint attack on the Jewish day of fasting",
             "The Gulf war involves Iraqi missile attack on Israeli cities and Israel's nuclear facilities",
             "The Second Intifada marks a resurgence of Palestinian protest and militancy"))
P2.q(127, "22742724281", UN,
     "Arrange the following events related to the history of the United Nations in chronological order\n" + MA,
     ["A,B,C,E,D", "B,C,A,D,E", "A,B,C,D,E", "B,A,C,E,D"], 3,
     "Korea action 1950, UNEF in Suez 1956, UNFICYP in Cyprus 1964, PRC seated 1971, ICC established 2002.",
     items=L("Security Council approves military action in Korea", "First UN Peace Keeping Force sent to the Suez Canal",
             "UN Peace Keeping Force sent to Cyprus",
             "People's Republic China replaces the Republic of China (Taiwan) at the UN Security Council",
             "International Criminal Court (ICC) established"))
P2.q(128, "22742724282", SA, "Arrange the Prime Ministers of Pakistan in chronological order:\n" + MA,
     ["D,A,B,E,C", "A,B,D,C,E", "A,D,B,C,E", "D,A,B,C,E"], 3,
     "Liaquat Ali Khan 1947, Mohammad Khan Junejo 1985, Benazir Bhutto 1988, Nawaz Sharif 1990, Raja Pervez Ashraf 2012.",
     items=L("Liaquat Ali Khan", "Benazir Bhutto", "Nawaz Sharif", "Mohammad Khan Junejo", "Raja Pervej Ashraf"))
P2.q(129, "22742724283", SEC,
     "Arrange the following countries who have detonated their nuclear weapon in chronological order.\n" + MA,
     ["A,B,D,C,E", "B,A,D,E,C", "A,D,B,C,E", "B,D,A,C,E"], 1,
     "USA 1945, USSR 1949, France 1960, China 1964, India 1974.",
     items=L("United States of America", "Soviet Union", "China", "France", "India"))
P2.q(130, "22742724284", UN, "Arrange major environmental initiative in chronological order:-\n" + MA,
     ["B,A,D,E,C", "A,B,E,D,C", "E,A,B,C,D", "A,B,C,D,E"], 4,
     "Antarctic Treaty 1959, Stockholm Conference 1972, Vienna Convention 1985, Brundtland Report 1987, Copenhagen Summit 2009.",
     items=L("Antarctic Treaty",
             "United Nations Conference on the Human environment in Stockholm which laid the foundation for environmental action at an international level.",
             "Vienna Convention for the Protection of the Ozone Layer",
             "Brundtland Commission Report which highlighted the idea of Sustainable Development",
             "The UN Climate Change Conference, commonly known as Copenhagen Summit convened to formulate a succession to the Kyoto Protocol"))
P2.q(131, "22742724285", UN,
     "Arrange the regional organisation in terms of their order of total number of members in descending order.\nChoose the correct option:",
     ["A,D,E,C,B", "B,C,D,E,A", "A,B,C,D,E", "B,A,D,C,E"], 3,
     "African Union 55, OAS 35, APEC 21, SAARC 8, NAFTA 3.",
     items=L("African Union", "Organsation of American States", "Asia-Pacific Economic Cooperation",
             "South Asian Association for Regional Cooperation", "North American Free Trade Agreement"))
P2.q(132, "22742724286", UN, "Arrange the GATT/ WTO Negotiation rounds in chronological order\n" + MA,
     ["A,B,C,D,E", "A,B,D,C,E", "B,A,C,D,E", "B,D,E,C,A"], 1,
     "Annecy 1949, Geneva (fourth round) 1956, Kennedy Round 1964-67, Tokyo Round 1973-79, Doha Round 2001.",
     items=L("Second GATT round held at Annecy, France", "Fourth GATT round held at Geneva, Switzerland",
             "Kennedy Round-achieves tariff cut worth $40 trillion of world trade",
             "Tokyo Round-achieves tariff reductions worth more than $300 trillion and reduction in non-tariff barriers",
             "Doha Round launched by the WTO."))
P2.q(133, "22742724287", AME, "Arrange the American Presidents in chronological order:-\n" + MA,
     ["A,B,C,D,E", "C,E,B,D,A", "B,C,D,E,A", "E,C,B,A,D"], 2,
     "Kennedy (1961), Nixon (1969), Reagan (1981), Clinton (1993), Trump (2017).",
     items=L("Donald Trump", "Ronald Reagan", "John F. Kennedy", "Bill Clinton", "Richard Nixon"))
P2.q(134, "22742724288", PT,
     "Identify the Philosophers who have contributed to Political Science International Relation theories in chorological order:-\n" + MA,
     ["A,C,D,B,E", "B,C,A,E,D", "A,B,D,C,E", "A,B,C,D,E"], 4,
     "Plato, Aristotle, Hobbes (1588-1679), Rousseau (1712-78), Kant (1724-1804).",
     items=L("Plato", "Aristotle", "Thomas Hobbes", "Jean- Jacques Rousseau", "Immanuel Kant"))
P2.q(135, "22742724289", EUR,
     "Identify the countries of Central Asian Republics in ascending order of the Geographical area:-\n" + MA,
     ["B,C,D,E,A", "C,D,B,E,A", "A,D,B,C,E", "D,A,C,B,E"], 3,
     "Tajikistan (about 143,000 sq km) < Kyrgyzstan (200,000) < Uzbekistan (449,000) < Turkmenistan (488,000) < Kazakhstan (2.7 million).",
     items=L("Tajikistan", "Uzbekistan", "Turkmenistan", "Kirgizstan", "Kazakhstan"))

P2.q(136, "22742724290", PT, "Given below are two statements: one is labelled as Assertion A and the other is labelled as reason R\n" + AR_P2_TAIL, AR_P2, 3,
     "The four upayas (saam, daam, bhed, dand) are correctly described; but they are distinct from the six-fold policy (shadgunya), which Reason wrongly attributes to upayas and lists incompletely. A is correct, R is not.",
     items=[["Assertion (A)", "Upayas is also known as Chanakya-Niti that explains Saam, Daam, Bhed and Dand"],
            ["Reason (R)", "Upayas is associated with Six-fold theory that explains Sandhi, Vigrah, Aasan, Samashray and Dvaidi bhaav."]])
P2.q(137, "22742724291", UN, AR_P2_STEM + "\n" + AR_P2_TAIL, AR_P2, 3,
     "Global governance is indeed a complex process involving formal and informal, state and non-state actors; but the USA is a state, not an organisation responsible for global governance. A is correct, R is not.",
     items=[["Assertion (A)", "Global governance is a broad, dynamic and complex process of interactive decision making at global level that involves formal and informal mechanisms as well as governmental and non-governmental bodies."],
            ["Reason (R)", "The United States of America is the fundamental organisation that is responsible for global governance, peace and development."]])
P2.q(138, "22742724292", PT, "Given below are two statement: one is labelled as Assertion A and the other is labelled as reason R\n" + AR_P2_TAIL,
     AR_P2, 3,
     "Kautilya's mandala theory first sorts states into hostile and friendly circles, so A is accepted; but mantra yuddha (war by counsel/diplomacy) is not the sole means, since Kautilya also prescribes open, concealed and silent war, so R is wrong.",
     items=[["Assertion (A)", "In the first exposition of theory of foreign policy, Kautilya divides states into two groups; the first two circles of states- the hostile ones and the friendly ones."],
            ["Reason (R)", "Mantra Yuddha was the essence of Circle of State concept of Kautilya. According to Circle of State, a king has to follow only Mantra Yuddha to win an open war with enemy."]])
P2.q(139, "22742724293", HIS, "Given are two statements:\nIn the light of the above statements, choose the most appropriate answer from the options given below.",
     ["Both Statement (I) and Statement (II) are true", "Both Statement (I) and Statement (II) are false.",
      "Statement (I) is true but Statement (II) is false.", "Statement (I) is false but Statement (II) is true."], 1,
     "After killing Afzal Khan (November 1659) Shivaji took Panhala within about eighteen days, and Adil Shah's counter-attack under Rustam Zaman and Fazal Khan was routed near Kolhapur by a pre-emptive Maratha attack. Both are true.",
     items=ST("Chhatrapati Shivaji Maharaj killed Afzal Khan and acting swiftly captured Panhala fort within eighteen days of defeat and death of Afzal Khan.",
              "Learning about the death of Afzal Khan, Adil Khan Shah decided to attack Shivaji. He planned attack under the leadership of Fazal Khan and Rustam Zaman. Fazal Khan, son of Afzal Khan waited for the opportunity. When Fazal's troops reached Kolhapur, the Maratha troops attacked first and routed Adil Shah's army."))
P2.q(140, "22742724294", IGP, "Given are two statements:\nIn the light of the above statements, choose the most appropriate answer from the options given below.",
     ["Both statement I and Statement II are correct", "Both Statement I and Statement II are incorrect",
      "Statement I is correct but Statement II is incorrect.", "Statement I is incorrect but Statement is correct."], 1,
     "Patel did warn Mountbatten that the Ittehad-ul-Muslimeen was spreading terror to advance Hyderabad's independence, and Walter Monckton, the Nizam's adviser, distinguished 'association' (which preserves independence in law) from 'accession' (which ends it). Both are correct.",
     items=ST("Sardar Patel informed Mountbatten, \"I have authentic information that the recent activities of Ittehad-ul-Mussalmeen are designed to create a feeling of terror among non-muslim population, so that its agitation in favour of the independence of Hyderabad, with possible alliance with Pakistan, should flourish.\"",
              "According to Monckton, an agreement of \"association\", as opposed to \"accession\", meant that \"a treaty or agreement, short of accession, preserves independence in law, where as, accession destroys it and involves merger of organic union. eg. If Pakistan and Hyderabad grow strong enough, the treaty can be denounced.\""))

P2.q(141, "22742724296", IGP, "Grant of __________ was one of the vital factors to establish British Empire in India:-",
     ["Victory", "Sanads", "Employment of hard power", "Independence"], 2,
     "The passage says Indian states became part of the British Empire with sanads being granted to the rulers.", group="s1")
P2.q(142, "22742724297", IGP, "How many decades did it take British Empire to evolve a machinery for controlling Indian States?",
     ["Four", "Five", "Six", "Seven"], 2,
     "'The next five decades were occupied with the task of evolving a machinery for controlling the States.'", group="s1")
P2.q(143, "22742724298", IGP, "Which department was set up under the Governor General to control Indian States?",
     ["Political Department", "Sanads", "Secretary of States", "Prince Crown"], 1,
     "A Political Department was set up under the direct charge of the Governor General.", group="s1")
P2.q(144, "22742724299", IGP, "Which service was at the disposal of Governor General to set up Political Department?",
     ["Residents as agents", "Indian Police service", "Indian Political Service", "Indian diplomatic Service"], 3,
     "The Political Department had at its disposal the Indian Political Service, manned by ICS and Army officers.", group="s1")
P2.q(145, "22742724300", IGP, "Who kept a close control over activities of the Political Department?",
     ["Secretary of State", "Indian Army", "Indian Police service", "Political agents"], 1,
     "The Secretary of State kept a close control over the Political Department because of the Crown's interest in the rulers' rights.",
     group="s1")

P2.q(146, "22742724302", SEC, "G-20 declaration on counter terrorism has not condemned terrorism on the basis of:-",
     ["Xenophobia", "Racism", "Marxism", "Any other form of intolerance"], 3,
     "The declaration condemns terrorism based on xenophobia, racism and other forms of intolerance or in the name of religion; Marxism is not mentioned.",
     group="t1")
P2.q(147, "22742724303", SEC, "G-20 Declaration does not condemn all terrorists acts against:-",
     ["Non critical infrastructure", "Critical infrastructure", "Critical energy Facilities", "Vulnerable targets."], 1,
     "It condemns attacks on critical infrastructure, critical energy facilities and vulnerable targets; non-critical infrastructure is not named.",
     group="t1")
P2.q(148, "22742724304", SEC, "A holistic approach on the basics of _______ can effectively counter the terrorism:-",
     ["National Law", "International Law", "United Nations Economic collaborations", "Non-inclusivity"], 2,
     "'A holistic approach on the basis of international law can effectively counter the terrorism.'", group="t1")
P2.q(149, "22742724305", SEC,
     "Which of the following does not strengthen effectiveness of economic cooperation against terrorism?",
     ["Deny terrorist groups safe haven.", "Provide freedom of operation", "Deny freedom of movement", "Prevent financial support"], 2,
     "Cooperation should deny terrorists safe haven, freedom of operations and movement, and financial support; providing freedom of operation does the opposite.",
     group="t1")
P2.q(150, "22742724306", SEC, "Terrorism has been considered as:-",
     ["Most serious threat to international peace and security", "No threat to international peace and security",
      "Threat only trade by sea", "India- Pakistan promotion policies."], 1,
     "The declaration says terrorism constitutes one of the most serious threats to international peace and security.", group="t1")
