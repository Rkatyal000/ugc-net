"""UGC-NET December 2021 & June 2022 (merged cycle) · 2022-07-09 · Shift 1 — real UGC-NET Politics incl. IR (090) paper, transcribed verbatim."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyqformat import PYQPaper

META = {"exam": "UGC-NET December 2021 & June 2022 (merged cycle)", "date": "2022-07-09", "shift": "Shift 1",
        "source_pdf": "90_politics_ir_jul_2022_qp_sh1.pdf", "key": "data/pyq/pyq-2022-07-09.key.json"}
P1 = PYQPaper("paper1")
P2 = PYQPaper("paper2")

SC = "Choose the correct answer from the options given below :"
SM = "Choose the most appropriate answer from the options given below :"
SI_STEM = "Given below are two statements :"
SI_C = ["Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect",
        "Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct"]
SI_T = ["Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
        "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"]
AR1_STEM = "Given below are two statements : One is labelled as Assertion (A) and the other is labelled as Reason (R) :"
AR2_STEM = "Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R"
AR2 = ["Both (A) and (R) are correct and R is the correct explanation of A",
       "Both (A) and (R) are correct but R is NOT the correct explanation of A",
       "(A) is correct but (R) is not correct", "(A) is not correct but (R) is correct"]
MATCH = "Match List I with List II\n" + "Choose the correct answer from the options given below:"


def L(*texts):
    return [[chr(65 + i), t] for i, t in enumerate(texts)]


GROUPS1 = {
    "g1": {"title": "Consider the following table that embodies details about the percentage distribution of population of five states A-E on the basis of poverty line and gender. In accordance with the data in the table, answer the questions 1-5:",
           "text": "State-wise Distribution of Population",
           "table": {"headers": ["State", "Percentage (%) of Population Below Poverty Line",
                                 "Below Poverty Line M : F", "Above Poverty Line M : F"],
                     "rows": [["A", "35", "5 : 6", "6 : 7"], ["B", "25", "3 : 5", "4 : 5"], ["C", "24", "1 : 2", "2 : 3"],
                              ["D", "19", "3 : 2", "5 : 3"], ["E", "15", "5 : 3", "3 : 2"]]}},
    "g35": {"title": "Spreadsheet (Question 35)",
            "table": {"headers": ["", "A", "B", "C"],
                      "rows": [["1", "Lunch Cost (Rs.)", "Dinner Cost (Rs.)", "Total Cost (Rs.)"], ["2", "15", "27", "42"],
                               ["3", "23", "35", "58"], ["4", "10", "35", "45"]]}},
    "g2": {"title": "Read the following passage and answer the questions :",
           "text": (
               "An essential function of hegemony involves convincing people to support the existence of a social system that "
               "does not support them in return. Marginalised groups do not often protest or revolt against ideologies that "
               "overwhelmingly support privileged groups because, on some level, they consent to being dominated. This statement "
               "prompts an immediate question: Why would anyone consent to such an arrangement? While dominant ideologies may "
               "reflect the desires and interests of socially powerful groups, for these ideologies to remain dormant or hegemonic, "
               "they must also feature an additional promise. It is in the best interest of the marginalized groups to accept these "
               "beliefs as well. Put another way, members of socially powerful groups act to have their world view accepted as the "
               "universal way of thinking, and members outside these groups come to accept some of these ideologies because they "
               "appear beneficial in some way. This is referred to as a process of spontaneous consent because it is typically "
               "informal or unnoticed. The best way to understand the spontaneous consent of hegemony is through an example. A "
               "number of ideological components within a nation's higher education system may not be in the best interests of "
               "students. One dominant belief suggests that college students should pay for their own education. Despite being "
               "affected by the belief, they accept it, and the ideology survives. When such consent fails, however, the concept of "
               "hegemony also explains how dominant ideologies evolve to contain this failure through a process of flexible "
               "appropriation. In such a situation, it is likely that dominant cultural institutions will absorb any challenging "
               "beliefs, integrate them into the hegemonic matrix, and re-establish the previous norm. As a result, hegemonic "
               "systems never go away. They simply change form through a process of constant give and take between social group. "
               "Hegemonic ideological structures maintain control in part through the never-ending process of integration and "
               "appropriation of marginalised ideologies.")},
}
GROUPS2 = {
    "k1": {"title": "Read the passage carefully and answer the question:",
           "text": (
               "Nationalism is a disputed but undenibly potent ideology of the modern world. Across the globe, political passions "
               "are continuously excited by the call of national allegiances. Civil War in Rwanda, Ireland and Bosnia testify the "
               "impact of the distructive and passionate force of Nationalism. The history of modern world bears witness of the "
               "terrible conflicts emerging from hearts of Europe over disputes about national identity and integrity.\n"
               "While disinterested academics might point out the fuzziness of nationalist account of political legitimacy, the "
               "flesh and blood populations of States are still swayed by appeals to their national character. Part of the "
               "suspicion with nationalism is viewed its capacity to accelerate passion, myth and ambition, which play un "
               "predictable but significant roles in the economy of human existence.")},
    "k2": {"title": "Read the following passage carefully and answer the questions 96-100",
           "text": (
               "Czechoslovakia and Poland were two Central and East European countries of special interest to SC Bose. He "
               "carefully studied the formation of a Czechoslovakia legion during World War I with British and Russian help to win "
               "freedom from Austrian Domination and a Polish legion with Japanese help to throw off the Russian yoke. He would "
               "cite these examples years later - of weaker nations needing the help of stronger ones to win independence - when "
               "he formed the Indian National Army during World War II.\n"
               "Bose's 'The Indian Struggle', his interpretation of the freedom movement from 1920 to 1934, was published by "
               "Lowrence and Wishalt in London on 17 January, 1935. The British Government in India lost no time in prescribing "
               "and banning its entry into India.\n"
               "Imprisoned and then home-interned in Kurseong on his return, Bose was not released until March, 1937. While "
               "recuperating in Dalhousie, he wrote two major articles on contemporary developments in Europe and East Asia. His "
               "'Europe : Today and Tomorrow' was an incisive, realist analysis of shifting configuration of power in that "
               "continent. 'If war comes', he argued. 'It will come as a result of a German challenge to the status quo in Central "
               "and Eastern Europe.")},
}

# ----------------------------------------------------------------------------------------------------------- Paper I
DI = "Data Interpretation"
P1.q(1, "1501001", DI, "What will be the number of females above poverty line in the state 'D', if it is known that the population of the state 'D' is 8 million?",
     ["3 million", "2.83 million", "2.63 million", "2.43 million"], 4,
     "Above poverty line in D = 81% of 8 million = 6.48 million; females are 3/8 of that = 2.43 million.", group="g1")
P1.q(2, "1501002", DI, "If the male population above poverty line for state 'C' is 1.9 million, then what is the total population of state 'C'?",
     ["6.25 million", "5.35 million", "4.85 million", "4.5 million"], 1,
     "In C, 76% are above the line and males are 2/5 of them: 0.4 x 0.76 x T = 1.9, so T = 1.9/0.304 = 6.25 million.", group="g1")
P1.q(3, "1501003", DI, "What will be the male population above poverty line for state 'A' if the female population below poverty line for state 'A' is 2.1 million?",
     ["2.3 million", "3.3 million", "4.4 million", "6.6 million"], 2,
     "Females are 6/11 of BPL, so BPL = 2.1 x 11/6 = 3.85 million = 35% of total, total = 11 million; above line = 7.15 million, males 6/13 = 3.3 million.", group="g1")
P1.q(4, "1501004", DI, "If the population of males below poverty line for state 'B' is 2.4 million and that for state 'E' is 6 million, the total population of states 'B' and 'E' is in the ratio of",
     ["2:5", "2:7", "3:7", "4:9"], 1,
     "B: 2.4 = (3/8) x 0.25 x T, T = 25.6 million. E: 6 = (5/8) x 0.15 x T, T = 64 million. 25.6 : 64 = 2 : 5.", group="g1")
P1.q(5, "1501005", DI, "If the total population of state 'C' and state 'D' is 5 million and 7 million, respectively, then what is the difference in the population below poverty line in these two states?",
     ["0.30 million", "0.23 million", "0.13 million", "0.11 million"], 3,
     "BPL in C = 24% of 5 = 1.20 million; BPL in D = 19% of 7 = 1.33 million; difference = 0.13 million.", group="g1")
P1.q(6, "1501006", "Teaching Aptitude", "Which of the following are correct regarding the process of learning?\n" + SC,
     ["(A), (B) and (C) only", "(B), (C) and (D) only", "(C), (D) and (E) only", "(B), (C), (D) and (E) only"], 2,
     "Learning is synthesis of old and new experience into new patterns, produces lasting change, and is acquisition, retention and modification of experience (B, C, D); rote reproduction and exam-only preparation are not learning.",
     items=L("Remembering the information and reproducing it in examination.",
             "Synthesis and organisation of the old and new experiences resulting in a novel pattern",
             "Carrying out activities which leave permanent effect on the learner.",
             "Learning means acquisition, retention and modification of experience.",
             "Preparing only for scoring good marks."))
P1.q(7, "1501007", "ICT", "What is the full form of MOODLE, an open source Learning Management System (LMS)?",
     ["Modular Object Oriented Digital Learning Environment", "Modular Object Oriented Dynamic Learning Environment",
      "MOOCs Oriented Digital Learning Environment", "Multiple Object Oriented Dynamic Learning Environment"], 2,
     "MOODLE stands for Modular Object-Oriented Dynamic Learning Environment.")
P1.q(8, "1501008", "Teaching Aptitude", SI_STEM + "\nIn the light of the above statements, choose the most appropriate answer from the options given below:",
     SI_C, 3,
     "Assessment does drive what and how students learn (I correct); formative assessment exists precisely to give feedback, so II is incorrect.",
     items=[["Statement I", "Assesment drives learning."],
            ["Statement II", "No feedback is required to be given in formative assessments."]])
P1.q(9, "1501009", "Teaching Aptitude", "According to Dewey, education is a",
     ["Social need", "Personal need", "Status need", "Financial need"], 1,
     "For Dewey education is a social process and a social necessity through which society renews itself.")
P1.q(10, "1501010", "Higher Education System", "Pandit Madan Mohan Malaviya National Mission on Teachers and Teaching has various components. Which of the following is not a component under this scheme?",
     ["Inter University Centres of UGC", "Faculty Development Centers (FDCs)", "Teaching Learning Centres (TLCs)", "School Of Education (SOE)"], 1,
     "PMMMNMTT components include Schools of Education, Teaching Learning Centres, Faculty Development Centres and an Inter-University Centre for Teacher Education; the general Inter University Centres of UGC are not a component.")
P1.q(11, "1501011", "Research Aptitude", "Which of the following are the features of case study method?\n" + SM,
     ["(A), (B), (C) only", "(B), (C), (D) only", "(C), (D), (E) only", "(A), (D), (E) only"], 2,
     "A case study is particularistic, descriptive, heuristic and inductive (B, C, D); it is not 'appreciative' or mechanical.",
     items=L("It is appreciative", "It is particularistic", "It is descriptive", "It is inductive", "It is mechanical"))
P1.q(12, "1501012", "Research Aptitude", "Which of the following are remote data collection procedures?\n" + SC,
     ["(A), (B), (C) only", "(B), (C), (D) only", "(C), (D), (E)only", "(A), (B), (E) only"], 2,
     "Pop-ups, database e-mail and instant messaging collect data at a distance; third-party interviews and panel discussions are face-to-face.",
     items=L("Third party interview", "Pop-ups", "Data base e-mail", "Instant messaging", "Panel discussions"))
P1.q(13, "1501013", "Research Aptitude", "To perform t-test which of the following softwares can be utilized?\n" + SM,
     ["(A) and (B) only", "(B), (C) and (D) only", "(A) and (C) only", "(A), (C) and (D) only"], 3,
     "MS Excel (Analysis ToolPak / T.TEST) and SPSS can run a t-test; Unix is an operating system and MS Equations is an equation editor.",
     items=L("MS Excel", "Unix", "SPSS", "MS Equations"))
P1.q(14, "1501014", "Research Aptitude", MATCH,
     ["A-I, B-II, C-III, D-IV", "A-II, B-III, C-IV, D-I", "A-IV, B-I, C-II, D-III", "A-I, B-III, C-IV, D-II"], 4,
     "Cohort analysis follows a population over time (I); cultivation analysis studies perceptions of the social world (III); factor analysis is a data-reduction technique (IV); canonical analysis analyses two or more data tables together (II).",
     lists={"heads": ["List I (Types of Research)", "List II (Research Characteristic)"],
            "left": ["Cohort analysis", "Cultivation analysis", "Factor analysis", "Canonical analysis"],
            "right": ["Study of a specific population as it undergoes change over time.", "Simultaneous analysis of two or more data tables.",
                      "Analysis of perceptions of social world.", "A multivariate statistical test used for data reduction."]})
P1.q(15, "1501015", "Research Aptitude", "The measures of inter-coder reliability are employed in research related to",
     ["Discourse analysis", "Narrative analysis", "Path analysis", "Content analysis"], 4,
     "Inter-coder reliability checks agreement between coders who categorise material, the core reliability measure in content analysis.")
P1.q(16, "1501016", "Communication", "Transforming ideas, thoughts and messages into verbal and non-verbal signs and symbols is known as",
     ["Channelisation", "Controlled communication", "Encoding", "Decoding"], 3,
     "Converting a message into signs and symbols is encoding; interpreting them is decoding.")
P1.q(17, "1501017", "Communication", "Which of the following are the effects of oral communication?\n" + SC,
     ["(A) and (B) only", "(A), (B) and (C) only", "(B) and (C) only", "(C), (D) and (E) only"], 3,
     "Oral communication builds personal connect and allows immediate feedback (B, C); it is not marked by objectivity or absence of interpretation, and fragmented information is not its intended effect.",
     items=L("Fragmented information", "Personal connect", "Feed back", "Objectivity", "Absence of interpretation"))
P1.q(18, "1501018", "Communication", SI_STEM + "\nIn the light of the above statements, choose the correct answer from the options given below:",
     SI_T, 1,
     "Failure to relate language to reality and experience is a psychological barrier, and stereotypes also stop language from reflecting social reality; both are true.",
     items=[["Statement I", "The psychological obstacle in communication can be seen when the receiver fails to refer language to reality and experience."],
            ["Statement II", "The stereotypes held by one also contribute to the failure of language to reflect social reality."]])
P1.q(19, "1501019", "Communication", "Identify the correct sequence of the elements of communication set by Aristotle:\n" + SC,
     ["(A), (D), (B), (C), (E)", "(D), (B), (A), (E), (C)", "(C), (D), (A), (E), (B)", "(B), (A), (D), (C), (E)"], 4,
     "Aristotle's model runs Speaker - Speech - Occasion - Audience - Effect, i.e. (B), (A), (D), (C), (E).",
     items=L("Speech", "Speaker", "Audience", "Occasion", "Effect"))
P1.q(20, "1501020", "Communication", MATCH,
     ["A-II, B-III, C-IV, D-I", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-II, D-I", "A-I, B-IV, C-II, D-III"], 3,
     "In Waples-Berelson's effects of reading, the instrumental effect comes from factual reports, prestige from sentimental fiction, reinforcement from a range of special requests and the aesthetic effect from the author's observation.",
     lists={"heads": ["List I (Types of Communication Effects)", "List II (Source of Service)"],
            "left": ["Instrumental", "Prestige", "Reinforcement", "Aesthetic"],
            "right": ["Author's observation", "A range of special requests", "Sentimental fiction", "Factual reports"]})
P1.q(21, "1501021", "Mathematical Reasoning", "Find the wrong term in the series given below:\n16, 22, 30, 45, 52, 66, .......",
     ["22", "30", "66", "45"], 4,
     "Differences should be +6, +8, +10, +12, +14: 16, 22, 30, 40, 52, 66. So 45 (should be 40) is wrong.")
P1.q(22, "1501022", "Mathematical Reasoning", "If the word EARTH be written as QPMZS in coded form, how can the word HEART be written in the same code?",
     ["SPMZQ", "SQMPZ", "SPMQZ", "SQPMZ"], 4,
     "E=Q, A=P, R=M, T=Z, H=S, so HEART = S Q P M Z.")
P1.q(23, "1501023", "Mathematical Reasoning", "Compute the value of [(0.35)^2 - (0.03)^2] / 0.19 upto 3 decimal places:",
     ["0.064", "0.64", "0.006", "0.694"], 2,
     "(0.35 - 0.03)(0.35 + 0.03) = 0.32 x 0.38 = 0.1216; 0.1216 / 0.19 = 0.640.")
P1.q(24, "1501024", "Mathematical Reasoning", "10 chairs and 5 tables were purchased for Rs. 17,500. If the average cost of a chair is Rs.1000, What is the average cost of a table?",
     ["Rs. 1,400", "Rs. 1,200", "Rs. 1,100", "Rs. 1,500"], 4,
     "Chairs cost 10 x 1000 = 10,000; tables cost 17,500 - 10,000 = 7,500; 7,500 / 5 = Rs. 1,500.")
P1.q(25, "1501025", "Mathematical Reasoning", "An Aeroplane started 30 minutes later than the scheduled time from a place 1500 km away from its destination. To reach the destination at the scheduled time the pilot needed to increase the speed by 250 km/hr. What was the speed of the Aeroplane during journey? (in km/hr).",
     ["750", "1000", "800", "900"], 2,
     "1500/v - 1500/(v + 250) = 1/2 gives v(v + 250) = 750000, so v = 750 (scheduled speed); the speed actually flown was 750 + 250 = 1000 km/hr.")
P1.q(26, "1501026", "Logical Reasoning", "In classical square of opposition if No S is P is given as false then which of the following could be immediately inferred from it?\n" + SC,
     ["(B), (D) and (E) only", "(A), (B) and (D) only", "(A), (D) and (E) only", "(B), (C) and (D) only"], 4,
     "If E is false, its contradictory I ('Some S is P') is true, while A and O remain undetermined: (B), (C), (D).",
     items=L("'Some S is not P' is true", "'All S is P' is undetermined", "'Some S is not P' is undetermined",
             "'Some S is P' is true", "'Some S is not P' is false"))
P1.q(27, "1501027", "Logical Reasoning", "Which Fallacy is committed in the following argument?\n\"Smooth Sailing is all that's there to LIFE with ABC Insurance Policy.\"",
     ["The Appeal to Emotion", "The Appeal to Pity", "The Appeal to Force", "Irrelevant Conclusion"], 1,
     "The advertisement persuades by evoking a pleasant feeling of carefree life rather than giving reasons, an appeal to emotion.")
P1.q(28, "1501028", "Logical Reasoning", SI_STEM + "\nIn the light of the above statements, choose the most appropriate answer from the options given below:",
     SI_C, 1,
     "Both are Copi's definitions: an analogy points to respects of similarity, and every analogical inference argues from similarity in some respects to similarity in a further respect.",
     items=[["Statement I", "To draw an analogy between two or more entities is to indicate one or more respects in which they are similar."],
            ["Statement II", "Every analogical inference proceeds from the similarity of two or more things in one or more respects to the similarity of those things in some further respect."]])
P1.q(29, "1501029", "Logical Reasoning", SI_STEM + "\nIn the light of the above statements, choose the correct answer from the options given below:",
     SI_T, 2,
     "NTA's key: Statement I is taken as true (classical Indian inference, anumana, is treated as syllogistic in form), but Statement II is false because the Nyaya syllogism has five members, not four.",
     items=[["Statement I", "For the Classical Indian thinkers, inference (anumana) means only syllogistic inference."],
            ["Statement II", "Unlike Aristotelian Syllogism, anumana involves four steps instead of three."]])
P1.q(30, "1501030", "Logical Reasoning", "Which of the following means of knowledge involves positing of something for making any unit of cognition self-complete?",
     ["Comparison (Upamana)", "Postulation (Arthapatti)", "Non-Cognition (Anupalabdhi)", "Verbal Testimony (Sabda)"], 2,
     "Arthapatti (postulation) posits a fact to make an otherwise inexplicable cognition complete, e.g. 'fat Devadatta does not eat by day' implies he eats at night.")
P1.q(31, "1501031", "ICT", "With respect to data communication, which of the following statements is true about fibre optic cable?",
     ["Fibre optic cable carries data in pulses of light and is prone to interference.",
      "Fibre optic cable carries data as electronic signals and is not prone to interference.",
      "Fibre optic cable carries data as electronic signals and is prone to interference.",
      "Fibre optic cable carries data in pulses of light and is not prone to interference."], 4,
     "Optical fibre transmits light pulses and is immune to electromagnetic interference.")
P1.q(32, "1501032", "ICT", "Arrange the following computer memory types from fastest to slowest speed:\n" + SC,
     ["(D), (E), (A), (B), (C)", "(A), (C), (B), (D), (E)", "(E), (D), (B), (A), (C)", "(D), (E), (B), (A), (C)"], 4,
     "Speed order: CPU registers > cache > RAM > hard disk > CD-ROM, i.e. (D), (E), (B), (A), (C).",
     items=L("Hard Disk", "Main Memory (RAM)", "CD-ROM", "CPU Registers", "Cache Memory"))
P1.q(33, "1501033", "ICT", "Which of the following statements about malware are true?\n" + SC,
     ["(A) and (B) only", "(A) and (C) only", "(B) and (C) only", "(A), (B) and (C)"], 4,
     "All three are standard definitions: a Trojan masquerades as legitimate software, a virus attaches to a host program, and a worm self-propagates without a host.",
     items=L("A Trojan Horse is malware disguised as legitimate software.",
             "A Virus inserts itself into another program. It runs and spreads itself when the program is opened.",
             "A worm is similar to a virus except that it does not need a program in order to run. It spreads by itself."))
P1.q(34, "1501034", "ICT", MATCH,
     ["A-III, B-II, C-IV, D-I", "A-II, B-IV, C-III, D-I", "A-III, B-IV, C-II, D-I", "A-I, B-IV, C-II, D-III"], 3,
     "Video = .mp4, podcast (audio) = .mp3, photograph = .jpg, spreadsheet = .xlsx.",
     lists={"heads": ["List I (File)", "List II (File Format)"],
            "left": ["Video", "Podcast", "Photograph", "Spreadsheet"],
            "right": [".xlsx", ".jpg", ".mp4", ".mp3"]})
P1.q(35, "1501035", "ICT", "In the following spreadsheet, which of the formulae below would be best for cell C2? Note that the formula must be able to be copied down from C2 to both C3 and C4.",
     ["= A$2 + $B2", "= $A$2 + B2", "= $A$2 + $B$2", "= $A2 + $B2"], 4,
     "The row numbers must stay relative so the formula becomes A3+B3 and A4+B4 when copied down; only =$A2+$B2 does that (the $ before the column letters is harmless).", group="g35")
P1.q(36, "1501036", "People, Development & Environment", AR1_STEM + "\nIn the light of the above statements, choose the most appropriate answer from the options given below:",
     ["Both (A) and (R) are correct and (R) is the correct explanation of (A)",
      "Both (A) and (R) are correct but (R) is NOT the correct explanation of (A)",
      "(A) is correct but (R) is not correct", "(A) is not correct but (R) is correct"], 3,
     "Detergents in soil do harm root growth and soil micro-organisms, but they are alkaline (phosphates, carbonates), so they make soil more alkaline, not acidic.",
     items=[["Assertion (A)", "Soil Pollution due to detergents affects the root growth of the plants and depresses the growth of soil micro-organisms."],
            ["Reason (R)", "Presence of detergents in soil makes the soil more acidic."]])
P1.q(37, "1501037", "People, Development & Environment", "Examples of Persistant Organic Pollutants (POPs) are:\n" + SC,
     ["(A), (D), (E) only", "(A), (B), (D) only", "(B), (C), (E) only", "(C), (D), (E) only"], 1,
     "Dioxins, furans and PCBs are Stockholm Convention POPs; PAN and VOCs are short-lived air pollutants.",
     items=L("Dioxins", "PAN", "VOC", "FURANS", "PCB"))
P1.q(38, "1501038", "People, Development & Environment", "In the first commitment period of Kyoto Protocol, how many green house gases were covered for reducing their emissions?",
     ["4", "5", "6", "7"], 3,
     "The first period (2008-12) covered six gases: CO2, CH4, N2O, HFCs, PFCs and SF6 (NF3 was added in the second period).")
P1.q(39, "1501039", "People, Development & Environment", AR1_STEM + "\nIn the light of the above statements, choose the correct answer from the options given below :",
     ["Both (A) and (R) are true and (R) is the correct explanation of (A)",
      "Both (A) and (R) are true but (R) is NOT the correct explanation of (A)",
      "(A) is true but (R) is false", "(A) is false but (R) is true"], 2,
     "Green hydrogen is seen as key to net-zero by 2050, and hydrogen does carry far more energy per kg than coal, but its importance comes from being carbon-free, so R does not explain A.",
     items=[["Assertion (A)", "Green hydrogen production will be critical for world community to achieve carbon neutrality by the year 2050."],
            ["Reason (R)", "The energy content of hydrogen gas is much higher than that of coal."]])
P1.q(40, "1501040", "People, Development & Environment", "Since the start of industrial revolution, the acidity of ocean's surface water has",
     ["increased by~10%", "remained constant", "decreased by ~25%", "increased by ~30%"], 4,
     "Surface ocean pH has fallen by about 0.1 unit since pre-industrial times, roughly a 30% increase in acidity (H+ concentration).")
P1.q(41, "1501041", "Higher Education System", "A Government University with Institute of Eminence status can have foreign faculty upto a maximum of",
     ["20% of total faculty strength", "25% of total faculty strength", "30% of total faculty strength", "35% of total faculty strength"], 2,
     "Under the UGC Institutions of Eminence regulations, an IoE may hire foreign faculty up to 25% of its total faculty strength.")
P1.q(42, "1501042", "Higher Education System", "Credits earned by a student and stored in Academic Bank of Credit, after the date of earning such credits, will have validity upto a maximum of",
     ["7 years", "10 years", "12 years", "15 years"], 1,
     "The UGC ABC regulations (2021) set the shelf life of stored credits at a maximum of seven years unless a discipline specifies otherwise.")
P1.q(43, "1501043", "Higher Education System", "Identify the statutory bodies of a University:\n" + SC,
     ["(A), (B), (C), (D) only", "(A), (C) only", "(A), (C), (E) only", "(B), (C), (D), (E) only"], 4,
     "NTA dropped this question; university Acts differ on which bodies are statutory authorities (Court, Executive Council, Academic Council, Finance Committee, Boards of Studies), so no single option could be defended.",
     items=L("Board of studies", "Academic Council", "Executive Council", "Finance Committee", "University Court"))
P1.q(44, "1501044", "People, Development & Environment", "Environmental education must be integral to all academic programmes as students need to be mainly sensitized about",
     ["its interdisciplinary and multidisciplinary nature", "its emergence as a specialized field", "relationship between culture and environment",
      "environmental degradation and its consequences for life on earth"], 4,
     "The purpose of compulsory environmental education is awareness of environmental degradation and its consequences for life.")
P1.q(45, "1501045", "Higher Education System", "'How could a lamp, which does not keep on burning, light another lamp?' This statement is from the book titled 'Siksha (learning). Who among the following is the author of this book?",
     ["Rabindranath Tagore", "Sarvapalli Radhakrishnan", "Jyoti Phule", "Savitribai Phule"], 1,
     "The lamp metaphor (a teacher who stops learning cannot teach) is Rabindranath Tagore's, from his writings on education (Shiksha).")
P1.q(46, "1501046", "Comprehension", "Despite hegemony, why marginalised people do not protest?",
     ["Because they are too weak.", "They are not bothered being dominated.", "Priviledged groups forcefully suppress them.",
      "Because of the promise that the dominant ideology is in their best interest."], 4,
     "The passage says dominant ideologies carry an additional promise that accepting them is in the marginalised groups' own best interest.", group="g2")
P1.q(47, "1501047", "Comprehension", "What is the acceptance of domination called?",
     ["Hegemony", "Marginalisation", "Spontaneous consent", "Reflective desire"], 3,
     "Accepting the dominant world view because it seems beneficial is 'referred to as a process of spontaneous consent'.", group="g2")
P1.q(48, "1501048", "Comprehension", "The dominant ideology survives because of its",
     ["Social Power", "Flexible appropriation", "Beneficial features", "Ideological components"], 3,
     "NTA's key: when consent fails, dominant ideologies contain the failure through 'flexible appropriation', absorbing challenges and re-establishing the norm, which is why hegemonic systems never go away.", group="g2")
P1.q(49, "1501049", "Comprehension", "The dominant cultural institutions have the power to\n" + SM,
     ["(A) and (B) only", "(B), and (C) only", "(C) and (D) only", "(A) and (D) only"], 4,
     "The passage says dominant cultural institutions 'absorb any challenging beliefs' and 're-establish the previous norm' (A and D).",
     items=L("Absorb challenges", "Maintain relations with social groups", "Destroy opposition", "Re-establish the preious norms"), group="g2")
P1.q(50, "1501050", "Comprehension", "The passage explains",
     ["The forced absorption of the marginalized into the mainstream", "The establishment of the ideology of the marginalised",
      "The defects of spontaneous consent", "The survival of dominant ideology against the challenges"], 4,
     "The passage as a whole explains how hegemonic ideology persists by consent and by appropriating challenges.", group="g2")

# ---------------------------------------------------------------------------------------------------------- Paper II
PT = "Political Theory & Thought"
CP = "Comparative Politics & Political Analysis"
IG = "Indian Government & Politics"
PA = "Public Administration & Governance"
IRT = "IR Theories, Concepts & Approaches"
HIST = "International History & Chronology"
SEC = "Strategic Studies, Conflict & Security"
UN = "UN, International Organisations & Global Governance"
IFP = "India's Foreign Policy & Bilateral Relations"
SA = "South Asia"
SEA = "Southeast Asia & Indo-Pacific"
WA = "West Asia"
EUR = "Europe, Russia & Former Soviet Region"
AM = "Americas"
TB = "Thinkers, Books & Authors"
CID = "Contemporary International Developments"
ALL = "All the above"

P2.q(51, "901001", IRT, "New regional order includes the following :",
     ["Rebalancing of major power relations", "Growth of intra and extra regional relations", "Growing respect of soft power", ALL], 4,
     "A new regional order involves rebalanced major-power relations, growing intra- and extra-regional links and greater weight for soft power, so all apply.")
P2.q(52, "901002", SEA, "Asian regional or system is characterised by :",
     ["Hegemonic Stability Theory", "Balance of Power Theory", "Definite Power Theory", "(1) and (2) above"], 4,
     "The Asian regional order is explained both by hegemonic stability (US primacy) and by balance-of-power dynamics.")
P2.q(53, "901003", IRT, "Scope of IR remains cemouflaged because of :",
     ["Language Barriers", "Lack of resources", "Dominance of Western Knowledge", ALL], 4,
     "Non-Western IR remains obscured by language barriers, lack of resources and the dominance of Western knowledge, all together.")
P2.q(54, "901004", UN, "Asia-Europe Meeting of 1996 was a platform for :",
     ["Equi-basis cooperation", "Free and informal exchange of views", "Fight against terrorism", ALL], 4,
     "ASEM (Bangkok, 1996) was set up as an informal process of dialogue and cooperation between Asia and Europe on an equal footing, covering political and security issues too; NTA keys 'All the above'.")
P2.q(55, "901005", PT, "Who is the father of 'Utilitarian Model' :",
     ["J.S. Mill", "Jeremy Bentham", "T.H. Green", "Herbert Spencer"], 2,
     "Jeremy Bentham founded classical utilitarianism (greatest happiness of the greatest number).")
P2.q(56, "901006", PT, "Mills doctrine of Individual liberty incorporated the following :",
     ["Impulse and desire in man", "Spontaniety in human welfare", "(1) and (2) as above", "Identify ideal state"], 3,
     "In On Liberty Mill defends individuality, including a person's own impulses and desires and spontaneity as an element of well-being.")
P2.q(57, "901007", PT, "Plato argued on the following :",
     ["Life force in man is intelligent", "Few have insight into 'good'", "Society should submit to authority of kings", ALL], 4,
     "Plato held reason to be the ruling part of the soul, that only few (philosophers) grasp the Good, and that society should submit to philosopher-kings.")
P2.q(58, "901008", HIST, "Treaty of Westphalia (1648) ended the;",
     ["Thirty years war", "Yom-kippur war", "First world war", "Sino-Vietnam war"], 1,
     "The Peace of Westphalia (1648) ended the Thirty Years' War.")
P2.q(59, "901009", IRT, "Hegemony means;",
     ["Surrender of a weak state", "Emergence of a pre-dominent state", "Periods of accommodation", "Containment strategy"], 2,
     "Hegemony is the leadership or dominance of one predominant state in a system.")
P2.q(60, "901010", HIST, "The term 'Detente' refers to ;",
     ["Loosening of Tensions", "Non-production of results in war", "Periods of accommodation", "'Prisoner of War' camp"], 1,
     "Detente means the relaxation (loosening) of tensions, especially US-Soviet relations in the 1970s.")
P2.q(61, "901011", EUR, "Glasnost represents ;",
     ["Re-structuring", "Openness", "Sovereignty", "Socialism"], 2,
     "Glasnost means openness; perestroika means restructuring.")
P2.q(62, "901012", IRT, "Foreign policy is influenced by the following personality aspects:",
     ["High level of nationalism", "Belief in ability to control events", "Low levels of conceptual complexity", "All of the above"], 4,
     "Margaret Hermann's leader-trait analysis includes nationalism, belief in one's ability to control events and conceptual complexity, all of which shape foreign policy.")
P2.q(63, "901013", IRT, "Balance of power represents",
     ["Managing power and state security", "Costs and benefits of Inter-state rivalry", "Rational Strategy on peace between nations", "Role of state in conflicts"], 1,
     "Balance of power is a mechanism for managing power distribution to preserve the security of states.")
P2.q(64, "901014", SEC, "Jus Ad Bellum refers to :",
     ["When it is Legal to go to war", "When it is Illegal to go to war", "When it is Legal to go for peace", "When it is Illegal to go for peace"], 1,
     "Jus ad bellum sets the conditions under which resort to war is lawful or just.")
P2.q(65, "901015", SEC, "The Nuclear Non-Proliferation Treaty came into force in",
     ["1968", "1969", "1970", "1971"], 3,
     "The NPT was opened for signature in 1968 and entered into force on 5 March 1970.")
P2.q(66, "901016", SEC, "Emerging Military Technologies showcase the following:",
     ["Penetrative patrolling", "Cyber war", "Star wars", "Moon war"], 2,
     "Cyber warfare is the emerging military technology among the options.")
P2.q(67, "901017", SEC, "Mass atrocity crimes (MAC) include the following:",
     ["Genocide", "Ethnic cleansing", "Crime against humanity", ALL], 4,
     "Under R2P, mass atrocity crimes are genocide, war crimes, ethnic cleansing and crimes against humanity.")
P2.q(68, "901018", SA, "SAARC agreed on which of the areas of cooperation:",
     ["Agriculture and Rural Development", "Human Resources Development", "Tele-communication", ALL], 4,
     "SAARC's Integrated Programme of Action covers agriculture and rural development, human resource development and telecommunications, among others.")
P2.q(69, "901019", AM, "'Coalition of the willing' was propounded by:",
     ["USA", "Europe", "Australia", "China"], 1,
     "The phrase was used by the US (George W. Bush administration) for the states backing the 2003 Iraq invasion.")
P2.q(70, "901020", IRT, "The 4th Great Debate reflects the following:",
     ["Social constructivism", "Post-structuralism", "Green politics", "All of the above"], 4,
     "The fourth debate (positivism vs post-positivism) brought in constructivism, post-structuralism and green and other critical theories.")
P2.q(71, "901021", CID, "Hyperglobalism depicts the following:",
     ["Revolutionary shifts in political tectonics", "Technological determinism", "Borderless world", ALL], 4,
     "Hyperglobalists see a technology-driven, borderless world marking a revolutionary shift in politics.")
P2.q(72, "901022", HIST, "One factor in 'death of cold war' is :",
     ["Structural defects in Soviet-style communism", "Triumph of Neo-liberalism", "New technology", "Politico-migratory flows"], 1,
     "The structural failure of the Soviet communist system was a key factor in ending the Cold War.")
P2.q(73, "901023", IRT, "Hegemonia in Greek means:",
     ["Social order", "Ledership", "Diplomacy", "Anarchy"], 2,
     "The Greek hegemonia means leadership.")
P2.q(74, "901024", IRT, "Company theories of imperialism include:",
     ["Conservatism - Preserve existing social order", "Self-determinism", "Global civil society", "Multilateralism"], 1,
     "Among the listed options only conservatism, imperialism as preserving the existing social order, is a theory of imperialism.")
P2.q(75, "901025", CID, "Sustainability of international relations incorporate;",
     ["Maintenance of ecological process", "Sustainable use of resources", "Maintenance of bio diversity", ALL], 4,
     "Sustainability includes maintaining ecological processes, sustainable use of resources and preserving biodiversity (World Conservation Strategy).")
P2.q(76, "901026", SEA, "Which of the following are called 'Four Asian Tigers'?",
     ["Hongkong, Singapore, South Korea and Taiwan", "India, Pakistan, Sri Lanka and Vietnam", "China, Bhutan, Myanmar and Vietnam", "North Korea, Japan, China and India"], 1,
     "The Four Asian Tigers are Hong Kong, Singapore, South Korea and Taiwan.")
P2.q(77, "901027", IG, "LPG refers to:",
     ["Liberalization, Privatisation and Globalization", "Liberalization, Penalization and Globalization",
      "Liberalization, Privatisation and Government", "Liberalization, Penalization and Government"], 1,
     "LPG stands for Liberalisation, Privatisation and Globalisation (India's 1991 reforms).")
P2.q(78, "901028", CID, "Environmental movement in IR involves:",
     ["Resource problems", "Sink problems", "Ethical problems", "All of the above"], 4,
     "Environmental politics deals with resource problems, sink (pollution) problems and ethical questions alike.")
P2.q(79, "901029", SEC, "\"Just War\" model depicts that;",
     ["War is justified", "War is ethical", "Human intervention", ALL], 1,
     "NTA's key is 'All the above': just war theory holds that war can be justified and ethical under set conditions, and it is used to judge humanitarian intervention.")
P2.q(80, "901030", IRT, "Critical approaches to human rights have;",
     ["Recast the liberal views on human rights", "Recast global justice system", "Transformed Feminist Movements", "Brought in cosmopolitianism"], 1,
     "Critical (post-colonial, feminist, Marxist) approaches mainly recast and challenge the liberal conception of human rights.")
P2.q(81, "901031", CID, "International Aid comprises of;",
     ["Humanistic view of poverty", "Global terrorism", "Realpolitic", "Pacifism"], 1,
     "International aid rests on a humanitarian view of poverty, transferring resources to reduce it.")
P2.q(82, "901032", HIST, "Paris peace conference was held on",
     ["1918-19", "1919-20", "1920-21", "1921-22"], 2,
     "The Paris Peace Conference ran from January 1919 to January 1920.")
P2.q(83, "901033", CID, "Herman Daly is recognized for his work on",
     ["Steady State Economics", "Global Financial Management", "International Trade Economics", "International Market Economics"], 1,
     "Herman Daly is the leading theorist of steady-state economics.")
P2.q(84, "901034", IRT, "'Democratic Peace' thesis proposes the following;",
     ["Democracy and peace are at logger heads", "Democracy and peace are inter-linked", "Democracy and peace lead to war", "Peace does not lead to democracy"], 2,
     "The democratic peace thesis holds that democracies rarely fight each other, linking democracy and peace.")
P2.q(85, "901035", IRT, "'Incrementalism model' in International relations is linked to;",
     ["Uncertain Decision Making", "Volatile Decision Making", "Rational Decision Making", "Irrational Decision Making"], 1,
     "NTA's key: incrementalism (Lindblom's 'muddling through') is a model of rational decision making, a bounded alternative to the comprehensive rational model.")
P2.q(86, "901036", EUR, "Who said \"There is no such thing as a society. There are only individual men, women and families\";",
     ["Nelson Mandela", "George Bush", "Margaret Thatcher", "Peter Botha"], 3,
     "Margaret Thatcher said this in a 1987 interview with Woman's Own.")
P2.q(87, "901037", CID, "Did economic globalization support the advance of Neo-liberalism?",
     ["Yes", "No", "Somewhat", "Perhaps"], 1,
     "Economic globalisation spread and entrenched neo-liberal policies (Washington Consensus).")
P2.q(88, "901038", PT, "What is true about 'Pluralism'?",
     ["It is a meta-ethical idea", "It is an epistemological connotation", "It is a notion of reason", "It is related to teleology"], 1,
     "Value pluralism (Berlin) is a meta-ethical claim that there are many genuine, incompatible values.")
P2.q(89, "901039", TB, "Who wrote the book 'Clash of Civilizations'?",
     ["Karen A. Mingst", "Howard J. Wiarda", "Samuel P. Huntington", "Terry O' Callaghan"], 3,
     "Samuel P. Huntington wrote The Clash of Civilizations (1996).")
P2.q(90, "901040", HIST, "American War of Independence was a manifestation of;",
     ["National Self-Determinism", "Assertion of Radical Liberal Principles", "Belief in Liberal Propositions", ALL], 4,
     "The American Revolution expressed national self-determination as well as radical liberal principles and beliefs.")
P2.q(91, "901041", CID, "Which of the following supports climate change?\n" + SC,
     ["(A), (B) and (C) only", "(B), (C), (D) and (E) only", "(C), (D), (A) and (E) only", "(A), (B), (C), (D) and (E) only"], 4,
     "NTA's key leaves out (B): the gap between recognising global warming and acting, renewables, economic restructuring and changing unequal values all bear on climate action, while 'capitalism is not anti-green' is treated as contested.",
     items=L("There is a wide gap between recognizing problem of global warming and effective international action",
             "Capitalism is not anti-green", "Renewable energy is likely to boost reduction in fossil fuel",
             "Changes in economic restructuring is likely to reduce global warming", "Changing unequal human values"))
P2.q(92, "901042", PT, "Identify correct statements about feminism\n" + SC,
     ["(A), (B), (C) and (E) only", "(B), (C), (A) and (D) only", "(A), (C), (D) and (E) only", "(A), (B), (C), (D) and (E) only"], 1,
     "First-wave liberal equality, second-wave radical liberation and androgyny (sex irrelevant to social roles; all humans equal) are correct; essentialism is not about sixteenth-century reform.",
     items=L("First wave of feminism was based on liberal goal of sexual equality in legal and political rights",
             "Second wave of feminism had higher radical concern with 'women' liberation",
             "Androgyny implied that humans are sexless persons and that is irrelevant to their social roles",
             "Essentialism reflected radical reforma in early sixteenth century",
             "Androgyny implied that all humans are equal"))
P2.q(93, "901043", UN, "Economic and Social Council supervises following UN institutes :\n" + SC,
     ["(A), (B), (C) and (E) only", "(B), (C), (D) and (E) only", "(A), (C), (D) and (E) only", "(A), (B), (C) and (D) only"], 3,
     "ECOSOC coordinates the specialised agencies and related bodies (World Bank, IMF, WHO, and the WTO by liaison); the Secretary-General heads a separate principal organ.",
     items=L("World Bank", "UN Secretary General", "International Monetary Fund (IMF)", "World Trade Organisation (WTO)", "World Health Organisation (WHO)"))
P2.q(94, "901044", UN, "Which all are the major organs of UNO?\n" + SC,
     ["(A), (B) and (C) only", "(B), (C), (D) and (E) only", "(C), (D), (A) and (E) only", "(A), (B), (C) and (D) only"], 1,
     "The General Assembly, Security Council and ICJ are principal organs; UNHCR is a subsidiary body and FAO a specialised agency.",
     items=L("The General Assembly", "The Security Council", "The International Court of Justice",
             "(UNHCR) United Nations High Commission for Refugees", "Food and Agriculture Organisation"))
P2.q(95, "901045", UN, "The Key features of global governance include the following :\n" + SC,
     ["(A), (B), (C) and (E) only", "(A), (B), (C) and (D) only", "(A), (B), (D) and (E) only", "(A), (B), (C), (D) and (E) only"], 4,
     "Heywood lists polycentrism, intergovernmentalism, mixed-actor involvement, multilevel processes and deformalisation as features of global governance.",
     items=L("Polycentricism", "Inter governmentation", "Mixed actor involvement", "Multi level process", "Deformalisation"))
P2.q(96, "901046", WA, "The Muslim Brotherhood founded in 1928 in Egypt was committed to the concept of :\n" + SC,
     ["(A), (B), (C) and (D) only", "(B), (C), (D) and (E) only", "(A), (B), (C) and (E) only", "(A), (B), (C), (D) and (E) only"], 3,
     "Hasan al-Banna's Brotherhood stressed da'wa, Salafiyya, a largely religious focus and obedience to Islamic injunctions; it was not built on opposing all non-Muslims.",
     items=L("Daawa", "Salafiyya", "Largely focused on religion", "Focussed on opposing all non-muslim community",
             "Obedience as per traditional islamic injunctions"))
P2.q(97, "901047", WA, "Arab spring offered which all benefits to Al-Qaeda?\n" + SC,
     ["(A), (B), (C) and (D) only", "(A), (B), (D) and (E) only", "(A), (B), (C) and (E) only", "(A), (B), (C), (D) and (E) only"], 3,
     "NTA's key is (A), (B), (D), (E): liberal-Islamist confrontation, failure of mainstream Islamists, mainstream Islamist groups feeling threatened by Al-Qaeda, and the Shia-Sunni divide; (C) is excluded.",
     items=L("Confrontation between liberals and mainstream Islamic groups",
             "Prepare ground for extremist upsurge on failure of main stream Islamists group",
             "Islamist upsurge if Islamist groups do not gain power through elections",
             "Islamist groups were threatened by Al-Qaeda", "Secterian divide between Shia and Sunni groups"))
P2.q(98, "901048", IFP, "Which of following are disputed areas in India-China Conflict?\n" + SC,
     ["(A), (B), (C) and (D) only", "(B), (C), (D) and (E) only", "(C), (D), (E) and (A) only", "(A), (B), (C), (D) and (E) only"], 2,
     "Arunachal Pradesh, the Finger area (Pangong), Shaksgam valley and Galwan are India-China disputes; Tangdhar is on the LoC with Pakistan.",
     items=L("Tanghdhar", "Arunachal Pradesh", "Finger Area", "Shaksgam Valley", "Galwan Valley"))
P2.q(99, "901049", IFP, "India and Russia support each other under the following treaties?\n" + SC,
     ["(A), (B), (C) and (D) only", "(A), (B), (C) and (E) only", "(B), (C), (D) and (E) only", "(A), (B), (C), (D) and (E) only"], 2,
     "RIC, BRICS, the 1971 Indo-Soviet Treaty and the Inter-Governmental Commission (IRIGC) link India and Russia; neither is in NATO.",
     items=L("RIC", "BRICS", "1971 Treaty of Friendship and Cooperation", "NATO", "IRIGC"))
P2.q(100, "901050", IFP, "Which points are part of Action Plan for future of E U-India Strategic Relationship?\n" + SC,
     ["(A), (B), (C) and (D) only", "(B), (C), (D) and (E) only", "(C), (D), (E) and (A) only", "(A), (B), (C), (D) and (E) only"], 4,
     "The 2005 EU-India Joint Action Plan covers dialogue mechanisms, political cooperation, people and cultures, economic policy dialogue and trade and investment, all five.",
     items=L("Strengthening dialogue & consulation mechanisms", "Political dialogue & cooperation", "Bringing people & culture together",
             "Economic policy dialogue", "Developing trade & investment ties"))
P2.q(101, "901051", UN, "BRICS include following countries?\n" + SC,
     ["(A), (B) and (C) only", "(A), (B), (C) and (D) only", "(A), (B), (C), (D) and (E) only", "(B), (C) and (D) only"], 1,
     "BRICS is Brazil, Russia, India, China and South Africa; Britain and Singapore are not members.",
     items=L("China", "Russia", "India", "Britain", "Singapore"))
P2.q(102, "901052", SA, "Which year witnessed Indo-Pak wars?\n" + SC,
     ["(A), (B), (C) and (E) only", "(A), (B), (C) and (D) only", "(A), (C), (D) and (E) only", "(B), (C), (D) and (E) only"], 3,
     "India and Pakistan fought in 1947-48, 1965, 1971 and 1999 (Kargil); 1962 was the India-China war.",
     items=L("1947-48", "1962", "1965", "1971", "1999"))
P2.q(103, "901053", SA, "What are the reasons of melt down of Sri Lankan economy in 2022?\n" + SC,
     ["(A), (B), (C) and (D) only", "(B), (C), (D) and (E) only", "(A), (B), (D) and (E) only", "(C), (D), (E) and (A) only"], 3,
     "Poor governance, the Chinese debt burden, administrative failure and Rajapaksa family dominance are cited; US interference is not.",
     items=L("Poor governance", "Chinese debt trap", "US interference", "Internal administrative failure",
             "Single family domination in politics (Dynasty politics)"))
P2.q(104, "901054", IFP, "Bilateral issues between India and Bangladesh include following :-\n" + SM,
     ["(A), (B), (C) and (D) only", "(B), (C), (D) and (E) only", "(C), (D), (E) and (A) only", "(A), (B), (C) and (E) only"], 4,
     "Water sharing, migration, Islamist fundamentalism and the Myanmar-Bangladesh-India gas pipeline are bilateral issues; (D) is misstated.",
     items=L("Water concerns", "Migration", "Islamist fundamentalism",
             "Both countries agreed to deny terrorists activities that emanate from Indian territory",
             "Transportation of natural gas pipe line from Myanmar to India"))
P2.q(105, "901055", EUR, "What are the key factors for Tulip Revolution?\n" + SM,
     ["(A), (B), (C) and (D) only", "(B), (C), (D) and (E) only", "(A), (C), (D) and (E) only", "(A), (B), (C), (D) and (E) only"], 1,
     "Kyrgyzstan's 2005 Tulip Revolution stemmed from vote-rigging, poverty, heavy debt and unemployment; corruption was rampant, so (E) is false.",
     items=L("Allegations of vote-rigging", "Half of the population of Kyrgyzetan lived under poverty",
             "Heavy external debt, five times country's annual income",
             "Massive unemployment due to shutting down of soviet built factories",
             "World bank reported excellent administration and zero curruption"))
P2.q(106, "901056", CID, "Which all are correct for Foreign Direct Investment (FDI)?\n" + SM,
     ["(A), (B), (C) and (D) only", "(A), (B), (C) and (E) only", "(B), (C), (D) and (E) only", "(A), (B), (C), (D) and (E) only"], 2,
     "FDI is cross-border investment by a company, distinct from portfolio investment, including acquiring local facilities, and it affects the host economy; loans are not FDI.",
     items=L("FDI is investment by a company in other countries", "FDI differs from foreign portfolio investment",
             "Investment in a foreign country via the acquisition of a local facility",
             "Loans from private financial institution in one country", "FDI impacts economy of a country immediately"))
P2.q(107, "901057", SA, "First SAARC Summit in Dhaka (1985) emphasized on;\n" + SM,
     ["(A), (B) and (C) only", "(B), (C) and (D) only", "(C), (D) and (E) only", "(D), (E) and (A) only"], 1,
     "The Dhaka summit stressed regional cooperation, solving common problems and economic cooperation; SAARC excludes bilateral and contentious issues such as war.",
     items=L("To cooperate regionally,", "To solve common problems,", "To promote economic cooperation",
             "To adjuticate in terms of war", "To enhance administrative processes"))
P2.q(108, "901058", SA, "Economic cooperation in SAARC entails :\n" + SM,
     ["(A) and (B) only", "(B), (C) and (D) only", "(D), (C) and (E) only", "(A) and (E) only"], 1,
     "SAARC economic cooperation aims at an integrated South Asian economy (South Asian Economic Union) through SAFTA.",
     items=L("An integrated South-Asian economy", "SAFTA Agreement", "Poverty alleviation and eradication",
             "Handloom Textile Development", "Rice distribution system"))
P2.q(109, "901059", CP, "Ethnic nationalism became prominent after:\n" + SM,
     ["(A) only", "(B) and (D) only", "(C) only", "(A), (D) and (E) only"], 1,
     "Ethnic nationalism surged after the end of the Cold War (Yugoslavia, the former USSR).",
     items=L("End of cold war", "Disintegration of USSR", "Rise of 'ancestrial homeland'", "Onset of globalization", "Incursion of LPG"))
P2.q(110, "901060", UN, "International Law varies on several dimensions. Which are important dimensions?\n" + SM,
     ["(A), (B), (C) and (D) only", "(A), (B) and (C) only", "(A), (C) and (D) only", "(B), (C), (E) and (D) only"], 3,
     "Abbott et al.'s legalization framework measures international law by obligation, precision and delegation.",
     items=L("Obligation", "Felicitation", "Precision", "Delegation", "Reception"))
P2.q(111, "901061", SEA, "The National Front for Liberation of South Vietnam promised following objectives :\n" + SC,
     ["(A), (B) and (C) only", "(B), (C) and (D) only", "(A), (C), (D) and (E) only", "(A), (B), (C) and (D) only"], 4,
     "The NLF's 1960 programme promised to free political prisoners, guarantee freedom to mass organisations, free opinion and press, and abolish the Diem constitution and assembly; it did not seek to dissolve pro-North factions.",
     items=L("Release all political prisoners unconditionally", "Guarantee freedom to all mass organisations",
             "Carry out freedom of opinion and freedom of the press", "Abrogate the constitution and dissolve the National Assembly",
             "Dissolve authority of factions supporting North Vietnam"))
P2.q(112, "901062", SA, "Which statements about Kargil War are correct?\n" + SM,
     ["(A), (B), (C) and (D) only", "(A), (C) and (D) only", "(A), (D) and (E) only", "(A), (B), (D) and (E) only"], 2,
     "Kargil (1999, not 1997) was an India-Pakistan war in Indian territory planned by Gen. Musharraf; the US pressed Pakistan to withdraw but did not militarily back the Indian Army.",
     items=L("It was fought between India and Pakistan", "It was fought in 1997",
             "Kargil sector is part of greater Himalayas in Indian Territory", "Kargil was master minded by General Pervez Musharraf",
             "US actively supported Indians Army"))
P2.q(113, "901063", IFP, "Which all statements define Indian Foreign Service?\n" + SC,
     ["(A), (B) and (C) only", "(B), (C) and (D) only", "(C), (D), (A) and (E) only", "(A), (B), (C) and (D) only"], 2,
     "NTA's key takes (B), (C), (D): the foreign service grew out of combined civil and defence services, it conducts diplomacy, and heads of missions can be non-IFS appointees.",
     items=L("Indian Foreign Service was originally clubbed together with Indian Civil Service only",
             "Indian Foreign Service was originally clubbed together with Indian defence forces and Indian Civil Services",
             "Indian Foreign Service is responsible to maintain diplomatic relations with other countries",
             "Head of an embassy (Indian) is not necessarily an IFS Officer",
             "Foreign ministry and IFS are non-related institutes"))
P2.q(114, "901064", SEA, "Which of the following are the objectives of ASEAN\n" + SC,
     ["(D), (A) and (E) only", "(C), (A) and (D) only", "(A), (B) and (D) only", "(B), (C), (D) and (E) only"], 4,
     "ASEAN aims at regional economic integration, economic cooperation and stability, socio-economic cooperation and peaceful settlement under international law; increasing intra-member competition is not an aim.",
     items=L("To increse competition among the members countries for better products",
             "To integrate the economics of the region to make region more attractive for investors",
             "To promote economic cooperation in Southeast Asia and ensure economic stability in the region",
             "To promote International adjudication", "To integrate socio-economic cooperation in south east Asia"))
P2.q(115, "901065", SEA, "Which countries supported Vietnam War of Independence with military aid :-\n" + SC,
     ["(C) and (D) only", "(A), (B) and (C) only", "(B), (C) and (D) only", "(D) and (E) only"], 1,
     "China and the Soviet Union supplied military aid to the Vietnamese communists; Australia fought on the other side.",
     items=L("India", "Australia", "China", "Soviet Union", "Brazil"))
P2.q(116, "901066", IFP, MATCH,
     ["A-II, B-III, C-I, D-IV", "A-II, B-I, C-IV, D-III", "A-III, B-II, C-I, D-IV", "A-II, B-III, C-IV, D-I"], 2,
     "Mekong-Ganga Cooperation (2000) under Vajpayee, Look East under Narasimha Rao, Act East under Modi, Gujral Doctrine under I.K. Gujral.",
     lists={"heads": ["List I", "List II"],
            "left": ["Mekong - Ganga project", "Look East policy", "Act East Policy", "Gujral Doctrine"],
            "right": ["P.V. Narasimha Rao", "Atal Bihari Vajpayee", "Inder Kumar Gujral", "Narendra Modi"]})
P2.q(117, "901067", IFP, MATCH,
     ["A-III, B-IV, C-II, D-I", "A-II, B-I, C-IV, D-III", "A-IV, B-II, C-III, D-I", "A-IV, B-III, C-II, D-I"], 1,
     "Malabar: India-US-Japan-Australia; Milan began with Indonesia, Sri Lanka, Singapore and Thailand; Varuna: France-India; SITMEX: India, Thailand and Singapore.",
     lists={"heads": ["List I", "List II"],
            "left": ["Malabar", "Milan", "Varuna", "SITMEX 2020"],
            "right": ["India, Thailand and Singapore", "France - India", "India - US - Japan - Australia",
                      "Indonesia, Sri-Lanka, Singapore & Thailand"]})
P2.q(118, "901068", SEA, MATCH,
     ["A-III, B-II, C-I, D-IV", "A-IV, B-II, C-I, D-III", "A-III, B-I, C-II, D-IV", "A-II, B-III, C-IV, D-I"], 3,
     "Vietnam joined on 28 July 1995, Cambodia on 30 April 1999, and Thailand and the Philippines were founders (8 August 1967).",
     lists={"heads": ["List I", "List II"],
            "left": ["Vietnam joined ASEAN", "Thailand joined ASEAN", "Cambodia joined ASEAN", "Philipinnes joined ASEAN"],
            "right": ["8 August 1967", "30 April 1999", "28 July 1995", "8 August 1967"]})
P2.q(119, "901069", TB, MATCH,
     ["A-I, B-IV, C-III, D-II", "A-II, B-III, C-IV, D-I", "A-I, B-III, C-IV, D-II", "A-II, B-I, C-IV, D-III"], 4,
     "Emanuel Adler, The International Practice of Arms Control; David Baldwin (ed.), Neorealism and Neoliberalism; E.H. Carr, The Twenty Years' Crisis; William Durch, UN Peacekeeping, American Politics and the Uncivil Wars of the 1990s.",
     lists={"heads": ["List I", "List II"],
            "left": ["Adler, E", "Baldwin, D", "Carr, E.H", "Durch, W"],
            "right": ["Neorealism and Neo-liberalism; the contemporary debate", "The International Practice of Arms Control",
                      "United Nations Peace keeping American Politics, and the uncivil wars of the 1990s",
                      "The Twenty Years Crisis : 1919-1939"]})
P2.q(120, "901070", UN, MATCH,
     ["A-II, B-IV, C-I, D-III", "A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-III, B-IV, C-I, D-II"], 3,
     "U Thant was from Myanmar (Burma), Kofi Annan from Ghana, Kurt Waldheim from Austria and Trygve Lie from Norway.",
     lists={"heads": ["List I (UN Secretary Generals)", "List II (Country/Nationality)"],
            "left": ["U Thant", "Kofi Annan", "Kurt Waldheim", "Trygve Lie"],
            "right": ["Norway", "Myanmar", "Ghana", "Austria"]})
P2.q(121, "901071", CID, MATCH,
     ["A-II, B-IV, C-I, D-III", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-II, B-I, C-IV, D-III"], 4,
     "Putin - Russia, Bashar al-Assad - Syria, Khurelsukh - Mongolia, Carlos Alvarado Quesada - Costa Rica.",
     lists={"heads": ["List I (Leaders)", "List II (Countries)"],
            "left": ["Vladimir putin", "Bashar al Assad", "Ukhnaagiin Khurellsukh", "Carlos Alvarado Quesada"],
            "right": ["Syria", "Russia", "Costa Rica", "Mongolia"]})
P2.q(122, "901072", TB, MATCH,
     ["A-I, B-II, C-III, D-IV", "A-II, B-I, C-IV, D-III", "A-III, B-IV, C-I, D-II", "A-IV, B-II, C-I, D-III"], 3,
     "Huntington, Political Order in Changing Societies; Holsti, Peace and War 1648-1989; Charles Jones, Global Justice: Defending Cosmopolitanism; Matthew Paterson, Global Warming and Global Politics.",
     lists={"heads": ["List I", "List II"],
            "left": ["Huntington, S", "Holsti, K", "Jones, C", "Paterson, M"],
            "right": ["Global Justice : Defending Cosmopolitanism", "Global Warming and Global Politics",
                      "Political order in changing societies", "Peace and War: Armed conflict and International Order, 1648-1989"]})
P2.q(123, "901073", CID, MATCH,
     ["A-III, B-I, C-II, D-IV", "A-IV, B-III, C-I, D-II", "A-III, B-II, C-IV, D-I", "A-II, B-III, C-I, D-IV"], 2,
     "South Africa - Cyril Ramaphosa, Iran - Ebrahim Raisi, Spain - Pedro Sanchez, Fiji - Wiliame Katonivere.",
     lists={"heads": ["List I (Countries)", "List II (Leaders)"],
            "left": ["South Africa", "Iran", "Spain", "Fiji"],
            "right": ["Pedro Sanchez", "Wiliame Katonivere", "Ebrahim Raisi", "Cyril Ramaphosa"]})
P2.q(124, "901074", UN, MATCH,
     ["A-II, B-I, C-III, D-IV", "A-II, B-III, C-IV, D-I", "A-III, B-IV, C-I, D-II", "A-IV, B-I, C-II, D-III"], 3,
     "Secretariats: SAARC in Kathmandu, ASEAN in Jakarta, EU in Brussels, BIMSTEC in Dhaka.",
     lists={"heads": ["List I", "List II"],
            "left": ["SAARC", "ASEAN", "EU", "BIMSTEC"],
            "right": ["Brussels", "Dhaka", "Kathmandu", "Jakarta"]})
P2.q(125, "901075", HIST, MATCH,
     ["A-I, B-III, C-II, D-IV", "A-III, B-IV, C-I, D-II", "A-II, B-I, C-III, D-IV", "A-II, B-III, C-IV, D-I"], 2,
     "Lenin led the Bolshevik Revolution, Mao the Cultural Revolution, the JVP is a Sri Lankan movement and the Zanzibar Revolution (1964) took place in Africa.",
     lists={"heads": ["List I", "List II"],
            "left": ["Vladimir Lenin", "Mao Zedong", "Janatha Vimukthi Peramuna", "Zanzibar Revolution"],
            "right": ["Sri-Lanka", "Africa", "Bolsevik Revolution", "Cultural Revolution"]})
P2.q(126, "901076", HIST, "Arrange the following events in the order of their occurrence using the correct codes given below\n" + SC,
     ["(A), (B), (C), (D), (E)", "(C), (D), (E), (A), (B)", "(B), (C), (A), (D), (E)", "(E), (A), (C), (B), (D)"], 2,
     "Iran-Iraq War 1980, USSR dissolved 1991, Lahore Declaration 1999, Global War on Terror 2001, CPEC 2013-15.",
     items=L("Global War on terrorism", "China-Pakistan Economic Corridor", "Iran - Irak War", "Dismantling of the USSR", "Lahore Declaration"))
P2.q(127, "901077", HIST, "Arrange the following events in the order of their sequencial order\n" + SC,
     ["(A), (B), (C), (D), (E)", "(D), (A), (C), (B), (E)", "(C), (A), (B), (E), (D)", "(A), (D), (E), (B), (C)"], 3,
     "US independence 1776, Myanmar 1948, ASEAN 1967, end of apartheid (laws repealed 1991, majority rule 1994) and Yugoslavia's final dissolution (2003/2006); NTA's order is C, A, B, E, D.",
     items=L("Independence of Myanmar", "Formation of ASEAN", "Independence of USA", "Dissolution of Yugoslovia", "End of Apartheid in South Africa"))
P2.q(128, "901078", CID, "Arrange the following environmental declarations in their sequencial order\n" + SC,
     ["(A), (B), (C), (D), (E)", "(B), (C), (A), (D), (E)", "(B), (A), (E), (C), (D)", "(C), (B), (A), (D), (E)"], 3,
     "Montreal Protocol 1987, UNFCCC 1992, Kyoto Protocol 1997, Paris Agreement 2015, Glasgow 2021.",
     items=L("United Nations Framework Convention on Climate Change", "Montreal Protocol", "Paris Climate Deal", "Glassow declaration", "Kyoto protocol"))
P2.q(129, "901079", UN, "Arrange the following organizations in the order of their foundational year:\n" + SC,
     ["(A), (B), (C), (D), (E)", "(C), (D), (A), (E), (B)", "(B), (C), (A), (D), (E)", "(D), (A), (C), (B), (E)"], 4,
     "ILO 1919, World Bank 1944-45, ICJ 1945-46, UNDP 1965, ADB 1966.",
     items=L("World Bank", "UNDP", "The ICJ", "ILO", "Asian Development Bank"))
P2.q(130, "901080", IG, "Arrange the following in order of (Defence Minister, Govt. of India) succession :-\n" + SC,
     ["(A), (B), (C), (D), (E)", "(A), (B), (D), (E), (C)", "(C), (A), (B), (D), (E)", "(E), (A), (D), (B), (C)"], 2,
     "Baldev Singh (1947), Jagjivan Ram (1970s), Mulayam Singh Yadav (1996), George Fernandes (1998), Nirmala Sitharaman (2017).",
     items=L("Sardar Baldev Singh", "Jagjivan Ram", "Nirmala Sitaraman", "Mulyam Singh Yadav", "George Fernandes"))
P2.q(131, "901081", IFP, "Arrange the following Foreign Minister, Govts. of India in order of succession\n" + SC,
     ["(A), (B), (C), (D), (E)", "(A), (B), (D), (E), (C)", "(A), (B), (E), (D), (C)", "(B), (C), (D), (A), (E)"], 3,
     "Swaran Singh (1964-66, 1970-74), Vajpayee (1977-79), N.D. Tiwari (1986-87), Jaswant Singh (1998-2002), S.M. Krishna (2009-12).",
     items=L("Sardar Swarn Singh", "Attal Bihari Vajpayee", "S.M. Krishna", "Jaswant Singh", "N.D. Tiwari"))
P2.q(132, "901082", HIST, "Arrange the following events chronologically\n" + SC,
     ["(E), (B), (A), (C),(D)", "(D), (C), (A), (B), (E)", "(A), (B), (D), (E),(C)", "(B), (C), (E), (A), (D)"], 1,
     "Philippine independence was declared in 1898, Egypt 1922, India 1947, Ceylon 1948, Namibia 1990.",
     items=L("India's Independence", "Egypt Independence", "Independence of Ceylon (Sri Lanka)", "Independence of Namibia", "Independence of Philippines"))
P2.q(133, "901083", HIST, "Arrange the following events chronologically\n" + SC,
     ["(A), (B), (C), (D), (E)", "(A), (E), (D), (C), (B)", "(B), (C), (E), (D), (A)", "(B), (D), (A), (E), (C)"], 2,
     "Lenin's NEP 1921, containment 1947, IAEA 1957, NAM 1961, perestroika and glasnost 1985-86.",
     items=L("New-economic policy (NEP)", "Perestoika and glasnost", "NAM", "IAEA", "Containment of Communisms"))
P2.q(134, "901084", AM, "Arrange the following US Presidents in 'oder of succession'\n" + SC,
     ["(A), (B), (C), (D), (E)", "(E), (B), (A), (C), (D)", "(B), (A), (C), (D), (E)", "(A), (B), (D), (C), (E)"], 3,
     "Lincoln (1861), Eisenhower (1953), Reagan (1981), Clinton (1993), Obama (2009).",
     items=L("Eisenhower", "Lincoln", "Reagan", "Clinton", "Obama"))
P2.q(135, "901085", HIST, "Arrange the following wars in 'order of Precedence'\n" + SC,
     ["(A), (B), (C), (D), (E)", "(A), (B), (C), (E), (D)", "(D), (A), (B), (C), (E)", "(A), (C), (B), (E), (D)"], 2,
     "Russo-Japanese 1904-05, Korean 1950-53, Sino-Indian 1962, Bangladesh 1971, Russia-Ukraine 2022.",
     items=L("Russo-Japanese War", "Korean War", "Sino-Indian War", "Russia-Ukraine War", "Bangladesh libration War"))
P2.q(136, "901086", PT, AR2_STEM + "\nIn the light of the above statements, choose the most appropriate answer from the options given below",
     AR2, 1,
     "In Kautilya's mandala the aakranda is the rear ally and the aakrandasara is the rear ally's friend; R's definition of aakranda explains A.",
     items=[["Assertion (A)", "'Aakranda-asara' meant 'rear ally's friend' as per Kautilya's definition of friends and enemies."],
            ["Reason (R)", "Aakranda meant an 'ally in the rear' as per the Kautilya's definition of friend. Kautilya used these definitions to explain relationship of a state with other states in vicnity."]])
P2.q(137, "901087", WA, AR2_STEM + "\nIn the light of the above statements, choose the most appropriate answer from the options given below",
     AR2, 2,
     "NTA's key: both are correct and R is taken to explain A, Saudi Arabia's Sunni identity being defined against Shia Iran in their rivalry.",
     items=[["Assertion (A)", "Saudi Arabia is a Sunni dominated oil rich economy of the Middle East."],
            ["Reason (R)", "Iron is a predominantly Shia dominated muslim country and is at regular conflict with Saudi Arabia due to Shia-Sunni conflict."]])
P2.q(138, "901088", IRT, AR2_STEM + "\nIn the light of the above statements,choose the most appropriate answer from the options given below",
     AR2, 3,
     "Politics among Nations is the classic realist text, but realism, liberalism and constructivism are major IR theories, so R is false.",
     items=[["Assertion (A)", "Book 'Politics among Nations' by Hans Morgenthau is a classic statement of the realist approach"],
            ["Reason (R)", "Realism, liberalism and constructvism are not related to theories of International Relations."]])
P2.q(139, "901089", PT, "Given below are two statements:\nIn the light of the above statements, choose the correct answer from the options given below",
     SI_T, 1,
     "Kautilya makes the king's duty the welfare and prosperity of the people and protecting dharma, and names philosophy (anvikshiki), the three Vedas, economics (varta) and science of government (dandaniti) as the four sciences.",
     items=[["Statement I", "The duties of a state are to safeguard the welfare of people, to promote their economic well-being and to preserve Dharma."],
            ["Statement II", "Traditionally; Philosophy, the Three Vedas, Economics and the Science of Government are considered to be the four branches of knowledge."]])
P2.q(140, "901090", PT, "Given below are two statements:\nIn the light of the above statements, choose the correct answer from the options given below",
     SI_T, 3,
     "NTA's key is both false: Aristotle said the state comes into existence for the sake of life and continues for the sake of the good life, and German idealists stressed the state, not extraordinary individual powers.",
     items=[["Statement I", "According to Aristotle, \"State comes into existence for the sake of good life\"."],
            ["Statement II", "The German idealists have laid great emphasis on extraordinary powers of individuals."]])
P2.q(141, "901091", CP, "One of the most potent ideology of the modern world explained in the passage relates to:",
     ["Nationalism and patriotism", "Nationalism and globalisation", "Patriotic fervour", "Nationalism"], 4,
     "The passage opens: Nationalism is a disputed but undeniably potent ideology of the modern world.", group="k1")
P2.q(142, "901092", CP, "Nationalism, as per passage included following example countries",
     ["Rwanda, Uganda and Bosnia", "Rwanda, Ireland and Uganda", "Rwanda, Bosnia and Ireland", "Ireland, Bosnia, Rwanda and Uganda"], 3,
     "The passage cites civil war in Rwanda, Ireland and Bosnia; Uganda is not mentioned.", group="k1")
P2.q(143, "901093", CP, "History of modern world bears witness to conflicts emerging from Europe over which all national issues?",
     ["Patriotism in Europe", "Identity and Integrity", "Foreign Policy and technology", "Interior Policy and integrity"], 2,
     "The conflicts arose 'over disputes about national identity and integrity'.", group="k1")
P2.q(144, "901094", CP, "Disinterested academics may bring political legitimacy that appeals to :-",
     ["National Character", "International approach", "National military power", "International treaties"], 1,
     "Populations 'are still swayed by appeals to their national character'.", group="k1")
P2.q(145, "901095", CP, "Nationalism is viewed with the view point that indicates:-",
     ["Predictability, terrorism and realism", "Passion, myth and emotions", "Groupism, politics and power", "Favour, will and plans"], 2,
     "The passage speaks of nationalism's capacity to accelerate passion, myth and ambition, closest to option 2.", group="k1")
P2.q(146, "901096", IFP, "Which country and its ruling country were studied by SC Bose for gaining independence:",
     ["Britain and Russia", "Czechoslovakia and Austria", "Czechoslovakia and Poland", "Czechoslovakia and Rusia"], 2,
     "Bose studied the Czechoslovak legion that sought freedom from Austrian domination.", group="k2")
P2.q(147, "901097", TB, "Which book was authored by SC Bose?",
     ["Europe and East Asia", "Freedom at Mid Night", "The Indian Struggle", "India's Spokesman Abroad"], 3,
     "The passage names Bose's 'The Indian Struggle' (1935).", group="k2")
P2.q(148, "901098", IFP, "Which countries were of major interest to Subhash Chandra Bose :-",
     ["Czechoslovakia and Poland", "Germany and France", "UK and Germany", "Poland and Russia"], 1,
     "The passage opens: Czechoslovakia and Poland were two countries of special interest to SC Bose.", group="k2")
P2.q(149, "901099", TB, "Who wrote the article 'Europe : Today and Tomorrow'?",
     ["J L Nehru", "M K Gandhi", "Aruna Asif Ali", "S C Bose"], 4,
     "Bose wrote 'Europe : Today and Tomorrow' while recuperating in Dalhousie.", group="k2")
P2.q(150, "901100", IFP, "Which of the following leaders said : \"If war comes, it will come as a result of a German Challenge to the status quo in Central and Eastern Europe\".",
     ["S C Bose", "J L Nehru", "Mohd Ali Jinnah", "M K Gandhi"], 1,
     "The passage attributes this argument to Bose in 'Europe : Today and Tomorrow'.", group="k2")
