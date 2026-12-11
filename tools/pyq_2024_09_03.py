"""UGC-NET June 2024 cycle (re-exam) · 2024-09-03 · Shift 1 — real UGC-NET Politics incl. IR (090) paper, transcribed verbatim."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyqformat import PYQPaper

META = {"exam": "UGC-NET June 2024 cycle (re-exam)", "date": "2024-09-03", "shift": "Shift 1",
        "source_pdf": "ugc-net-2024-politics-question-paper-pdf-sep-03-2024-shift-1-1778142357.pdf",
        "key": "data/pyq/pyq-2024-09-03.key.json"}
P1 = PYQPaper("paper1")
P2 = PYQPaper("paper2")

CH = "Choose the correct answer from the options given below:"
MA = "Choose the most appropriate answer from the options given below:"
ML = "Match the List-I with List-II"

GROUPS1 = {
    "g1": {
        "title": "City-wise Number of People",
        "text": ("The following table shows the number of people (in lakhs) living in five different cities A-E "
                 "along with the ratio of number of people in three different age groups I, II and III among them. "
                 "People are classified in three age groups as Group-I: 0 to less than 21 years; Group- II: 21 to less "
                 "than 41 years nd Group-III: 41 years and above. Based on the data in the table, answer the "
                 "questions that follow."),
        "table": {"headers": ["City", "Number of people (in lakhs)", "Ratio of Number of people in Age-groups I : II : III"],
                  "rows": [["A", "14.4", "1 : 3 : 2"], ["B", "16", "2 : 3 : 3"], ["C", "19.2", "1 : 1 : 2"],
                           ["D", "12.8", "3 : 1 : 4"], ["E", "12", "1 : 3 : 1"]]},
    },
    "g2": {
        "title": "Ethical living",
        "text": ("Ethical living is concerned primarily with the interpersonal dimension of our behavior. How do "
                 "we treat one another individually and in groups---and increasingly, other species and the "
                 "environment? The key here is that morality brings us into contact with others and asks us to "
                 "consider the quality of that contact. We start asking ourselves: 'Is that the way I should treat "
                 "someone else?' 'Is that the way someone else should treat me?' Because we have the ability to be "
                 "critical of our interpersonal behavior and our interaction with animals, we have the ability to "
                 "develop codes and norms to guide that behavior and interaction. Those moral norms and codes, in "
                 "addition to a set of virtuous character traits, are what we mean when we talk about ethics.\n\n"
                 "Ethics poses questions about how we ought to act in relationships and how we should live with "
                 "one another. Ethics asks us to consider whether our actions are right or wrong. It also asks us how "
                 "those character traits that help humans flourish (such as integrity, honest, faithfulness and "
                 "compassion) play out in everyday living. Ethical norms and principles have developed over time "
                 "and across cultures, as rational people of goodwill consider human relationships and how human "
                 "beings act when they are at their best.\n\n"
                 "This everyday ethical reflection must occur before we can effectively confront the larger moral "
                 "questions. A person who wants to take moral leadership in global issues must take special "
                 "responsibility for what is going on inside his or her own self—inside his or her own "
                 "consciousness—lest the act of leadership create more harm than good. All of us can be leaders for "
                 "good; the choice is ours."),
    },
}

GROUPS2 = {
    "g3": {
        "title": "Read the paragraph given below and answer the questions based on it:",
        "text": ("The state of India can be said to have come into existence in the period between granting of "
                 "independence in 1947 and adoption of its federal constitution in 1949. During this time, a UK "
                 "appointed Governor General continued to exercise supervision. In the same way, the American "
                 "Declaration of Independence in 1776 initiated the process through which the USA achieved "
                 "statehood, but this was not completed until the US constitution was ratified in 1789. The need of "
                 "empowerment also applies to subnational and super national bodies. In federal system, for "
                 "example, constituent provinces or states have their own constitutions in order to guarantee their "
                 "sphere of authority relative to that of central government. Although the idea of a formal EU "
                 "constitution was abondoned in 2005, following rejection by the Netherlands and France, a "
                 "collection of treaties including; the Treaty of Rome (1957), Single European Act (1986), Treaty "
                 "on European Union (1993) and the Treaty of Lisbon (2009) have constitutional effect"),
    },
    "g4": {
        "title": "Read the paragraph given below and answer the questions based on it:",
        "text": ("Ancient teachers have laid down that the king shall allot duties to ministers appropriate to their "
                 "integrity as determined by four tests based on Dharma, Artha, Kama and Fear. He shall appoint "
                 "those proved pure by the test of Dharma to judicial and law and order posts. Those proved pure "
                 "by Artha test shall be appointed as chancellor or the treasurer. Those proved pure by the test of "
                 "Kama as controller of recreation inside and outside the palace. Those proved pure by test of fear "
                 "to duties near the king. Those who succeed in every test shall be appointed to the highest office of "
                 "councilor. Those who fail in every test shall be sent off to posts such as mines, forests, elephant "
                 "forests or factories.\n\n"
                 "The King under no circumstances shall make himself or queen the target of ascertaining the "
                 "probity of a minister. Further more, he shall not corrupt the uncorrupted; that would be like "
                 "adding poison to water, for, it may well happen that a case may not be found for one so corrupted"),
    },
}

# =====================================================================================
# PAPER I (General Paper on Teaching & Research Aptitude)
# =====================================================================================
DI = "Data Interpretation"
P1.q(1, "3421238884", DI,
     "What is the ratio of the number of people of age group-I of city A and D together to the number of people of age group-I of city C and E together?",
     ["1:2", "1:1", "2:1", "3:2"], 2,
     "Group-I: A = 14.4 x 1/6 = 2.4, D = 12.8 x 3/8 = 4.8, total 7.2 lakh; C = 19.2 x 1/4 = 4.8, E = 12 x 1/5 = 2.4, total 7.2 lakh. Ratio 7.2 : 7.2 = 1 : 1.",
     group="g1")
P1.q(2, "3421238885", DI,
     "Number of people in age group III of city D is _______% more than that of age group II of city B.",
     ["7%", "6 1/4%", "6 2/3%", "6%"], 3,
     "Group III of D = 12.8 x 4/8 = 6.4 lakh; Group II of B = 16 x 3/8 = 6 lakh. (6.4 - 6)/6 x 100 = 6 2/3%.",
     group="g1")
P1.q(3, "3421238886", DI,
     "The difference between the total number of people in age group II of city A and B together and age group III of city C and E together is",
     ["2 lakhs", "1.2 lakhs", "2.4 lakhs", "0.8 lakhs"], 2,
     "Group II: A = 14.4 x 3/6 = 7.2, B = 6, total 13.2 lakh. Group III: C = 19.2 x 2/4 = 9.6, E = 12 x 1/5 = 2.4, total 12 lakh. Difference = 1.2 lakhs.",
     group="g1")
P1.q(4, "3421238887", DI,
     "Number of people of age group I is more than 4 lakhs in exactly _______ city/cities.",
     ["one", "two", "three", "four"], 2,
     "Group I: A 2.4, B 4.0, C 4.8, D 4.8, E 2.4 lakh. Only C and D exceed 4 lakh (B is exactly 4), so two cities.",
     group="g1")
P1.q(5, "3421238888", DI,
     "For city C, if the number of people who will turn 21 years of age next year is 16000; the number of new born will be 32000, and the number of people in age group III will remain the same, then what will be the new ratio of people in different age groups?",
     ["31 : 31 : 60", "31 : 32 : 60", "31 : 32 : 56", "21 : 23 : 35"], 1,
     "City C now: I = 480000, II = 480000, III = 960000. New I = 480000 - 16000 + 32000 = 496000; new II = 480000 + 16000 = 496000; III = 960000. 496 : 496 : 960 = 31 : 31 : 60.",
     group="g1")

TA = "Teaching Aptitude"
P1.q(6, "3421238889", TA,
     "Which of the following tool is used to create pre and post-session polls to gauge students learning from each session?",
     ["Mentimeter", "Github", "Plotagon", "Labster"], 1,
     "Mentimeter is an interactive presentation and polling tool used to run live polls and quizzes before and after a session; Github is code hosting, Plotagon makes animations and Labster offers virtual labs.")
P1.q(7, "3421238890", TA,
     "The style that involves a student's tendency to take more time to respond on the accuracy of answers is known as:",
     ["Impulsive style", "Surface style", "Reflective style", "Manipulative style"], 3,
     "In Kagan's reflectivity-impulsivity dimension, reflective learners take more time to respond and focus on accuracy, whereas impulsive learners respond quickly with more errors.")
P1.q(8, "3421238891", TA,
     "\"If a student gets a part time job in an architect's office and applies what was learnt in geometry class to help the architect analyze a spatial problem that is quite different from any problem the student encountered in geometry class\" is an example of _______ learning?",
     ["Near transfer", "Forward-reaching transfer", "Low- road transfer", "Far transfer"], 4,
     "Far transfer is the application of learning to a context very different from the one in which it was learnt, as when classroom geometry is applied to a dissimilar real-world architectural problem.")
P1.q(9, "3421238892", "ICT",
     ML + "\n" + CH, ["A-IV, B-I, C-II, D-III", "A-I, B-III, C-IV, D-II", "A-II, B-IV, C-I, D-III", "A-III, B-II, C-I, D-IV"], 3,
     "Canvas is a Learning Management System, Virbela is a virtual reality/virtual world platform, Zoom is a video conferencing tool and Audacity is used to record and edit podcasts: A-II, B-IV, C-I, D-III.",
     lists={"heads": ["List-I (ICT Tools)", "List-II (Example)"],
            "left": ["Learning Management System (LMS)", "Virtual Reality", "Video Conferencing", "Podcast"],
            "right": ["Zoom", "Canvas", "Audacity", "Virbela"]})
P1.q(10, "3421238893", TA,
     "Which of the following is an example of positive-transfer of learning?",
     ["Mastering algebra helps in understanding calculus.",
      "Learning to play piano makes it more difficult to learn the violin.",
      "Knowing how to drive a car makes it harder to learn how to ride a bicycle.",
      "Learning to speak French hinders learning Spanish."], 1,
     "Positive transfer occurs when earlier learning facilitates new learning, as algebra does for calculus; the other three options describe interference, i.e. negative transfer.")

RA = "Research Aptitude"
P1.q(11, "3421238894", RA,
     "A quantitative research would be mainly concerned with\n" + CH,
     ["A, B and C Only", "A, B and D Only", "B, C and D Only", "A, C and D Only"], 2,
     "Quantitative research is preoccupied with measurement, causality, generalisation and replication (Bryman); attention to context is a hallmark of qualitative research. Hence A, B and D.",
     items=[["A", "measurement"], ["B", "causality"], ["C", "context"], ["D", "replication"]])
P1.q(12, "3421238895", RA,
     "The criterion of 'credibility' in qualitative research is equivalent to which of the following criteria in quantitative research?",
     ["external validity", "internal validity", "objectivity", "reliability"], 2,
     "In Lincoln and Guba's trustworthiness criteria, credibility parallels internal validity, transferability parallels external validity, dependability parallels reliability and confirmability parallels objectivity.")
P1.q(13, "3421238896", RA,
     "Identify correct statements about content analysis.\n" + CH,
     ["A, B and C Only", "B, C and D Only", "A, C and D Only", "A, B and D Only"], 3,
     "Content analysis has mainly been applied to printed texts and documents, coding is central to it, and coding manuals almost always involve some interpretation by coders. It is regarded as a highly transparent method, so B is wrong: A, C and D.",
     items=[["A", "The main use of content analysis has been in the examination of printed texts and documents."],
            ["B", "Content analysis lacks transparency."],
            ["C", "Coding is crucial in content analysis."],
            ["D", "It is almost impossible to devise coding manuals that do not entail some interpretation on the part of coders."]])
P1.q(14, "3421238897", RA,
     "The numerator and denominator degrees of freedom are used in which of the following test-statistic in hypothesis testing?",
     ["t", "F", "Z", "χ² (chi square)"], 2,
     "The F statistic is a ratio of two variance estimates, so its distribution is defined by two parameters: numerator and denominator degrees of freedom.")
P1.q(15, "3421238898", RA,
     "Sharpness of the peak of a statistical distribution is represented by",
     ["Kurtosis", "Skewness", "Mean", "Median"], 1,
     "Kurtosis measures the peakedness (and tail weight) of a distribution; skewness measures its asymmetry.")

CO = "Communication"
P1.q(16, "3421238899", CO,
     "A symbol that represents an idea or thought in non-verbal communication is referrred to as",
     ["Hidden symbol", "Effective symbol", "Abstract symbol", "Ideational symbol"], 3,
     "A symbol that stands for an idea or thought rather than a concrete object is an abstract symbol; the official key gives option 3.")
P1.q(17, "3421238900", CO,
     "In any conventional media, the point of content production and the point of consumption involve",
     ["Temporal separation", "Imaginary hurdles", "Free marketing", "Technological over- dependence"], 1,
     "In conventional (print and broadcast) media, content is produced at one time and consumed later, so production and consumption are separated in time.")
P1.q(18, "3421238901", CO,
     "What do people basically want to extract from the communicated message?",
     ["Compulsions", "Meaning", "Synergy", "Behavioural pattern"], 2,
     "Communication is the process of sharing meaning; the receiver decodes the message essentially to extract its meaning.")
P1.q(19, "3421238902", CO,
     "Making way for technologies of automation is _______ transformation of modern society",
     ["Cyber-nation", "Mechanical", "Political", "Artificial"], 1,
     "'Cybernation' refers to the transformation of society through automation controlled by computers, making way for automated technologies.")
P1.q(20, "3421238903", CO,
     "In the early stages of development, broadcast media were marked by",
     ["Positive communication", "Negative communication", "One-way communication", "Two-way communication"], 3,
     "Early radio and television broadcasting transmitted messages from a sender to a mass audience with no feedback channel, i.e. one-way communication.")

MR = "Mathematical Reasoning"
P1.q(21, "3421238904", MR,
     "If a person travels in a car at a sped of 36 km/hour, then he will reach his destination on time. He covers half the journey in (4/5)th time. What should be his speed for the remaining part of the journey so that he reaches his destination on time?",
     ["80 km/hour", "75 km/hour", "90 km/hour", "85 km/hour"], 3,
     "Let total distance D and scheduled time T = D/36. The remaining half (D/2) must be covered in T/5, so speed = (D/2)/(T/5) = 2.5 x D/T = 2.5 x 36 = 90 km/hour.")
P1.q(22, "3421238905", MR,
     "Let L and M be the sum and average of four consecutive odd numbers (a, b, c and d) respectively, and, P and Q be the sum and average of three consecutive even numbers (x, y and z) respectively. If M = Q - 6 and P = L - 16, then M =",
     ["32", "34", "36", "30"], 2,
     "Odd numbers a..a+6: L = 4a + 12, M = a + 3. Even numbers x..x+4: P = 3x + 6, Q = x + 2. M = Q - 6 gives x = a + 7; P = L - 16 gives 3a + 27 = 4a - 4, so a = 31 and M = 34.")
P1.q(23, "3421238906", MR,
     "Three positive numbers are in the ratio 2 : 3 : 4. If the sum of their squares is 2349, then the numbers respectively are",
     ["14, 21 and 28", "18, 27 and 36", "16, 24 and 32", "12, 18 and 24"], 2,
     "(2k)^2 + (3k)^2 + (4k)^2 = 29k^2 = 2349, so k^2 = 81 and k = 9; the numbers are 18, 27 and 36.")
P1.q(24, "3421238907", "Logical Reasoning",
     "In a certain coding scheme the word 'SCHOLAR' is coded as 'TEKSQGY'. In the same coding scheme, the word 'GREEN' will be coded as",
     ["ITGGP", "HTHIS", "EPCGP", "JUHHQ"], 2,
     "Letters are shifted forward by +1, +2, +3, +4, ... (S+1=T, C+2=E, H+3=K ...). GREEN: G+1=H, R+2=T, E+3=H, E+4=I, N+5=S, giving HTHIS.")
P1.q(25, "3421238908", MR,
     "In what time will a sum of money double itself at the rate of 12.5% per annum simple interest?",
     ["10 years", "8 years", "6 years", "12 years"], 2,
     "To double, simple interest must equal the principal: P = P x 12.5 x t/100, so t = 100/12.5 = 8 years.")

LR = "Logical Reasoning"
P1.q(26, "3421238909", LR,
     "\"Abhay's mind is a cave, deep, dark and full of bats.\" Which of the following is correct about the above statement?",
     ["It contains analogical argument.", "It is a valid and sound argument.", "It contains analogy.",
      "It is a valid but not a sound argument."], 3,
     "The sentence is a figurative comparison (an analogy used descriptively), not an argument: there are no premises and conclusion, so it cannot be valid, sound or an analogical argument.")
P1.q(27, "3421238910", LR,
     "Arrange the following terms in order of decreasing in intension?\n" + CH,
     ["C, D, A, B", "B, A, D, C", "C, A, D, B", "B, D, A, C"], 3,
     "Intension (connotation) grows as terms become more specific. Fielder is the most specific, then baseball player, then ball player, then athlete: C, A, D, B.",
     items=[["A", "Baseball player"], ["B", "Athlete"], ["C", "Fielder"], ["D", "Ball player"]])
P1.q(28, "3421238911", LR,
     "I have read that one aspirin taken everyday reduces the risk of heart attack. Why not take two a day and double the protection.\" Which informal fallacy is committed in the above statement?",
     ["Fallacy of composition", "Begging the question", "Hasty generalisation", "Slippery slope"], 1,
     "The reasoning assumes that what holds for one unit (one aspirin) holds for the aggregate (two aspirins doubling protection), which is the textbook illustration of the fallacy of composition.")
P1.q(29, "3421238912", LR,
     "Which of the following statements are logically equivalent?\n" + CH,
     ["A and B Only", "B, C and D Only", "B and C Only", "A, C and D Only"], 4,
     "D is the obverse of A (some S are not P = some S are non-P), and C is the contrapositive of A (some non-P are not non-S). B is a different I proposition. So A, C and D are equivalent.",
     items=[["A", "Some beverages are not liquids."], ["B", "Some beverages are liquids."],
            ["C", "Some non-liquids are not non-beverages."], ["D", "Some beverages are non-liquids."]])
P1.q(30, "3421238913", LR,
     "According to classical Indian School of Logic (Nyāya) the statement \"fire is cold because it is a substance\" is fallacious because:",
     ["It has a non-inferentially contradicted middle term.", "The middle term has an impossible locus.",
      "The middle term instead of proving its presence in major term proves its absence.",
      "The major term proves its presence"], 1,
     "This is the Nyaya fallacy of badhita (sublated/contradicted middle): the conclusion 'fire is cold' is contradicted by perception, a non-inferential source of knowledge.")

IC = "ICT"
P1.q(31, "3421238914", IC,
     "In computer Networking, MAC addresses are unique to each device. Which of the following is the meaning of the term MAC?",
     ["Medium Access Card", "Media Address Command", "Modem Addressing Card", "Media Access Control"], 4,
     "MAC stands for Media Access Control; the MAC address is the hardware address of a network interface.")
P1.q(32, "3421238915", IC,
     "Which of the following \"Digital India\" themes is incorrectly matched with its purpose?",
     ["Spoken Tutorial- Learn various free and open-source software all by oneself",
      "FOSSEE- Reduce dependency on proprietary software in Educational Institutions",
      "e-Kalpa- Create Digital-learning environment for design",
      "e-ShodhSindhi- Spread education in Embedded systems and Robotics"], 4,
     "e-ShodhSindhu provides access to e-journals and e-resources for higher education; spreading education in embedded systems and robotics is the purpose of e-Yantra. So option 4 is mismatched.")
P1.q(33, "3421238916", IC,
     "With reference to ICT, which of the following statements is true?",
     ["Global Positioning Systems (GPSs) in cars send signals to satellite which then work out where they are and send this data back to the car.",
      "HTTP stands for HyperText Transfer policy.", "RAM stands for Rapid Access Menory.",
      "Geographic Information System (GIS) is a computer based tool for mapping and analysing things that exist and events that happen on earth."], 4,
     "GPS receivers only receive satellite signals and compute position themselves; HTTP is HyperText Transfer Protocol; RAM is Random Access Memory. Only the GIS statement is true.")
P1.q(34, "3421238917", IC,
     "Based on the following, which of the following statements is true.\nA CD contains 12 music tracks which are of lengths (in minute): 3, 7, 4, 3, 5, 6, 4, 5, 4, 7, 8, 8 and each minute of music requires 12 MB of storage.",
     ["512 MB of memory is used for the 12 music tracks.", "1 GB of memory is used for the 12 music tracks.",
      "768 MB of memory is used for the 12 music tracks.",
      "If the tracks are to be stored in MP3 format, then each music track will be reduced in size by 90%. The storage that the 12 tracks would require is 69.12 MB."], 3,
     "Total length = 64 minutes; 64 x 12 MB = 768 MB. A 90% reduction would leave 76.8 MB, not 69.12 MB.")
P1.q(35, "3421238918", IC,
     ML + "\n" + CH, ["A-II, B-III, C-IV, D-I", "A-II, B-I, C-IV, D-III", "A-I, B-III, C-IV, D-II", "A-IV, B-III, C-II, D-I"], 1,
     "The ALU carries out arithmetic and logic, the Control Unit directs input/output flow in the CPU, a pen drive is secondary/offline storage, and main memory is immediate access storage: A-II, B-III, C-IV, D-I.",
     lists={"heads": ["List-I (Computer Components)", "List-II (Description)"],
            "left": ["ALU", "Control Unit", "Pen Drive", "Main Memory"],
            "right": ["Immediate access storage", "Carries out arithmetical and logical calculations",
                      "Directs the input and output flow in the CPU", "Secondary/ offline storage"]})

PD = "People, Development & Environment"
P1.q(36, "3421238919", PD,
     "International Solar Alliance (ISA) is the alliance of countries, most of which lie.",
     ["Between North Pole ad Tropic of cancer", "Between Tropic of Capricorn and South Pole", "At equator",
      "Between Tropic of cancer and Tropic of capricorn"], 4,
     "The ISA, launched by India and France in 2015, was conceived as an alliance of solar-resource-rich countries lying fully or partly between the Tropic of Cancer and the Tropic of Capricorn.")
P1.q(37, "3421238920", PD,
     "Biomass\n" + CH,
     ["A, B and C Only", "A, C and D Only", "B, D and E Only", "A, B and E Only"], 2,
     "Biomass is considered carbon-neutral, can be converted into solid, liquid and gaseous fuels, and can be gasified into producer gas. Its calorific value is lower than coal, and energy crops are a major source of it. So A, C and D.",
     items=[["A", "is a carbon cycle neutral fuel"], ["B", "has significantly higher calorific value then coal"],
            ["C", "can be converted in solid, liquid and gaseous fuels"], ["D", "can be converted into Producer Gas"],
            ["E", "can not be obtained from energy crops"]])
P1.q(38, "3421238921", PD,
     "Hydrochlorofluorocarbons (HCFCs), replacement for chlorofluorocarbons (CFCs), have to be phased out completely by the year",
     ["2025", "2030", "2035", "2040"], 2,
     "Under the accelerated HCFC phase-out schedule of the Montreal Protocol (2007), HCFCs are to be phased out by 2030 (with only a small servicing tail allowed for developing countries until 2040); the key takes 2030.")
P1.q(39, "3421238922", PD,
     "Softening of hard water is done by\n" + CH,
     ["A, B and C Only", "B, C and E Only", "B, C and D Only", "C, D and E Only"], 2,
     "Hardness is removed by boiling (temporary hardness), the lime-soda process and ion exchange. Aeration and ozonation are used for removing gases/odour and for disinfection, not softening.",
     items=[["A", "Aeration"], ["B", "Boiling"], ["C", "Lime soda"], ["D", "Ozonation"], ["E", "Ion exchange"]])
P1.q(40, "3421238923", PD,
     "Due to over fertilization of lakes, quality of fish produced",
     ["does not change", "impaires", "impoves", "first improves then impaires"], 2,
     "Over-fertilisation causes eutrophication: algal blooms deplete dissolved oxygen, so fish quality and diversity deteriorate.")

HE = "Higher Education System"
P1.q(41, "3421238924", HE,
     "The National Knowledge Commission suggested that the proposed national universities should not have",
     ["Affiliated colleges", "Public funding", "Linkage with industries", "Teaching departments"], 1,
     "The NKC (2006-09) proposed 50 National Universities as unitary teaching and research universities, without the burden of affiliated colleges.")
P1.q(42, "3421238925", HE,
     "Who among the following was the principal of Bengal National College, established in 1906?",
     ["Motilal Ghosh", "Aurobindo Ghosh", "Satish Chandra Mukharjee", "Bipin Chandra Paul"], 2,
     "Sri Aurobindo Ghose was the first principal of the Bengal National College founded in 1906 under the National Council of Education during the Swadeshi movement.")
P1.q(43, "3421238926", HE,
     "Most recommendations of the Calcutta University Commission were influened by",
     ["The Hunter Commission", "Wood's Dispatch", "The Haldane Commission", "The Indian Universities Commission"], 3,
     "The Calcutta University (Sadler) Commission of 1917-19 drew heavily on the Haldane Commission on the University of London, e.g. separating intermediate classes and creating unitary teaching universities.")
P1.q(44, "3421238927", HE,
     "Which of the following institutions were to play a role in shaping the National System of Education at higher level under the National Education Policy (1986)?\n" + CH,
     ["A, B and C Only", "B, C and D Only", "A, C and D Only", "C, D and E Only"], 4,
     "NPE 1986 assigned national bodies such as UGC, AICTE and ICAR (along with ICMR etc.) a role in shaping the national system of higher education; UNESCO and UNDP are international agencies.",
     items=[["A", "UNESCO"], ["B", "UNDP"], ["C", "UGC"], ["D", "AICTE"], ["E", "ICAR"]])
P1.q(45, "3421238928", HE,
     "The education imparted at Nalanda University was both religious and",
     ["Irreligious", "Entertaining", "Secular", "Business- oriented"], 3,
     "Nalanda taught Buddhist philosophy alongside secular subjects such as logic, grammar, medicine and mathematics.")

CP = "Comprehension"
P1.q(46, "3421238930", CP,
     "Ethical living is based on\n" + CH,
     ["B and C Only", "A and B Only", "A, B and C Only", "A, B, C and D"], 3,
     "The passage defines ethics as moral norms and virtuous character traits concerning how we treat others, other species and the environment; material satisfaction is not mentioned. So A, B and C.",
     items=[["A", "our own virtuous attributes"], ["B", "our behaviour towards other species"],
            ["C", "our behaviour towards environment"], ["D", "material satisfaction"]], group="g2")
P1.q(47, "3421238931", CP,
     "Identify the virtuous character traits which help an individual to flourish in life.\n" + CH,
     ["A, B, C and D Only", "A, C and D Only", "A, B, C,D and E", "A, C, D and E Only"], 4,
     "The passage lists integrity, honesty, faithfulness and compassion as traits that help humans flourish; sycophancy is not a virtue. So A, C, D and E.",
     items=[["A", "Integrity"], ["B", "Psychophancy"], ["C", "Honesty"], ["D", "Compassion"], ["E", "Faithfulness"]],
     group="g2")
P1.q(48, "3421238932", CP,
     "Which of the following statement is incorrect?",
     ["Culture is static", "All cultures have developed their ethical norms and principles over time",
      "Rational people of goodwill exist in all cultures", "Culture is dynamic"], 1,
     "The passage says ethical norms have developed over time and across cultures, implying culture is dynamic; 'culture is static' is incorrect.",
     group="g2")
P1.q(49, "3421238933", CP,
     "For a good leader it is imperative to have",
     ["resources", "daily reflections on his conduct", "higher educational background", "belief in spirituality"], 2,
     "The passage says everyday ethical reflection must come first and a moral leader must take responsibility for what goes on inside his or her own consciousness, i.e. reflect daily on conduct.",
     group="g2")
P1.q(50, "3421238934", CP,
     "Quality of our interactions in human relationships is gauged by",
     ["economic status", "social status", "interpersonal behaviour", "educational background"], 3,
     "The passage says ethical living concerns the interpersonal dimension of behaviour and asks us to consider the quality of our contact with others.",
     group="g2")

# =====================================================================================
# PAPER II (Politics including International Relations)
# =====================================================================================
IH = "International History & Chronology"
TB = "Thinkers, Books & Authors"
IFP = "India's Foreign Policy & Bilateral Relations"
UN = "UN, International Organisations & Global Governance"
IRT = "IR Theories, Concepts & Approaches"
EU = "Europe, Russia & Former Soviet Region"
AM = "Americas"
SA = "South Asia"
SEA = "Southeast Asia & Indo-Pacific"
WA = "West Asia"
AF = "Africa"
SS = "Strategic Studies, Conflict & Security"
CID = "Contemporary International Developments"
PT = "Political Theory & Thought"
CPA = "Comparative Politics & Political Analysis"

P2.q(51, "3421238935", IH,
     "_______ is used to denote a phase in the Cold War which implied relaxation of tensions between two superpowers:",
     ["Berlin Blockade", "Marshall Plan", "Truman Doctrine", "De'tente"], 4,
     "Detente (French for relaxation) denotes the late-1960s and 1970s easing of US-Soviet tensions, marked by SALT I, the ABM Treaty and the Helsinki Final Act.")
P2.q(52, "3421238936", EU,
     "When was 'The Treaty of Amsterdam' signed which paved the way for the eastward expansion of the European Union (EU)?",
     ["2009", "1993", "1986", "1997"], 4,
     "The Treaty of Amsterdam was signed on 2 October 1997 (in force 1999); it reformed EU institutions in preparation for eastward enlargement.")
P2.q(53, "3421238937", TB,
     "Who wrote the book \"The Big Push: Exposing and Challenging the Persistence of Patriarchy\"?",
     ["Cynthia Enloe", "Joseph Love", "J. Ann. Tickner", "Christine Sylvester"], 1,
     "'The Big Push: Exposing and Challenging the Persistence of Patriarchy' (2017) is by feminist IR scholar Cynthia Enloe.")
P2.q(54, "3421238938", TB,
     "'The Tragedy of the Commons' is name of book by:",
     ["Murray Bookchin", "Robert Cox", "Arne Naess", "Garrett Hardin"], 4,
     "'The Tragedy of the Commons' (1968) is by ecologist Garrett Hardin; it argues that open-access resources get overused by self-interested individuals.")
P2.q(55, "3421238939", IFP,
     "Which Indian Prime Minister visited China first time after 1962 war?",
     ["Indira Gandhi", "Rajiv Gandhi", "Jawaharlal Nehru", "Morarji Desai"], 2,
     "Rajiv Gandhi's December 1988 visit was the first by an Indian Prime Minister to China since the 1962 war (Vajpayee had visited in 1979 as External Affairs Minister).")
P2.q(56, "3421238940", IFP,
     "The Ministry of Overseas Indian Affairs was created in:-",
     ["1997", "1999", "2001", "2004"], 4,
     "The Ministry of Non-Resident Indians' Affairs was set up in May 2004 and renamed the Ministry of Overseas Indian Affairs in September 2004; it merged with MEA in 2016.")
P2.q(57, "3421238941", AM,
     "Which US Secretary of State held that \"neutrality is an immoral conception\"?",
     ["John Foster Dulles", "Hillary Clinton", "Nancy Pelosi", "Henry Kissinger"], 1,
     "John Foster Dulles, Eisenhower's Secretary of State, called neutrality 'an immoral and shortsighted conception' (1956), criticising nonaligned states such as India.")
P2.q(58, "3421238942", IFP,
     "The India-Brazil-South Africa (IBSA) Dialogue Forum was formed in_-",
     ["April 2004", "June 2003", "June 2006", "July 2007"], 2,
     "IBSA was formalised by the Brasilia Declaration of 6 June 2003, signed by the foreign ministers of India, Brazil and South Africa.")
P2.q(59, "3421238943", SA,
     "Who was the first Indian King who conquered Kabul?",
     ["Maharaja Ranjit Singh", "Maharana Pratap", "Chatrapati Shivaji Maharaj", "Raja Man Singh"], 4,
     "The official key gives Maharaja Ranjit Singh, whose Sikh Empire pushed Afghan power back beyond the Khyber and is popularly credited with the conquest of Kabul.")
P2.q(60, "3421238944", IH,
     "Treaty of Versailles was signed in the year:-",
     ["1929", "1939", "1919", "1909"], 3,
     "The Treaty of Versailles, the main peace treaty with Germany after the First World War, was signed on 28 June 1919.")
P2.q(61, "3421238945", EU,
     "Maastricht Treaty 1993 is associated with:-",
     ["South Asia", "African Union", "Latin America", "European Union"], 4,
     "The Maastricht Treaty (Treaty on European Union), signed in 1992 and in force from November 1993, created the European Union.")
P2.q(62, "3421238946", IH,
     "Bandung Afro- Asian Summit took place in :-",
     ["1953", "1955", "1956", "1959"], 2,
     "The Asian-African Conference at Bandung, Indonesia, was held in April 1955 and is seen as a forerunner of the Non-Aligned Movement.")
P2.q(63, "3421238947", IFP,
     "Which American President stated about India that,\n\"You spent the last fifteen years preaching morality to us, and then you go and act the way any normal country would behave. People are saying, the preacher has been caught coming out of the brothel\"?",
     ["Donald Trump", "John. F Kennedy", "Richard Nixon", "George .W. Bush"], 2,
     "John F. Kennedy made this remark to Indian Ambassador B.K. Nehru after India's December 1961 military action to liberate Goa.")
P2.q(64, "3421238948", IFP,
     "Which Indian Prime Minister launched \"Act East Policy\"?",
     ["Atal Bihari Vajpayee", "V. P. Singh", "Rajiv Gandhi", "Narendra Modi"], 4,
     "Narendra Modi upgraded the 1991 Look East Policy into the Act East Policy, announced at the East Asia Summit in November 2014.")
P2.q(65, "3421238949", TB,
     "\"Social Theory of International Politics\" (1999) is name of a book by",
     ["Alexander Wendt", "Robert Owen", "Kenneth Waltz", "John Rawls"], 1,
     "Alexander Wendt's 'Social Theory of International Politics' (1999) is the foundational text of systemic constructivism.")
P2.q(66, "3421238950", IFP,
     "Under which American Presidency, 2+2 Strategic Dialogues status has been accorded to India?",
     ["Donald Trump", "Joe Biden", "George. W. Bush", "Ronald Reagan"], 1,
     "The India-US 2+2 ministerial dialogue was agreed in 2017 and first held in September 2018 during the Trump administration.")
P2.q(67, "3421238951", TB,
     "Who wrote the book \"Tragedy of the Great Power Politics\"?",
     ["Meghnad Desai", "John Mearsheimer", "Fareed Zakaria", "Sunil Khilnani"], 2,
     "'The Tragedy of Great Power Politics' (2001) is John Mearsheimer's statement of offensive realism.")
P2.q(68, "3421238952", IFP,
     "First time as Prime Minister, Jawaharlal Nehru visited China in:",
     ["1954", "1956", "1957", "1958"], 1,
     "Nehru made his first prime-ministerial visit to China in October 1954, a few months after the Panchsheel Agreement.")
P2.q(69, "3421238953", SS,
     "In Which year, the United States killed Osama Bin Laden in Pakistan?",
     ["2011", "2009", "2013", "2015"], 1,
     "US Navy SEALs killed Osama bin Laden in Abbottabad, Pakistan, on 2 May 2011 (Operation Neptune Spear).")
P2.q(70, "3421238954", IRT,
     "Who stated:\n\"The West has an interest in maintaining peace in Europe. It therefore has an interest in maintaining the Cold War Order and hence an interest in the continuation of the Cold War conforntation, developments that threaten to end it, are dangerous\"",
     ["John Mearsheimer", "Woodrow Wilson", "Joseph H. Nye", "C. Raja Mohan"], 1,
     "This is from John Mearsheimer's 'Back to the Future: Instability in Europe after the Cold War' (1990), which argued that bipolar Cold War stability had kept Europe at peace.")
P2.q(71, "3421238955", SEA,
     "In which year ANZUS alliance was formed between Australia, New Zeland, and the United States as a Treaty for Pacific Security ?",
     ["1957", "1955", "1953", "1951"], 4,
     "The ANZUS Treaty (Australia, New Zealand, United States Security Treaty) was signed in San Francisco on 1 September 1951.")
P2.q(72, "3421238956", TB,
     "Who wrote the book\n\"Engaging India: Diplomacy, Democracy and the Bomb\"?",
     ["C. Raja Mohan", "Jaswant Singh", "Strobe Talbott", "Fareed Zakaria"], 3,
     "Strobe Talbott's 'Engaging India: Diplomacy, Democracy, and the Bomb' (2004) recounts his post-Pokhran-II dialogue with Jaswant Singh.")
P2.q(73, "3421238957", IH,
     "Treaty of Westphalia was inked in :-",
     ["1648", "1649", "1643", "1641"], 1,
     "The Peace of Westphalia (treaties of Osnabruck and Munster), signed in 1648, ended the Thirty Years' War and is linked with the modern sovereign-state system.")
P2.q(74, "3421238958", EU,
     "In which year, the United Kingdom became the first country to leave the European Union?",
     ["2013", "2015", "2016", "2017"], 3,
     "The UK voted to leave the EU in the referendum of 23 June 2016 (formal exit on 31 January 2020); among the options the key takes 2016.")
P2.q(75, "3421238959", AM,
     "The notion of \"Containment of Communism\" was propounded by:",
     ["Susan Sirk", "Keneeth Waltz", "George F. Kenon", "Henri Kissinger"], 3,
     "George F. Kennan set out containment in the 1946 'Long Telegram' and the 1947 'X Article' ('The Sources of Soviet Conduct').")
P2.q(76, "3421238960", TB,
     "Who coined the term \"Femonationalism\"?",
     ["Ernest Gellner", "Sara Farris", "Ana Ballesteros Peiro", "John Austin"], 2,
     "Sara R. Farris coined 'femonationalism' (In the Name of Women's Rights, 2017) for the use of feminist themes by nationalist and anti-Islam campaigns.")
P2.q(77, "3421238961", CID,
     "Which of the following countries pulled out of its plan to join BRICS?",
     ["Argentina", "Iran", "Saudi Arabia", "Ethiopia"], 1,
     "Argentina was invited to join BRICS in 2023, but President Javier Milei formally declined membership in December 2023.")
P2.q(78, "3421238962", AM,
     "Which of the following country is not a member of Pacific Alliance?",
     ["Chile", "Colombia", "Mexico", "Brazil"], 4,
     "The Pacific Alliance (2011) consists of Chile, Colombia, Mexico and Peru; Brazil is not a member.")
P2.q(79, "3421238963", IRT,
     "Critical theory developed out of the works of:-",
     ["Chinese School", "Frankfurt School", "British School", "Austrian School"], 2,
     "Critical theory originated in the Frankfurt School (Horkheimer, Adorno, Marcuse, later Habermas) and entered IR through Cox and Linklater.")
P2.q(80, "3421238964", SEA,
     "Mekong- Ganga Cooperation was launched in 2000 through which declaration?",
     ["Vientiane Declaration", "Bangkok Declaration", "Hanoi Declaration", "Phnom Penh Declaration"], 1,
     "Mekong-Ganga Cooperation (India, Thailand, Myanmar, Cambodia, Laos, Vietnam) was launched by the Vientiane Declaration of November 2000.")
P2.q(81, "3421238965", AF,
     "In 1975, Mozambique became independent from:",
     ["Britain", "France", "Germany", "Portugal"], 4,
     "Mozambique won independence from Portugal on 25 June 1975, after the Carnation Revolution in Lisbon.")
P2.q(82, "3421238966", UN,
     "Who is associated with UNDP's 1993 Human Development Report?",
     ["Mahbub ul Haq", "Nelson Mandela", "Andrew Linklater", "Joseph Stiglitz"], 1,
     "Mahbub ul Haq founded the UNDP Human Development Report series in 1990 and directed the early reports, including that of 1993.")
P2.q(83, "3421238967", IH,
     "Which of the following countries defeated Russia in 1905?",
     ["China", "Turkey", "France", "Japan"], 4,
     "Japan defeated Russia in the Russo-Japanese War of 1904-05, which ended with the Treaty of Portsmouth in 1905.")
P2.q(84, "3421238968", SS,
     "Partial Test Ban Treaty was signed in the year:",
     ["1961", "1963", "1968", "1970"], 2,
     "The Partial Test Ban Treaty, banning nuclear tests in the atmosphere, outer space and under water, was signed in Moscow in August 1963.")
P2.q(85, "3421238969", TB,
     "Who wrote the book, \"Scientific Man vs Power Politics\"?",
     ["Michael Oakeshott", "Henry Kissinger", "Hans Margenthau", "A. T. Mahan"], 3,
     "'Scientific Man vs. Power Politics' (1946) is Hans J. Morgenthau's critique of liberal rationalism.")
P2.q(86, "3421238970", IRT,
     "'That approach to theorizing that derives from philosophy, history and law, and that is characterized by explicit reliance upon the exercise of judgement'.\nThe above statement is associated with:",
     ["Anthony Giddins", "Kenneth Waltz", "Thomas Hobbes", "Headley Bull"], 4,
     "Hedley Bull defined the classical approach in these terms in 'International Theory: The Case for a Classical Approach' (1966), during the second great debate.")
P2.q(87, "3421238971", SS,
     "Who withdrew from the Non- Proliferation Treaty (NPT) in 2003?",
     ["North Korea", "Iran", "India", "Pakistan"], 1,
     "North Korea announced its withdrawal from the NPT in January 2003, the only state to have done so.")
P2.q(88, "3421238972", TB,
     "\"If population grows unchecked, it will increase at a geometric rate, where as food resources will increase at an arithmatic rate\".\nwho said this?",
     ["Thomas Hobbes", "Adam Smith", "Charles Darwin", "Thomas Malthus"], 4,
     "Thomas Malthus advanced this proposition in 'An Essay on the Principle of Population' (1798).")
P2.q(89, "3421238973", UN,
     "Which article authorizes the UN Secretary General to bring to the attention of the Security Council any matter which in his opinion may threaten the maintenance of international peace and security?",
     ["Article 99", "Article 51", "Article 1", "Article 42"], 1,
     "Article 99 of the UN Charter gives the Secretary-General this power; Article 51 is self-defence and Article 42 is military enforcement.")
P2.q(90, "3421238974", UN,
     "2005 UN World Summit endorsed the idea of'-",
     ["Fight against Child Labour", "Responsibility to Protect", "Protect Rights of Displaced Persons",
      "Strengthen Rights of Refugees"], 2,
     "Paragraphs 138-139 of the 2005 World Summit Outcome Document endorsed the Responsibility to Protect against genocide, war crimes, ethnic cleansing and crimes against humanity.")
P2.q(91, "3421238975", IH,
     "Arrange the following in chronological order :\nChoose the most appropriate answers from the options given below:",
     ["E, B, A, C, D", "A, B, E, D, C", "E, C, D, B, A", "B, C, E, D, A"], 1,
     "Paris Peace Conference 1919 (E), USSR expelled from the League 1939 (B), Dumbarton Oaks 1944 (A), UN Charter signed 1945 (C), Soviet invasion of Czechoslovakia 1968 (D).",
     items=[["A", "Dumbarton Oaks Conference."], ["B", "Soviet Union expelled from the League of Nations."],
            ["C", "UN Charter signed in San Francisco."], ["D", "Soviet Union invasion of Czchoslovakia"],
            ["E", "Paris Peace Conference."]])
P2.q(92, "3421238976", EU,
     "Arrange the countries in the order of distance (near to far) from Russia:\n" + MA,
     ["A, B, C, D, E", "A, C, B, D, E", "A, E, C, B, D", "A, C, E, B, D"], 4,
     "Moving westwards and southwards from Russia: Ukraine (bordering), Romania, Serbia, Italy, then Spain: A, C, E, B, D.",
     items=[["A", "Ukraine"], ["B", "Italy"], ["C", "Romania"], ["D", "Spain"], ["E", "Serbia"]])
P2.q(93, "3421238977", IH,
     "Arrange following events in chronological order:\n" + MA,
     ["A, B, C, D, E", "B, C, A, D, E", "D, B, A, E, C", "A, D, B, E, C"], 3,
     "Truman Doctrine 1947 (D), first Soviet atomic test 1949 (B), Korean War 1950 (A), Soviet invasion of Afghanistan 1979 (E), German reunification 1990 (C).",
     items=[["A", "Korean war"], ["B", "Soviets tests atomic bomb ending US Nuclear monopoly."],
            ["C", "Germany reunified"], ["D", "Announcement of Truman Doctrine"],
            ["E", "Soviet Union invasion of Afghanistan."]])
P2.q(94, "3421238978", WA,
     "Arrange following in chronological orders:\n" + MA,
     ["B, E, D, C, A", "B, D, E, C, A", "B, D, E, A, C", "B, E, C, D, A"], 3,
     "Six Day War 1967 (B), Yom Kippur War 1973 (D), Madrid Peace Conference 1991 (E), Operation Protective Edge 2014 (A), Hamas attack on Israel October 2023 (C).",
     items=[["A", "Operation Protective Edge"], ["B", "Six Day War"],
            ["C", "Hamas attack Israel, kills 1200, takes 240 people as hostage."], ["D", "Yom Kippur War"],
            ["E", "Madrid Peace Conference"]])
P2.q(95, "3421238979", UN,
     "Arrange the following in chronological order:\n" + MA,
     ["A, B, D, C, E", "B, A, E, D, C", "E, A, B, C, D", "D, A, B, E, C"], 2,
     "Treaty of Rome 1957 (B), APEC 1989 (A), Mercosur 1991 (E), FTAA process launched 1994 (D), Brexit 2016-20 (C).",
     items=[["A", "Creation of Asia Pacific Economic Co-operation (APEC)"], ["B", "Treaty of Rome"], ["C", "Brexit"],
            ["D", "Free Trade Area of the Americas (FTAA)"], ["E", "Mercosur Agreement."]])
P2.q(96, "3421238980", SEA,
     "Arrange the incidents of conflicts between China and the Philippines in chronological order :\n" + MA,
     ["A, E, B, C, D", "A, C, B, E, D", "A, B, C, E, D", "A, B, E, C, D"], 4,
     "China's Law on the Territorial Sea 1992 (A), Philippines renames the area West Philippine Sea 2012 (B), arbitration filed January 2013 (E), 10-year Enhanced Defense Cooperation Agreement 2014 (C), Marcos Jr. in Washington May 2023 (D).",
     items=[["A", "China passed law on Territorial Sea."],
            ["B", "Philippines renamed South China Sea as West Philippines Sea."],
            ["C", "US- Philippines sign a New 10 year Defence Pact"],
            ["D", "Philippines President Ferdinand Marcos Junior visited Washington D.C."],
            ["E", "Philippines files UN arbitration over China's sovereignty claims to Spratly Island."]])
P2.q(97, "3421238981", CID,
     "Arrange sequence of events of war between Russia and Ukraine in reverse chronological order:\n" + MA,
     ["A, B, C, D, E", "A, C, B, D, E", "A, B, C, E, D", "A, D, C, B, E"], 4,
     "NTA dropped this question; the true reverse order is E, D, C, B, A (A, the February 2022 invasion, is the earliest event), but every option begins with A.",
     items=[["A", "Russia invaded Ukraine."],
            ["B", "US Congress passes Ukraine Democracy Defense Land Lease Act of 2022, signed by Joe Biden."],
            ["C", "US Department of Defence announced $ 3 Billion in additional security assistance for Ukraine under USAI."],
            ["D", "Department of Defence of US announced $ 2 billion aid to Ukraine on one year anniversary of the war."],
            ["E", "Secretary of Defense Lloyd J. Austin III addressed 23rd Ukraine Defense contact group."]])
P2.q(98, "3421238982", IH,
     "Arrange following in chronological order:-\n" + MA,
     ["A, E, B, C, D", "A, B, C, D, E", "A, C, B, D, E", "E, D, B, C, A"], 3,
     "Bhutto hanged 1979 (A), Karzai becomes President 2001-02 (C), Abe's first term 2006 (B), Trump President 2017 (D), Taliban return to power 2021 (E).",
     items=[["A", "Zulfikar Ali Bhutto hanged to death."], ["B", "Shinzo Abe became PM of Japan for the first time."],
            ["C", "Hamid Karzai became President of Afghanistan."], ["D", "Donald Trump became President of America."],
            ["E", "Taliban-2 came into power in Afghanistan"]])
P2.q(99, "3421238983", UN,
     "Arrange the refugees and stateless persons related Organisation/ Convention by UN in reverse chronological order:\n" + MA,
     ["A, B, C, D, E", "B, A, C, D, E", "A, C, E, D, B", "A, C, D, B, E"], 3,
     "Reverse order: 1967 Protocol (A), 1961 Statelessness Reduction Convention (C), 1954 Stateless Persons Convention (E), 1951 Refugee Convention (D), 1946 IRO Constitution (B).",
     items=[["A", "Protocol relating to Status of Refugees."], ["B", "Constitution of International Refugees Organisation."],
            ["C", "Convention on Reduction of Statelessness."], ["D", "Convention relating to Status of Refugees."],
            ["E", "Convention relating to Status of Stateless Persons."]])
P2.q(100, "3421238984", PT,
     "Arrange the friend or enemy in the rear side of a conquerer as a given in Arthashastra in (near to far) distance order:\n" + MA,
     ["A, B, C, D, E", "E, D, C, B, A", "A, C, B, D, E", "A, C, B, E, D"], 1,
     "In Kautilya's mandala, the conqueror's rear has, in order, the rear enemy (Parshnigraha), the rear friend (Aakranda), the enemy's ally (Parshnigrahasara) and the friend's ally (Aakrandasara), with the neutral (Udasina) beyond: A, B, C, D, E.",
     items=[["A", "Parsh nigraha"], ["B", "Aakranda"], ["C", "Parsh nigrah-asara"], ["D", "Akranda asara"], ["E", "Udasina"]])
P2.q(101, "3421238985", AM,
     "Arrange the USA Presidents in chronological order of their tenure:\n" + MA,
     ["A, B, C, D, E", "A, D, B, C, E", "A, C, B, D, E", "A, E, B, D, C"], 2,
     "Kennedy 1961-63 (A), Nixon 1969-74 (D), Reagan 1981-89 (B), Obama 2009-17 (C), Biden 2021-25 (E).",
     items=[["A", "John.F. Kennedy"], ["B", "Ronald Reagan"], ["C", "Barack Obama"], ["D", "Richard.M. Nixon"], ["E", "Joe Biden"]])
P2.q(102, "3421238986", PT,
     "Arrange political thinkers in reverse chronological order as per their life span:\n" + MA,
     ["B, E, A, C, D", "B, A, E, C, D", "B, E, C, A, D", "B, C, A, E, D"], 1,
     "J.S. Mill 1806-73 (B), Burke 1729-97 (E), Locke 1632-1704 (A), Machiavelli 1469-1527 (C), Aquinas 1225-74 (D).",
     items=[["A", "John Locke"], ["B", "John Stuart Mill"], ["C", "Niccolo Machiavelli"], ["D", "Thomas Acquinas"], ["E", "Edmond Burke"]])
P2.q(103, "3421238987", SEA,
     "Organise the events related to North Korea in chronological order:-\n" + MA,
     ["A, D, C, E, B", "A, C, D, E, B", "A, B, C, D, E", "A, E, C, D, B"], 1,
     "Kim Jong-il dies December 2011 (A), Leap Day deal unravels with the April 2012 satellite launch (D), UNSC sanctions resolution after the 2013 test (C), Ulchi Freedom Guardian 2013 (E), Xi's first visit June 2019 (B).",
     items=[["A", "North Korean leader Kim Jong- Il died and was succeeded by his son, Kim Jong- Un."],
            ["B", "Chinese President Xi's first visit to North Korea as Chinese leader for fifth Xi- Kim Summit, Pyongyang."],
            ["C", "UNSC adopts resolution 2014 condemning North Korean nuclear test and expands sanction."],
            ["D", "Leap Day Agreement begins to unravel as North Korea launches Earth Observation Satellite."],
            ["E", "US and South Korea militaries hold combined Ulchi freedom Guardian Excercise."]])
P2.q(104, "3421238988", IH,
     "Arrange the wars in reverse chronological order:\n" + MA,
     ["E, A, B, C, D", "E, B, C, A, D", "E, A, C, B, D", "E, C, A, B, D"], 4,
     "Persian Gulf War 1990-91 (E), Argentina's Dirty War 1976-83 (C), Algerian War 1954-62 (A), Korean War 1950-53 (B), Russo-Japanese War 1904-05 (D).",
     items=[["A", "Algerian war"], ["B", "Korean war"], ["C", "Dirty war"], ["D", "Russo- Japanese war"], ["E", "Persian Gulf War"]])
P2.q(105, "3421238989", CID,
     "Arrange the events related to environment in reverse chronological order:\n" + MA,
     ["E, D, C, B, A", "A, B, D, C, E", "A, B, C, D, E", "A, C, B, D, E"], 3,
     "Greta Thunberg's school strike 2018 (A), Paris Agreement in force 2016 (B), Great Pacific Garbage Patch identified and mapped from 1997 (C), Antarctic ozone hole discovered 1985 (D), first Earth Day 1970 (E).",
     items=[["A", "Greta Thunberg ushers into a new generation of activism."],
            ["B", "Paris Agreement to combat climate change goes into effect."],
            ["C", "The great Pacific garbage is mapped."], ["D", "Antarctic ozone hole is discovered."],
            ["E", "First Earth Day celebrated"]])
P2.q(106, "3421238990", TB,
     "Identify correct statements:-\n" + MA,
     ["B, C, D, E only", "A, B, D, E only", "A, B, C, D only", "A, B, C, D, E"], 3,
     "Tickner is a feminist IR theorist, Said wrote Orientalism, Wallerstein pioneered world-systems theory and Beck wrote Risk Society. 'Pakistan: Nationalism without a Nation' was edited by Christophe Jaffrelot, not Benedict Anderson. So A, B, C, D.",
     items=[["A", "J. Ann Tickner is the feminist international relations theorist."],
            ["B", "'Edward Said' advocated the notion of 'orientalism'"],
            ["C", "Immanuel Wallerstein is the pioneer of World System Theory."],
            ["D", "Ulrich Beck examined the perils of globalisation in the book 'The Risk Society'."],
            ["E", "Benedict Anderson's book is 'Pakistan: A Nation without Nationalism'"]])
P2.q(107, "3421238991", IH,
     "Find out the correct statements from the following:\n" + MA,
     ["A, B, D, E only", "A, D, E only", "A, C, B only", "A, B, C, D, E"], 2,
     "The 1917 Russian Revolution created the first communist state and the USSR tested its bomb in 1949. Mao's collectivisation was in the 1950s and Mao (not Lenin) led the 1934 Long March. The key accepts the Nuremberg trials as 1946 (they opened in November 1945 and gave judgment in 1946), so A, D, E.",
     items=[["A", "Russian revolution created world's first communist state."],
            ["B", "Mao Zedong forced collectivization in 1920."], ["C", "Lenin began the Long March in 1934."],
            ["D", "Nuremberg trials began in 1946."], ["E", "USSR exploded the nuclear bomb in 1949."]])
P2.q(108, "3421238992", TB,
     "Find out the correct statements from the following:\n" + MA,
     ["B, C, D, E only", "A, C, D, E only", "A, B, C, D only", "A, B, C, D, E"], 3,
     "Sun Tzu wrote The Art of War, Machiavelli saw human nature as selfish, Hobbes grounds obligation in Leviathan and Kant's theory is moral. 'The Twenty Years' Crisis' is by E.H. Carr, not Morgenthau. So A, B, C, D.",
     items=[["A", "Sun Tzu is the author of the book 'The Art of War'"],
            ["B", "N. Machiavelli believed that human nature is characterized by selfishness and greed."],
            ["C", "J. Hobbes discussed the grounds of political obligation in Leviathan."],
            ["D", "I Kant's theory was based on morality."],
            ["E", "H.J. Morgenthau wrote the book 'The Twenty Year's Crisis, 1919-1939'"]])
P2.q(109, "3421238993", WA,
     "Consider the following statements and choose the correct answer:\n" + MA,
     ["A, B, C only", "B, D, E only", "B, C, E only", "A, B, C, E only"], 3,
     "Israel was declared in 1948, not 1958, and Al Jazeera was founded in Qatar in 1996, not by bin Laden. The Camp David Accords led to the 1979 peace treaty, the 1956 Suez Crisis saw Israel invade Sinai, and Chomsky criticises mass media and US foreign policy. So B, C, E.",
     items=[["A", "Declaration of the State of Israel in 1958."],
            ["B", "The Camp David Accords of 1978-79 led to the 1979 Israel- Egypt Peace Treaty."],
            ["C", "The Suez Crises of 1956 led to Israeli invasion of the Sinai peninsula."],
            ["D", "Al Jazeera was founded by Osama-bin-Laden in Afghanistan."],
            ["E", "Noam Chomsky was the radical critique of mass media and US Foreign Policy"]])
P2.q(110, "3421238994", TB,
     "Identify the correct statements :-\n" + MA,
     ["A, B, C, D, E", "B, C, D, E only", "A, C, D only", "A, B, D only"], 2,
     "'The End of History and the Last Man' is by Francis Fukuyama, so A is wrong. Huntington wrote 'Political Order in Changing Societies', Nye coined soft and smart power, Strange wrote Casino Capitalism and Mad Money, and Khomeini became Supreme Leader in 1979: B, C, D, E.",
     items=[["A", "Samuel Huntington wrote the book 'The End of History and the Last Man'."],
            ["B", "Huntington has also written the book 'Political Order in Changing Society.'"],
            ["C", "Joseph S. Nye supported the idea of soft power and smart power."],
            ["D", "Susan Strange examined the instability and volatility of market- based economies in 'Casino Capitalism' and 'Mad Money'"],
            ["E", "Ayatollah Khomeini became Iran's supreme leader in 1979."]])
P2.q(111, "3421238995", EU,
     "Choose the correct statements regarding NATO:\n" + MA,
     ["A, C only", "A, B, C only", "A, B, C, D only", "A, B, C, D, E"], 1,
     "NATO was formed in 1949 and aims to safeguard members' freedom and security by political and military means. Its decisions are taken by consensus, it is not an economic organisation, and Russia has never been a member: A, C.",
     items=[["A", "NATO was formed in 1949."], ["B", "All NATO decesions are taken on the basis of majority."],
            ["C", "NATO aims to safeguard the freedom and security of its member countries by political or military means."],
            ["D", "NATO is world's premier military and economic organisation."],
            ["E", "Russia became the member of NATO in 2022."]])
P2.q(112, "3421238996", TB,
     "Find out the correct statements:\n" + MA,
     ["A, B, D only", "B, C, D, E only", "A, B, C, E only", "C, D, E only"], 3,
     "Walzer wrote on just war and defended humanitarian intervention, Gandhi protested discrimination in South Africa and India, Oppenheimer is called father of the atomic bomb, and Sachs advocates sustainable development. 'The Republic' is Plato's, not Grotius's. So A, B, C, E.",
     items=[["A", "Michael Walzer developed a 'Just War' theory and defended humanitarian intervention."],
            ["B", "Mahatma Gandhi organised protests against discrimination in South Africa and India."],
            ["C", "J. Robert Oppenheimer is often called the Father of the Atomic Bomb."],
            ["D", "Hugo Grotius wrote the book 'The Republic'"],
            ["E", "Jeffery Sachs is the advocate of sustainable development."]])
P2.q(113, "3421238997", EU,
     "Find out the correct statements regarding European Integration:\n" + MA,
     ["A, C, D, E only", "B, C, D only", "A, B, D only", "C, D, E only"], 3,
     "The European Council sits in Brussels, the Court of Justice in Luxembourg and the ECB in Frankfurt. Parliament's seat is Strasbourg, not Paris, and the Brexit vote was in 2016, not 2010: A, B, D.",
     items=[["A", "European Council is located in Brussels."], ["B", "EU Court of Justice is situated in Luxembourg."],
            ["C", "European Parliament is situated in Paris."], ["D", "European Central Bank is situated in Frankfurt."],
            ["E", "British electorate voted to leave European Union in 2010."]])
P2.q(114, "3421238998", CID,
     "Consider the following statements regarding Environment:\n" + MA,
     ["A, D, E only", "B, C, D, E only", "A, B, C, E only", "A, C, D only"], 4,
     "Bhopal was 1984, MARPOL 1973 and UNCLOS 1982. The Torrey Canyon spill was in 1967 and Chernobyl in 1986: A, C, D.",
     items=[["A", "Bhopal chemical plant disaster-1984"], ["B", "Torrey canyon oil tanker disaster- 1997."],
            ["C", "MARPOL Convention on oil pollution from ships- 1973."], ["D", "UN Law of the Sea Convention- 1982."],
            ["E", "Chernobyl nuclear disaster- 1996."]])
P2.q(115, "3421238999", UN,
     "Identify the correct answers from the following statements on Human Rights:\n" + MA,
     ["A, B, D only", "A, C, D, E only", "A, B, E only", "A, B, C, D, E"], 2,
     "The Charter was signed on 26 June 1945, ICESCR entered into force in January 1976, the Human Rights Council was created in 2006 and South Africa's TRC dealt with gross violations. The UDHR was adopted on 10 December 1948, not 1958: A, C, D, E.",
     items=[["A", "The Charter of United Nations was adopted on June 26, 1945."],
            ["B", "Universal Declaration of Human Rights was adopted by UN General Assembly on 10 December 1958."],
            ["C", "International Convenant on Economic, Social and Cultural Rights entered into force in 1976."],
            ["D", "Human Rights Council was established in 2006."],
            ["E", "Truth and Reconciliation Commission in South Africa was made to deal with the gross violation of Human Rights."]])
P2.q(116, "3421239000", UN,
     "Identify the correct answers from the following Conventions/Covenants:\n" + MA,
     ["A, B, C, D only", "A, B, C only", "A, D, B only", "A, D, E only"], 4,
     "ICCPR was adopted on 16 December 1966, the CRC in 1989 and the CRPD in 2006. CERD was adopted in 1965 and CEDAW in 1979: A, D, E.",
     items=[["A", "International Covenant on Civil and Political Rights was adopted on 16 December 1966."],
            ["B", "International Convention on the Elimination of All Forms of Racial Discrimination was adopted in 1945."],
            ["C", "Convention on the Elimination of All Forms of Descrimination against Women was adopted in 1879."],
            ["D", "Conventions on the Rights of the Child was adopted in 1989."],
            ["E", "Convention on the Rights of Persons with Disabilities was adopted in 2006."]])
P2.q(117, "3421239001", UN,
     "Choose the correct answers from the following statements:\n" + MA,
     ["A, B, C only", "A, B, C, D only", "A, B, D, E only", "A, B, C, D, E"], 1,
     "The Montevideo Treaty on Political Asylum and Refuge dates from 1939, the Refugee Convention from 1951 and the Guiding Principles on Internal Displacement from 1998. The SDGs were adopted in 2015 and the MDGs set out in 2000: A, B, C.",
     items=[["A", "Montevideo Convention on Political Asylum and Refugee was adopted in 1939."],
            ["B", "Convention related to the Status of Refugees was adopted in 1951."],
            ["C", "UN adopted guiding principles on internal displacement in 1998."],
            ["D", "UN General Assembly adopted Sustainable Development Goals in 2005."],
            ["E", "Millennium Development Goals were set out in 1990."]])
P2.q(118, "3421239002", UN,
     "Choose the correct answers from the following on global finance:\n" + MA,
     ["A, B, D, E only", "A, B, E only", "A, B, C only", "A, B, C, D, E"], 3,
     "MFN is in GATT Article I, India granted Pakistan MFN in 1996 and Bretton Woods met in 1944. The WTO replaced GATT in 1995, and the Communist Manifesto is by Marx and Engels: A, B, C.",
     items=[["A", "The Most Favoured Nation (MFN) principle is formally laid down in GATT Article 1."],
            ["B", "India gave MFN status to Pakistan in 1996."], ["C", "Bretton Woods Conference was organised in 1944."],
            ["D", "In place of GATT, WTO was established in 2005."],
            ["E", "Karl Marx and John M Keynes jointly wrote the \"Communist Manifesto.\""]])
P2.q(119, "3421239003", EU,
     "Consider the following statements about regionalism in international affairs and choose the correct answers:\nChoose the most appropriate answers from the options given below:",
     ["B, C, D, E only", "C, D, E only", "A, B, C, D only", "A, B, C, D, E"], 2,
     "The CIS was created in 1991 and the Baltic states never joined it. Georgia announced its withdrawal in 2008 after the war with Russia, India and Pakistan became full SCO members in 2017 and the BRI was unveiled in 2013: C, D, E.",
     items=[["A", "Commonwealth of Independent States (CIS) was created in 1981."],
            ["B", "Estonia, Latvia and Lithuania joined CIS in 1991."],
            ["C", "Georgia withdrew from CIS in 2008 following conflict with Russia."],
            ["D", "India and Pakistan became full members of Shanghai Cooperation Organisation in 2017."],
            ["E", "In 2013, China unveiled its Belt and Road Initiative."]])
P2.q(120, "3421239004", UN,
     "Consider the following facts about formation of Regional Organisations and choose the correct answers:\n" + MA,
     ["A, B, C only", "B, C, D, E only", "B, D, E only", "A, C, D, E only"], 4,
     "ASEAN 1967, SAARC 1985, Arab Maghreb Union 1989 and OAU 1963 are correct; APEC was formed in 1989, not 1979: A, C, D, E.",
     items=[["A", "ASEAN was formed in 1967."], ["B", "APEC was formed in 1979"], ["C", "SAARC was formed in 1985."],
            ["D", "Arab Maghreb Union came into being in 1989."], ["E", "Organisation of Africa Unity created in 1963."]])
P2.q(121, "3421239005", UN,
     "Consider the following statements regarding United Nations Security Council:\n" + MA,
     ["A, B, C, D only", "A, C, E only", "C, D, E only", "A, B, C, D, E"], 3,
     "The General Assembly is the deliberative, not executive, organ, and the Council went from 11 to 15 members in 1965. India seeks permanent membership, Resolution 2758 (1971) seated the PRC, and the Holy See and Palestine are the two non-member observer states: C, D, E.",
     items=[["A", "UN General Assembly is the main executive body of the United Nations."],
            ["B", "UN Security Council was enlarged from 11 to 15 in 1975."],
            ["C", "India claims for permanent membership of the Security Council."],
            ["D", "General Assembly resolution 2758 of October 1971 is related to China."],
            ["E", "There are two permanent non- member observer states at the UN: The Holy See and Palestine."]])
P2.q(122, "3421239006", UN,
     "Choose the correct statements:\nChoose the most appropriate answers from the options given below:",
     ["A, B, C only", "A, D, E only", "C, D, E only", "B, C, D, E only"], 2,
     "The AIIB began operations in January 2016, South Sudan became the 193rd UN member in 2011, and ECOWAS is the Economic Community of West African States. China (not the USA) founded the AIIB, and the ILO dates from 1919: A, D, E.",
     items=[["A", "Asian Infrastructure Investment Bank (AIIB) was established in 2016."],
            ["B", "AIIB was established by USA but opposed by China."],
            ["C", "International Labour Organisation was established in 1929."],
            ["D", "South Sudan became 193rd UN member in 2011."],
            ["E", "ECOWAS is the Economic Community of West African States."]])
P2.q(123, "3421239007", SS,
     "Consider the following contributions of the strategic thinkers and find out the correct answers.\n" + MA,
     ["A, C, D, E only", "A, D, E only", "A, C, E only", "A, B, C, D only"], 2,
     "Clausewitz wrote On War, Mackinder wrote 'The Geographical Pivot of History' (1904) and Kissinger wrote 'Ending the Vietnam War' (2003). The Prince is Machiavelli's, and The Influence of Sea Power upon History is Mahan's: A, D, E.",
     items=[["A", "Carl Von Clausewitz wrote the book 'On War'."], ["B", "Kautilya wrote the book 'The Prince'."],
            ["C", "Antonio Jomini has written the book 'The Influence of Sea Power Upon History'."],
            ["D", "Halford Mackinder wrote the book 'Geographical Pivot of History'."],
            ["E", "H. Kissinger wrote the book 'Ending the Vietnam War'."]])
P2.q(124, "3421239008", SA,
     "Choose the incorect statements from the below:-\n" + MA,
     ["A, B, C only", "A, B only", "B, C, D, E only", "A, B, C, D, E"], 2,
     "Benazir Bhutto was assassinated in December 2007, and Zardari became President, not Prime Minister, in 2008, so A and B are incorrect. Bilawal chairs the PPP, Gilani became Senate Chairman in 2024 and Hina Rabbani Khar is an MNA.",
     items=[["A", "Benazir Bhutto was assassinated in July 2009."],
            ["B", "Asif Ali Zardari became Prime Minister of Pakistan in 2008."],
            ["C", "Bilawal Bhutto Zardari is the Chairman of Pakistan Peoples Party."],
            ["D", "Yusuf Reza Gillani is the Chairman of Pakistani Senate."],
            ["E", "Hina Rabbani Khar is the member of Pakistan's National Assembly."]])
P2.q(125, "3421239009", SS,
     "Choose the incorrect statements related to strategic doctrines:\n" + MA,
     ["A, B, C only", "A, D, E only", "B, C, D, E only", "A, B, C, D, E"], 3,
     "Massive retaliation was indeed Eisenhower/Dulles policy, so A is correct. Japan never had a MAD policy, SDI was Reagan's 1983 proposal, deterrence is not a sustainable-development concept and Japan beat Russia in 1905: B, C, D, E are incorrect.",
     items=[["A", "Eisenhower Administration developed the Concept of Massive Retaliation."],
            ["B", "Japan used the mutual assured destruction policy."],
            ["C", "Strategic Defence Initiative was first proposed by President George Bush in 1983."],
            ["D", "Concept of Deterrence is used in Sustainable Development"], ["E", "Japan defeated Russia in 1910"]])
P2.q(126, "3421239010", TB,
     ML + "\n" + CH, ["A-I, B-III, C-II, D-IV", "A-III, B-IV, C-I, D-II", "A-II, B-I, C-IV, D-III", "A-IV, B-II, C-I, D-III"], 3,
     "Huntington wrote The Third Wave, Heywood wrote Politics, Mahbub ul Haq wrote The Poverty Curtain and Ramesh Thakur wrote the UN, peace and security book: A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Author)", "List-II (Book)"],
            "left": ["Samuel P Huntington", "Andrew Heywood", "Mahbubul Haq", "Ramesh Thakur"],
            "right": ["Politics", "Third Wave Democratisation in the Late Twentieth Century",
                      "The United Nations, Peace and Security for Collective Security to the Responsibility to Protect",
                      "The Poverty Curtain"]})
P2.q(127, "3421239011", IH,
     ML + "\n" + CH, ["A-III, B-II, C-I, D-IV", "A-II, B-I, C-IV, D-III", "A-IV, B-III, C-II, D-I", "A-I, B-III, C-II, D-IV"], 2,
     "FDR was elected in 1932, Stalin began forced collectivisation in 1929, the Boxer Rebellion was 1900-01 and Pearl Harbor was attacked in 1941: A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (World history events)", "List-II (Year)"],
            "left": ["F. D. Roosevelt elected U.S President", "Stalin begun forced collectivization in Soviet Union",
                     "Boxer Rebellion in China", "Japanese attack on Pearl Harbour"],
            "right": ["1929", "1932", "1941", "1900-1901"]})
P2.q(128, "3421239012", IH,
     ML + "\n" + CH, ["A-II, B-I, C-IV, D-III", "A-I, B-II, C-IV, D-III", "A-III, B-I, C-II, D-IV", "A-IV, B-II, C-I, D-III"], 1,
     "Gagarin flew in 1961, the USSR collapsed in 1991, the Soviets invaded Czechoslovakia in 1968 and the PRC took China's UN seat in 1971: A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Cold War Events)", "List-II (Year)"],
            "left": ["Yuri Gagrin first man in Space", "Collapse of the Soviet Union", "Soviet invasion of Czechslovakia",
                     "Communist China joined the United Nations"],
            "right": ["1991", "1961", "1971", "1968"]})
P2.q(129, "3421239013", UN,
     ML + "\n" + CH, ["A-I, B-II, C-IV, D-III", "A-III, B-II, C-I, D-IV", "A-II, B-I, C-IV, D-III", "A-IV, B-III, C-I, D-II"], 3,
     "Somalia 1992 (UNITAF), Rwanda 1994 (Operation Turquoise), East Timor 1999 (INTERFET) and Sierra Leone 2000 (British intervention): A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Humanitarian Intervention)", "List-II (Year)"],
            "left": ["Somalia", "Rwanda", "East Timor", "Sierra Leone"],
            "right": ["1994", "1992", "2000", "1999"]})
P2.q(130, "3421239014", IH,
     ML + "\n" + CH, ["A-I, B-III, C-IV, D-II", "A-IV, B-I, C-II, D-III", "A-II, B-III, C-I, D-IV", "A-II, B-III, C-IV, D-I"], 2,
     "Versailles was 1919, Mussolini's March on Rome 1922, the invasion of Abyssinia 1935 and the remilitarisation of the Rhineland 1936: A-IV, B-I, C-II, D-III.",
     lists={"heads": ["List-I (Events)", "List-II (Year)"],
            "left": ["Treaty of Versailles", "Mussolini seized power in Italy", "Italy invaded Abyssinia",
                     "Germany reoccupied the Rhineland"],
            "right": ["1922", "1935", "1936", "1919"]})
P2.q(131, "3421239015", CID,
     ML + "\n" + CH, ["A-II, B-IV, C-I, D-III", "A-I, B-II, C-III, D-IV", "A-III, B-I, C-IV, D-II", "A-IV, B-III, C-II, D-I"], 1,
     "The Libyan civil war began in 2011, the Kosovo war was 1999, Myanmar's military coup was in 2021 and Russia invaded Georgia in 2008: A-II, B-IV, C-I, D-III.",
     lists={"heads": ["List-I (Events)", "List-II (Year)"],
            "left": ["Libyan Civil War", "Kosovo war", "Recent military Revolt in Myanmar", "Russia invaded Georgia"],
            "right": ["2021", "2011", "2008", "1999"]})
P2.q(132, "3421239016", TB,
     ML + "\n" + CH, ["A-I, B-III, C-IV, D-II", "A-III, B-IV, C-I, D-II", "A-IV, B-II, C-III, D-I", "A-II, B-I, C-IV, D-III"], 4,
     "Lasswell wrote Politics: Who Gets What, When, How, Mann wrote The Sources of Social Power, Carmichael and Hamilton wrote Black Power, and Nye wrote Understanding International Conflicts: A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Author)", "List-II (Book)"],
            "left": ["Herold Lasswell", "Michael Mann", "Stokely Carmichel and Charles V. Hamilton", "Joseph. S. Nye"],
            "right": ["The Sources of Social Power", "Politics Who Gets What, When, How",
                      "Understanding International Conflict", "Black Power, The Politics of Liberation in America"]})
P2.q(133, "3421239017", SA,
     ML + "\n" + CH, ["A-II, B-I, C-IV, D-III", "A-I, B-III, C-II, D-IV", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II"], 1,
     "SAARC years: 1990 Girl Child, 1991 Shelter, 1993 Disabled Persons, 1995 Poverty Eradication: A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Designated SAARC Agenda)", "List-II (Year)"],
            "left": ["SAARC year of Girl Child", "SAARC year of Shelter", "SAARC year of Disabled Persons",
                     "SAARC year of Poverty Eradication"],
            "right": ["1991", "1990", "1995", "1993"]})
P2.q(134, "3421239018", SS,
     ML + "\n" + CH, ["A-I, B-III, C-II, D-IV", "A-III, B-I, C-II, D-IV", "A-IV, B-I, C-III, D-II", "A-II, B-I, C-IV, D-III"], 4,
     "The Durand Line is the Pakistan-Afghanistan border, the Radcliffe Line India-Pakistan, the 38th parallel divides the Koreas, and the key pairs the 31st parallel with Iran-Iraq: A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Border)", "List-II (Countries)"],
            "left": ["Durand Line", "Redcliffe Line", "38th Parallel", "31st Parallel"],
            "right": ["India- Pakistan", "Pakistan- Afghanistan", "Iran and Iraq", "North Korea -South Korea"]})
P2.q(135, "3421239019", SS,
     ML + "\n" + CH, ["A-III, B-I, C-II, D-IV", "A-II, B-I, C-III, D-IV", "A-I, B-IV, C-II, D-III", "A-IV, B-I, C-III, D-II"], 2,
     "Madrid train bombings 2004, Bali bombings 2002, Indian Parliament attack 2001 and Peshawar Army Public School attack 2014: A-II, B-I, C-III, D-IV.",
     lists={"heads": ["List-I (Terror Attacks)", "List-II (Location / Target)"],
            "left": ["Madrid Attack", "Bali Attack", "Indian Parliament Attack", "Army School attack in Peshawar"],
            "right": ["2002", "2004", "2001", "2014"]})
P2.q(136, "3421239020", UN,
     ML + "\n" + CH, ["A-III, B-I, C-II, D-IV", "A-I, B-II, C-IV, D-III", "A-II, B-III, C-IV, D-I", "A-IV, B-III, C-I, D-II"], 1,
     "The Genocide Convention entered into force in 1951, the Declaration on Torture was adopted in 1975, the Vienna human rights conference was in 1993, and the Refugee Convention entered into force in 1954: A-III, B-I, C-II, D-IV.",
     lists={"heads": ["List-I (Global Human Rights Convention)", "List-II (Year of Enactment)"],
            "left": ["Genocide Convention", "Declaration on Torture", "Vienna Convention on Human Rights",
                     "Convention Relating to the Status of Refugees"],
            "right": ["1975", "1993", "1951", "1954"]})
P2.q(137, "3421239021", CID,
     ML + "\n" + CH, ["A-I, B-III, C-II, D-IV", "A-II, B-I, C-III, D-IV", "A-II, B-I, C-IV, D-III", "A-IV, B-II, C-III, D-I"], 3,
     "Zardari is President of Pakistan, Macron President of France, Meloni Prime Minister of Italy and Sanchez Prime Minister of Spain: A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (President / Prime Minister)", "List-II (Country)"],
            "left": ["Asif Ali Zardari", "Immanuel Macron", "Georgia Meloni", "Pedro Sanchez"],
            "right": ["France", "Pakistan", "Spain", "Italy"]})
P2.q(138, "3421239022", SS,
     ML + "\n" + CH, ["A-I, B-IV, C-II, D-III", "A-II, B-I, C-IV, D-III", "A-II, B-I, C-III, D-IV", "A-IV, B-II, C-III, D-I"], 3,
     "India-China war 1962, Sino-Vietnamese war 1979, Sino-Soviet border clashes 1969 and the Falklands War 1982: A-II, B-I, C-III, D-IV.",
     lists={"heads": ["List-I (War)", "List-II (Years)"],
            "left": ["India- China War", "Vietnam- China War", "Soviet Union- China war", "Argentina-United Kingdom War"],
            "right": ["1979", "1962", "1969", "1982"]})
P2.q(139, "3421239023", IH,
     ML + "\n" + CH, ["A-II, B-I, C-IV, D-III", "A-III, B-I, C-IV, D-II", "A-IV, B-III, C-II, D-I", "A-I, B-III, C-IV, D-II"], 1,
     "Cuban Missile Crisis 1962, Greek Civil War 1946-49, Paraguayan Civil War 1947 and Costa Rican Civil War 1948: A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Cold war events)", "List-II (Year)"],
            "left": ["Cuban Missile Crisis", "Greek Civil War", "Paraguayan Civil War", "Costa Rican Civil War"],
            "right": ["1946-1949", "1962", "1948", "1947"]})
P2.q(140, "3421239024", UN,
     ML + "\n" + CH, ["A-I, B-III, C-IV, D-II", "A-III, B-IV, C-II, D-I", "A-IV, B-I, C-III, D-II", "A-II, B-I, C-IV, D-III"], 4,
     "African Union 2002, NAFTA 1994, BIMSTEC 1997 and APEC 1989: A-II, B-I, C-IV, D-III.",
     lists={"heads": ["List-I (Regional Organisation)", "List-II (Founded)"],
            "left": ["African Union", "North American Free Trade Agreement",
                     "Bay of Bengal Initiative for Multi-Sectoral Technical and Economic Cooperation",
                     "Asia- Pacific Economic Cooperation"],
            "right": ["1994", "2002", "1989", "1997"]})

P2.q(141, "3421239026", CPA,
     "The state of India came into existence between:-",
     ["Granting of Independence and first Lok Sabha election", "Identifying Independence Day and Republic day",
      "Adoption of federal constitution and first Lok Sabha election",
      "Granting of independence and adoption of its federal constitution"], 4,
     "The passage says the state of India came into existence between the granting of independence in 1947 and the adoption of its federal constitution in 1949.",
     group="g3")
P2.q(142, "3421239027", CPA,
     "Who was appointed by UK between 1947 and 1950 to exercise supervision?",
     ["Prime Minister", "Governor General", "Defence Minister", "President"], 2,
     "The passage says a UK-appointed Governor General continued to exercise supervision during this period.",
     group="g3")
P2.q(143, "3421239028", CPA,
     "The American Declaration of Independence in 1776 intiated a process through which:-",
     ["USA achieved statehood", "USA achieved guaranteed security", "USA achieved world dominanace",
      "USA achieved welfare status of the Americans"], 1,
     "The passage says the 1776 Declaration began the process through which the USA achieved statehood, completed with ratification of the constitution in 1789.",
     group="g3")
P2.q(144, "3421239029", CPA,
     "The need of empowerment also applies to:",
     ["Sub national and super national bodies", "Supra national bodies and Super national bodies.",
      "Sub national and super national bodies", "Sub national and superior national bodies"], 1,
     "The passage says empowerment also applies to subnational and super national bodies. Options 1 and 3 are printed identically, so the key accepts both.",
     group="g3")
P2.q(145, "3421239030", CPA,
     "Which Treaty does not have constitutional effect?",
     ["Treaty of Lisbon", "Treaty of Paris", "Treaty of Rome", "Treaty of European Union"], 2,
     "The passage lists the Treaty of Rome, the Single European Act, the Treaty on European Union and the Treaty of Lisbon as having constitutional effect; the Treaty of Paris is not among them.",
     group="g3")
P2.q(146, "3421239032", PT,
     "The King shall conduct integrity test based on:-",
     ["Dharma, Artha, Kama, Moksha", "Dharma, Rajya, Kama, Fear", "Dharma, Artha, Kama, Fear",
      "Dharma, Heenrajya, Kama, Artha"], 3,
     "The passage (from Kautilya's Arthashastra) names four tests of integrity: Dharma, Artha, Kama and Fear.",
     group="g4")
P2.q(147, "3421239033", PT,
     "Minister who proves pure by Kama shall be appointed as:-",
     ["Controller of recreation inside and outside the Palace", "Recreation for Queen and Princes", "Chancellor",
      "Judicial and law and order posts"], 1,
     "Ministers proved pure by the Kama test are made controllers of recreation inside and outside the palace.",
     group="g4")
P2.q(148, "3421239034", PT,
     "Minister who proves pure by Dharma test, shall be apointed as:-",
     ["Treasurer", "Judicial and Law and order posts", "Recreation", "Forests"], 2,
     "Those proved pure by the Dharma test are appointed to judicial and law-and-order posts.",
     group="g4")
P2.q(149, "3421239035", PT,
     "Minister who succeeds in all tests shall be appointed as:-",
     ["Chancellor", "Councillor", "Forests", "Treasurer"], 2,
     "Those who succeed in every test are appointed to the highest office of councillor.",
     group="g4")
P2.q(150, "3421239036", PT,
     "Under what circumstances the king shall make himself or his Queen the target of ascertaining the probity of a minister?",
     ["Under special circumstances", "Under no circumstances", "Only at time at selection of Councillor",
      "At the time of appointment of Treasurer."], 2,
     "The passage states that the King under no circumstances shall make himself or the queen the target of ascertaining a minister's probity.",
     group="g4")
