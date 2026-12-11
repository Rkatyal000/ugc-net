"""UGC-NET December 2024 cycle · 2025-01-16 · Shift 2 — real UGC-NET Politics incl. IR (090) paper, transcribed verbatim."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyqformat import PYQPaper

META = {"exam": "UGC-NET December 2024 cycle", "date": "2025-01-16", "shift": "Shift 2",
        "source_pdf": "ugc_net_90_politics_ir_dec_2024_qp.pdf", "key": "data/pyq/pyq-2025-01-16.key.json"}
P1 = PYQPaper("paper1")
P2 = PYQPaper("paper2")

CH = "Choose the correct answer from the options given below:"
MATCH = "Match the LIST-I with LIST-II"
SI = ["Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
      "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"]

GROUPS1 = {
    "g1": {"title": "The following table shows the number of Hard Disk Drives (HDDs) sold by two different computer shops A and B "
                    "on five different days from Monday to Friday along with the percentage of the number of HDDs purchased by "
                    "females from these two shops. Based on the data in the table, answer the questions that follow.",
           "text": "Day-wise sale Details of HDDs by Shops",
           "table": {"headers": ["Day", "Shop A: Number of HDDs Sold", "Shop A: Percentage (%) of number of HDDs Purchased by Females",
                                 "Shop B: Number of HDDs Sold", "Shop B: Percentage (%) of number of HDDs Purchased by Females"],
                     "rows": [["Monday", "460", "30%", "640", "30%"],
                              ["Tuesday", "560", "45%", "880", "65%"],
                              ["Wednesday", "720", "40%", "540", "80%"],
                              ["Thursday", "720", "60%", "760", "25%"],
                              ["Friday", "840", "65%", "550", "40%"]]}},
    "g2": {"title": "Read the passage below and answer the questions that follow:",
           "text": ("Spirituality plays a significant role in human life by offering individuals a sense of purpose, inner peace and "
                    "connection to something higher than themselves. As opposed to religion, which often involves specific belief and "
                    "rituals, spirituality is more personal and introspective. This is true that spirituality propels people to reflect "
                    "deeper within themselves, cultivate compassion and decipher meaning in their day to day existence. Very often people "
                    "turn to spirituality in difficult times, finding comfort and strength through meditation, prayer or nature. It has "
                    "been argued that spirituality promotes mental well-being by reducing stress and nurturing resilience.\n\n"
                    "Research has suggested that spirituality is helpful in improving emotional health, contributing to a more fulfilling "
                    "life. People believe spirituality involves exploring questions of life and existence while for others, it is a way "
                    "to connect with others and contribute meaningfully to the ways of the world. In an increasingly busy world, "
                    "spirituality can be understood as a way to mindfulness, helping people stay grounded and focus on what really counts.")},
}
GROUPS2 = {}

# ---------------- PAPER I ----------------
DI = "Data Interpretation"
P1.q(1, "37674913427", DI, "Total number of HDDs purchased by females from shop A on Wednesday and Thursday together is ________% less than the total number of HDDS purchased by males from shop B on Thursday and Friday together:",
     ["18", "20", "22.22", "25"], 2,
     "Females from A: Wed 40% of 720 = 288, Thu 60% of 720 = 432, total 720. Males from B: Thu 75% of 760 = 570, Fri 60% of 550 = 330, total 900. (900 - 720)/900 = 20% less.", group="g1")
P1.q(2, "37674913428", DI, "What is the ratio between the total number of HDDs purchased by males from shop A on Tuesday and Wednesday together to the total number of HDDs purchased by females from shop B on Thursday and Friday together?",
     ["45:73", "71:41", "73:41", "74:41"], 4,
     "Males from A: Tue 55% of 560 = 308, Wed 60% of 720 = 432, total 740. Females from B: Thu 25% of 760 = 190, Fri 40% of 550 = 220, total 410. 740:410 = 74:41.", group="g1")
P1.q(3, "37674913429", DI, "What the total number of HDDs purchased by males from shop B on all the five days?",
     ["882", "1704", "1764", "1664"], 3,
     "Males from B = 70% of 640 + 35% of 880 + 20% of 540 + 75% of 760 + 60% of 550 = 448 + 308 + 108 + 570 + 330 = 1764.", group="g1")
P1.q(4, "37674913430", DI, "If the total number of HDDs purchased from shop A and shop B on Saturday are 20% more and 30% more than the total number of HDDs sold by shop A and shop B on Wednesday, respectively, then what is the total number of HDDs purchased from shop A and shop B together on Saturday?",
     ["1656", "1566", "1624", "1646"], 2,
     "Shop A on Saturday = 1.2 x 720 = 864; shop B on Saturday = 1.3 x 540 = 702; total = 864 + 702 = 1566.", group="g1")
P1.q(5, "37674913431", DI, "Total number of HDDs sold by shop A on Thursday and Friday together is ________% of the total number of HDDS sold by shop B on Wednesday and Thursday together.",
     ["125", "100", "120", "80"], 3,
     "Shop A Thu + Fri = 720 + 840 = 1560; shop B Wed + Thu = 540 + 760 = 1300; 1560/1300 x 100 = 120%.", group="g1")

TA = "Teaching Aptitude"
P1.q(6, "37674913432", TA, "Which of the following is the function of Placement Evaluation?",
     ["To know entry Behaviour", "To know mastery in content", "To solve learning difficulties", "To certify the learner"], 1,
     "Placement evaluation is done at the start of instruction to determine the learner's entry behaviour (prior knowledge and readiness) so the learner can be placed appropriately.")
P1.q(7, "37674913433", "Higher Education System", "Which of the following are the features of Choice Based Credit System (CBCS)?\n" + CH,
     ["A and D only", "B, C and D only", "A, B, C and D", "A, B and C only"], 3,
     "CBCS widens learning opportunities, lets learners (including working learners) accumulate credits over an extended period, aims at quality and excellence, and lets learners match courses to their abilities and aspirations, so all four are features.",
     items=[["A", "Enhancement of learning opportunities of the learners."],
            ["B", "Flexibility for working learners to complete the programme over an extended period of time"],
            ["C", "Improvement in educational quality and excellence"],
            ["D", "Compatibility between the learners' scholastic abilities and aspirations"]])
P1.q(8, "37674913434", TA, "Which of the following are the components of formative evaluation culture in classroom.\n" + CH,
     ["A, B and C only", "B and D only", "A and D only", "B and C only"], 1,
     "A formative culture uses varied transactional approaches, tracks individual progress against learning goals, and gives feedback with adjustments to teaching; passive engagement (D) is contrary to it.",
     items=[["A", "Use of multiple transactional approaches to address diverse needs of students"],
            ["B", "Identification of learning goals and tracking of individual progress"],
            ["C", "Feedback and adjustments in teaching learning process as per the needs of students"],
            ["D", "Passive engagement of students in learning process"]])
P1.q(9, "37674913435", TA, "Which of the following are the features of learner-centered assessment strategies?\n" + CH,
     ["A, C, D and E only", "C and D only", "B, D and E only", "A, B, C and D only"], 4,
     "Learner-centred assessment uses multiple data sources, addresses skills according to learners' needs, combines individual and collaborative elements and is tied to the student's learning goals; learners are active, not passive (E is wrong).",
     items=[["A", "It involves multiple data sources"], ["B", "It involves skills depending on the needs of the learners"],
            ["C", "It involves individual and collaborative elements"], ["D", "It is related to student's learning goals"],
            ["E", "Learners are passively involved in the assessment process"]])
P1.q(10, "37674913436", TA, "Which of the following learning provides strategic help in the initial stages of learning, gradually diminishing as students gain independence?",
     ["Latent learning", "Assisted learning", "Active learning", "Passive learning"], 2,
     "Assisted learning (scaffolding in Vygotsky's sense) gives strategic help at the start and withdraws it gradually as the learner becomes independent.")

RA = "Research Aptitude"
P1.q(11, "37674913437", RA, "Which of the following is correct?",
     ["Factor design is used for one dependent variable and two or more independent variables",
      "Factor design is used for extraneous variables", "Factor design has only one independent variable",
      "Factor design is used for two or more dependent variables"], 1,
     "A factorial design studies the effect of two or more independent variables (factors), and their interaction, on one dependent variable.")
P1.q(12, "37674913438", RA, "What is 'ANOVA'?",
     ["Analysis of Variables", "Analysis of Variance", "Analysis of Variations", "Analysis of variable Averages"], 2,
     "ANOVA stands for Analysis of Variance, a test comparing means of three or more groups by partitioning variance.")
P1.q(13, "37674913439", RA, "Which of the following is correct?",
     ["Validity does not focus on the accuracy of instrument's measurement",
      "Validity does not check the systematic and random errors in the measurement process",
      "Reliability and validity are related to each other",
      "Face validity is probably the strongest way to find out the validity of the measurement for a research"], 3,
     "Reliability and validity are related: a measure must be reliable to be valid, though reliability alone does not guarantee validity. Validity is about accuracy, and face validity is the weakest form.")
P1.q(14, "37674913440", RA, "Identify the correct statements regarding variables.\n" + CH,
     ["A and B only", "A only", "A, B and C only", "B and D only"], 1,
     "The researcher manipulates the independent variable and measures the dependent variable as the outcome; extraneous variables are not always controlled, and control variables are used to avoid spurious relationships, not create them.",
     items=[["A", "The researcher manipulates an independent variable"], ["B", "A dependent variable is the outcome being measured"],
            ["C", "Extraneous variables are always controlled"], ["D", "Control variables lead to spurious relationships"]])
P1.q(15, "37674913441", RA, MATCH,
     ["A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-I, B-II, C-III, D-IV", "A-II, B-IV, C-I, D-III"], 4,
     "Simple random sampling selects every element independently (II); non-probability sampling depends on personal judgment (IV); cluster sampling divides the population into groups (I); systematic sampling picks a random start and then every ith element (III).",
     lists={"heads": ["LIST-I (Type of Sampling)", "LIST-II (Statement)"],
            "left": ["Simple Random sampling", "Non-Probability Sampling", "Cluster Sampling", "Systematic sampling"],
            "right": ["Population is divided into group of elements",
                      "Every sample element is selected independently from the population",
                      "Elements are selected by picking a random starting point and then choosing ith element consecutively from population",
                      "Selection of sample unit depends on the personal judgment"]})

CO = "Communication"
P1.q(16, "37674913442", CO, "Which of the following is a news website?",
     ["Naptol.com", "Hotstar.com", "Hoot.com", "NDTV.com"], 4,
     "NDTV.com is the website of the news broadcaster NDTV; Naaptol is a shopping site and Hotstar a streaming platform.")
P1.q(17, "37674913443", CO, "Who argued that \"technological changes in the ways in which we encode information lead to radical changes in the society.\"?",
     ["Stuart Hall", "Immanuel Castells", "Harold Rheingold", "Marshal McLuhan"], 4,
     "Marshall McLuhan (\"the medium is the message\") argued that changes in communication technology transform society.")
P1.q(18, "37674913444", CO, "Arrange the following developments in mass communication in chronological sequence.\n" + CH,
     ["A, C, D, B, E", "A, B, D, C, E", "A, B, C, D, E", "A, C, B, D, E"], 4,
     "Printing press (15th century), radio broadcasting (1920s), first television networks (1930s-40s), the internet (ARPANET 1969 onwards) and then social media platforms (2000s).",
     items=[["A", "Invention of Printing Press"], ["B", "Launch of first Television network"], ["C", "Emergence of radio broadcasting"],
            ["D", "Creation of the internet"], ["E", "Introduction of social Media Platforms"]])
P1.q(19, "37674913445", CO, "Identify the correct statements about effective communication.\n" + CH,
     ["A and B only", "A, B and C only", "B, C and D only", "C and D only"], 3,
     "Cultural differences shape interpretation, interpersonal communication is direct interaction, and effective communication ensures clarity and mutual understanding; written words are verbal, not non-verbal, communication.",
     items=[["A", "Non-verbal Communication includes written words."], ["B", "Cultural differences can affect the interpretation of a message."],
            ["C", "Interpersonal communication involves direct interaction."], ["D", "Effective communication ensures clarity and mutual understanding."]])
P1.q(20, "37674913446", CO, MATCH,
     ["A-II, B-I, C-III, D-IV", "A-I, B-II, C-IV, D-III", "A-I, B-II, C-III, D-IV", "A-II, B-I, C-IV, D-III"], 3,
     "Verbal communication uses spoken or written words (I); non-verbal uses facial expression and body language (II); encoding converts thoughts into a message (III); decoding interprets the message (IV).",
     lists={"heads": ["LIST-I (Terminology)", "LIST-II (Meaning)"],
            "left": ["Verbal Communication", "Non-Verbal Communication", "Encoding", "Decoding"],
            "right": ["Use of spoken or written words", "Facial expression and body language", "Converting thoughts into message",
                      "Interpreting the message"]})

MR = "Mathematical Reasoning"
P1.q(21, "37674913447", MR, "Find the next term of the letter series.\nAaC, BbD, DdF, HhJ, ________",
     ["LlN", "MmO", "PpR", "NnP"], 3,
     "The first letter doubles its position: A(1), B(2), D(4), H(8), P(16); the pattern is Xx followed by the letter two places on, so the next term is PpR.")
P1.q(22, "37674913448", MR, "If the mean of x, y and z is K, then the mean of x/y, 1, z/y",
     ["K", "K/y", "K/x", "K/z"], 2,
     "(x/y + 1 + z/y)/3 = (x + y + z)/(3y) = 3K/(3y) = K/y.")
P1.q(23, "37674913449", MR, "If V₁, V₂ are volumes and S₁, S₂ are the surface areas of two cubes then",
     ["S₁³V₁² = S₂³V₂²", "S₁/S₂ = (V₁/V₂)^(2/3)", "V₁/V₂ = (S₁/S₂)^(2/3)", "V₁S₁² = V₂S₂²"], 2,
     "For a cube of side a, S = 6a² and V = a³, so a = V^(1/3) and S is proportional to V^(2/3); hence S₁/S₂ = (V₁/V₂)^(2/3).")
P1.q(24, "37674913450", MR, "In a school survey of 400 students 100 were taking apple juice, 150 orange juice and 75 were taking both apple and orange juice. How many students were taking neither apple nor orange juice?",
     ["275", "250", "175", "225"], 4,
     "Students taking at least one = 100 + 150 - 75 = 175; neither = 400 - 175 = 225.")
P1.q(25, "37674913451", MR, "Ayush and Bilal can do a job in 'D' days. If Ayush can alone do the job in D+3 days and Bilal alone can do the job in D+12 days, find the value of D.",
     ["9", "8", "6", "5"], 3,
     "1/(D+3) + 1/(D+12) = 1/D gives D² = 3 x 12 = 36, so D = 6.")

LR = "Logical Reasoning"
P1.q(26, "37674913452", LR, "Which of the following statements are logically equivalent?\n" + CH,
     ["A, B and C only", "A and B only", "B, C and D only", "A and D only"], 4,
     "\"Some animals are not non-herbivores\" is the obverse of \"Some animals are herbivores\", so A and D are equivalent; the others are not.",
     items=[["A", "Some animals are herbivores"], ["B", "Some non-herbivores are not animals"],
            ["C", "Some animals are non-herbivores"], ["D", "Some animals are not non-herbivores"]])
P1.q(27, "37674913453", LR, "If the statement-\"All cows are herbivores\" is given as true, then which of the following statements can be immediately inferred to be true?",
     ["No herbivores are cows", "Some cows are herbivores", "Some herbivores are not cows", "All non-cows are non-herbivores"], 2,
     "By subalternation, if the A proposition \"All cows are herbivores\" is true, the I proposition \"Some cows are herbivores\" is also true.")
P1.q(28, "37674913454", LR, "Which of the following statements are so related that they cannot both be true, nor can they both be false?\n" + CH,
     ["A and C only", "B and C only", "C and D only", "A and D only"], 1,
     "Statements that can neither both be true nor both be false are contradictories; A (All S are P) and C (Some S are not P) form a contradictory pair.",
     items=[["A", "All dogs are omnivores"], ["B", "Some dogs are omnivores"], ["C", "Some dogs are not omnivores"], ["D", "No dogs are omnivores"]])
P1.q(29, "37674913455", LR, "\"There is no theoretical principle that can not be put into practice because such theoretical principle is no theoretical principle at all\"\nWhich logical fallacy is committed in the above argument?",
     ["Slippery slope", "Straw man", "Inappropriate authority", "Begging the question"], 4,
     "The premise simply restates the conclusion by definition, so the argument assumes what it sets out to prove: begging the question.")
P1.q(30, "37674913456", LR, "According to classical Indian logicians (Naiyāyikas), which of the following arguments commits the fallacy of irregular middle?",
     ["Sound is a quality because it is visible", "Sound is eternal because it is produced", "Sound is eternal because is is audible",
      "Fire is cold because it a substance"], 3,
     "The irregular (inconclusive, savyabhicāra) middle includes the uncommon (asādhāraṇa) form, where the reason (audibility) belongs only to the subject and is found in neither similar nor dissimilar instances; \"produced\" is a contradictory reason and \"visible\" an unproved one.")

ICT = "ICT"
P1.q(31, "37674913457", ICT, "The abbreviation S/MIME implies",
     ["Secure / Multimedia Internet Mailing Extensions", "Secure / Multipurpose Internet Multimedia Extensions",
      "Standard / Multimedia Internet Media Extensions", "Secure / Multipurpose Internet Mail Extensions"], 4,
     "S/MIME stands for Secure/Multipurpose Internet Mail Extensions, a standard for signing and encrypting e-mail.")
P1.q(32, "37674913458", ICT, "Performance of computer hardware components is measured in different ways. Which of the following hardware component's performance is measured in Hertz?",
     ["Hard Disk Drive (HDD)", "Solid State Drive (SSD)", "CPU", "Laser Printer"], 3,
     "CPU clock speed is measured in hertz (GHz); drives are rated by capacity, RPM or transfer rate and printers by pages per minute.")
P1.q(33, "37674913459", ICT, "Identify the correct order of the terms A-E related to document production to complete the following paragraph.\nThe unit used to measure the size of a font is called ________. A page orientation can be either ________ or ________. The special margin that is placed at the top or edge to clear the text from the fold in a page is called the ________. When the first line of a paragraph appears in the last line of a page, then this is called ________.\n" + CH,
     ["C, A, E, B, D", "B, E, A, C, D", "A, D, B, C, E", "C, B, A, D, E"], 1,
     "Font size is measured in points (C); orientation is portrait (A) or landscape (E); the binding margin is the gutter (B); a paragraph's first line stranded at the bottom of a page is an orphan (D).",
     items=[["A", "Portrait"], ["B", "Gutter"], ["C", "Point"], ["D", "Orphan"], ["E", "Landscape"]])
P1.q(34, "37674913460", ICT, "Which of the following are examples of an application software?\n" + CH,
     ["A, B and C only", "A, B, C and D only", "D and E only", "A, B, C, D and E"], 2,
     "Browsers (Internet Explorer, Firefox) and office suites (Microsoft Office, Apache OpenOffice) are application software; Apple iOS is an operating system (system software).",
     items=[["A", "Internet Explorer"], ["B", "Mozilla Firefox"], ["C", "Microsoft office"], ["D", "Apache Open office"], ["E", "Apple iOS"]])
P1.q(35, "37674913461", ICT, MATCH,
     ["A-IV, B-I, C-II, D-III", "A-III, B-I, C-II, D-IV", "A-II, B-III, C-IV, D-I", "A-III, B-II, C-I, D-IV"], 2,
     "Payload is the destructive event or prank a virus delivers (III); a worm replicates itself across a network (I); phishing is the official-looking scam e-mail (II); spamming is mass unsolicited e-mail (IV).",
     lists={"heads": ["LIST-I (Malware term)", "LIST-II (Definition)"],
            "left": ["Payload", "Worm", "Phishing", "Spamming"],
            "right": ["A program that can replicate itself and travels over network",
                      "Scam in which a perpetrator sends an official looking email message that attempts to obtain personal and/or financial information",
                      "Destructive event or prank, a virus was created to deliver",
                      "E-mailing an unsolicited message to many people at the same time"]})

PDE = "People, Development & Environment"
P1.q(36, "37674913462", PDE, "T of BTEX (Air pollutant) stands for.",
     ["Tetra Ethyl lead (TEL)", "Toluene", "TriNitro Toluene (TNT)", "Tri Chloroethylene (TCE)"], 2,
     "BTEX stands for Benzene, Toluene, Ethylbenzene and Xylene, a group of volatile aromatic pollutants.")
P1.q(37, "37674913463", PDE, "Which of the following is the full form of PCB?",
     ["Poly Cyclic Benzene", "Poly Chlorinated Benzene", "Poly Chlorinated Biphenyls", "Poly Cyclic Bi phenyls"], 3,
     "PCBs are polychlorinated biphenyls, persistent organic pollutants listed under the Stockholm Convention.")
P1.q(38, "37674913464", PDE, MATCH,
     ["A-IV, B-II, C-I, D-III", "A-II, B-III, C-IV, D-I", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II"], 3,
     "Mining yields uranium ore (III); milling yields yellow cake (IV); enrichment yields reactor-grade uranium (II); disposal deals with spent fuel (I).",
     lists={"heads": ["LIST-I (Nuclear Fuel cycle Processes)", "LIST-II (Their Products)"],
            "left": ["Mining", "Milling", "Enrichment", "Disposal"],
            "right": ["Spent fuels", "Reactor grade uranium", "Uranium ore", "Yellow coke"]})
P1.q(39, "37674913465", PDE, "Which of the following are units of measuring turbidity?\n" + CH,
     ["A, B and C only", "A, C and E only", "B, D and E only", "A, D and E only"], 2,
     "Turbidity is measured in Jackson Turbidity Units (JTU), Nephelometric Turbidity Units (NTU) and Formazin Turbidity Units (FTU); there are no Darcy or Fermi turbidity units.",
     items=[["A", "Jackson Turbidity Unit"], ["B", "Darcy Turbidity Unit"], ["C", "Nephelometric Turbidity Unit"],
            ["D", "Fermi Turbidity Unit"], ["E", "Formazin Turbidity Unit"]])
P1.q(40, "37674913466", PDE, MATCH,
     ["A-II, B-III, C-I, D-IV", "A-II, B-III, C-IV, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I"], 4,
     "MDG 1 is to end poverty and hunger (IV), MDG 2 universal primary education (III), MDG 4 reduce child mortality (II) and MDG 7 environmental sustainability (I).",
     lists={"heads": ["LIST-I (Millennium Development Goal (MDG))", "LIST-II (Goal)"],
            "left": ["MDG 1", "MDG 2", "MDG 4", "MDG 7"],
            "right": ["Ensure Environmental sustainability", "Reduce Child Mortality", "Achieve universal Primary education",
                      "End poverty and Hunger"]})

HE = "Higher Education System"
P1.q(41, "37674913467", HE, "Which of the following was established in 1925 to promote University activities by sharing information and co-operation in the field of education, culture, sports and allied areas",
     ["Inter-University Accelerator", "Board of Higher Studies", "Central Board of University Education",
      "Inter-University Board (later known as Association of Indian Universities)"], 4,
     "The Inter-University Board, set up in 1925 and later renamed the Association of Indian Universities, promotes cooperation among universities in education, culture and sports.")
P1.q(42, "37674913468", HE, "The bill floated by Ministry of Human Resourse development to repeal the UGC Act, 1956, is called.",
     ["Higher Education Reforms Bill", "University Education Reforms Bill", "University Education Commission Bill",
      "Higher Education Commission of India Bill"], 4,
     "The draft Higher Education Commission of India (Repeal of University Grants Commission Act) Bill, 2018 proposed replacing the UGC with HECI.")
P1.q(43, "37674913469", HE, "Which of the following statements are true regarding Takshashila?\n" + CH,
     ["B and D only", "A, B and C only", "A and D only", "A, B and D only"], 4,
     "Panini and Kautilya are both associated with Takshashila, and students there paid fees to their teachers (or served them if poor); free education open to all is not the accepted description.",
     items=[["A", "The great grammarian Panini had his education there."], ["B", "Kautilya was a learner there"],
            ["C", "It had its gates open to all providing free education"], ["D", "Students had to pay for their education"]])
P1.q(44, "37674913470", HE, "Act of Incorporation, passed by Lord Canning in January 1857, provided for the establishment of which of the following Universities?\n" + CH,
     ["A, B and C only", "A, C and D only", "B and D only", "A, B, C and D"], 2,
     "The 1857 Acts of Incorporation set up the Universities of Calcutta, Bombay and Madras; Delhi University came only in 1922.",
     items=[["A", "University of Calcutta"], ["B", "University of Delhi"], ["C", "University of Madras"], ["D", "Bombay University"]])
P1.q(45, "37674913471", HE, "Which of the following commissions under the chairmanship of Dr. K. L. Shrimali submitted its report in 1955 regarding problems in Higher education in rural parts of India?",
     ["The Education Commission for State Universities", "Rural Higher Eduaction Commission", "Shrimali Commission for Rural Education",
      "Inter State Universities Board"], 2,
     "The Rural Higher Education Committee chaired by K. L. Shrimali reported in 1955 and led to the rural institutes scheme.")

C = "Comprehension"
P1.q(46, "37674913473", C, "What benefit does spirituality offer for mental well being?",
     ["Increases Intelligence", "reduces stress and promotes resilience", "Improves physical strength", "Leads to financial success"], 2,
     "The passage says spirituality promotes mental well-being by reducing stress and nurturing resilience.", group="g2")
P1.q(47, "37674913474", C, "Which of the following practices is mentioned as a way by which people engage with spirituality?",
     ["Travelling to new places", "Scientific experiments", "Meditation or prayer", "Sports and Music"], 3,
     "The passage names meditation, prayer or nature as sources of comfort and strength.", group="g2")
P1.q(48, "37674913475", C, "What do people gain from spirituality during difficult times?",
     ["Fame and profit", "Material wealth", "Social recognition", "Confort and strength"], 4,
     "People turning to spirituality in difficult times find comfort and strength, according to the passage.", group="g2")
P1.q(49, "37674913476", C, "According to the passage how does spirituality differ from religion?",
     ["Religion is less comforting", "Religion is more about common rituals", "Spirituality is more personal and introspective",
      "Religion is primarily a social practice"], 3,
     "The passage states that, as opposed to religion, spirituality is more personal and introspective.", group="g2")
P1.q(50, "37674913477", C, "What does spirituality help people focus on in an increasingly busy world?",
     ["On what truly matters", "On personal fame", "On scientific discovery", "On economic growth"], 1,
     "The passage ends by saying spirituality helps people stay grounded and focus on what really counts.", group="g2")

GROUPS2["g3"] = {"title": "Read the passage and answer the questions that follow (Questions 141 to 145).",
                 "text": ("The BRICS re-narrated a specific cluster of large emerging economies as safe, long-term financial asset providers. "
                          "This attempted to balance the adoption of select parts of the Washington Consensus template while defending and "
                          "often reinventing the relevance of state-led development policies under the guise of being compliant with the "
                          "Washington Consensus itself. In so doing, they have neither pioneered a post-neoliberal transformation, nor have "
                          "they proved to be simply forces for the continuation of Washington Consensus ideas and policies in the global economy.\n\n"
                          "What makes them particularly interesting to us, however, is that although these countries went through their "
                          "impressive growth spurts in an international context dominated by neoliberal economic ideas and narratives about the "
                          "dos and don'ts of development, they nevertheless reclaimed the role of the state in development far beyond the limits "
                          "of the Washington Consensus framework, The BRICS have a greater degree of policy autonomy from the Washington Consensus "
                          "core institutions-International Monetary Fund and World Bank- than other states in the 'Global South.'")}
GROUPS2["g4"] = {"title": "Read the passage and answer the questions that follow (Questions 146 to 150).",
                 "text": ("Kautilya's theory assumes that every state bordering on yours is an enemy, and every state that does not touch yours "
                          "but is a neighbour of your enemy is a potential ally. For Kautilya, principles of justice or fairness or the rule of "
                          "law do not apply in international relations. Nations act for self-interest. If both sides observe a treaty, it is "
                          "because there is a balance of power. Diplomatic missions do not serve the cause of peace, but rather they help with "
                          "the timing of conquest.\n\n"
                          "In process to win a war, Kautilya set forth elaborate discussions of propaganda, disinformation, the use of religion "
                          "to enhance the morale of his troops. Kautilya classified warfare into three categories. Open warfare is traditional "
                          "warfare, armies arrayed openly against each other and concealed warfare is what we call the guerrilla warfare, "
                          "attacking and fleeing, harassing an enemy with surprise. Silent warfare involves openly praising another king as a "
                          "friend and an ally, all while striking him again and again with calamity after calamity, assassination after "
                          "assassination and quarrel after quarrel among high-ranking officials and officers instigated by spies and saboteurs. "
                          "Strike the enemy again and again, said Kautilya, all while openly declaring peace and friendship.")}

# ---------------- PAPER II ----------------
PT = "Political Theory & Thought"
CP = "Comparative Politics & Political Analysis"
IGP = "Indian Government & Politics"
PA = "Public Administration & Governance"
IRT = "IR Theories, Concepts & Approaches"
HIS = "International History & Chronology"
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

P2.q(51, "37674913478", SEC, "Which of the following is NOT the fundamental objective of national security?",
     ["Safeguarding territorial integrity", "Maintaining domestic tranquillity", "Preserving sovereignty", "Promoting universal tranquillity"], 4,
     "National security is about a state's own territorial integrity, sovereignty and internal order; promoting universal tranquillity is a broader global aim, not a core national-security objective.")
P2.q(52, "37674913479", TB, "Who among the following is known as the 'father of international law'?",
     ["J. G. Starke", "Saint Augustine", "Hugo Grotius", "Marcus T. Cicero"], 3,
     "Hugo Grotius, author of De Jure Belli ac Pacis (1625), is called the father of international law.")
P2.q(53, "37674913480", AM, "The infamous 'watergate scandal' is associated with the administration of which US President?",
     ["Richard Nixon", "Jimmy Cater", "Lyndon B. Johnson", "Ronald Reagan"], 1,
     "The Watergate break-in (1972) and cover-up led to Richard Nixon's resignation in 1974.")
P2.q(54, "37674913481", IRT, "Who formulated the Neo-liberal traditions in International Relations?",
     ["E. H. Carr", "Robert O. Keohane and Josaph Nye", "R. Niebhur", "G. F. Kennon"], 2,
     "Neoliberal institutionalism and complex interdependence were formulated by Robert Keohane and Joseph Nye (Power and Interdependence, 1977); Carr, Niebuhr and Kennan are realists.")
P2.q(55, "37674913482", TB, "Who among the following stated that \"Geopolitics is a Pseudo-Science\"?",
     ["Barry Buzan", "N. J. Spikman", "H. J. Morgenthau", "S. P. Cohen"], 3,
     "In Politics Among Nations, Hans Morgenthau dismissed geopolitics as a pseudo-science that makes geography an absolute.")
P2.q(56, "37674913483", IRT, "The concept of mixed-motive game is offered by:",
     ["Anatol Rapoport", "John Mearsheimer", "Thomas Schelling", "A. F. K. Organski"], 3,
     "Thomas Schelling (The Strategy of Conflict, 1960) described bargaining as a mixed-motive game combining conflict and common interest.")
P2.q(57, "37674913484", TB, "The idea of \"risk society\" is given by",
     ["Alexander Wendt", "Ulrich Beck", "David Held", "Fareed Zakaria"], 2,
     "Ulrich Beck developed the idea of the risk society (Risikogesellschaft, 1986).")
P2.q(58, "37674913485", TB, "Who coined the word \"casino capitalism\"?",
     ["Robert Keohane", "Samir Amin", "A.G. Frank", "Susan Strange"], 4,
     "Susan Strange used the term in her book Casino Capitalism (1986) to describe volatile, speculative global finance.")
P2.q(59, "37674913486", SEA, "Which one of the following Islands has no dispute between China and its neighbours?",
     ["Spartly Islands", "Pitcairn Islands", "Scarborough Islands", "Paracel Islands"], 2,
     "The Pitcairn Islands are a British territory in the South Pacific; the Spratly, Scarborough and Paracel features are disputed in the South China Sea.")
P2.q(60, "37674913487", UN, "The term \"sustainable development\" was firstly used by :",
     ["Brundtland Commission", "Shah Commission", "Canberra Commission", "Srikrishna Commission"], 1,
     "The Brundtland Commission's report Our Common Future (1987) popularised and defined sustainable development.")
P2.q(61, "37674913488", SEC, "Electronic spying operation called \"Ghost.Net\" is related to:",
     ["Israel", "France", "China", "Singapore"], 3,
     "GhostNet, exposed in 2009, was a large cyber-espionage network traced mainly to servers in China.")
P2.q(62, "37674913489", UN, "The concept of human security was for the first time put forward by which organisation?",
     ["World Bank", "United Nations Development Program", "Redcross Society", "Amnesty International"], 2,
     "UNDP's Human Development Report 1994 first set out the concept of human security.")
P2.q(63, "37674913490", HIS, "The Nuremberg Trials were associated with:",
     ["Human rights violation", "Land mines", "Intellectual property rights disputes", "War between Egypt and Great Britain"], 1,
     "The Nuremberg Trials (1945-46) prosecuted Nazi leaders for war crimes and crimes against humanity, i.e. grave human rights violations.")
P2.q(64, "37674913491", IFP, "In which of these countries does India have a military air base?",
     ["Uzbekistan", "Turkmenistan", "Kyrgyzstan", "Tajikistan"], 4,
     "India has operated the Ayni (Gissar) air base and earlier Farkhor in Tajikistan.")
P2.q(65, "37674913492", IFP, "What was the theme of India's G20 Presidency?",
     ["One Earth, One Family, One Future", "Recover Together, Recover Stronger", "People, Planet and Prosperity", "Vasudhaiva Kutumbakam"], 1,
     "The theme of India's 2023 G20 Presidency was \"One Earth, One Family, One Future\" (drawn from Vasudhaiva Kutumbakam); \"Recover Together, Recover Stronger\" was Indonesia's.")
P2.q(66, "37674913493", IFP, "Which among the following countries is not a part of a Memorandum of Understanding (MoU) to set up the India-Middle East-Europe Economic Corridor (IMEC) during the G20 summit in New Delhi?",
     ["India", "USA", "Saudi Arabia", "Turkiye"], 4,
     "The IMEC MoU (September 2023) was signed by India, the USA, Saudi Arabia, the UAE, the EU, France, Germany and Italy; Turkiye was not a party.")
P2.q(67, "37674913494", UN, "Which of the following types of intellectual property rights are not covered in Trade Related Intellectual Property Rights (TRIPS)",
     ["Copyrights and related rights", "Geographical indications", "Industrial designs", "Moral rights of authors"], 4,
     "TRIPS Article 9 incorporates the Berne Convention but expressly excludes the moral rights of Article 6bis.")
P2.q(68, "37674913495", TB, "Which one of the following books is written by S. Jaishankar?",
     ["Cross Winds: Nehru, Zhou and the Anglo-American Competition over China", "Modi : The Challenges of 2024",
      "Strategic Choices: Ethical Dilemmas", "Why Bharat Matters"], 4,
     "S. Jaishankar wrote Why Bharat Matters (2024), after The India Way (2020).")
P2.q(69, "37674913496", SA, "Under the Indus Water Treaty (IWT), waters of which river were distributed to India?",
     ["Indus, Jhelum, Beas", "Ravi, Jhelum, Beas", "Ravi, Beas, Sutlej", "Jhelum, Sutlej, Indus"], 3,
     "The 1960 treaty gave India the eastern rivers (Ravi, Beas, Sutlej) and Pakistan the western rivers (Indus, Jhelum, Chenab).")
P2.q(70, "37674913497", IRT, "What is NOT true about 'Track -II Diplomacy?",
     ["Individuals outside the government carry out negotiations", "Takes longer process of sustained dialogue",
      "Government officials participate in negotiations", "Influencing public opinion in their respective states"], 3,
     "Track II involves unofficial actors outside government; negotiations by government officials are Track I diplomacy.")
P2.q(71, "37674913498", IGP, "Under the Constitution of India, promotion of international peace and security is the part of :",
     ["Fundamental Rights (Article - 19e)", "Fundamental Duties (Article - 51A)", "Preamble", "Directive Principles of State Policy (Article-51)"], 4,
     "Article 51, a Directive Principle, directs the State to promote international peace and security.")
P2.q(72, "37674913499", SA, "Which of the following countries has conferred the Indian Prime Minister Narendra Modi the Order of the 'Druk Gyalpo', in 2024 making him the first foreign head of the Government to receive the honour?",
     ["Myanmar", "Vietnam", "Bhutan", "Nepal"], 3,
     "Bhutan's King conferred the Order of the Druk Gyalpo on Narendra Modi in March 2024.")
P2.q(73, "37674913500", UN, "The International Solar Alliance (ISA) is headquartered in which city of India?",
     ["New Delhi", "Gurugram", "Chennai", "Nagpur"], 2,
     "The ISA secretariat is at Gwal Pahari, Gurugram (Haryana).")
P2.q(74, "37674913501", IFP, "India is not a party of which of the following pacts/agreements",
     ["East Asia Summit (EAS)", "Regional Comprehensive Economic Partnership (RCEP)", "Asia Pacific Trade Agreement (APTA)",
      "Asian Infrastructure Investment Bank (AIIB)"], 2,
     "India withdrew from the RCEP negotiations in November 2019 and did not join; it is a member of EAS, APTA and AIIB.")
P2.q(75, "37674913502", SA, "Who was World Bank's chief negotiator in Indus Water Treaty (1960)?",
     ["Sir William Alfrad Mahan", "Sir William Radcliff", "Sir William Illif", "John Foster Dulles"], 3,
     "W. A. B. Iliff, Vice-President of the World Bank, led the Bank's mediation that produced the Indus Waters Treaty.")
P2.q(76, "37674913503", IFP, "The \"Necklace of Diamonds\" is a counter strategy of India to the Chinese \"String of Pearls.\" Which of the following ports is not the part of the \"Necklace of Diamonds\"?",
     ["Changi Naval Base, Singapore", "Duqm Port, Oman", "Assumpation Island, Seychelles", "Kyaukphyu, Myanmar"], 4,
     "Kyaukphyu in Myanmar is a Chinese-built port (part of the String of Pearls); Changi, Duqm and Assumption Island are Indian access points.")
P2.q(77, "37674913504", SEC, "The \"Cabbage Wrapping\" tactics is a military strategy of which country?",
     ["Ukraine", "Russia", "China", "Israel"], 3,
     "China's cabbage strategy surrounds a disputed feature with layers of fishing, coast-guard and naval vessels, as at Scarborough Shoal.")
P2.q(78, "37674913505", SA, "Which among the following is the largest ethnic community in Afghanistan.",
     ["Hazaras", "Nuristanis", "Pashtuns", "Tajiks"], 3,
     "Pashtuns form the largest ethnic group in Afghanistan, followed by Tajiks.")
P2.q(79, "37674913506", AM, "In recent years, a scandal involving Brazil's state oil company, Petrobas, underwent an investigation under which codename?",
     ["Laundry List", "Petro Parade", "Car Wash", "Oil Slick"], 3,
     "Operation Lava Jato (Car Wash), begun in 2014, probed bribery at Petrobras.")
P2.q(80, "37674913507", IFP, "'Operation Ganga' of the Government of India is related to which of the following:",
     ["Ensure 'zero-discharge' of untreated Industrial waste in river Ganga by 2025",
      "Development of the National Waterways 1 (NW-1) or Ganga - Bhagirathi - Hooghly river system",
      "Promoting policies for increased participation of women in Armed Forces",
      "Evacuation and repatriation of Indians stuck in Ukraine during the Russia-Ukraine conflict"], 4,
     "Operation Ganga (2022) evacuated Indian nationals, mostly students, from Ukraine through neighbouring countries.")
P2.q(81, "37674913508", AF, "Which among the following is a buffer state?",
     ["Angola", "Chad", "Namibia", "South Africa"], 2,
     "The key treats Chad as a buffer state, lying between Arab North Africa (Libya) and sub-Saharan states and long contested by Libya and France; the others are not usually so described.")
P2.q(82, "37674913509", EU, "Which of the following is a 'Double-Landlocked' country?",
     ["Paraguay", "Moldova", "Uzbekistan", "Bhutan"], 3,
     "Uzbekistan (with Liechtenstein) is doubly landlocked: every neighbour is itself landlocked.")
P2.q(83, "37674913510", IFP, "Which among the following countries is India's top importer of Akash Surface-to-Air Missile (SAM)",
     ["Armenia", "Azerbaijan", "Georgia", "Lithuania"], 1,
     "Armenia became the first foreign buyer of the Akash air-defence system (2023).")
P2.q(84, "37674913511", UN, "Which of the following is NOT correct about the Exclusive Economic Zones (EEZ)?",
     ["They are prescribed by the United Nation's Convention on the Law of the Sea (UNCLOS)",
      "It gives a state exclusive rights reagarding the exploration and use of marine resources",
      "The states have full sovereignty over the areas coming under its EEZ",
      "It may extend upto 200 nautical miles from the coastal baseline of a state"], 3,
     "In the EEZ a state has only sovereign rights over resources, not full sovereignty, which applies to the 12-nautical-mile territorial sea.")
P2.q(85, "37674913512", SEA, "'Samudra Laksamana' is a Bilateral Maritime Exercise between India and which other country?",
     ["Thailand", "Malaysia", "Sri Lanka", "Vietnam"], 2,
     "Samudra Laksamana is the India-Malaysia bilateral naval exercise.")
P2.q(86, "37674913513", EU, "NATO was created by 12 countries from Europe and North America on 4th April 1949, which of the following countries was not part of the original 12 founding members of NATO?",
     ["Luxembourg", "Germany", "Denmark", "Belgium"], 2,
     "West Germany joined NATO only in 1955; Luxembourg, Denmark and Belgium were founding members.")
P2.q(87, "37674913514", HIS, "In which year the Warsaw Pact was dissolved?",
     ["1990", "1991", "1992", "1993"], 2,
     "The Warsaw Pact was formally dissolved on 1 July 1991.")
P2.q(88, "37674913515", UN, "Who among the following became the first Director General of World Trade Organisation on 1st January, 1995?",
     ["Tedros Adhanom Ghebreyesu", "Ngozi Okonjo Iweala", "Peter Sutherland", "Pascal LAmy"], 3,
     "Peter Sutherland, the last GATT Director-General, was WTO Director-General when it came into being on 1 January 1995, until Renato Ruggiero took over in May 1995.")
P2.q(89, "37674913516", HIS, "Which of the following leaders from the USA and the USSR signed the SALT I Treaty?",
     ["Eisenhover and Gromyko", "Kennedy and Khrushchev", "Reagan and Gorvachev", "Brezhnev and Nixon"], 4,
     "SALT I was signed in Moscow in May 1972 by Richard Nixon and Leonid Brezhnev.")
P2.q(90, "37674913517", SA, "Who among the following has become President of Sri Lanka in a presidential election held in September 2024?",
     ["Mahinda Rajpakshe", "Anura Kumara Dissanayake", "Maithripal Sirisena", "Ranil Wickremesinghe"], 2,
     "Anura Kumara Dissanayake of the NPP won the 21 September 2024 presidential election.")
P2.q(91, "37674913518", HIS, "Arrange in ascending order with regard to the independence of following countries from Great Britain.\n" + CH,
     ["A, B, C, D", "A, B, D, C", "C, A, B, D", "D, C, B, A"], 1,
     "Pakistan (14 August 1947), India (15 August 1947), Burma (4 January 1948), Sri Lanka (4 February 1948).",
     items=[["A", "Independence of Pakistan"], ["B", "Independence of India"], ["C", "Independence of Burma"], ["D", "Independence of Sri Lanka"]])
P2.q(92, "37674913519", HIS, "Arrange the following in descending order:\n" + CH,
     ["B, C, D, E, A", "C, B, D, E, A", "B, C, E, D, A", "C, B, D, A, E"], 3,
     "The key accepts B, C, E, D, A, which is the chronological sequence EU (1993), ARF (1994), BIMSTEC (1997), BRICS (2006/2009), BRI (2013); although the stem says descending, only this option orders the events correctly.",
     items=[["A", "China's announcement of BRI Project"], ["B", "Establishment of EU"], ["C", "Birth of ARF"],
            ["D", "Establishment of BRICS"], ["E", "Establishment of BIMSTEC"]])
P2.q(93, "37674913520", UN, "Arrange the following organization in descending order of their establishment:\n" + CH,
     ["C, B, A, D", "A, D, C, B", "D, A, C, B", "B, A, C, D"], 2,
     "The key accepts A, D, C, B: World Bank (1944), UN (1945), IAEA (1957), WTO (1995). This is the chronological (oldest-first) sequence despite the word descending in the stem.",
     items=[["A", "World Bank"], ["B", "World Trade Organization"], ["C", "International Atomic Energy Agency"], ["D", "United Nations Organization"]])
P2.q(94, "37674913521", HIS, "Arrange the timeline of the Cold War in descending order.\n" + CH,
     ["D, B, A, C", "A, D, C, B", "B, C, A, D", "B, A, C, D"], 2,
     "The key accepts A, D, C, B: Vietnamese intervention in Cambodia (1978), fall of the Berlin Wall (November 1989), Gorbachev as President of the USSR (March 1990), German unification (October 1990), i.e. the chronological sequence.",
     items=[["A", "Vietnamese intervention in Cambodia"], ["B", "Unification of Germany"], ["C", "Gorbachev becomes the President of the USSR"],
            ["D", "Fall of the Berlin Wall"]])
P2.q(95, "37674913522", AF, "Arrange the evolution of Unions in Africa in ascending order.\n" + CH,
     ["B, C, E, D & A", "A, C, B, D & A", "D, A, C, B & E", "A, B, C, D & E"], 1,
     "UDEAC (1964), ECOWAS (1975), ECCAS (1983), SADC (1992) and the African Union (2002).",
     items=[["A", "African Union"], ["B", "Central African Customs and Economic Union"], ["C", "Economic Community of West African States"],
            ["D", "Southern African Development Community"], ["E", "Economic Community of Central African States"]])
P2.q(96, "37674913523", HIS, "Arrange the following economic crisis in a ascending order :\n" + CH,
     ["E, B, C, D, A", "A, C, B, D, E", "B, C, D, E, A", "A, B, C, D, E"], 1,
     "Mexican crisis (1994), Asian financial crisis (1997), dot-com crash (2000), Uruguay banking crisis (2002), US sub-prime crisis (2007-08).",
     items=[["A", "US Sub-prime Mortgage Crisis"], ["B", "Asian Financial Crisis"], ["C", "Dot-com Crisis"], ["D", "Uruguay Banking Crisis"],
            ["E", "Mexican Economic Crisis"]])
P2.q(97, "37674913524", UN, "Arrange the following International Instruments on Environment in ascending order.\n" + CH,
     ["C, B, D, A & E", "D, E, C, A & B", "B, D, E, A & C", "A, B, C, D & E"], 1,
     "Antarctic Treaty (1959), CITES (1973), UNCLOS (1982), Brundtland Commission (set up 1983), Vienna Convention for the Protection of the Ozone Layer (1985).",
     items=[["A", "Brundtland Commission"], ["B", "Convention on International Trade in Endangered Species"], ["C", "Antarctic Treaty"],
            ["D", "United Nations Convention on the Law of the Sea"], ["E", "Vienna Convention for the Protection of the Ozone Layer"]])
P2.q(98, "37674913525", UN, "Arrange the international human rights documents in ascending order of their adoption.\n" + CH,
     ["C, A, B, D, E", "C, D, E, A, B", "C, D, A, B, E", "C, D, B, A, E"], 3,
     "UDHR (1948), Declaration against Torture (1975), CEDAW (1979), Convention on the Rights of the Child (1989), Vienna Declaration on Human Rights (1993).",
     items=[["A", "Convention on the Elimination of all Forms of Discrimination against Women"], ["B", "Convention on the Rights of Child"],
            ["C", "Universal Declaration of Human Rights"], ["D", "Declaration of Torture"], ["E", "Vienna convention on Human Right"]])
P2.q(99, "37674913526", AM, "Arrange the US Presidents in ascending order of their tenure.\n" + CH,
     ["A, C, D, B", "D, B, A, C", "B, C, D, A", "C, A, B, D"], 2,
     "Truman (1945-53), Kennedy (1961-63), Nixon (1969-74), Reagan (1981-89).",
     items=[["A", "Richard Nixon"], ["B", "John F. Kennedy"], ["C", "Ronald Reagan"], ["D", "Harry S. Truman"]])
P2.q(100, "37674913527", UN, "Arrange the following organisations with the strength of their membership in ascending order.\n" + CH,
      ["B, A, C, D", "C, A, D, B", "A, B, C, D", "C, B, D, A"], 2,
      "BIMSTEC has 7 members, SAARC 8, SCO 9 to 10 and OPEC 12 to 13, giving C, A, D, B.",
      items=[["A", "SAARC"], ["B", "OPEC"], ["C", "BIMSTEC"], ["D", "SCO"]])
P2.q(101, "37674913528", CID, "Arrange the following summit/conference in ascending order of their date of occurrence.\n" + CH,
      ["A, C, D, B", "B, D, A, C", "A, B, C, D", "D, C, A, B"], 4,
      "The key accepts D, C, A, B: the 19th SAARC Summit (scheduled 2016, Islamabad) comes first and the 16th BRICS Summit (Kazan, October 2024) last. Strictly the 23rd SCO Summit (July 2023) preceded the 50th G7 Summit (June 2024), but option 4 is the closest sequence offered.",
      items=[["A", "23rd SCO Summit"], ["B", "16th BRICS Summit"], ["C", "50th G7 Summit"], ["D", "19th SAARC Summit"]])
P2.q(102, "37674913529", EU, "Starting from the event that happened first, arrange the following in ascending order:\n" + CH,
      ["B, C, D, E, A", "C, B, D, A, E", "B, A, D, E, C", "C, D, B, E, A"], 4,
      "Maastricht Treaty signed (1992), Austria, Finland and Sweden join (1995), euro introduced (1999/2002), the ten-state enlargement (2004), Bulgaria joins (2007).",
      items=[["A", "Bulgaria joining EU"], ["B", "Introduction of Euro as the new currency"], ["C", "Treaty of Maastricht was signed"],
             ["D", "Austria, Finland and Sweden join the EU"],
             ["E", "Cyprus, the Czech Republic, Estonia, Hungary, Latvia, Lithuania, Malta, Poland, Slovakia and Slovenia joined EU"]])
P2.q(103, "37674913530", UN, "Arrange the following in ascending order of their year of establishment.\n" + CH,
      ["D, A, C, B", "A, D, B, C", "B, A, C, D", "C, D, B, A"], 2,
      "FAO (1945), World Tourism Organisation (1975), New Development Bank (agreed 2014, operational 2015), International Solar Alliance (launched November 2015).",
      items=[["A", "Food and Agricultural Organisation"], ["B", "New Development Bank"], ["C", "International Solar Alliance"],
             ["D", "World Tourism Organisation"]])
P2.q(104, "37674913531", AM, "Which of the following matches are correct about the country with its respective region?\n" + CH,
      ["A, B Only", "A, B, D Only", "C, D Only", "A, B, C, D"], 4,
      "The Dominican Republic is Caribbean, Costa Rica is Central American, Kiribati is a Pacific island state and Bolivia is South American, so all four are correct.",
      items=[["A", "Dominica Republic is a part of the Caribbean"], ["B", "Costa Rica is a part of the Central America"],
             ["C", "Kiribati is a part of the Pacific Islands"], ["D", "Bolivia is a South American Country"]])
P2.q(105, "37674913532", IFP, "The Sagarmala Programme was approved by the Government of India in 2015 with which of the following vision(s)?\n" + CH,
      ["A, B, C, D Only", "A, B, D, E Only", "A, B, C, E Only", "B, C, D, E Only"], 2,
      "Sagarmala's vision is to cut logistics costs: cheaper cargo transport, industrial capacity near the coast, optimised EXIM container movement and port-proximate manufacturing clusters; defence capability is not part of it.",
      items=[["A", "Reducing cost of transporting cargo"],
             ["B", "Lowering logistics cost of bulk commodities by locating future industrial capacities near the coast."],
             ["C", "Improving defense capabilities of India near the coast"], ["D", "Optimizating time/cost EXIM container movement"],
             ["E", "Improving export competitiveness by developing port proximate discrete manufacturing chesters"]])
P2.q(106, "37674913533", IFP, "Why Jawaharlal Nehru adopted non-alignment as the Lodestar of India's Foreign Policy?\n" + CH,
      ["A, C, D Only", "A, B Only", "B, C Only", "B, D Only"], 2,
      "Non-alignment let India avoid the cost of bloc-driven defence spending and protect its newly won independence of decision; it was not aimed at containing communism or capitalism.",
      items=[["A", "Avoid the opportunity cost of defence spending"], ["B", "Intended to maintaining India's hard won independence"],
             ["C", "Intended to contain Communism in the region"], ["D", "Intended to contain Capitalism in the region"]])
P2.q(107, "37674913534", EU, "The last two countries who were admitted and made members of NATO in 2023?\n" + CH,
      ["A and B Only", "B and C Only", "A and D Only", "B and E Only"], 4,
      "Finland (April 2023) and Sweden (March 2024) are NATO's two newest members; Poland, Hungary and Latvia joined in 1999 and 2004.",
      items=[["A", "Poland"], ["B", "Finland"], ["C", "Hungary"], ["D", "Latvia"], ["E", "Sweden"]])
P2.q(108, "37674913535", SA, "Who among the following military commanders have commanded the International Security Assistance Force (ISAF) in Afghanistan\n" + CH,
      ["A, C and D Only", "B, C and D Only", "A, B and C Only", "A and D Only"], 3,
      "McChrystal, David Richards and Petraeus all commanded ISAF; Westmoreland commanded US forces in Vietnam.",
      items=[["A", "Stanley McChrystal"], ["B", "David Richards"], ["C", "David H. Petraeus"], ["D", "William C. Westmoreland"]])
P2.q(109, "37674913536", CID, "Consider the following statements regarding the Russia-Ukraine War.\n" + CH,
      ["A and B Only", "B and C Only", "A, B and C Only", "C and D Only"], 2,
      "Poland received the largest initial influx of Ukrainian refugees and more than 6 million Ukrainians sought refuge abroad; the war began in February 2022 and civilian deaths were in the tens of thousands, not 2.5 million.",
      items=[["A", "Russia-Ukraine war started in 2023"], ["B", "Poland has seen the largest influx of Ukrainian refugees"],
             ["C", "More than 6 million Ukrainians have sought refuge abroad"], ["D", "By the end of 2023, 2.5 million civilians had lost their lives"]])
P2.q(110, "37674913537", UN, "Which of the following are the principles of the New International Economic Order (NIEO) as per the UNGA declaration of 1974?\n" + CH,
      ["A and C Only", "A, B and D Only", "A, B, C Only", "B and D Only"], 3,
      "The 1974 Declaration includes preferential non-reciprocal treatment, ending waste of natural resources and each state's right to choose its economic system; assistance was to be free of political or military conditions, so D is wrong.",
      items=[["A", "Preferential and non-reciprocal treatment for developing countries wherever feasible, in all fields of international economic cooperation whenever possible"],
             ["B", "The need for all states to put as end to the waste of natural resources, including food products"],
             ["C", "The right of every country to adopt the economic and social system that it deems the most appropriate for its own development"],
             ["D", "Extensions of active assistance to developing countries by the whole international community, depending on the political/military conditions"]])
P2.q(111, "37674913538", PT, "Which of the following is/are part of Shadgunya methods of foreign policy according to Kautilya?\n" + CH,
      ["A, B, E Only", "C, D, E Only", "A, C, D Only", "B, C, E Only"], 1,
      "The six measures (shadgunya) are sandhi, vigraha, asana, yana, samshraya and dvaidhibhava; udasina and prakriti are mandala terms, not gunas.",
      items=[["A", "Vigraha"], ["B", "Yana"], ["C", "Udasina"], ["D", "Prakriti"], ["E", "Asana"]])
P2.q(112, "37674913539", UN, "Which of the following statement is/are correct regarding migration studies\n" + CH,
      ["A, B and C Only", "A and C Only", "B, C and D Only", "C and D Only"], 2,
      "UNHCR was created by the UNGA in December 1950, and the 21st century saw major refugee crises in Africa and West Asia; refugees (who cross borders) differ from IDPs, and Rohingya originate from Myanmar.",
      items=[["A", "The office of the UNHCR was created in 1950"], ["B", "Refugees and Internally Displaced Persons come under the same category of migration"],
             ["C", "The Twenty-first century witnessed major refugee crisis in Africa and Middle East Asia"], ["D", "Rohingya refugees are the origins of Bangladesh"]])
P2.q(113, "37674913540", IFP, "Which of the following statements are correct?\n" + CH,
      ["A, D, E Only", "B, C, D Only", "A, B, C, D Only", "C, D, E Only"], 3,
      "India has embassies in Pyongyang and Tallinn, relations with Solomon Islands, and Timor-Leste has a mission in India; India does have diplomatic relations with Iraq, so E is false.",
      items=[["A", "India has a diplomatic mission in North Korea."], ["B", "India has a diplomatic mission in Estonia."],
             ["C", "India has a diplomatic relation with Solomon Island."], ["D", "East Timor has diplomatic mission in India."],
             ["E", "India has no diplomatic relations with Iraq."]])
P2.q(114, "37674913541", CID, "Which of the following events are correct ?\n" + CH,
      ["B and C Only", "A and B Only", "D and E Only", "C and D Only"], 2,
      "The European Communities began with six members, and Morocco withdrew from the OAU (the AU's predecessor) in 1984, rejoining in 2017; India is not in the NSG, the US did not restore economic ties with Iran, and US withdrawal from Afghanistan was in 2021.",
      items=[["A", "The initial number of EU member was Six."], ["B", "Morroco has withdrawn its membership from AU"],
             ["C", "India has become the member of NSG"], ["D", "USA re-established economic relation with Iran in 2023"],
             ["E", "USA has withdrawn its forces from Afghanistan in 2020."]])
P2.q(115, "37674913542", HIS, "Which of the following statesmen are highly appreciated for their contribution to NAM?\n" + CH,
      ["A, D, E Only", "B, C, D Only", "C, D, E Only", "A, B, D Only"], 4,
      "Sukarno, Tito and Nasser, with Nehru and Nkrumah, are NAM's founding leaders; Syngman Rhee was a US ally and Limann a later Ghanaian president.",
      items=[["A", "Sukarno of Indonesia"], ["B", "Tito of Yugoslavia"], ["C", "Rhee of South Korea"], ["D", "Nasser of Egypt"], ["E", "Limann of Ghana"]])
P2.q(116, "37674913543", WA, "Correlate correctly the issues/events of the Israel-Palestine conflict.\n" + CH,
      ["C, D Only", "A, B, C Only", "A, B, D Only", "B, C, D Only"], 3,
      "Yom Kippur War is the 1973 Arab-Israeli War, Hamas took Gaza after winning the 2006 elections (consolidated in 2007), and Operation Al-Aqsa Flood was Hamas's 7 October 2023 attack; the first intifada began in 1987, not 1974.",
      items=[["A", "Yom Kippur War is also known as 1973 Arab-Israeli War"],
             ["B", "Hamas took over governance of Gaza after it won 2006 Palestinian legislative elections"],
             ["C", "A popular uprising by the Palestinians against the Israeli occupation began in 1974"],
             ["D", "Operation Al-Aqsa Flood is associated with Hamas"]])
P2.q(117, "37674913544", IRT, "Which among the following are correct?\n" + CH,
      ["A, B, C Only", "B, A Only", "A, C Only", "B Only"], 1,
      "Nye identifies soft power in culture, political values and foreign policy; open culture, democracy and a free press enhance it; and multilateral engagement widens participation in decision making.",
      items=[["A", "Country's soft power has been identified on the basis of its culture, its political values and its foreign policy"],
             ["B", "Vibrant and open culture, values such as democracy, guarantee of a free press is seen as enhancing a country's soft power"],
             ["C", "Foreign policy is currently encompassing many multi-lateral platforms to enable greater participation in international decision making"]])
P2.q(118, "37674913545", IFP, "Consider the following :\n" + CH,
      ["A, B and C Only", "A and C Only", "B, C and D Only", "A, B and D Only"], 2,
      "The Gujral Doctrine sought better ties with South Asian neighbours and Neighbourhood First is the Modi government's policy; Gujral's principle was non-reciprocity rather than bilateral beneficialism, and Neighbourhood First is not a SAARC principle.",
      items=[["A", "Gujral doctrine has been applied to improve relations with South Asian neighbours"],
             ["B", "Bilateral Benificialism has been introduced by I. K. Gujral"],
             ["C", "\"Neighbourhood First\" policy is adopted by Prime Minister Narendra Modi"],
             ["D", "\"Neighbourhood First\" policy is one of the principals of SAARC"]])
P2.q(119, "37674913546", SA, "Which of the following is/are correct about SAARC?\n" + CH,
      ["B Only", "A, B and C Only", "B and C Only", "A and B Only"], 1,
      "The SAARC Charter requires decisions by unanimity and excludes bilateral and contentious issues; Afghanistan joined in 2007 and Myanmar is not a member.",
      items=[["A", "In the SAARC Summit, all the bilateral issues are discussed in a manner to resolve them"],
             ["B", "All the decisions in SAARC summit are taken on consensus"], ["C", "Afghanistan become member of SAARC in 2010"],
             ["D", "Myanmar became member of SAARC in 2007"]])
P2.q(120, "37674913547", SEA, "Identify the correct statements regarding QUAD's Indo-Pacific Strategy.\n" + CH,
      ["B, C Only", "A, B, C Only", "A, D Only", "B, C, D Only"], 2,
      "The Quad stresses a rules-based order, freedom of navigation and open trade, and is widely seen as balancing China; it has no plan for a joint military base in the North Pacific.",
      items=[["A", "The core objective of the QUAD is to secure a rules-based global order"],
             ["B", "The QUAD focuses on freedom of navigation and a liberal trading system"],
             ["C", "Strategically to counter China's hegemonic design in the Indo-Pacific"],
             ["D", "The QUAD countries are willing to establish a military-base in the North Pacific"]])
P2.q(121, "37674913548", UN, "Correctly match the gender-related international conventions.\n" + CH,
      ["B, C Only", "A, C Only", "A, B, C Only", "B, C, D Only"], 3,
      "The first UN World Conference on Women was in Mexico City (1975), CEDAW was adopted in 1979 and the Beijing Platform in 1995; the SDGs were adopted in 2015, not 2000.",
      items=[["A", "The first United Nations World Conference on Women was held in 1975 in Mexico City"],
             ["B", "The UN General Assembly adopts the convention on the Elimination of All Forms of Discrimination Against Women (CEDAW) in 1979"],
             ["C", "The Beijing Platform was put forward in 1995"],
             ["D", "Sustainable Development Goals (SDGs), including the achievement of gender equality was adopted in 2000"]])
P2.q(122, "37674913549", UN, "Which among the following are true about global commons?\n" + CH,
      ["A, B, C Only", "B, C, D Only", "A, C, D Only", "C, B, D Only"], 1,
      "The atmosphere, Antarctica, the ocean floor and outer space are global commons lying outside sovereign jurisdiction, and their management reflects the North-South divide; the key does not accept D as a settled claim.",
      items=[["A", "The Earth's atmosphere, Antartica, Ocean floor and outer space are considered as part of the global commons"],
             ["B", "The global commons are outside sovereign jurisdiction"],
             ["C", "The question of managing the global commons has reflected the North-South divide"],
             ["D", "The countries of the North are more concerned about the protection of the global commons than the countries of the South"]])
P2.q(123, "37674913550", IRT, "Which of the following is not correct for the thesis of the clash of civilizations?\n" + CH,
      ["A Only", "A, C Only", "B, C Only", "A, B Only"], 3,
      "The key gives B and C. Huntington's thesis rests on the relative decline of the West; the key treats Asian economic rise with cultural affirmation and the West's quest for market expansion as not part of the thesis as framed here.",
      items=[["A", "The relative decline of the West"], ["B", "The rise of the Asian economy and its associated cultural affirmation"],
             ["C", "The never-ending quest of the West for market expansion"]])
P2.q(124, "37674913551", IRT, "Identify the incorrect answer in the following :\n" + CH,
      ["A, B, C Only", "C, B Only", "D Only", "A, D Only"], 3,
      "The key treats only D as incorrect: deterritorialisation, time-space compression and a changed role of sovereignty are accepted features of globalisation, while the disaggregated state is not simply a consequence of globalisation.",
      items=[["A", "Globalization has contributed to certain extent of deterritorialization"],
             ["B", "State sovereignty has lost its significance due to globalization"],
             ["C", "One can witness time-space compression in a globalized world"],
             ["D", "The disaggregated state is the consequences of the process of globalization"]])
P2.q(125, "37674913552", IRT, "Which of the following theoretical propositions is/are correct?\n" + CH,
      ["A, B Only", "B, C Only", "A Only", "B Only"], 3,
      "Constructivists hold that identity shapes perceived reality; it is post-positivists who stress language, and positivists who hold that an objective, measurable reality exists.",
      items=[["A", "Constructivists argue that identity shapes perception of \"reality\""],
             ["B", "Positivists argue that language shapes perception of \"reality\""],
             ["C", "Post-positivists argue that there is an objective reality that can be measured"]])
P2.q(126, "37674913553", SEC, MATCH,
      ["A-IV, B-I, C-III, D-II", "A-II, B-III, C-IV, D-I", "A-III, B-I, C-IV, D-II", "A-I, B-III, C-IV, D-II"], 3,
      "BWC was opened for signature in 1972 (III), the CWC entered into force in 1997 (I), the CTBT was adopted in 1996 (IV) and the NPT signed in 1968 (II).",
      lists={"heads": ["LIST-I (Agreements/Treaties)", "LIST-II (Year)"],
             "left": ["Biological Weapons Convention (BWC)", "Chemical Weapons Convention (CWC)", "Comprehensive Test Ban Treaty (CTBT)",
                      "Nuclear Non-Proliferation Treaty (NPT)"],
             "right": ["1997", "1968", "1972", "1996"]})
P2.q(127, "37674913554", IFP, MATCH,
      ["A-II, B-III, C-I, D-IV", "A-I, B-II, C-III, D-IV", "A-IV, B-III, C-II, D-I", "A-I, B-IV, C-III, D-II"], 2,
      "Operation Cactus Lily was the 1971 Indo-Pak operation (I), Meghdoot secured Siachen in 1984 (II), Pawan was the IPKF operation in Sri Lanka in 1987 (III) and Devi Shakti the 2021 Afghanistan evacuation (IV).",
      lists={"heads": ["LIST-I (India's operations)", "LIST-II (Related Issues)"],
             "left": ["Operation Cactus Lily", "Operation Meghdoot", "Operation Pawan", "Operation Devi Shakti"],
             "right": ["Indo-Pak Border (1971)", "Siachen Glacier (1984)", "IPKF (1987)", "Afghanistan Evacuation (2021)"]})
P2.q(128, "37674913555", HIS, MATCH,
      ["A-III, B-I, C-IV, D-II", "A-III, B-IV, C-I, D-II", "A-I, B-II, C-III, D-IV", "A-II, B-III, C-IV, D-I"], 2,
      "Paris Agreement 2015 (III), TPNW 2017 (IV), Oslo Accords 1993 (I), India-USSR Treaty of Peace and Friendship 1971 (II).",
      lists={"heads": ["LIST-I (International Treaty/Accords)", "LIST-II (Year)"],
             "left": ["Paris Climate Accords", "Treaty on the Prohibition of Nuclear Weapons (TPNW)", "Oslo Accords", "India-USSR Peace and Friendship Treaty"],
             "right": ["1993", "1971", "2015", "2017"]})
P2.q(129, "37674913556", TB, MATCH,
      ["A-IV, B-II, C-III, D-I", "A-II, B-IV, C-III, D-I", "A-II, B-III, C-IV, D-I", "A-III, B-II, C-IV, D-I"], 3,
      "Michael Klare wrote of an era of multiple schisms (II), George Kennan sent the Long Telegram (III), Graham Allison coined the Thucydides Trap (IV) and Samuel Huntington described waves of democracy (I).",
      lists={"heads": ["LIST-I (Ideas/Event)", "LIST-II (Scholar/Stateman)"],
             "left": ["Era of Multiple Schism", "Long Telegram", "Thucydide Trap", "Waves of Democracy"],
             "right": ["Samuel P. Huntington", "Michael T. Klare", "George F. Kennan", "Graham T. Allison"]})
P2.q(130, "37674913557", TB, MATCH,
      ["A-II, B-IV, C-III, D-I", "A-IV, B-I, C-II, D-III", "A-III, B-IV, C-II, D-I", "A-I, B-IV, C-III, D-II"], 2,
      "Waltz wrote Theory of International Politics (IV), Keohane After Hegemony (I), Linklater Men and Citizens in the Theory of International Relations (II) and Morgenthau Politics Among Nations (III).",
      lists={"heads": ["LIST-I (Thinkers)", "LIST-II (Books)"],
             "left": ["Kenneth Waltz", "Robert O. Keohane", "Andrew Linklater", "Hans J. Morgenthau"],
             "right": ["After Hegemony : Cooperation and Discord in the World Political Economy",
                       "Men and Citizens in the Theory of International Relations",
                       "Politics Among Nations : The Struggle for Power and Peace", "Theory of International Politics"]})
P2.q(131, "37674913558", TB, MATCH,
      ["A-I, B-II, C-IV, D-III", "A-III, B-II, C-I, D-IV", "A-IV, B-II, C-III, D-I", "A-I, B-II, C-III, D-IV"], 1,
      "The Anarchical Society is by Hedley Bull (I), Democratic Ideals and Reality by Mackinder (II), Tradition Never Dies by S. S. Bawa (IV) and Terror and Resistance by E. V. Walter (III).",
      lists={"heads": ["LIST-I", "LIST-II"],
             "left": ["The Anarchical Society : A Study of Order in World Politics", "Democratic Ideals and Realities", "Tradition Never Dies",
                      "Terror and Resistance"],
             "right": ["Headley Bull", "H. J. Mackinder", "E. V. Walter", "S. S. Bawa"]})
P2.q(132, "37674913559", IRT, MATCH,
      ["A-II, B-IV, C-I, D-III", "A-I, B-IV, C-II, D-II", "A-I, B-II, C-III, D-IV", "A-IV, B-III, C-I, D-II"], 1,
      "The key pairs relative realism with Kennan (II), transcendental realism with Morgenthau (IV), defensive neorealism with Jack Snyder (I) and neoclassical realism with Randall Schweller (III).",
      lists={"heads": ["LIST-I (Theory)", "LIST-II (Thinker)"],
             "left": ["Relative realism", "Transcendental realism", "Defensive neorealism", "Neoclassical realism"],
             "right": ["Jack Snyder", "George F. Kennan", "Randall Schweller", "Hans J. Morgenthau"]})
P2.q(133, "37674913560", WA, MATCH,
      ["A-II, B-IV, C-I, D-III", "A-II, B-III, C-I, D-IV", "A-I, B-II, C-III, D-IV", "A-IV, B-III, C-II, D-I"], 2,
      "OPEC 1960 (II), Organisation of Islamic Conference 1969 (III), Arab League 1945 (I), Gulf Cooperation Council 1981 (IV).",
      lists={"heads": ["LIST-I (Organizations)", "LIST-II (Years of establishment)"],
             "left": ["OPEC", "Islamic Conference Organization", "Arab League", "Gulf Co-operation Council"],
             "right": ["1945", "1960", "1969", "1981"]})
P2.q(134, "37674913561", SA, MATCH,
      ["A-I, B-III, C-II, D-IV", "A-II, B-I, C-IV, D-III", "A-III, B-II, C-I, D-IV", "A-IV, B-III, C-II, D-I"], 2,
      "SAARC Agricultural Information Centre was in Dhaka (II), the Tuberculosis Centre is in Kathmandu (I), the Documentation Centre in New Delhi (IV) and the Human Resources Development Centre in Islamabad (III).",
      lists={"heads": ["LIST-I (SAARC centers)", "LIST-II (Location)"],
             "left": ["SAARC Agricultural Information Centre", "SAARC Tuberculosis Centre", "SAARC Documentation Centre",
                      "SAARC Human Resources Development Centre"],
             "right": ["Kathmandu", "Dhaka", "Islamabad", "New Delhi"]})
P2.q(135, "37674913562", AM, MATCH,
      ["A-I, B-II, C-III, D-IV", "A-II, B-III, C-I, D-IV", "A-III, B-I, C-IV, D-II", "A-IV, B-III, C-I, D-II"], 4,
      "Canada is in NAFTA (IV), Argentina in MERCOSUR (III), the USA in CAFTA-DR (I) and Costa Rica in the Central American Common Market (II).",
      lists={"heads": ["LIST-I (Regional Trade Groups)", "LIST-II (Member)"],
             "left": ["NAFTA", "MERCOSUR", "CAFTA-DR", "CACM"],
             "right": ["USA", "Costa Rica", "Argentina", "Canada"]})
P2.q(136, "37674913563", TB, MATCH,
      ["A-I, B-III, C-II, D-IV", "A-III, B-II, C-I, D-IV", "A-IV, B-III, C-II, D-I", "A-II, B-I, C-IV, D-III"], 1,
      "Bhagwati wrote In Defense of Globalization (I), Sen Development as Freedom (III), Pogge Realizing Rawls (II) and Sumit Ganguly India as an Emerging Power (IV).",
      lists={"heads": ["LIST-I (Authors)", "LIST-II (Books)"],
             "left": ["Jagdish Bhagwati", "Amartya Sen", "Thomas Pogge", "Sumit Ganguly"],
             "right": ["In Defense of Globalization", "Realizing Rawls", "Development as Freedom", "India as an Emerging Power"]})
P2.q(137, "37674913564", HIS, MATCH,
      ["A-III, B-II, C-I, D-IV", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-I, D-II", "A-III, B-II, C-IV, D-I"], 3,
      "Rwanda genocide 1994 (III), Kosovo War 1999 (IV), 9/11 attacks 2001 (I), Gulf War 1991 (II).",
      lists={"heads": ["LIST-I (Events)", "LIST-II (Year of occurrence)"],
             "left": ["Rwanda Genocide", "Kosovo War", "September 11 terrorist attacks on the US", "Gulf War"],
             "right": ["2001", "1991", "1994", "1999"]})
P2.q(138, "37674913565", SEC, MATCH,
      ["A-I, B-IV, C-II, D-III", "A-III, B-II, C-IV, D-I", "A-II, B-III, C-I, D-IV", "A-III, B-IV, C-II, D-I"], 4,
      "NPT Article I bars nuclear-weapon states from helping others acquire weapons (III), Article IV affirms the right to peaceful nuclear energy (IV), Article VI commits to disarmament negotiations (II) and Article X allows withdrawal on three months' notice (I).",
      lists={"heads": ["LIST-I (Article of NPT)", "LIST-II (Provisions)"],
             "left": ["ARTICLE I", "ARTICLE IV", "ARTICLE VI", "ARTICLE X"],
             "right": ["Requires a nation to give 3 months notice to withdraw from the Treaty",
                       "Commits the NWSs to pursue negotiations for the cessation of the nuclear arms race for nuclear disarmament",
                       "NWS agree not to help non-nuclear weapon states to develop or acquire nuclear weapons",
                       "Acknowledges the inalienable right of NWSs to research, develop and use nuclear energy for non-weapons purposes"]})
P2.q(139, "37674913566", TB, MATCH,
      ["A-III, B-II, C-IV, D-I", "A-I, B-II, C-IV, D-III", "A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV"], 4,
      "Thatcher: \"I am extraordinarily patient, provided I get my own way in the end\" (III); Napoleon: \"In politics stupidity is not a handicap\" (I); Mao: \"Politics is war without bloodshed\" (II); Reagan compared inflation to a mugger (IV).",
      lists={"heads": ["LIST-I (Politicians)", "LIST-II (Statements)"],
             "left": ["MARGARET THATCHER", "NAPOLEAN BONAPARTE", "MAO ZEDONG", "RONALD REAGAN"],
             "right": ["In Politics stupidity is not a handicap",
                       "Politics is war without bloodshed while war is politics with bloodshed",
                       "I am extraordinarily patient, provided I get my own way in the end",
                       "Inflation is as violent as a mugger, as frightening as an armed robber and as deadly as a hit man."]})
P2.q(140, "37674913567", HIS, MATCH,
      ["A-III, B-IV, C-II, D-I", "A-IV, B-III, D-I, D-II", "A-II, B-I, C-III, D-IV", "A-I, B-III, C-IV, D-II"], 2,
      "Korean War 1950-1953 (IV), Bay of Pigs 1961 (III), Russo-Japanese War 1904-1905 (I), Suez Crisis 1956 (II); option 2 prints \"D-I\" where C-I is meant.",
      lists={"heads": ["LIST-I (War/Crisis)", "LIST-II (Year)"],
             "left": ["The Korean War", "The Bay of Pigs War", "The Russo-Japanese War", "The Suez Crisis"],
             "right": ["1904-1905", "1956", "1961", "1950-1953"]})

P2.q(141, "37674913569", CID, "What can you infer from the above passage?",
      ["The BRICS rejects every aspect of Washington Consensus.", "The BRICS accepts some aspects of Washington Consensus",
       "The BRICS is a replica of Washington Consensus", "The BRICS and Washington Consensus are not engaging with each other"], 2,
      "The passage says the BRICS balanced the adoption of select parts of the Washington Consensus template with state-led policies.", group="g3")
P2.q(142, "37674913570", CID, "Which of the following is not true about the BRICs?",
      ["Its share in the global economy has increased", "It has transformed the neoliberal economic order",
       "It has autonomy from the Washington Consensus", "It plays an important role in the global economy."], 2,
      "The passage states the BRICS have neither pioneered a post-neoliberal transformation, so saying they transformed the neoliberal order is not true.", group="g3")
P2.q(143, "37674913571", CID, "The author refers to \"transnational policy paradigm\" in the passage. It refers to :",
      ["BRICS Policy", "The policy of the rising states", "Policy of Washington Consensus", "Welfare policies of the government"], 3,
      "The transnational policy paradigm the passage discusses is the Washington Consensus template promoted by the IMF and World Bank.", group="g3")
P2.q(144, "37674913572", CID, "What was considered as common denominator for the formation of BRICs?\n" + CH,
      ["A and E", "A, C and E", "A, B and D", "A, B, C and D"], 1,
      "The passage presents the BRICS as safe, long-term financial asset providers with a greater degree of policy autonomy, i.e. A and E.",
      items=[["A", "Sustainable financial assets providers for higher economic growth."], ["B", "Protect emerging economy, nascent financial institutions"],
             ["C", "Risk-taking, short term financial assets providers for low economic growth."], ["D", "Protected, advanced economy, matured financial market"],
             ["E", "To provide a greater degree of policy autonomy"]], group="g3")
P2.q(145, "37674913573", CID, "Why is the Global South dependent on international financial institutions?",
      ["Developed Economies", "Weak domestic financial market", "High economic growth", "Stable political system"], 2,
      "States of the Global South lack the BRICS' autonomy because their weak domestic financial markets leave them reliant on the IMF and World Bank.", group="g3")
P2.q(146, "37674913575", PT, "Kautilya's view of inter-state relations belongs to which school of thought?",
      ["Realist", "Neo-realist", "Liberalist", "Neo-liberalist"], 1,
      "Kautilya's emphasis on self-interest, power and the irrelevance of justice between states is classical realism.", group="g4")
P2.q(147, "37674913576", PT, "According to Kautilya in international relations.",
      ["Diplomatic mission serves the cause of peace", "Diplomatic mission serves as mediator", "Diplomatic mission helps with the timing of the war",
       "Diplomatic mission bridges the areas of conflict"], 3,
      "The passage says diplomatic missions do not serve peace but help with the timing of conquest.", group="g4")
P2.q(148, "37674913577", PT, "Kautilya considers that nations co-exist because:",
      ["They believe in justice", "They want rule of law", "They possess equal military power", "They are dependent on each other"], 3,
      "Treaties are observed, per the passage, only because there is a balance of power, i.e. comparable military strength.", group="g4")
P2.q(149, "37674913578", PT, "How did Kautilya visualize justice and peace in the subcontinent?",
      ["Make treaties with the states", "Expand and take states into their protective fold", "Not to attack the weaker states",
       "Live with established rule of law"], 2,
      "Kautilya's vijigishu seeks to conquer and bring states under one protective rule (chakravartin ideal), which he saw as the way to order in the subcontinent.", group="g4")
P2.q(150, "37674913579", PT, "\"Silent warfare\" was used for the first time by Kautilya. What did refer to ?",
      ["In open having cordiality with the enemy but harassing it by other means.",
       "Being friends at multilateral forum but pursing enmity in bilateral relations.",
       "Allowing friendship among commoners but pursing enmity at political level.",
       "Openly damaging enemy's strength by instigating officers for quarrel and assassination."], 1,
      "Silent warfare means openly praising the enemy as a friend while covertly striking him with calamities, assassinations and instigated quarrels.", group="g4")
