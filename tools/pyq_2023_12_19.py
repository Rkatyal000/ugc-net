"""UGC-NET December 2023 · 2023-12-19 · Shift 2 — real UGC-NET Politics incl. IR (090) paper, transcribed verbatim."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyqformat import PYQPaper

META = {"exam": "UGC-NET December 2023", "date": "2023-12-19", "shift": "Shift 2",
        "source_pdf": "ugc_net_90_politics_ir_19-dec_2023_qp.pdf", "key": "data/pyq/pyq-2023-12-19.key.json"}
P1 = PYQPaper("paper1")
P2 = PYQPaper("paper2")

SC = "Choose the correct answer from the options given below :"
SI_STEM = "Given below are two statements :"
SI_TAIL = "In the light of the above statements, choose the most appropriate answer from the options given below :"
SI_C = ["Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect",
        "Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct"]
SI_T = ["Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
        "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"]
AR_STEM = ("Given below are two statements : one is labelled as Assertion (A) and the other is labelled as Reason (R).")
AR = ["Both (A) and (R) are correct and (R) is the correct explanation of (A)",
      "Both (A) and (R) are correct but (R) is not the correct explanation of (A)",
      "(A) is correct but (R) is not correct", "(A) is not correct but (R) is correct"]
MATCH = "Match List - I with List - II.\n" + SC


def L(*texts):
    return [[chr(65 + i), t] for i, t in enumerate(texts)]


GROUPS1 = {
    "g1": {"title": "The following table shows the number of employees working in five different colleges A-E, alongwith the ratio of Males to Females [M : F] among them. Based on the data in the table, answer the questions that follow.",
           "text": "College-wise Details of Employees",
           "table": {"headers": ["College", "Number of Employees", "Ratio M : F"],
                     "rows": [["A", "3040", "13 : 6"], ["B", "3360", "4 : 3"], ["C", "2920", "9 : 11"],
                              ["D", "2760", "10 : 13"], ["E", "2840", "13 : 7"]]}},
    "g32": {"title": "MS-EXCEL screenshot (Question 32)",
            "table": {"headers": ["", "A", "B", "C", "D"],
                      "rows": [["1", "Product Code", "State", "Quality", ""], ["2", "A1", "HP", "A", ""],
                               ["3", "A2", "MP", "A", ""], ["4", "A3", "UP", "A", ""], ["5", "A4", "UP", "B", ""],
                               ["6", "A5", "UP", "B", ""], ["7", "", "", "", ""]]}},
    "g2": {"title": "Read the passage and answer the questions that follow :",
           "text": (
               "Science and the techniques to which it has given rise have changed human life during the last hundred and fifty "
               "years more than it had been changed since men took to agriculture, and the changes that are being wrought by "
               "science continue at an increasing speed. There is no sign of any new stability to be attained on some scientific "
               "plateau. On the contrary, there is every reason to think that the revolutionary possibilities of science extend "
               "immeasurably beyond what has so far been realised. Can the human race adjust itself quickly enough to these "
               "vertiginous transformations, or will it, as innumerable former species have done, perish from lack of adaptability? "
               "The dinosaurs were, in their day, the lords of creation, and if there had been philosophers among them, not one "
               "would have foreseen that the whole race might perish. But they became extinct because they could not adapt "
               "themselves to a world without swamps. In the case of man and science there is a wholly new factor, namely that man "
               "himself is creating the changes of environment to which he will have to adjust himself with unprecedented "
               "rapidity. But, although man through his scientific skill is the cause of the changes of environment, most of these "
               "changes are not willed by human beings. Although they come about through human agencies, they have, or at any rate "
               "have had so far, something of the inexorable inevitability of natural forces. Whether Nature dried up the swamps or "
               "men deliberately drained them, makes little difference as regards the ultimate result. Whether men will be able to "
               "survive the changes of environment that their own skill has brought about is an open question. If the answer is in "
               "the affirmative, it will be known some day; if not, not. If the answer is to be in the affirmative, men will have to "
               "apply scientific ways of thinking to themselves and their institutions.")},
}
GROUPS2 = {
    "k1": {"title": "Read the following passage and answer the following questions :",
           "text": (
               "The Kautilyan Economy\n"
               "The 'Arthashastra' is one of the world's oldest treatises on the economic administration of a state. The aim of the "
               "three main types of economic activities - agriculture, cattle rearing and trade, was to generate resources in the form "
               "of grains, cattle, gold, forest produce and labours. Using these, the king obtained a treasury and an army which were "
               "then used to bring under his control both own people and the people of the enemy. Wealth alone enabled the creation "
               "of more wealth. A king with a depleated treasury ate into the very vitality of the country.\n"
               "The wealth of the state was the toality of the surplus stored in the king's treasury, the commodity warehouse, the "
               "granary, the store for forest produce and the ordnance depots. Of these, the treasury was the most important; the king "
               "was advised to devote his best attention to it, because all the activities of the state depended on it.")},
    "c1": {"title": "Read the following passage and answer the questions :",
           "text": (
               "SecuringCyber Space\n"
               "Transitioning to 'Clouds offers immense benefits, especially, in terms of cost, flexibility, scalability and agility. "
               "Cloud technology is a great opportunity for users, service and technology provider organisations. However, there are "
               "major challenges - non tarrif barriers in the form of restrictions on the global data flows, jurisdictional issues "
               "because of location of servers in the cloud, stringent investigations/ Surveillance regulations in countries that give "
               "legal rights to Law Enforcement Agencies for accessing data, concerns over security and privacy of sensitive business "
               "and personal information hosted in the cloud and sharing of ownership and accountability between the user and provider "
               "organisations. Full potential of the cloud can only be realised if these challenges are addressed through appropriate "
               "policy measures, standard contracts, legislation and diplomacy.")},
}

# =====================================================================================
# PAPER I (General Paper on Teaching & Research Aptitude)
# =====================================================================================
DI = "Data Interpretation"
P1.q(1, "87827041980", DI, "What is the total number of male employees taking all the Colleges together ?",
     ["8120", "8240", "8360", "8560"], 3,
     "Males: A 3040x13/19 = 2080, B 3360x4/7 = 1920, C 2920x9/20 = 1314, D 2760x10/23 = 1200, E 2840x13/20 = 1846; total = 8360.",
     group="g1")
P1.q(2, "87827041981", DI, "What is the average number of female employees taking all the colleges together ?",
     ["1312", "1372", "1336", "1292"], 1,
     "Females: A 960, B 1440, C 1606, D 1560, E 994; total 6560, average = 6560/5 = 1312.", group="g1")
P1.q(3, "87827041982", DI,
     "The number of male employees working in Colleges A and C together is approximately _______ % more than the number of female employees working in colleges B and D together.",
     ["9", "15", "11", "13"], 4,
     "Males A + C = 2080 + 1314 = 3394; females B + D = 1440 + 1560 = 3000; (3394 - 3000)/3000 = 13.1%, i.e. about 13%.",
     group="g1")
P1.q(4, "87827041983", DI, "What is the ratio of female employees working in College D to that in College E?",
     ["7:4", "780 : 497", "390 : 491", "9:5"], 2,
     "Females in D = 2760x13/23 = 1560 and in E = 2840x7/20 = 994; 1560 : 994 = 780 : 497.", group="g1")
P1.q(5, "87827041984", DI, "The number of employees working in College C is approximately _______ % more than that in College D.",
     ["8", "6", "4", "10"], 2,
     "(2920 - 2760)/2760 = 160/2760 = 5.8%, approximately 6%.", group="g1")

TA = "Teaching Aptitude"
P1.q(6, "87827041985", TA,
     "An economics teacher wants to create an infographics to explain supply and demand to her students. Which of the following tools would be most suitable ?",
     ["Edpuzzle", "Canva", "Quizlet", "Mindmeister"], 2,
     "Canva is a graphic-design tool with ready infographic templates; Edpuzzle is for interactive video, Quizlet for flashcards and Mindmeister for mind maps.")
P1.q(7, "87827041986", TA, SI_STEM + "\n" + SI_TAIL, SI_C, 1,
     "Norm-referenced interpretation compares a score with those of other examinees; criterion-referenced interpretation compares performance with a defined behavioural domain or standard. Both statements are correct.",
     items=[["Statement I", "Norm referencing is used to interpret a score of an individual by comparing it with those of other individuals."],
            ["Statement II", "Criterion referencing is used to interpret a person's performance by comparing it to some specified behavioural domain."]])
P1.q(8, "87827041987", TA, "Which of the following are the elements of observational learning ?\n" + SC,
     ["(B), (C) and (D) Only", "(A) and (E) Only", "(A), (B), (D) and (E) Only", "(C) Only"], 3,
     "Bandura's observational learning involves attention, retention, (motor) production/reproduction and motivation; identification is not one of the four processes.",
     items=L("Production", "Attention", "Identification", "Retention", "Motivation"))
P1.q(9, "87827041988", TA, "In 'VARK' model of learning styles, 'A' stands for",
     ["Auspicious", "Augmentary", "Authentic", "Aural"], 4,
     "Fleming's VARK stands for Visual, Aural (auditory), Read/write and Kinesthetic.")
P1.q(10, "87827041989", TA,
     "When a very bright light is incident on our eyes, we immediately close our eyelids. This is an example of",
     ["Biological instincts", "Reflex actions", "Desired instincts", "Intrapersonal instincts"], 2,
     "Blinking at a sudden bright light is an involuntary, automatic response to a stimulus, i.e. a reflex action.")

RA = "Research Aptitude"
P1.q(11, "87827041990", RA, "Identify the disadvantages of open ended questions in survey research.\n" + SC,
     ["(A) and (B) Only", "(B) and (C) Only", "(A) and (C) Only", "(A), (B) and (C)"], 2,
     "Not suggesting answers to respondents is an advantage of open-ended questions; their disadvantages are that they take interviewers longer to administer and demand more effort from respondents.",
     items=L("The questions do not suggest certain kinds of answer to respondents.",
             "They are time consuming for interviewers to administer.", "They require greater effort from respondents."))
P1.q(12, "87827041991", RA,
     "In a reference written in APA style, arrange the information pertaining to the reference in correct order.\n" + SC,
     ["(A), (B), (C), (D)", "(B), (A), (C), (D)", "(D), (C), (B), (A)", "(C), (D), (B), (A)"], 4,
     "An APA journal reference runs Author (year). Title of the article. Journal, Volume(issue), pages. DOI, so the order is C, D, B, A.",
     items=L("DOI number", "Volume number", "Name of author", "Title of the article"))
P1.q(13, "87827041992", RA, "A research study is said to have heuristic value if :",
     ["It leads to no further research", "It generates more research", "Its results lack consistency", "Its results lack validity"], 2,
     "A study has heuristic value when it stimulates new questions and generates further research.")
P1.q(14, "87827041993", RA,
     "An entrance examination with objective type questions is conducted. For each correct answer, 1 mark is awarded and for each incorrect answer 0.25 marks are deducted. The number of marks scored by candidates who appeared in the examination, is an example of:",
     ["nominal variable", "discrete variable", "ordinal variable", "continuous variable"], 2,
     "Marks can take only separate countable values in steps of 0.25 (no values in between), so the score is a discrete variable.")
P1.q(15, "87827041994", RA, SI_STEM + "\n" + SI_TAIL, SI_C, 1,
     "Animal-research ethics literature notes that medical research usually involves pain or distress for animals, whereas psychological research is usually benign with little, if any, discomfort. Both statements are correct.",
     items=[["Statement I", "Medical research usually involves pain or distress in animals."],
            ["Statement II", "Psychological research is usually benign and may involve little, if any, discomfort for the animals."]])

CO = "Communication"
P1.q(16, "87827041995", CO, "A photograph constitutes a/an :",
     ["Protective text", "Refined text", "Closed text", "Open text"], 4,
     "A photograph is polysemic and open to many readings by different viewers, so in semiotic terms it is an open text.")
P1.q(17, "87827041996", CO, "The Buddhist concept of communication is marked by :",
     ["Mono-causality", "Dyadic causality", "Multi-causality", "Skewed causality"], 3,
     "Based on dependent co-origination (paticca samuppada), the Buddhist view sees communication as arising from many interdependent causes and conditions, i.e. multi-causality.")
P1.q(18, "87827041997", CO, "At present, cyber communication is a :",
     ["Fictitious reality", "Palpable reality", "Futuristic reality", "Conventional reality"], 2,
     "Cyber communication is now an everyday, tangible part of life, a palpable reality rather than a futuristic or fictitious one.")
P1.q(19, "87827041998", CO,
     "The main objectives of public policy sphere communication is to involve citizens in :\n" + SC,
     ["(A), (B) and (C) Only", "(B), (C) and (D) Only", "(C), (D) and (E) Only", "(A), (D) and (E) Only"], 1,
     "Public-sphere policy communication seeks citizens' participation in generating ideas, critiquing policy and innovative practices; ignoring opposition and promoting stereotypes are its antithesis.",
     items=L("Idea generation", "Policy critique", "Innovative policy practices", "Ignoring oppositional views",
             "Promotion of stereotypes"))
P1.q(20, "87827041999", CO, SI_STEM + "\n" + SI_TAIL, SI_T, 1,
     "Western linear models analysed communicative elements (sender, message, receiver) individually, while the Buddhist approach stresses that each element is contextual and interdependent. Both statements are true.",
     items=[["Statement I", "Western communication models examined the relationship among communicative elements on an individual basis."],
            ["Statement II", "The Buddhist concept of communication emphasises the contextualisation of each of the communicative elements."]])

MR = "Mathematical Reasoning"
P1.q(21, "87827042000", MR,
     "A man, a woman and a boy can do a piece of work in 6, 9 and 18 days, respectively. How many boys should assist one man and one woman to do the work in one day ?",
     ["13", "15", "11", "10"], 1,
     "Man + woman do 1/6 + 1/9 = 5/18 of the work per day; the remaining 13/18 needs 13 boys at 1/18 each.")
P1.q(22, "87827042001", MR,
     "A family consists of 6 members namely A, B, C, D, E and F. B is the brother-in-law of C's mother. C is the father of F. D is the father of A and F is the grandson of D. There are two female members in the family. Which of the following pairs represent the female members in the family ?",
     ["A and D", "D and E", "A and E", "B and C"], 3,
     "D is grandfather of F through his son C, so C's mother (D's wife) is E and B is D's brother; D, B, C, F are male, leaving A (D's daughter) and E as the two females.")
P1.q(23, "87827042002", MR,
     "Find the number that can replace question mark (?) in the series given below.\n1.5, 5, 10.5, 18, 27.5, 39, ?, ...",
     ["48.5", "52.5", "62.5", "72.5"], 2,
     "Differences are 3.5, 5.5, 7.5, 9.5, 11.5, so the next difference is 13.5: 39 + 13.5 = 52.5.")
P1.q(24, "87827042003", MR,
     "A child is looking for his father. He goes 100 meter towards east and then turns to his right and goes 30 meters. From there the child again turns to his right and goes for 40 meters. Where he finds his father at his uncle's place. How far is his uncle's place from the starting point of the child ?",
     ["30√5 meter", "40 meter", "40√5 meter", "30√10 meter"], 1,
     "Net displacement: 100 - 40 = 60 m east and 30 m south; distance = √(60² + 30²) = √4500 = 30√5 m.")
P1.q(25, "87827042004", MR,
     "In a certain coding language :\n(a) 1000 i.e. 10³ is coded as 1331\n(b) 125 i.e. 5³ is coded as 216\nHow 729 will be coded in that language ?",
     ["1000", "1728", "1331", "2197"], 1,
     "n³ is coded as (n+1)³: 10³ to 11³ = 1331, 5³ to 6³ = 216; so 729 = 9³ becomes 10³ = 1000.")

LR = "Logical Reasoning"
P1.q(26, "87827042005", LR, "Which of the following statements are contradictory to each other ?\n" + SC,
     ["(B) and (D) Only", "(A) and (B) Only", "(C) and (D) Only", "(A) and (D) Only"], 1,
     "E (No S is P) and I (Some S is P) are contradictories; A and B are contraries, C and D subcontraries, A and D subalterns.",
     items=L("All plants are fungi", "No plants are fungi", "Some plants are not fungi", "Some plants are fungi"))
P1.q(27, "87827042006", LR,
     "If the statement - \"All trucks are polluting vehicles\" is given as false, then which of the following statements can be immediately inferred to be true ?",
     ["Some trucks are polluting vehicles.", "Some trucks are not polluting vehicles.", "No trucks are polluting vehicles.",
      "No polluting vehicles are trucks."], 2,
     "If the A proposition is false, its contradictory O proposition (Some trucks are not polluting vehicles) must be true; the I and E forms remain undetermined.")
P1.q(28, "87827042007", LR,
     "Which of the following statements is equivalent to the statement - \"Some philosophers are not idealists.\"?",
     ["Some philosophers are not non-idealists.", "No idealists are philosophers.", "Some non-idealists are not philosophers.",
      "Some non-idealists are not non-philosophers."], 4,
     "The contrapositive of an O proposition is valid: Some S are not P is equivalent to Some non-P are not non-S, i.e. Some non-idealists are not non-philosophers.")
P1.q(29, "87827042008", LR,
     "Which fallacy is involved in the following statement \"Indian pharmaceutical companies are profitable, therefore, average Indian pharmaceutical company is profitable\"?",
     ["Fallacy of Division", "Hasty Generalisation", "Slippery Slope", "Fallacy of Accident"], 1,
     "It infers that what is true of the whole (the industry collectively) is true of its parts (each average company), which is the fallacy of division.")
P1.q(30, "87827042009", LR, SI_STEM + "\n" + SI_TAIL, SI_T, 4,
     "The Aristotelian syllogism is deductive and formal, not inductive, so Statement I is false; the Nyaya five-membered syllogism is both deductive-inductive and formal-material, so Statement II is true.",
     items=[["Statement I", "The Aristotelian syllogism is only inductive and formal."],
            ["Statement II", "Nyāya syllogism is deductive - inductive and formal-material."]])

ICT = "ICT"
P1.q(31, "87827042010", ICT,
     "An advantage to a business that uses Intranet capabilities is that it allows employees to share the business's information with",
     ["Customers.", "Each other.", "Competitors", "Former employees."], 2,
     "An intranet is a private network restricted to an organisation's own members, letting employees share information with each other.")
P1.q(32, "87827042011", ICT,
     "Consider the following MS-EXCEL screenshot that shows the product code, name of the state which produced the product and Quality of the product:\n"
     "Which of the following EXCEL formulae can be typed in Cell D1 to answer the question : How many different product codes form UP are of Grade \"A\" quality?\n" + SC,
     ["(A) and (B) Only", "(A) and (C) Only", "(B) and (C) Only", "(A), (B) and (C)"], 4,
     "COUNTIFS accepts criteria pairs in any order and treats \"UP\" and \"=UP\" identically, so all three formulae return 1 (only A3).",
     items=[["A", "= COUNTIFS (B2:B6, \"=UP\", C2:C6,\"=A\")"], ["B", "= COUNTIFS (C2:C6, \"=A\", B2:B6,\"=UP\")"],
            ["C", "= COUNTIFS (B2:B6, \"UP\", C2:C6, \"A\")"]], group="g32")
P1.q(33, "87827042012", ICT, SI_STEM + "\n" + SI_TAIL, SI_T, 4,
     "Defragmentation makes fragmented files contiguous (the reverse of Statement I), so I is false; a device controller interacts with the OS through its device driver, so II is true.",
     items=[["Statement I", "'Disk defragmentation' makes files that are contiguous in a disk as fragmented."],
            ["Statement II", "A device controller that controls a device will deal with the operating system through device driver."]])
P1.q(34, "87827042013", ICT,
     "Which of the following statements regarding Artificial Intelligence (AI) is/ are correct ?\n" + SC,
     ["(A) Only", "(A) and (B) Only", "(A) and (C) Only", "(B) and (C) Only"], 2,
     "AI powers spam filters and can reason with uncertain information; a system for capturing and displaying data on positions on earth's surface describes GIS, not AI.",
     items=L("AI systems can be used in email spam filters.", "AI systems are capable of analyzing uncertain information.",
             "An AI system is a system for capturing, storing, processing and displaying data related to positions on earth's surface."))
P1.q(35, "87827042014", ICT,
     "Which of the following features are available in word processing software such as MS-WORD ?\n" + SC,
     ["(A), (B) and (D) Only", "(A) and (C) Only", "(B) and (C) Only", "(A), (B) and (C) Only"], 4,
     "Word offers spell checker/thesaurus, page orientation and mail merge; slide transitions belong to presentation software like PowerPoint.",
     items=L("Spell checker and Thesaurus", "Page Orientation", "Mail Merge", "Slide Transitions"))

PDE = "People, Development & Environment"
P1.q(36, "87827042015", PDE, "Which one of the following is not caused by polluted water ?",
     ["Cholera", "Dysentery", "Typhoid", "Tuberculosis"], 4,
     "Cholera, dysentery and typhoid are water-borne; tuberculosis is an air-borne bacterial disease.")
P1.q(37, "87827042016", PDE, SI_STEM + "\n" + SI_TAIL, SI_C, 3,
     "Toxic chemicals do injure organs and organ systems (I correct); toxicants damaging the kidneys are nephrotoxic, hepatotoxic ones damage the liver (II incorrect).",
     items=[["Statement I", "Toxic chemicals often injure human organs and organ systems."],
            ["Statement II", "Toxicants that damage kidneys are called as Hepatotoxic."]])
P1.q(38, "87827042017", PDE,
     "Which of the following are related to 'source reduction' in integrated solid waste management?\n" + SC,
     ["(A), (B) and (C) Only", "(A), (C) and (E) Only", "(B), (C) and (D) Only", "(C), (D) and (E) Only"], 2,
     "Source reduction cuts the amount and toxicity of waste generated: reduced toxicity, less packaging and more durable products; composting and landfill handle waste after it is produced.",
     items=L("Reduced Toxicity", "Composting", "Less Packaging", "Landfill", "More durable products"))
P1.q(39, "87827042018", PDE, "Depletion of stratospheric ozone results into\n" + SC,
     ["(A), (B), (C) and (D) Only", "(A), (C) and (D) Only", "(B), (C), (D) and (E) Only", "(A), (B) and (C) Only"], 2,
     "Ozone depletion raises surface UV radiation, causing more skin cancer and significant impacts on terrestrial flora and fauna; it does not raise infra-red radiation and it increases (not decreases) cataracts.",
     items=L("Increase in the ultraviolet radiation", "Increase in infra-red radiation", "Increase in skin cancer",
             "Significant impact on terrestrial flora and fauna", "Decrease in cataract cases"))
P1.q(40, "87827042019", PDE, "Nitrous Oxide (N₂O).\n" + SC,
     ["(A), (D) and (E) Only", "(C), (D) and (E) Only", "(B) and (D) Only", "(A) and (E) Only"], 3,
     "N2O is laughing gas and a potent greenhouse gas; it is not a criteria air pollutant (NO2 is), not a main acid-rain agent and not classed as carcinogenic.",
     items=L("causes acid rain", "is laughing gas", "is carcinogenic", "is a green house gas", "is a criterion air pollutant"))

HE = "Higher Education System"
P1.q(41, "87827042020", HE, "The Michael Sadler commission was constituted to study the problems of :",
     ["Bombay University", "Madras University", "Poona University", "Calcutta University"], 4,
     "The Sadler Commission (1917-19) was the Calcutta University Commission.")
P1.q(42, "87827042021", HE, "The National Education Policy, 1986 recommended the establishment of _______ in the country.",
     ["Community colleges", "Open universities", "National universities of eminence", "Discipline-wise universities"], 2,
     "NPE 1986 promoted the open university system; IGNOU was set up in 1985 and state open universities followed.")
P1.q(43, "87827042022", HE, SI_STEM + "\n" + SI_TAIL, SI_T, 3,
     "Curzon's reforms reflected the official desire to control and restrict higher education (I true), but the Indian Universities Act 1904 was strongly opposed by Indian nationalists such as Gokhale (II false).",
     items=[["Statement I", "Curzon's university reforms reflected the official attitude towards the spread of higher education in India."],
            ["Statement II", "There was no resistance to the Indian universities Bill piloted by Curzon from any section of Indians."]])
P1.q(44, "87827042023", HE, MATCH,
     ["A-III, B-II, C-I, D-IV", "A-II, B-I, C-III, D-IV", "A-II, B-III, C-I, D-IV", "A-II, B-IV, C-I, D-III"], 3,
     "Panini - grammar, Jivaka - medicine, Bhaskara - astronomy, Kanada - physics (atomism).",
     lists={"heads": ["List-I (Ancient thinkers)", "List-II (Area of study)"],
            "left": ["Panini", "Jivaka", "Bhaskara", "Kanada"], "right": ["Astronomy", "Grammar", "Medicine", "Physics"]})
P1.q(45, "87827042024", HE, MATCH,
     ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-III, B-II, C-IV, D-I"], 1,
     "Bombay 1857, Delhi 1922, Utkal 1943, SNDT Women's University 1916.",
     lists={"heads": ["List-I (Name of University)", "List-II (Year of Establishment)"],
            "left": ["Bombay University", "Delhi University", "Utkal University", "S.N.D.T. Women University"],
            "right": ["1916", "1943", "1922", "1857"]})

CP = "Comprehension"
P1.q(46, "87827042026", CP, "Dinosaurs became extinct because of :",
     ["A massive earthquake", "Incessant rainfall", "Extreme cold", "Lack of adaptability"], 4,
     "The passage says dinosaurs became extinct because they could not adapt themselves to a world without swamps.", group="g2")
P1.q(47, "87827042027", CP, "In the scientific age who is responsible for the changing environment ?",
     ["Nature", "Man", "Natural Disasters", "Wars"], 2,
     "The passage says man himself, through his scientific skill, is creating the changes of environment.", group="g2")
P1.q(48, "87827042028", CP, "The main focus of the passage is on:",
     ["Extinction of Species", "Extinction of Dinosaurs", "Science and Human life", "Destruction of Forests"], 3,
     "The passage is about how science changes human life and whether humans can adapt; dinosaurs are only an analogy.", group="g2")
P1.q(49, "87827042029", CP, "\"If the answer is in the affirmative\" refers to the question related to :",
     ["Changes in environment", "Human survival", "Human extinction", "Changes in scientific approach"], 2,
     "The preceding sentence asks whether men will be able to survive the changes of environment, i.e. human survival.", group="g2")
P1.q(50, "87827042030", CP, "According to the passage the following are true :\n" + SC,
     ["(A), (D) and (E) Only", "(A), (B) and (E) Only", "(A) and (E) Only", "(B), (C) and (E) Only"], 1,
     "Science changes life at increasing speed (A), mankind may perish from lack of adaptability (D), and human-made changes have had the inevitability of natural forces (E); the passage denies a plateau (B) and does not say man will definitely perish (C).",
     items=L("Science is bringing about rapid changes.", "There is every likelihood that a scientific plateau will be reached.",
             "Man will definitely perish like the Dinosaurs.",
             "There are chances that mankind may become extinct due to lack of adaptability.",
             "Changes in the environment made through human agencies have so far shown almost the same inexorable inevitability as that of natural forces in the past."),
     group="g2")

# =====================================================================================
# PAPER II (Politics including International Relations)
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
TBA = "Thinkers, Books & Authors"
CID = "Contemporary International Developments"
PT = "Political Theory & Thought"
CPA = "Comparative Politics & Political Analysis"
IGP = "Indian Government & Politics"

P2.q(51, "87827042031", IRT, "The Realist approach to international politics is focused on :",
     ["State of peace", "Disarmament", "Power politics", "Decolonization"], 3,
     "Realism sees international politics as a struggle for power among states, i.e. power politics.")
P2.q(52, "87827042032", TBA, "According to Michael Foucault, there is link between :",
     ["Arms and military power", "Animal and environment security", "Power and knowledge", "Arms race and power"], 3,
     "Foucault's power/knowledge thesis holds that power and knowledge directly imply one another.")
P2.q(53, "87827042033", IRT, "The discipline of International Relations emerged after :",
     ["The Second World War", "West Phalian Treaty", "The First World War", "Rise of Stalin"], 3,
     "IR became an academic discipline after the First World War, with the Woodrow Wilson Chair at Aberystwyth in 1919.")
P2.q(54, "87827042034", IRT, "According to Keohane and Nye International Relations are defined by :",
     ["Cultural Race", "Intra-state rivalry", "Complex interdependence", "Human security"], 3,
     "Keohane and Nye's Power and Interdependence (1977) characterised world politics by complex interdependence.")
P2.q(55, "87827042035", HIST, "The Treaty of Westphalia took place in the year :",
     ["1468", "1660", "1648", "1948"], 3,
     "The Peace of Westphalia ending the Thirty Years' War was concluded in 1648.")
P2.q(56, "87827042036", IFP, "Which port in Iran is of economic and strategic significance for India ?",
     ["Hambantota port", "Djibouti port", "Chabahar port", "Port of Victoria"], 3,
     "India is developing the Shahid Beheshti terminal at Chabahar in Iran as a gateway to Afghanistan and Central Asia.")
P2.q(57, "87827042037", UN, "Which Country joined the SCO as the ninth member ?",
     ["Iraq", "Iran", "Japan", "Nepal"], 2,
     "Iran became the ninth full member of the SCO at the July 2023 virtual summit chaired by India.")
P2.q(58, "87827042038", HIST, "The Second World War would not have happened without :",
     ["Rise of China", "Rise of Hitler", "Growing power of Brazil", "Role of India"], 2,
     "Hitler's rise and Nazi Germany's expansionism (culminating in the invasion of Poland) are seen as the decisive cause of the Second World War.")
P2.q(59, "87827042039", IRT, "Marxist considered the First World War as :",
     ["Environmental war", "War for peace", "Imperialist war", "War for Democratic balance of power"], 3,
     "Lenin and other Marxists described the First World War as an imperialist war among capitalist powers over colonies and markets.")
P2.q(60, "87827042040", UN, "Which of the following is known as 'Alliance of East' ?",
     ["NAFTA", "BRICS", "SCO", "QUAD"], 3,
     "The Shanghai Cooperation Organisation is often described as the 'Alliance of the East' (an eastern counterweight to NATO).")
P2.q(61, "87827042041", HIST, "International politics during Cold War period can be characterised as :",
     ["Unipolar", "Bipolar", "Multipolar", "Polycentric"], 2,
     "The Cold War system was dominated by two superpowers, the US and the USSR, i.e. bipolar.")
P2.q(62, "87827042042", TBA, "Samuel Huntington's 'Clash of Civilization' focused on tension between :",
     ["East and West", "North and South", "Nations and group from 'different civilisations'", "US and Russia"], 3,
     "Huntington argued that the principal conflicts would occur between nations and groups of different civilizations.")
P2.q(63, "87827042043", HIST, "The United States of America proposed the Marshall plan for:",
     ["Rebuilding of Australia", "Rebuilding of Indonesia", "Rebuilding of Europe", "Rebuilding of Africa"], 3,
     "The Marshall Plan (European Recovery Program, 1947-48) financed the reconstruction of Western Europe.")
P2.q(64, "87827042044", IRT, "Globalization can best be defined as :",
     ["Challenge to liberalism", "Increasing interdependence among nations", "Increasing rivalries between China and North Korea",
      "Cold War Status quo"], 2,
     "Globalization denotes the growing interconnectedness and interdependence of states, economies and societies.")
P2.q(65, "87827042045", TBA, "Fukuyama's 'End of History' is linked to :",
     ["End of Liberalism", "Emergence of critical theories", "Triumph of Liberalism", "Emergence of Myanmar"], 3,
     "Fukuyama argued that the end of the Cold War marked the triumph of Western liberal democracy as the end point of ideological evolution.")
P2.q(66, "87827042046", CID, "Which country joined the International Solar Alliance (ISA) in 2023 ?",
     ["Japan", "Brazil", "Algeria", "Bolivia"], 2,
     "The official key gives Bolivia, which signed the ISA Framework Agreement in 2023; Japan and Brazil were already signatories.")
P2.q(67, "87827042047", AM, "The US Strategic Defense Initiative (SDI) program was associated with which administration?",
     ["Carter", "Reagan", "Kennedy", "Clinton"], 2,
     "President Reagan announced the SDI ('Star Wars') missile-defence programme in 1983.")
P2.q(68, "87827042048", TBA, "Clausewitz considered war as a :",
     ["Defense weapon to destroy enemy", "Political weapon continuation of politics by other means",
      "Weapon of peace during cold war period", "Weapon of culture"], 2,
     "Clausewitz's On War famously calls war the continuation of politics (policy) by other means.")
P2.q(69, "87827042049", EU, "In which year the European Economic Community was established ?",
     ["1949", "1950", "1957", "1962"], 3,
     "The EEC was created by the Treaty of Rome signed in 1957 (in force 1958).")
P2.q(70, "87827042050", SEA,
     "In the Permanent Court of Arbitration (PCI, Hague in July 2016) rejected China's claim and sovereign rights over:",
     ["Antarctica", "Africa", "South China Sea", "Indian Ocean"], 3,
     "In Philippines v. China (July 2016) the PCA tribunal rejected China's nine-dash-line historic rights claim in the South China Sea.")
P2.q(71, "87827042051", UN, "Which year the UN Peacekeeping Commission was established ?",
     ["2003", "2005", "2006", "2007"], 2,
     "The UN Peacebuilding Commission was established in December 2005 by concurrent GA and SC resolutions.")
P2.q(72, "87827042052", UN, "Which UN Organ functions from Peace Palace in The Hague ?",
     ["UN Security Council (UNSC)", "General Assembly (GA)", "Economic and Social Council", "International Court of Justice"], 4,
     "The International Court of Justice sits at the Peace Palace in The Hague.")
P2.q(73, "87827042053", IFP, "India adopted policy of Non-Alignment to keep itself aloof from :",
     ["Economic powers", "United Nations", "Superpowers Rivalry", "European Union"], 3,
     "Non-alignment kept India out of the Cold War blocs and the rivalry between the superpowers.")
P2.q(74, "87827042054", IFP, "Security and Growth for All in the Region (SAGAR) refers to :",
     ["Space security", "Maritime security", "Human welfare", "Feminism"], 2,
     "SAGAR, announced by PM Modi in 2015, is India's Indian Ocean maritime security and cooperation vision.")
P2.q(75, "87827042055", IFP, "Who was India's Defense Minister during India China war, 1962 ?",
     ["G.B. Pant", "V.K. Krishna Menon", "Jagjivan Ram", "R.N. Thapar"], 2,
     "V.K. Krishna Menon was Defence Minister in 1962 and resigned after the debacle.")
P2.q(76, "87827042056", SA, "The Indus Water Treaty of 1960 was signed in which of the following city ?",
     ["Lahore", "New Delhi", "Karachi", "Islamabad"], 3,
     "Nehru and Ayub Khan signed the Indus Waters Treaty in Karachi on 19 September 1960.")
P2.q(77, "87827042057", SA, "Where is headquarter of BIMSTEC located ?",
     ["Dhaka", "Colombo", "Bangkok", "Kathmandu"], 1,
     "The BIMSTEC permanent secretariat is in Dhaka, Bangladesh (opened 2014).")
P2.q(78, "87827042058", IFP,
     "Which of the following two countries elevated their strategic partnership with the initiative on Critical and Emerging Technology (iCET) in 2023?",
     ["India and Russia", "India and United States", "United States and Russia", "India and European Union"], 2,
     "The India-US initiative on Critical and Emerging Technology (iCET) was launched by the two NSAs in January 2023.")
P2.q(79, "87827042059", PT, "The concept of Vasudhaiva Kutumbkam originated from :",
     ["Maha Upanishad", "Discovery of India", "My Experiments with Truth", "Geetanjali"], 1,
     "'Vasudhaiva Kutumbakam' (the world is one family) comes from the Maha Upanishad.")
P2.q(80, "87827042060", CID, "The International Day of Yoga is celebrated every year globally on :",
     ["June 30", "June 21", "July 30", "July 21"], 2,
     "UNGA resolution 69/131 (2014) proclaimed 21 June as the International Day of Yoga.")
P2.q(81, "87827042061", CID,
     "During 2023 New Delhi G-20 Summit, India announced a mega infra-economic project, the India-Middle East-Europe Economic corridor. Which one of the following is not the part of the corridor?",
     ["UAE", "European Union", "Saudi Arabia", "Russia"], 4,
     "The IMEC MoU was signed by India, the US, Saudi Arabia, UAE, France, Germany, Italy and the EU; Russia is not part of it.")
P2.q(82, "87827042062", AF, "Azali Assoumani is the :",
     ["Chairperson of the African Union", "President of WHO", "Chairman of UN Committee on Ukraine Crisis",
      "New Secretary General of G-20"], 1,
     "Comoros President Azali Assoumani was the 2023 Chairperson of the African Union, which joined the G20 at the New Delhi summit.")
P2.q(83, "87827042063", IGP,
     "Under the Constitution of India, 'Promotion of international peace and security' is the part of :",
     ["Fundamental duties", "Preamble", "Directive Principles of State Policy", "Fundamental Rights"], 3,
     "Article 51, a Directive Principle, directs the State to promote international peace and security.")
P2.q(84, "87827042064", EU, "Kherson and Luhansk are related to :",
     ["South-China Sea", "Ukraine and Russia", "Taiwan-China", "Sweden and Finland"], 2,
     "Kherson and Luhansk are Ukrainian regions that Russia claimed to annex in September 2022.")
P2.q(85, "87827042065", UN, "IORA (Indian Ocean Rim Association) secretariat is situated in :",
     ["Bangladesh", "Maldives", "Seychelles", "Mauritius"], 4,
     "The IORA secretariat is at Ebene, Mauritius.")
P2.q(86, "87827042066", SEC,
     "The special meeting of the UN Security Council Counter-Terrorism Committee on 'Countering the use of New and Emerging Technologies for Terrorist purposes' was held on 22 October, 2022 in :",
     ["New Delhi", "Mumbai", "Srinagar", "Chennai"], 2,
     "The special CTC meeting chaired by India opened in Mumbai (at the Taj hotel, a 26/11 site) and concluded in New Delhi in October 2022; the key takes Mumbai.")
P2.q(87, "87827042067", UN, "Which article of NATO Treaty deals with 'Enlargement of Membership' ?",
     ["Article 3", "Article 10", "Article 15", "Article 16"], 2,
     "Article 10 of the North Atlantic Treaty provides for inviting other European states to accede (the open-door clause).")
P2.q(88, "87827042068", SA, "'Ramayan Circuit' is associated with :",
     ["India and Nepal", "India and Indonesia", "India and Srilanka", "India and Thailand"], 1,
     "India and Nepal launched the Ramayana Circuit linking Ayodhya and Janakpur (bus service 2018, Bharat Gaurav train 2022).")
P2.q(89, "87827042069", IGP,
     "Which one of the following organisations was established by India to attain the sustainable development goals?",
     ["Commission for Environment", "Niti Aayog", "Commission for Labour Development", "Press Information Bureau"], 2,
     "NITI Aayog is the nodal body overseeing implementation and monitoring of the SDGs in India (SDG India Index).")
P2.q(90, "87827042070", UN,
     "International law identifies four global commons. Which one of the following is not among the four?",
     ["High seas", "The Atmosphere", "The Antarctica", "Global Pandemic"], 4,
     "The four global commons are the high seas, the atmosphere, Antarctica and outer space; a pandemic is not one.")
P2.q(91, "87827042071", TBA, "Hedley Bull distinguishes three levels of justice in world politics :\n" + SC,
     ["(A), (B), (C) Only", "(B), (C), (D) Only", "(A), (B), (E) Only", "(B), (D), (E) Only"], 3,
     "In The Anarchical Society Bull distinguishes international (interstate) justice, individual (human) justice and world (cosmopolitan) justice.",
     items=L("International or interstate justice", "Individual or human justice", "Prohibitive justice", "Imperial justice",
             "World justice"))
P2.q(92, "87827042072", TBA,
     "Characteristics of 'Group think' approach in foreign policy, according to Irwing Janis, include :\n" + SC,
     ["(A), (B), (C), (D) Only", "(B), (C), (D), (E) Only", "(A), (B), (C), (E) Only", "(A), (B), (C), (D), (E)"], 3,
     "Janis's symptoms of groupthink include the illusion of invulnerability, belief in the group's inherent morality, self-censorship and direct pressure on dissenters; 'reversion to tribal state' is not one.",
     items=L("Illusion of invulnerability", "Belief in inherent morality of the group", "Self-Censorship",
             "Reversion to Tribal state", "Direct pressure on dissenters"))
P2.q(93, "87827042073", IRT, "Alexander Wendt suggests three ideal types of anarchy :\n" + SC,
     ["(A), (B), (C), (D) Only", "(A), (C), (D), (E) Only", "(A), (C), (D) Only", "(B), (C), (D), (E) Only"], 3,
     "Wendt's Social Theory of International Politics describes Hobbesian (enmity), Lockean (rivalry) and Kantian (friendship) cultures of anarchy.",
     items=L("Hobbesian", "Applebian", "Lockean", "Kantian", "Freudian"))
P2.q(94, "87827042074", SEC,
     "Law of Armed Conflict (LOAC) stipulates that countries may resort to armed forces only if following criteria of Jus ad Bellum are met :\n" + SC,
     ["(A), (B), (C), (D) Only", "(A), (B), (C), (E) Only", "(A), (C), (D), (E) Only", "(A), (B), (C), (D), (E)"], 2,
     "Jus ad bellum criteria include just cause, proportionality, last resort and public declaration by a legitimate authority; 'Gandhian ideological confluence' is not one.",
     items=L("Just cause", "Proportionality", "Last resort", "Gandhian ideological confluence", "Public declaration of war"))
P2.q(95, "87827042075", CPA, "The Chinese Communist Party includes following party organs/offices :\n" + SC,
     ["(A), (B), (C), (D) Only", "(B), (C), (D), (E) Only", "(A), (B), (C), (E) Only", "(B), (D), (E) Only"], 3,
     "CCP organs include the Politburo, the General Secretary, the National Party Congress and the Central Military Commission; there is no 'Tiananmen square security congress'.",
     items=L("Politburo", "General Secretary", "National Party Congress", "Tiannenman square security congress",
             "Central Military Commission"))
P2.q(96, "87827042076", SEC, "Cyber threats can be put into categories of :\n" + SC,
     ["(A), (B), (C), (D) Only", "(A), (B), (C), (D), (E) Only", "(B), (C), (D), (E) Only", "(A), (C), (D), (E) Only"], 1,
     "Cyber threats are commonly categorised as cyber warfare, cyber espionage, cyber crime and cyber terrorism; 'cyber winter' is not a category.",
     items=L("Cyber warfare", "Cyber espionage", "Cyber crime", "Cyber terrorism", "Cyber winter"))
P2.q(97, "87827042077", IRT, "Underlying assumptions of Mercantilism include the following :\n" + SC,
     ["(A), (B), (C) Only", "(A), (B), (E) Only", "(B), (D), (E) Only", "(C), (D), (E) Only"], 4,
     "Mercantilism holds that the international economy is conflictual, that anarchy's insecurity breeds competition and that economics is subordinate to state interest.",
     items=L("Humans are super natural", "Economics is superior to state interest", "International economy is conflictual",
             "Insecurity of anarchy breeds competition", "Economics is subordinate to state interest"))
P2.q(98, "87827042078", SEC,
     "Negative sanctions as instruments of economic statecraft against a target state include :\n" + SC,
     ["(A), (B), (C) Only", "(B), (C), (D) Only", "(C), (D), (E) Only", "(A), (D), (E) Only"], 2,
     "Freezing assets, arms embargoes and export/import limits are negative sanctions; MFN status, investment guarantees and tax breaks are positive inducements.",
     items=L("Grant of Most-Favoured Nations (MFN) status", "Freezing of assets", "Arms embargo",
             "Export/Import limits of selected technology", "Investment guarantees and tax breaks"))
P2.q(99, "87827042079", SA,
     "Pakistan Army and Raiders launched offensive in Jammu and Kashmir in October, 1947. These belonged to following tribes :\n" + SC,
     ["(A), (B), (C), (D) Only", "(A), (C), (D), (E) Only", "(A), (B), (D), (E) Only", "(B), (C), (D), (E) Only"], 1,
     "The October 1947 raiders were Pashtun tribesmen from the NWFP, chiefly Afridis, Wazirs, Mahsuds and Swatis; Sindhis were not among them.",
     items=L("Afridi", "Wazir", "Mahsud", "Swathi", "Sindhi"))
P2.q(100, "87827042080", HIST, "The 'Four Power Treaty' on Berlin in 1971 included the following countries :\n" + SC,
     ["(A), (B), (C), (D) Only", "(B), (C), (D), (E) Only", "(B), (C), (D) Only", "(A), (B), (D), (E) Only"], 4,
     "The 1971 Quadripartite Agreement on Berlin was signed by the four occupying powers: Britain, France, the United States and the USSR.",
     items=L("Britain", "France", "China", "United States", "USSR"))
P2.q(101, "87827042081", UN, "Types of enforcement of International Law include :\n" + SC,
     ["(A), (B), (C), (D) Only", "(A), (B), (D), (E) Only", "(B), (C), (D), (E) Only", "(A), (C), (D), (E) Only"], 1,
     "International law is enforced vertically (through institutions), horizontally (reciprocity/self-help), through states' self-interest and through norms and ethics; climate change mitigation is not an enforcement type.",
     items=L("Vertical enforcement", "Horizontal enforcement", "Self interest", "Norms and ethics", "Climate change Mitigation"))
P2.q(102, "87827042082", CPA, "Absolute monarchy under authoritarian rule exists in following countries.\n" + SC,
     ["(A), (C), (E) Only", "(A), (B), (D) Only", "(A), (B), (E) Only", "(B), (C), (D), (E) Only"], 3,
     "Kuwait, Qatar and Saudi Arabia are ruled by monarchs with near-absolute power; Venezuela is a republic and Denmark a constitutional monarchy.",
     items=L("Kuwait", "Qatar", "Venezuela", "Denmark", "Saudi Arabia"))
P2.q(103, "87827042083", HIST, "Following factors are associated with the end of the Cold War :\n" + SC,
     ["(A), (B), (C), (D) Only", "(B), (C), (D), (E) Only", "(A), (B), (C), (E) Only", "(A), (B), (D), (E) Only"], 3,
     "Heywood lists the structural weakness of Soviet-style communism, Gorbachev's reforms, US policy and the 'Second' Cold War, and economic and cultural globalization; Iran did not disintegrate.",
     items=L("Structural weakness of Soviet-style commission", "Impact of Gorbachev's reform process",
             "American policy and the 'Second' Cold War", "Disintegration of Iran", "Economic and Cultural globalization"))
P2.q(104, "87827042084", EU,
     "Following Republics became independent countries after the disintegration of USSR in 1991.\n" + SC,
     ["(A), (B), (C), (D) Only", "(A), (C), (D), (E) Only", "(B), (C), (D), (E) Only", "(A), (B), (C), (D), (E)"], 2,
     "Moldova, Belarus, Lithuania and Azerbaijan were Soviet republics; Poland was an independent Warsaw Pact state, not part of the USSR.",
     items=L("Moldova", "Poland", "Belarus", "Lithuania", "Azerbaijan"))
P2.q(105, "87827042085", IRT,
     "According to Mearsheimer's neorealist stability theory, conditions of stable bipolarity include :\n" + SC,
     ["(A), (B), (C), (D) Only", "(A), (C), (D) Only", "(B), (C), (D), (E) Only", "(C), (D), (E) Only"], 2,
     "In 'Back to the Future' Mearsheimer explains Cold War Europe's stability by bipolarity of two superpowers and nuclear deterrence; several great powers would mean multipolarity.",
     items=L("Two Superpowers", "Several great powers", "Nuclear deterrence", "Europe during Cold War",
             "Conventional military rivalry"))
P2.q(106, "87827042086", IRT, "The policy prescriptions of 'Washington Consensus' include the following :\n" + SC,
     ["(A), (B), (C), (D) Only", "(B), (C), (D), (E) Only", "(A), (B), (D), (E) Only", "(A), (C), (D), (E) Only"], 3,
     "Williamson's Washington Consensus includes trade liberalization, removal of FDI barriers, secure property rights and deregulation; it prescribed privatization, not nationalization.",
     items=L("Trade Liberalization", "Elimination of barriers to FDI", "Nationalization of state owned enterprises",
             "Enforcement of property rights", "Deregulation of the economy"))
P2.q(107, "87827042087", SEA, "'Asian Tigers' which experienced rapid economic growth were :\n" + SC,
     ["(A), (B), (C), (D) Only", "(B), (C), (D), (E) Only", "(A), (B), (C), (E) Only", "(C), (D), (E) Only"], 3,
     "The four Asian Tigers are Hong Kong, Taiwan, Singapore and South Korea.",
     items=L("Hong Kong", "Taiwan", "Singapore", "The Philippines", "South Korea"))
P2.q(108, "87827042088", SEC,
     "Steps taken by India to strengthen cyber defensive capabilities include the following :\n" + SC,
     ["(A), (B), (C) Only", "(A), (B), (D) Only", "(B), (C), (D) Only", "(C), (D), (E) Only"], 2,
     "India announced the National Cyber Security Policy (2013), appointed a National Cyber Security Coordinator (2015) and set up the NCIIPC; there is no 'National criminal center' or 'Indian Social Response Team' (it is CERT-In).",
     items=L("National cyber security policy announced and is being implimented",
             "National cyber security coordinator appointed in 2015", "National criminal center established",
             "National Critical Information Infrastructure Protection center established", "Indian Social Response Team"))
P2.q(109, "87827042089", SEA,
     "As per 2019 Chinese defense white paper, following national defense aims and objective were identified :\n" + SC,
     ["(A), (B), (C) Only", "(B), (C), (D), (E) Only", "(C), (D), (E) Only", "(A), (B), (C), (E) Only"], 4,
     "China's 2019 white paper lists safeguarding political security and social stability, opposing 'Taiwan independence', safeguarding maritime rights and supporting sustainable development; joining QUAD is absurd for China.",
     items=L("To safeguard national political security, the people security and social stability",
             "To oppose and contain 'Taiwan independence'", "To safeguard PRC's maritime rights and interests",
             "To join QUAD as a member", "To support sustainable development of China"))
P2.q(110, "87827042090", IRT, "Which of the following Scholars are regarded as Neoclassical realist ?\n" + SC,
     ["(A), (B), (C), (D) Only", "(A), (C), (D), (E) Only", "(B), (C), (D), (E) Only", "(A), (B), (C), (D), (E)"], 4,
     "Gideon Rose coined 'neoclassical realism'; Zakaria is one of its exemplars and Ripsman, Taliaferro and Lobell systematised it, so all five are neoclassical realists.",
     items=L("Norrin M. Ripsman", "Jeffrey W. Taliferro", "Fareed Zakaria", "Steven E. Lobell", "Gideon Rose"))
P2.q(111, "87827042091", PT, "According to Kautilya, which principles should govern a country's foreign policy :\n" + SC,
     ["(A), (B), (C), (D) Only", "(B), (C), (D), (E) Only", "(A), (B), (D), (E) Only", "(A), (B), (C), (E) Only"], 4,
     "Kautilya's realist foreign policy stresses developing one's own state, treating helpers as friends, prudence and just conduct in victory and defeat; he did not prescribe non-violence in all circumstances.",
     items=L("King shall develop his state", "Those who help are friends", "A prudent course shall always be adopted",
             "Non-violence is to be preferred in all circumstances", "King's behavior, in victory and in defeat, must be just"))
P2.q(112, "87827042092", SEA,
     "Founding members of the Association of South East Asian Nations (ASEAN) include :\n" + SC,
     ["(A), (C), (D) Only", "(A), (D), (E) Only", "(B), (C), (D) Only", "(C), (D), (E) Only"], 4,
     "ASEAN's 1967 founders were Indonesia, Malaysia, the Philippines, Singapore and Thailand; Myanmar and Cambodia joined in 1997 and 1999.",
     items=L("Myanmar", "Cambodia", "Indonesia", "The Philippines", "Singapore"))
P2.q(113, "87827042093", CID, "Identify following statements regarding new age technology :\n" + SC,
     ["(A), (B), (C) Only", "(B), (C), (D) Only", "(C), (D), (E) Only", "(A), (B), (D) Only"], 1,
     "McCarthy coined 'Artificial Intelligence' (1955-56), Shakey was the first AI mobile robot and Siri launched in 2011; Deep Blue beat Kasparov in 1997 and WorkFusion dates from 2010-11.",
     items=L("John McCarthy coined the term \"Artificial Intelligence\"",
             "'Shakey' was first mobile robot which employed artificial intelligence",
             "Apple launched 'Siri', a speech-recognition and language processing software in 2011",
             "A super computer defeated chess champion Garry Kasparov in 1989",
             "Workfusion, a platform which assigns work to humans was launched in 2003"))
P2.q(114, "87827042094", HIST, "Identify correct agreements made at Potsdam Conference 1945 :\n" + SC,
     ["(A), (B), (D) Only", "(A), (B), (C) Only", "(B), (C), (D) Only", "(B), (C), (E) Only"], 2,
     "Potsdam agreed on four occupation zones, democratisation of Germany and banning the Nazi party; it moved Poland's (not Finland's) frontier westwards and imposed reparations.",
     items=L("Division of Germany into four occupied zones", "To reestablished democracy in Germany", "Banning the Nazi party",
             "To more Finland frontier eastwards", "Germany to pay zero reparations"))
P2.q(115, "87827042095", AM, "Identify correct statements about Woodrow Wilson.\n" + SC,
     ["(A), (B), (C) Only", "(A), (D), (E) Only", "(B), (C), (D) Only", "(C), (D), (E) Only"], 3,
     "Wilson was President of Princeton, Governor of New Jersey and author of the Fourteen Points; he was US President 1913-21 (not 1913-25), and containment was a Cold War (Kennan) idea.",
     items=L("US President 1913-25", "Served as President of Princeton University", "Worked as Governor of New Jersy",
             "Stipulated Fourteen Points Principle", "Cherished the idea of containment diplomacy"))
P2.q(116, "87827042096", TBA, MATCH,
     ["A-I, B-III, C-II, D-IV", "A-IV, B-II, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-III, B-I, C-IV, D-II"], 3,
     "Jack Snyder - The Soviet Strategic Culture; Renu Srivastava - India and the Non aligned Summits; Ian Taylor - India's Role in Africa; Denny Roy - China's Foreign Relations.",
     lists={"heads": ["List-I (Author)", "List-II (Book)"],
            "left": ["Jack Snyder", "Renu Srivastava", "Ian Taylor", "Denny Roy"],
            "right": ["India's Role in Africa", "The Soviet Strategic Culture : Implications for Limited Nuclear Operations",
                      "China's Foreign Relations", "India and the Non aligned Summits : Belgrade to Jakarta"]})
P2.q(117, "87827042097", IFP, MATCH,
     ["A-I, B-II, C-III, D-IV", "A-II, B-I, C-IV, D-III", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I"], 2,
     "Look East - P.V. Narasimha Rao (1991); Act East - Narendra Modi (2014); Non-Alignment - Nehru; SAARC - proposed by Bangladesh's General Zia-ur Rahman.",
     lists={"heads": ["List-I (Policy)", "List-II (Leader)"],
            "left": ["Look East Policy", "Act East Policy", "Non Aligned Policy", "SAARC"],
            "right": ["Narendra Modi", "P. V. Narshinga Rao", "General Zia-ur Rahman", "Pandit Jawaharlal Nehru"]})
P2.q(118, "87827042098", HIST, MATCH,
     ["A-II, B-IV, C-I, D-III", "A-IV, B-II, C-III, D-I", "A-III, B-I, C-IV, D-II", "A-I, B-III, C-II, D-IV"], 3,
     "Truman Doctrine 1947, Soviet invasion of Hungary 1956, Berlin Wall 1961, Communist China joins the UN 1971.",
     lists={"heads": ["List-I (Event)", "List-II (Year)"],
            "left": ["Truman Doctrine announced", "Soviet Invasion of Hungry", "Berlin wall is erected",
                     "Communist China joins the UN"],
            "right": ["1956", "1971", "1947", "1961"]})
P2.q(119, "87827042099", HIST, MATCH,
     ["A-III, B-II, C-I, D-IV", "A-II, B-III, C-IV, D-I", "A-I, B-IV, C-III, D-II", "A-IV, B-I, C-II, D-III"], 4,
     "Gulf War 1991, European Union established (Maastricht in force) 1993, Rwandan genocide 1994, Kosovo war 1999.",
     lists={"heads": ["List-I (Event)", "List-II (Year)"],
            "left": ["Gulf war", "Establishment of European Union", "Rwandan Genocide", "Kosovo war"],
            "right": ["1993", "1994", "1999", "1991"]})
P2.q(120, "87827042100", TBA, MATCH,
     ["A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-II, B-IV, C-I, D-III", "A-IV, B-II, C-III, D-I"], 2,
     "Machiavelli - The Prince; Morgenthau - In Defence of the National Interest; Waltz - Man, the State and War; Marx - Communist Manifesto.",
     lists={"heads": ["List-I (Author)", "List-II (Book)"],
            "left": ["Niccolo Machiavelli", "Hans Morgenthau", "Kenneth Waltz", "Karl Marx"],
            "right": ["In Defence of the National Interest", "Man, the state, and war", "The Prince", "Communist Manifesto"]})
P2.q(121, "87827042101", CID, MATCH,
     ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I", "A-I, B-II, C-III, D-IV", "A-II, B-I, C-IV, D-III"], 4,
     "Arif Alvi - Pakistan; Emmanuel Macron - France; Giorgia Meloni - Italy; Abiy Ahmed - Ethiopia.",
     lists={"heads": ["List-I (Leader)", "List-II (Country)"],
            "left": ["Arif Alvi", "Enamuel Macron", "Giorgia Meloni", "Abiy Ahmed"],
            "right": ["France", "Pakistan", "Ethopia", "Italy"]})
P2.q(122, "87827042102", SEC, MATCH,
     ["A-II, B-I, C-IV, D-III", "A-I, B-IV, C-III, D-II", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I"], 1,
     "Partial Test Ban Treaty 1963, Outer Space Treaty 1967, Antarctic Treaty 1959, Strategic Offensive Reductions Treaty (Moscow Treaty) 2002.",
     lists={"heads": ["List-I (Treaty)", "List-II (Year)"],
            "left": ["Partial Test Ban Treaty", "Outer Space Treaty", "Antarctic Treaty", "Strategic Offensive Reduction Treaty"],
            "right": ["1967", "1963", "2002", "1959"]})
P2.q(123, "87827042103", UN, MATCH,
     ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I", "A-II, B-I, C-IV, D-III", "A-I, B-II, C-III, D-IV"], 3,
     "Refugee Convention 1954 (entry into force; adopted 1951), Declaration on Torture 1975, Convention on the Rights of the Child 1990 (in force), EU Charter of Fundamental Rights 2000.",
     lists={"heads": ["List-I (International Human Rights Documents)", "List-II (Year)"],
            "left": ["Convention relating to the status of Refugees", "Declaration on Torture",
                     "Convention on the Rights of the Child", "Charter of Fundamental Rights of the European Union"],
            "right": ["1975", "1954", "2000", "1990"]})
P2.q(124, "87827042104", UN, MATCH,
     ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I", "A-II, B-I, C-IV, D-III", "A-I, B-II, C-III, D-IV"], 3,
     "ASEAN 1967, European Union 1993, SAARC 1985, BIMSTEC 1997.",
     lists={"heads": ["List-I (Regional organisation)", "List-II (Year of Establishment)"],
            "left": ["ASEAN", "European Union", "SAARC", "BIMSTEC"], "right": ["1993", "1967", "1997", "1985"]})
P2.q(125, "87827042105", UN, MATCH,
     ["A-II, B-I, C-IV, D-III", "A-I, B-II, C-III, D-IV", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I"], 1,
     "Somalia 1992 (UNITAF), Haiti 1994, East Timor 1999 (INTERFET), Sierra Leone 2000 (British intervention).",
     lists={"heads": ["List-I (Humanitarian Intervention)", "List-II (Year)"],
            "left": ["Somalia", "Haiti", "East Timor", "Sierra Leone"], "right": ["1994", "1992", "2000", "1999"]})
P2.q(126, "87827042106", IGP, "Arrange the following Indian Prime Ministers in Chronological order :\n" + SC,
     ["(B), (D), (E), (A), (C)", "(D), (B), (C), (E), (A)", "(B), (E), (D), (C), (A)", "(B), (D), (E), (C), (A)"], 4,
     "Shastri 1964, Morarji Desai 1977, Chandra Shekhar 1990, Deve Gowda 1996, Manmohan Singh 2004.",
     items=L("Dr. Manmohan Singh", "Lal Bahadur Shastri", "H. D. Devegowda", "Morarji Desai", "Chandra Shekhar"))
P2.q(127, "87827042107", IFP, "Arrange the following Defense Ministers of India in chronological order.\n" + SC,
     ["(B), (A), (D), (E), (C)", "(B), (A), (D), (C), (E)", "(B), (D), (A), (C), (E)", "(D), (B), (E), (C), (A)"], 2,
     "Krishna Menon 1957, Jagjivan Ram 1970/1977, Mulayam Singh Yadav 1996, Jaswant Singh 2000-01, Manohar Parrikar 2014.",
     items=L("Jagjivan Ram", "Krishna Menon", "Jaswant Singh", "Mulayam Singh Yadav", "Manohar Parikar"))
P2.q(128, "87827042108", SEC, "Arrange following Nuclear arms central agreements in chronological order :\n" + SC,
     ["(A), (C), (B), (D), (E)", "(A), (B), (C), (D), (E)", "(A), (C), (D), (B), (E)", "(A), (D), (B), (E), (C)"], 2,
     "NPT 1968, SALT I 1972, INF Treaty 1987, START I 1991, CTBT 1996.",
     items=L("Nuclear Non-Proliferation Treaty", "Strategic Arms Limitation Treaty", "Intermediate Nuclear Force Treaty",
             "Strategic Arms Reduction Treaty", "Comprehensive Test Ban Treaty"))
P2.q(129, "87827042109", HIST, "Arrange the post Cold War events in chronological order :\n" + SC,
     ["(B), (A), (C), (E), (D)", "(A), (B), (E), (C), (D)", "(A), (B), (C), (D), (E)", "(B), (A), (D), (E), (C)"], 3,
     "Yugoslav civil war 1991, Taliban takes Kabul 1996, Kosovo war 1998-99, Russia invades Georgia August 2008, Mumbai attack November 2008.",
     items=L("Civil war breaks out in Yugoslavia", "Taliban-1 seizes power in Afghanistan", "Kosovo war", "Russia invades Georgia",
             "Mumbai terror attack"))
P2.q(130, "87827042110", IFP, "Arrange the following foreign ministers of India in chronological order :\n" + SC,
     ["(A), (C), (B), (D), (E)", "(A), (C), (B), (E), (D)", "(C), (A), (D), (B), (E)", "(B), (A), (C), (D), (E)"], 1,
     "Swaran Singh (1964-66, 1970-74), Vajpayee 1977-79, N.D. Tiwari 1986-87/1988-89, Jaswant Singh 1998-2002, Sushma Swaraj 2014-19.",
     items=L("Sardar Swarn Singh", "N.D. Tewari", "Atal Bihari Vajpayee", "Jaswant Singh", "Sushma Swaraj"))
P2.q(131, "87827042111", SEC,
     "Arrange the national defense budget expenditure in descending order as given in Annual Report on military, security developments on China, 2021 presented to US Congress :\n" + SC,
     ["(B), (A), (C), (E), (D)", "(A), (B), (C), (D), (E)", "(A), (B), (D), (C), (E)", "(B), (C), (A), (D), (E)"], 3,
     "The key follows the DoD 2021 China report's comparison, which ranks defence budgets as United States, China, Russia, India, Japan.",
     items=L("United States of America", "China", "Russia", "India", "Japan"))
P2.q(132, "87827042112", HIST, "Arrange the Cold War events in chronological order.\n" + SC,
     ["(A), (B), (D), (C), (E)", "(B), (A), (D), (E), (C)", "(B), (A), (E), (D), (C)", "(A), (B), (C), (D), (E)"], 4,
     "Marshall Plan 1947, Soviet atomic bomb 1949, Gagarin 1961, Apollo 11 1969, Gorbachev becomes leader 1985.",
     items=L("Marshall plan announced", "Soviet atomic Bomb explosion", "Yuri Gagarin first person in space",
             "Apollo II lands on the moon", "Gorvachev becomes soviet leader"))
P2.q(133, "87827042113", HIST, "Arrange the following events in chronological order :\n" + SC,
     ["(A), (B), (C), (D), (E)", "(A), (B), (D), (C), (E)", "(B), (A), (D), (E), (C)", "(B), (D), (A), (C), (E)"], 1,
     "Russo-Japanese war 1904-05, Treaty of Versailles 1919, Mussolini 1922, Munich Agreement 1938, Stalingrad 1942-43.",
     items=L("Russia-Japan war", "Treaty of Versailles", "Mussolini seizes power in Italy", "Munich Agreement",
             "Battle of Stalingrad"))
P2.q(134, "87827042114", EU,
     "Arrange the following historical facts about the European Union in chronological order :\n" + SC,
     ["(A), (B), (C), (D), (E)", "(A), (C), (B), (E), (D)", "(B), (D), (C), (E), (A)", "(B), (C), (D), (E), (A)"], 4,
     "Denmark, Ireland, UK 1973; Greece 1981; Portugal and Spain 1986; Austria, Finland, Sweden 1995; ten new states 2004.",
     items=L("10 new states join the EU, bringing its membership to 25 countries", "Denmark, Ireland and the UK join the EC",
             "Greece joins the EC", "Portugal and Spain join the EC", "Austria, Finland and Sweden join the EU"))
P2.q(135, "87827042115", UN,
     "Arrange the following Secretary Generals of the United Nations in chronological order.\n" + SC,
     ["(A), (B), (E), (C), (D)", "(A), (B), (C), (E), (D)", "(B), (A), (D), (E), (C)", "(B), (D), (A), (E), (C)"], 2,
     "Hammarskjold 1953, U Thant 1961, Waldheim 1972, Boutros-Ghali 1992, Kofi Annan 1997.",
     items=L("Dag Hammarskjold", "U Thant", "Kurt Waldheim", "Kofi Annan", "Boutros Boutros Ghali"))
P2.q(136, "87827042116", HIST, AR_STEM + "\n" + SI_TAIL, AR, 1,
     "The First Opium War began the dismantling of China's tribute system, and the Reason describes how defeat, British force and gunboat diplomacy ended that system, so R explains A.",
     items=[["Assertion (A)", "The first Opium War (1839-1842) marked a momentous bench mark event in reshaping of East Asian International relations in the nineteenth century. It marked the beginning of the end of the tribute system in China."],
            ["Reason (R)", "The crushing defeat of China (opium war) in its first military confrontation with the West failed to modify the Sinocentric image of out landish barbarians. But in addition, the British resorted to use of force. Contradictory policy of China led to western powers using gunboats and which led to rise of gunboat diplomacy during 1842-1856. It ended tribute system in China."]])
P2.q(137, "87827042117", PT, AR_STEM + "\n" + SI_TAIL, AR, 1,
     "Kautilya's Saptanga theory names seven limbs of the state, and the Reason lists them (Swami, Amatya, Janapada, Durga, Kosha, Danda/Sena, Mitra), explaining the Assertion.",
     items=[["Assertion (A)", "Saptang theory propounded by Kautilya relates to seven elements or constituents of a state."],
            ["Reason (R)", "Seven Elements that constitute a state are the king (Raja), minister (Amatya), territory of the state along with population (Janipada), fortified towns and cities (Durg) treasury (Kosha), the forces (Sena) and the allies(Friends). This is called Saptang theory."]])
P2.q(138, "87827042118", SEC, AR_STEM + "\n" + SI_TAIL, AR, 3,
     "Trafficking is the movement of persons through deception or coercion for exploitation (A correct); it is neither limited to women nor based on willing cooperation (R incorrect).",
     items=[["Assertion (A)", "People trafficking involves movement of persons based on deception and coercion, with the purpose of exploiting them, usually through their sale into sexual or other forms of slavery"],
            ["Reason (R)", "People trafficking involves movement of only woman based on willing cooperation to enable them develop additional sources of income"]])
P2.q(139, "87827042119", IGP, SI_STEM + "\n" + SI_TAIL, SI_C, 3,
     "The official key treats both as correct: Menon credited Patel with averting Balkanisation of the princely states, and Gandhi did propose to Mountbatten that Jinnah be invited to form the government amid warnings of civil war.",
     items=[["Statement I", "Indian Foreign Secretary, KPS Menon wrote, \"when the British left India, the unity even of divided India was in danger. There were 560 princely states in India. It was open to them to accede to India, to accede to Pakistan, or to remain independent. This looked as if India was going to be Balkanised. This danger was averted by firm handling by a man of iron, Sardar Vallabh Bhai Patel\"."],
            ["Statement II", "In a meeting with Mountbatten on 01 April 1946, Gandhi appealed to dismiss the existing cabinet and call on Jinnah to appoint an all-muslim administration. In May 1946, Jinnah stated \"India stands on the Brink of Civil war\"."]])
P2.q(140, "87827042120", PT, SI_STEM + "\n" + SI_TAIL, SI_C, 1,
     "Shivaji captured Torna (1646), Javali (1656) and Jinji (1677), and his early Maval companions included Yesaji Kank, Baji Pasalkar and Tanaji Malusare; both statements are correct.",
     items=[["Statement I", "Chhatrapati Shivaji Maharaj captured Torna, Jawali, and Jinji forts."],
            ["Statement II", "Early Mavals who joined Chhatrapati Shivaji Maharaj were Yesaji Kank, Baji Pasalkar and Tanaji Malsure."]])

P2.q(141, "87827042122", PT,
     "Which one of the following is the world's oldest treaties on the economic administration of the state?",
     ["The moral and political thought of Mahatma Gandhi by Raghvan Iyer", "Arthashastra by Kautilya",
      "War and political Theory by Brian Orend", "The Art of war by Sun Tzu"], 2,
     "The passage calls the Arthashastra one of the world's oldest treatises on the economic administration of a state.", group="k1")
P2.q(142, "87827042123", PT, "Which one of the following is not an economic activity ?",
     ["Agriculture", "Cattle Rearing", "Trade", "Waging war"], 4,
     "The passage names agriculture, cattle rearing and trade as the three economic activities; waging war is not one.", group="k1")
P2.q(143, "87827042124", PT,
     "Economic activity was used to generate resources. Which of the following was not part of the resources mentioned in the Kautilyan Economy?",
     ["Grains", "Cattle", "Rivers", "Gold"], 3,
     "Resources listed are grains, cattle, gold, forest produce and labour; rivers are not mentioned.", group="k1")
P2.q(144, "87827042125", PT, "Which one of the following was not the wealth of the state ?",
     ["The treasury", "The commodity warehouse", "The Granary", "Villager's Produce"], 4,
     "State wealth was the surplus in the treasury, commodity warehouse, granary, forest-produce store and ordnance depots, not villagers' produce.",
     group="k1")
P2.q(145, "87827042126", PT, "Wealth alone enabled creation of :",
     ["Less wealth", "More wealth", "Unknown treasury", "Known treasury"], 2,
     "The passage states: 'Wealth alone enabled the creation of more wealth.'", group="k1")
P2.q(146, "87827042128", SEC, "Which of the following is not a benefit of transitioning to 'Cloud' ?",
     ["Cost", "Flexibility", "Scalability", "Technical disability"], 4,
     "The passage lists cost, flexibility, scalability and agility as benefits; technical disability is not a benefit.", group="c1")
P2.q(147, "87827042129", SEC, "Cloud technology is not a great opportunity for :",
     ["Users", "Passive population", "Service providers organisation", "Technology provider organisation"], 2,
     "The passage calls cloud an opportunity for users, service and technology provider organisations, not for a passive population.",
     group="c1")
P2.q(148, "87827042130", SEC, "Which one of the following is not a major challenge to cloud technology ?",
     ["Restriction on the global data flows", "Jurisdictional issues", "Stringent investigation regulation",
      "Power play between the weak powers"], 4,
     "Data-flow restrictions, jurisdiction and stringent investigation/surveillance regulations are named challenges; power play between weak powers is not.",
     group="c1")
P2.q(149, "87827042131", SEC, "Countries that gave legal rights to Law Enforcement Agencies could :",
     ["Access data", "Misuse personal information", "Express concerns over security", "Privacy of sensitive business information"], 1,
     "The official key gives 'Misuse personal information', reading the passage's link between law-enforcement access rights and concerns over the security and privacy of personal information; the passage literally says these rights are for accessing data.",
     group="c1")
P2.q(150, "87827042132", SEC, "Full potential of Cloud Technology can only be realised if :",
     ["The challenges are addressed", "Policy measures followed", "Policy measures are violated", "Legislation is followed"], 1,
     "The official key gives option 3, although the passage says the full potential is realised only if the challenges are addressed through policy measures, contracts, legislation and diplomacy (option 1); the key appears to be an NTA error.",
     group="c1")
