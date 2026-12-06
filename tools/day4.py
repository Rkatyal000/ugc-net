"""Day 4 (7 Dec 2026) — HARD paper. Focus slices: learner characteristics, hypotheses and variables, urban climate
adaptation, barriers and noise, ratios/mixtures/ages, pramanas, literacy DI, number systems, natural hazards,
post-independence education commissions; liberalism and functionalism, WWI and the peace settlements, nuclear strategy,
Secretaries-General and peacekeeping, India–US, Bangladesh, South China Sea, Iran, AU institutions, EU institutions,
Latin American regionalism, liberal authors, climate COPs."""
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
        "Cities were long imagined as places where climate change is caused rather than suffered, but heatwaves, "
        "cloudbursts and rising seas have reversed that picture. Adaptation — the adjustment of systems to actual or "
        "expected climatic stress — is now an urban project as much as a national one. The temptation is to treat it as "
        "an engineering problem: higher sea walls, wider drains, more air-conditioning. Such measures matter, but they can "
        "also lock cities into what researchers call maladaptation, where a response reduces risk for some people while "
        "shifting it onto others or increasing it in the future. Air-conditioning cools the interiors of those who can "
        "afford it while pumping waste heat into the streets where vendors and construction workers spend their days. A "
        "sea wall may protect a business district while diverting floodwater towards an informal settlement downstream. "
        "The alternative is not to abandon infrastructure but to ask whose vulnerability it reduces. Vulnerability depends "
        "not only on exposure to a hazard but also on sensitivity and on the capacity to cope, and these are distributed "
        "by income, housing and work. Restoring wetlands, protecting lakes and planting street trees can lower both flood "
        "peaks and temperatures, often at lower cost than concrete alone, and they deliver benefits to residents who never "
        "appear in a project appraisal. Equally important is information: an early-warning system that reaches a "
        "smartphone but not a shared room in a crowded settlement protects selectively. Adaptation that is planned with "
        "the people most at risk, rather than for them, is slower to design but less likely to fail when the next extreme "
        "event arrives."
    ),
}
DI = {
    "title": "Study the table and answer the questions that follow. Literacy rate (%) by sex in five states, 2001 and 2011 (hypothetical data).",
    "table": {
        "headers": ["State", "Male 2001", "Female 2001", "Male 2011", "Female 2011"],
        "rows": [["P", "80", "60", "88", "72"], ["Q", "70", "45", "78", "60"], ["R", "90", "80", "94", "88"],
                 ["S", "64", "40", "75", "56"], ["T", "76", "52", "84", "70"]],
    },
}

A = "Teaching Aptitude"
P1.match(A, "List-I (Piagetian stage)", "List-II (Characteristic achievement or limitation)",
         ["Sensorimotor", "Preoperational", "Concrete operational", "Formal operational"],
         ["Hypothetico-deductive reasoning", "Object permanence", "Conservation and reversibility", "Egocentrism and centration"],
         ["A-IV, B-II, C-III, D-I", "A-II, B-IV, C-III, D-I", "A-II, B-III, C-IV, D-I", "A-II, B-IV, C-I, D-III"], 1,
         "Sensorimotor: object permanence. Preoperational: egocentrism and centration. Concrete operational: conservation and "
         "reversibility. Formal operational: hypothetico-deductive reasoning. Conservation is the classic trap — it is absent in the preoperational stage.")
P1.stm(A, "Which of the following statements about Vygotsky's theory are correct?",
       ["The zone of proximal development is the gap between what a learner can do alone and what the learner can do with guidance.",
        "Vygotsky regarded children's private speech as egocentric talk that simply fades away without serving any function.",
        "The term 'scaffolding' was introduced by Wood, Bruner and Ross (1976) to describe support within such guided learning.",
        "Cultural tools, above all language, mediate the development of higher mental functions.",
        "Development must be complete before learning of the corresponding kind can take place."],
       ["A, B, C and D only", "A and D only", "A, C and D only", "A, C, D and E only"], 2,
       "A, C and D are correct. B is Piaget's view; Vygotsky saw private speech as a tool of self-regulation that becomes inner speech. "
       "E is also Piaget-like; Vygotsky held that good learning runs ahead of and leads development.")
P1.si(A, "For Piaget, assimilation means fitting a new experience into an existing schema, while accommodation means modifying the schema itself.",
      "Piaget called the state of cognitive conflict that arises when experience does not fit existing schemas 'equilibrium'.", SI_TF,
      "Statement I is correct. Statement II is false: that conflict is disequilibrium; equilibration is the process that restores balance.")
P1.stm(A, "Which of the following are correctly attributed?",
       ["Adolescence as a period of 'storm and stress' — G. Stanley Hall",
        "'Identity versus role confusion' as the crisis of adolescence — Erik Erikson",
        "'Imaginary audience' and 'personal fable' in adolescent egocentrism — David Elkind",
        "'Zone of proximal development' — Jean Piaget"],
       ["A, B, C and D", "A and B only", "A, B and C only", "B, C and D only"], 2,
       "A, B and C are correct. The zone of proximal development is Lev Vygotsky's concept, not Piaget's.")
P1.mcq(A, "A student has firmly committed to the career her parents chose for her without ever exploring alternatives. In James Marcia's terms, her identity status is:",
       ["Identity achievement", "Moratorium", "Identity diffusion", "Foreclosure"], 3,
       "Foreclosure is commitment without exploration. Moratorium is exploration without commitment yet, and achievement needs both exploration and commitment.")

A = "Research Aptitude"
P1.match(A, "List-I (Variable)", "List-II (Description)",
         ["Independent variable", "Dependent variable", "Moderator variable", "Intervening (mediating) variable"],
         ["Changes the strength or direction of the relation between two other variables", "Presumed cause that is manipulated or selected by the researcher",
          "Unobserved process that links the cause to the effect", "Outcome measured to detect the effect"],
         ["A-II, B-IV, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-IV, B-II, C-I, D-III", "A-II, B-I, C-IV, D-III"], 0,
         "IV: presumed cause; DV: measured outcome; moderator: alters the strength or direction of a relation; intervening variable: "
         "the process through which the cause works. Moderator and mediator are the usual swap trap.")
P1.stm(A, "Which of the following are characteristics of a good research hypothesis?",
       ["It is empirically testable.", "It is stated in clear terms that can be operationalised.",
        "It must be proved true for the study to be valid.", "It is consistent with existing theory and known facts.",
        "When stated as a null hypothesis, it predicts a significant difference between groups."],
       ["A, B, C and D only", "A, B and D only", "A, B, D and E only", "B, D and E only"], 1,
       "A, B and D are correct. A study is valid whether the hypothesis is supported or rejected (C), and the null hypothesis states NO difference or relationship (E).")
P1.mcq(A, "'Students taught through peer tutoring will score higher on the final examination than students taught by lecture.' This is a:",
       ["Directional alternative hypothesis", "Null hypothesis", "Non-directional alternative hypothesis", "Hypothesis of no relationship"], 0,
       "It predicts the direction of the difference ('higher'), so it is directional (one-tailed). A non-directional hypothesis would only say the groups will differ.")
P1.mcq(A, "Defining 'academic stress' as a student's total score on a specified 20-item stress inventory is an example of:",
       ["A constitutive (conceptual) definition", "A nominal scale", "Construct validity", "An operational definition"], 3,
       "An operational definition specifies the procedure by which a concept is measured. A constitutive definition explains a concept through other concepts.")
P1.ar(A, "Random assignment of participants to experimental and control groups strengthens the internal validity of an experiment.",
      "Random assignment spreads participant characteristics evenly across groups on average, so they cannot systematically confound the treatment effect.", AR_EXPL,
      "Both are true, and R explains A: by removing systematic differences between groups, random assignment rules out pre-existing differences as rival explanations.")

A = "Comprehension"
P1.mcq(A, "The central argument of the passage is that:",
       ["Engineering measures such as sea walls should be abandoned in favour of nature-based solutions",
        "Cities are the main cause of climate change and must cut emissions before adapting",
        "Urban adaptation should be judged by how it distributes risk, not merely by its engineering",
        "Early-warning systems are the most cost-effective form of adaptation"], 2,
       "The author asks 'whose vulnerability it reduces'. Abandoning infrastructure is explicitly rejected ('The alternative is not to abandon infrastructure').",
       group="reading")
P1.mcq(A, "As used in the passage, 'maladaptation' refers to:",
       ["A response that reduces risk for some while shifting it onto others or increasing it in the future",
        "A failure to build any adaptation infrastructure", "Adaptation planned together with the communities most at risk",
        "The natural recovery of ecosystems after a disaster"], 0,
       "The passage defines it as a response that 'reduces risk for some people while shifting it onto others or increasing it in the future'.",
       group="reading")
P1.mcq(A, "According to the passage, vulnerability depends on:",
       ["Exposure to a hazard alone", "Income, housing and work only",
        "Exposure, sensitivity and the capacity to cope", "Distance from the sea and from drains"], 2,
       "Exposure, sensitivity and coping capacity are the components. Income, housing and work are what distribute them, not the components themselves.",
       group="reading")
P1.mcq(A, "The air-conditioning example is used to show that:",
       ["Cooling technology is unaffordable for most urban residents", "Waste heat is the main cause of urban heatwaves",
        "Sea walls fail during extreme events", "A private benefit can impose costs on people who work outdoors"], 3,
       "Air-conditioning cools those who can afford it while pushing waste heat onto vendors and construction workers in the street.",
       group="reading")
P1.mcq(A, "Which of the following would the author most likely support?",
       ["An early-warning system that relies only on smartphone alerts",
        "Restoring an urban lake as part of a flood plan designed with nearby residents",
        "A sea wall protecting the business district regardless of downstream effects",
        "Expanding air-conditioning as the main response to heatwaves"], 1,
       "It combines a nature-based measure with planning 'with the people most at risk'. A smartphone-only system 'protects selectively'.",
       group="reading")

A = "Communication"
P1.match(A, "List-I (Barrier)", "List-II (Example)",
         ["Semantic barrier", "Physical noise", "Psychological barrier", "Physiological barrier"],
         ["The listener has a hearing impairment", "Drilling at a construction site outside the classroom",
          "A technical term understood differently by sender and receiver", "Prejudice against the speaker leads the listener to dismiss the message"],
         ["A-III, B-II, C-I, D-IV", "A-II, B-III, C-IV, D-I", "A-III, B-II, C-IV, D-I", "A-IV, B-II, C-III, D-I"], 2,
         "Semantic: differing meanings of a term. Physical: external sound. Psychological: prejudice and attitudes. Physiological: a condition of the body, such as hearing impairment.")
P1.stm(A, "Which of the following statements about the Shannon–Weaver model are correct?",
       ["It grew out of Claude Shannon's work on telecommunication engineering at Bell Laboratories.",
        "Its noise source acts on the signal between the transmitter and the receiver.",
        "Redundancy in a message helps to overcome the effects of noise.",
        "Feedback from the receiver was a central element of the original model."],
       ["A, B, C and D", "A, B and C only", "B, C and D only", "A and C only"], 1,
       "A, B and C are correct. The original model was linear; feedback was added in later models such as Osgood–Schramm's.")
P1.si(A, "'Filtering' is a barrier in which the sender manipulates information so that it will be seen more favourably by the receiver.",
      "'Information overload' occurs when the information to be handled exceeds the receiver's capacity to process it.", SI_TT,
      "Both are standard organisational barriers. Filtering is deliberate shaping of the message by the sender; overload is a capacity problem at the receiver's end.")
P1.mcq(A, "'Selective perception' as a barrier to communication means that receivers:",
       ["Choose the channel through which they receive messages",
        "Interpret messages in the light of their own needs, interests and expectations",
        "Cannot physically hear part of a message",
        "Receive more information than they can process"], 1,
       "Receivers see and hear selectively according to their own needs and expectations. Receiving more than one can process is information overload, a different barrier.")

A = "Mathematical Reasoning"
P1.mcq(A, "₹ 7,800 is divided among A, B and C in the ratio 1/2 : 1/3 : 1/4. What is B's share?",
       ["₹ 2,600", "₹ 1,800", "₹ 2,400", "₹ 3,600"], 2,
       "Multiplying by 12 gives 6 : 4 : 3 (13 parts). B gets 7,800 × 4/13 = ₹ 2,400. ₹ 2,600 is an equal three-way split, and ₹ 3,600 and ₹ 1,800 are A's and C's shares.")
P1.mcq(A, "In what ratio must rice costing ₹ 42 per kg be mixed with rice costing ₹ 54 per kg so that the mixture is worth ₹ 46 per kg?",
       ["2 : 1", "1 : 2", "3 : 2", "4 : 3"], 0,
       "By alligation, cheaper : dearer = (54 − 46) : (46 − 42) = 8 : 4 = 2 : 1. 1 : 2 is the reversed (wrong-way) alligation.")
P1.mcq(A, "A vessel contains 40 litres of milk. 4 litres are drawn out and replaced with water, and this operation is performed three times in all. How much milk is left?",
       ["28 litres", "32.4 litres", "29.16 litres", "30 litres"], 2,
       "Milk left = 40 × (1 − 4/40)³ = 40 × 0.729 = 29.16 litres. 28 litres wrongly subtracts 4 litres of milk each time, and 32.4 litres is the amount after only two operations.")
P1.mcq(A, "The present ages of a father and his son are in the ratio 7 : 2. After 10 years the ratio will be 9 : 4. What is the father's present age?",
       ["30 years", "42 years", "45 years", "35 years"], 3,
       "(7x + 10)/(2x + 10) = 9/4 gives 28x + 40 = 18x + 90, so x = 5. The father is 35 (son 10); 45 is the father's age after 10 years.")
P1.mcq(A, "Five years ago the average age of A, B and C was 25 years. When D joins them, the average present age of all four is 32 years. What is D's present age?",
       ["53 years", "33 years", "43 years", "38 years"], 3,
       "A, B and C now total 75 + 15 = 90 years; the four total 128, so D is 38. 53 forgets to add 5 years to each of A, B and C.")

A = "Logical Reasoning"
P1.match(A, "List-I (School)", "List-II (Number of pramanas accepted)",
         ["Charvaka", "Vaisheshika", "Nyaya", "Bhatta Mimamsa"],
         ["Four", "One", "Six", "Two"],
         ["A-II, B-I, C-IV, D-III", "A-II, B-IV, C-I, D-III", "A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I"], 1,
         "Charvaka: perception only. Vaisheshika: perception and inference. Nyaya: these two plus comparison and testimony. Bhatta Mimamsa adds postulation and non-apprehension to make six.")
P1.stm(A, "Which of the following statements about pramanas are correct?",
       ["Upamana yields knowledge of the relation between a name and an object through similarity.",
        "Arthapatti is illustrated by concluding that a fat man who does not eat by day must eat at night.",
        "Anupalabdhi is the pramana through which absence is known.",
        "Shabda, for Nyaya, is the testimony of a reliable person (apta).",
        "Nyaya accepts arthapatti as an independent pramana."],
       ["A, B and D only", "A, B, C and D only", "A, B, C, D and E", "B, C and E only"], 1,
       "A to D are correct. Nyaya does not treat arthapatti as independent; it reduces postulation to inference (anumana).")
P1.mcq(A, "Which pramana is accepted by Kumarila Bhatta's school and by Advaita Vedanta but rejected by Prabhakara Mimamsa?",
       ["Anupalabdhi", "Arthapatti", "Upamana", "Shabda"], 0,
       "Prabhakara accepts five pramanas and denies anupalabdhi as a separate means, explaining absence through perception. Arthapatti is accepted by both Mimamsa schools.")
P1.mcq(A, "In Nyaya, perception that grasps an object without name, class or any qualification is called:",
       ["Savikalpaka pratyaksha", "Alaukika pratyaksha", "Nirvikalpaka pratyaksha", "Manasa pratyaksha"], 2,
       "Nirvikalpaka is indeterminate, non-conceptual perception. Savikalpaka is determinate perception in which the object is cognised as qualified by name and class.")
P1.mcq(A, "Which school accepts exactly three pramanas — perception, inference and verbal testimony?",
       ["Nyaya", "Sankhya", "Vaisheshika", "Prabhakara Mimamsa"], 1,
       "Sankhya accepts these three. Nyaya adds comparison (four), Vaisheshika omits testimony as separate (two), and Prabhakara accepts five.")

A = "Data Interpretation"
P1.mcq(A, "Which state recorded the largest reduction in the gender gap in literacy (male minus female, in percentage points) between 2001 and 2011?",
       ["Q", "S", "P", "T"], 3,
       "Gaps fell P 20→16 (4), Q 25→18 (7), S 24→19 (5), T 24→14 (10). Q had the widest 2001 gap but T narrowed it most.", group="di")
P1.mcq(A, "By what percentage did female literacy in State S increase from 2001 to 2011?",
       ["16%", "28.6%", "40%", "56%"], 2,
       "(56 − 40)/40 = 40%. 16 is the rise in percentage points, not per cent, and 28.6% wrongly divides by the 2011 value.", group="di")
P1.mcq(A, "In State Q in 2011 the male and female populations aged seven and above were 50 lakh and 45 lakh. The overall literacy rate of Q in 2011 is approximately:",
       ["69.0%", "69.5%", "70.4%", "66.0%"], 1,
       "Literates = 0.78 × 50 + 0.60 × 45 = 39 + 27 = 66 lakh; 66/95 = 69.5%. 69.0% is the unweighted mean of 78 and 60, which ignores the unequal populations.", group="di")
P1.mcq(A, "By how many percentage points did the simple average female literacy of the five states rise from 2001 to 2011?",
       ["13.8", "24.9", "14.2", "12.6"], 0,
       "Averages: 2001 = 277/5 = 55.4; 2011 = 346/5 = 69.2; rise = 13.8 points. 24.9 is the relative (per cent) increase, not percentage points.", group="di")
P1.mcq(A, "Measured by the ratio of female to male literacy in 2011, which state ranks SECOND highest?",
       ["P", "Q", "T", "S"], 2,
       "Ratios: R 0.936, T 0.833, P 0.818, Q 0.769, S 0.747. P has higher female literacy than T in absolute terms but a lower ratio.", group="di")

A = "ICT"
P1.mcq(A, "The hexadecimal number 3B is equal to the decimal number:", ["311", "57", "49", "59"], 3,
       "3 × 16 + 11 = 59. Reading 'B' as 11 and writing the digits side by side gives the trap 311.")
P1.match(A, "List-I (Number)", "List-II (Equivalent)",
         ["(25) in decimal, written in binary", "(17) in octal, written in decimal", "(1010) in binary, written in hexadecimal", "(FF) in hexadecimal, written in decimal"],
         ["255", "11001", "15", "A"],
         ["A-II, B-III, C-IV, D-I", "A-III, B-II, C-IV, D-I", "A-II, B-III, C-I, D-IV", "A-II, B-IV, C-III, D-I"], 0,
         "25 = 16 + 8 + 1 = 11001; octal 17 = 8 + 7 = 15; binary 1010 = 10 = A in hexadecimal; FF = 15 × 16 + 15 = 255.")
P1.stm(A, "Which of the following statements are correct?",
       ["A nibble consists of 4 bits.", "The largest unsigned integer that can be stored in 8 bits is 255.",
        "In IEC notation, 1 KiB equals 1,000 bytes.", "In the binary convention, 1 PB equals 1,024 TB.",
        "One byte can represent 256 distinct values."],
       ["A, B and D only", "A, B, D and E only", "A, B, C, D and E", "B, D and E only"], 1,
       "Only C is wrong: a kibibyte (KiB) is 1,024 bytes; the decimal kilobyte (kB) is 1,000 bytes.")
P1.mcq(A, "In 8-bit two's complement representation, −1 is written as:",
       ["10000001", "11111110", "11111111", "01111111"], 2,
       "Invert 00000001 to get 11111110 (one's complement) and add 1 to get 11111111. 10000001 is the sign-magnitude form.")

A = "People, Development & Environment"
P1.match(A, "List-I (Scale)", "List-II (Measures)",
         ["Richter scale", "Saffir–Simpson scale", "Enhanced Fujita scale", "Volcanic Explosivity Index"],
         ["Tornado intensity from damage", "Earthquake magnitude", "Size of volcanic eruptions", "Hurricane category by sustained wind speed"],
         ["A-II, B-IV, C-I, D-III", "A-II, B-I, C-IV, D-III", "A-III, B-IV, C-I, D-II", "A-II, B-IV, C-III, D-I"], 0,
         "Richter: earthquake magnitude. Saffir–Simpson: hurricanes. Enhanced Fujita: tornadoes. VEI: volcanic eruptions. Fujita and Saffir–Simpson are the usual swap.")
P1.stm(A, "Which of the following statements about India's Disaster Management Act, 2005 are correct?",
       ["It established the National Disaster Management Authority, chaired by the Prime Minister.",
        "It provides for State Disaster Management Authorities chaired by the Chief Ministers.",
        "It provides for the constitution of the National Disaster Response Force.",
        "It provides for the National Institute of Disaster Management.",
        "The National Disaster Management Authority is chaired by the Union Home Minister."],
       ["A, B and C only", "A, B, C and D only", "B, C, D and E only", "A, C and D only"], 1,
       "A to D are correct. The NDMA is chaired by the Prime Minister, not the Home Minister, so E is false.")
P1.si(A, "A tsunami is commonly triggered by an undersea earthquake that suddenly displaces the seafloor vertically.",
      "In the deep open ocean, tsunami waves are very tall but travel slowly.", SI_TF,
      "Statement I is correct. Statement II reverses the truth: in deep water tsunamis are low (often under a metre) but travel at jet-aircraft speed, rising only near the coast.")
P1.mcq(A, "Tropical cyclones rarely form within about 5° of the equator mainly because:",
       ["Sea-surface temperatures there are too low", "There is too little evaporation there",
        "Trade winds never converge there", "The Coriolis force there is too weak"], 3,
       "The Coriolis force approaches zero at the equator, so the rotation needed for a cyclone cannot develop. Equatorial seas are in fact warm enough.")
P1.mcq(A, "The Hyogo Framework for Action, the predecessor of the Sendai Framework, covered the period:",
       ["1990–1999", "2000–2010", "2005–2015", "2015–2030"], 2,
       "Hyogo ran 2005–2015. The 1990s were the International Decade for Natural Disaster Reduction, and 2015–2030 is Sendai.")
P1.mcq(A, "Enforcing earthquake-resistant building codes and constructing flood embankments are examples of which phase of disaster management?",
       ["Mitigation", "Response", "Recovery", "Relief"], 0,
       "Structural steps taken before a hazard to reduce its impact are mitigation. Response and relief follow the event, and recovery rebuilds afterwards.")

A = "Higher Education System"
P1.match(A, "List-I (Commission / Committee)", "List-II (Chairperson)",
         ["Secondary Education Commission (1952–53)", "Education Commission (1964–66)", "National Knowledge Commission (2005)", "Committee for the draft National Education Policy (2019)"],
         ["Sam Pitroda", "K. Kasturirangan", "A. Lakshmanaswami Mudaliar", "D. S. Kothari"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II", "A-III, B-IV, C-I, D-II"], 3,
         "Mudaliar: Secondary Education Commission; Kothari: Education Commission; Pitroda: National Knowledge Commission; Kasturirangan: the draft that became NEP 2020.")
P1.stm(A, "Arrange the following in chronological order:",
       ["First National Policy on Education", "UGC established as a statutory body by an Act of Parliament",
        "National Knowledge Commission constituted", "Acharya Ramamurti Committee reviews the NPE",
        "Rashtriya Uchchatar Shiksha Abhiyan (RUSA) launched"],
       ["A, B, D, C, E", "B, A, D, C, E", "B, A, C, D, E", "B, D, A, C, E"], 1,
       "UGC Act 1956, NPE 1968, Ramamurti Committee 1990, National Knowledge Commission 2005, RUSA 2013.")
P1.stm(A, "Which of the following statements are correct?",
       ["Operation Blackboard was launched in pursuance of the National Policy on Education, 1986.",
        "The NPE 1986 was modified in 1992.", "The NPE 1968 was based largely on the recommendations of the Kothari Commission.",
        "The NPE 1986 was adopted when Rajiv Gandhi was Prime Minister.", "The NPE 1986 created the Academic Bank of Credits."],
       ["A, B and C only", "A, B, C and D only", "A, B, C, D and E", "B, C, D and E only"], 1,
       "A to D are correct. The Academic Bank of Credits is a NEP 2020 initiative.")
P1.mcq(A, "The Yash Pal Committee (2009) recommended replacing bodies such as the UGC and AICTE with a single:",
       ["Higher Education Commission of India", "Rashtriya Shiksha Aayog",
        "National Commission for Higher Education and Research", "National Accreditation Regulatory Authority"], 2,
       "Yash Pal proposed the NCHER. The Higher Education Commission of India is the NEP 2020 proposal, and the Rashtriya Shiksha Aayog is NEP 2020's apex advisory body.")
P1.mcq(A, "The report of the Education Commission (1964–66) was titled:",
       ["Education and National Development", "Learning Without Burden",
        "Towards an Enlightened and Humane Society", "Challenge of Education: A Policy Perspective"], 0,
       "Kothari's report was 'Education and National Development'. 'Learning Without Burden' is Yash Pal's 1993 report, and 'Towards an Enlightened and Humane Society' is the Ramamurti review (1990).")
P1.mcq(A, "The Rashtriya Uchchatar Shiksha Abhiyan (RUSA) is best described as:",
       ["A statutory regulator for state universities", "A central sector scheme funding only IITs and NITs",
        "A centrally sponsored scheme for strategic funding of state higher education institutions", "An accreditation agency under NAAC"], 2,
       "RUSA (2013) is a centrally sponsored scheme that funds state universities and colleges. It neither regulates nor accredits, and it does not cover central institutions like IITs.")


# =====================================================================================
# PAPER II
# =====================================================================================
P2 = Paper()

IR_PASSAGE = {
    "title": "Read the passage carefully and answer the questions that follow.",
    "text": (
        "David Mitrany's functionalism began from a distrust of grand constitutional designs. Peace, he argued in A Working "
        "Peace System, would come not from federating states or drafting charters but from organising particular needs — "
        "transport, health, communications — across borders, so that cooperation would follow the task rather than the map. "
        "Form would follow function: each agency would take whatever shape and membership its task required, and over time "
        "a dense web of such agencies would make war increasingly irrational. Ernst Haas, studying the European Coal and "
        "Steel Community in The Uniting of Europe, kept the emphasis on technical cooperation but brought politics back in. "
        "Integration in one sector, he argued, creates pressures for integration in related sectors — a process later called "
        "spillover — and interest groups, parties and officials gradually shift their expectations and loyalties towards a "
        "new centre with authority over the existing national states. Where Mitrany expected loyalty to be diffused across "
        "many functional bodies, Haas expected it to be concentrated in a supranational authority. The setbacks of the "
        "1960s, above all the 'empty chair' crisis provoked by de Gaulle, exposed the limits of this expectation, and Haas "
        "himself later described regional integration theory as obsolescent. Intergovernmentalists replied that governments, "
        "not technocrats, control the pace of integration and that they pool sovereignty only where it serves national "
        "preferences. Yet the revival of integration in the mid-1980s persuaded many scholars that the spillover thesis had "
        "been premature rather than mistaken."
    ),
}

A = "IR Theories, Concepts & Approaches"
P2.mcq(A, "According to the passage, the central difference between Mitrany and Haas concerns:",
       ["Whether technical cooperation matters at all", "Whether peace is a desirable goal",
        "Where the loyalties shifted by integration would ultimately be located", "The role of military alliances in integration"], 2,
       "Mitrany expected loyalty to be 'diffused across many functional bodies', Haas expected it to be 'concentrated in a supranational authority'. Both valued technical cooperation.",
       group="irp")
P2.mcq(A, "The phrase 'form would follow function' in the passage means that:",
       ["The structure and membership of each agency should be determined by the task it performs",
        "International agencies should be modelled on national constitutions",
        "Functional agencies should always be organised on a regional basis",
        "All agencies should have identical, universal membership"], 0,
       "Each agency 'would take whatever shape and membership its task required'. Mitrany specifically rejected constitutional and fixed regional designs.",
       group="irp")
P2.mcq(A, "As described in the passage, 'spillover' refers to:",
       ["The diffusion of loyalties across many functional agencies",
        "Governments controlling the pace of integration",
        "The obsolescence of regional integration theory",
        "Integration in one sector generating pressures for integration in related sectors"], 3,
       "That is the passage's definition. The diffusion of loyalty is Mitrany's expectation, and government control of the pace is the intergovernmentalist reply.",
       group="irp")
P2.mcq(A, "The passage cites the 'empty chair' crisis as evidence that:",
       ["Spillover operated automatically in the 1960s",
        "Assertive national governments could check the shift of loyalty to a supranational centre",
        "Mitrany's functionalism had succeeded in Europe", "Intergovernmentalism was itself obsolescent"], 1,
       "The crisis 'exposed the limits' of Haas's expectation of a shift of loyalty to the new centre, showing that a national government could halt the process.",
       group="irp")
P2.mcq(A, "What conclusion does the passage draw from the revival of integration in the mid-1980s?",
       ["It proved that intergovernmentalism was entirely mistaken",
        "It vindicated Mitrany's rejection of regional integration",
        "It suggested that the spillover thesis had been premature rather than wrong",
        "It showed that the 'empty chair' crisis had never occurred"], 2,
       "The final sentence says many scholars concluded that spillover had been 'premature rather than mistaken'. Nothing is said about intergovernmentalism being disproved.",
       group="irp")
P2.match(A, "List-I (Approach)", "List-II (Scholar)",
         ["Functionalism", "Neofunctionalism", "Transactionalism and security communities", "Liberal intergovernmentalism"],
         ["Andrew Moravcsik", "Karl Deutsch", "David Mitrany", "Ernst Haas"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-II, C-IV, D-I"], 1,
         "Mitrany: functionalism. Haas: neofunctionalism. Deutsch: transactions and security communities. Moravcsik: liberal intergovernmentalism (The Choice for Europe).")
P2.stm(A, "Which of the following statements about Karl Deutsch's work on security communities are correct?",
       ["He distinguished amalgamated from pluralistic security communities.",
        "In a pluralistic security community, member states retain their legal independence.",
        "The concept was developed in 'Political Community and the North Atlantic Area' (1957).",
        "A security community requires its members to place their forces under a common military command."],
       ["A, B, C and D", "A and B only", "A, B and C only", "B, C and D only"], 2,
       "A, B and C are correct. A security community is defined by dependable expectations of peaceful change, not by a joint command; D confuses it with an alliance.")
P2.stm(A, "Which of the following were among Woodrow Wilson's Fourteen Points (January 1918)?",
       ["Open covenants of peace, openly arrived at", "Absolute freedom of navigation upon the seas",
        "Removal, so far as possible, of economic barriers to trade", "A general association of nations",
        "Payment by Germany of the entire cost of the war"],
       ["A, B and D only", "A, B, C and D only", "A, B, C, D and E", "B, C, D and E only"], 1,
       "A to D appear in the Fourteen Points (Points I, II, III and XIV). Reparations were imposed at Versailles and were not part of Wilson's programme.")
P2.si(A, "Norman Angell's 'The Great Illusion' argued that war between industrialised states had become economically futile, even for the victor.",
      "'The Great Illusion' was first published after the First World War, in 1919.", SI_TF,
      "Statement I is correct. Statement II is false: the book appeared in 1909–10, before the war, which is why the war was later used to mock it.")
P2.ar(A, "Neoliberal institutionalists hold that sustained cooperation is possible even under anarchy.",
      "International regimes reduce transaction costs and provide information, which lessens states' fear of being cheated.", AR_EXPL,
      "Both are true, and R explains A. This is Keohane's argument in After Hegemony: institutions make cooperation rational by easing the problems of information and cheating.")
P2.mcq(A, "Andrew Moravcsik's 'Taking Preferences Seriously' (1997) identifies three variants of liberal theory. Which of the following is NOT one of them?",
       ["Ideational liberalism", "Commercial liberalism", "Republican liberalism", "Institutional liberalism"], 3,
       "Moravcsik's variants are ideational, commercial and republican. He deliberately leaves out institutionalism, which he treats as a separate theory.")
P2.mcq(A, "In Kant's 'Perpetual Peace' (1795), cosmopolitan right is limited to conditions of:",
       ["Free trade among republics", "World government", "Universal hospitality", "Collective security"], 2,
       "The third definitive article limits cosmopolitan right to universal hospitality. Kant explicitly rejected a world state in favour of a federation of free states.")

A = "International History & Chronology"
P2.stm(A, "Arrange the following in chronological order:",
       ["Treaty of Sèvres signed", "United States declares war on Germany", "Allied landings at Gallipoli",
        "Treaty of Brest-Litovsk signed", "Battle of Verdun begins"],
       ["E, C, B, D, A", "C, E, D, B, A", "C, E, B, D, A", "C, B, E, D, A"], 2,
       "Gallipoli April 1915, Verdun February 1916, US entry April 1917, Brest-Litovsk March 1918, Sèvres August 1920.")
P2.match(A, "List-I (Treaty)", "List-II (Defeated state)",
         ["Treaty of Versailles", "Treaty of Saint-Germain", "Treaty of Trianon", "Treaty of Neuilly"],
         ["Bulgaria", "Hungary", "Germany", "Austria"],
         ["A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II"], 0,
         "Versailles: Germany. Saint-Germain: Austria. Trianon: Hungary. Neuilly: Bulgaria. Saint-Germain and Trianon are the usual confusion.")
P2.stm(A, "Which of the following were provisions of the Treaty of Versailles?",
       ["Article 231, the so-called 'war guilt' clause", "Limitation of the German army to 100,000 men",
        "Return of Alsace-Lorraine to France", "Placing of the Saar under League of Nations administration for 15 years",
        "Admission of Germany as a founding member of the League of Nations"],
       ["A, B and C only", "A, B, C, D and E", "A, B, C and D only", "A, C, D and E only"], 2,
       "A to D are correct. Germany was excluded from the League at first and joined only in 1926.")
P2.si(A, "The Treaty of Lausanne (1923) was signed with the Ottoman Sultan's government at Constantinople.",
      "The Treaty of Lausanne replaced the Treaty of Sèvres, which had never been put into effect.", SI_FT,
      "Statement I is false: Lausanne was negotiated with the Ankara government of the Grand National Assembly, and the Sultanate had been abolished in 1922. Statement II is true.")
P2.mcq(A, "At the Paris Peace Conference, the 'Big Four' were Wilson, Lloyd George, Clemenceau and:",
       ["Vittorio Orlando", "Sidney Sonnino", "Saionji Kinmochi", "Paul Hymans"], 0,
       "Italian Prime Minister Orlando. Sonnino was Italy's Foreign Minister, and Saionji led the Japanese delegation.")
P2.mcq(A, "The total German reparations bill of 132 billion gold marks was fixed by the London Schedule of Payments in:",
       ["1919", "1921", "1924", "1929"], 1,
       "May 1921. The Treaty of 1919 left the sum to be decided later, and 1924 and 1929 are the Dawes and Young Plans, which rescheduled payments.")
P2.mcq(A, "Which 1922 treaty re-established diplomatic relations between Germany and Soviet Russia, both outsiders of the Versailles order?",
       ["Treaty of Riga", "Treaty of Locarno", "Treaty of Rapallo", "Treaty of Berlin"], 2,
       "Rapallo (April 1922). Riga (1921) ended the Polish–Soviet war, Locarno came in 1925, and the Treaty of Berlin (1926) was a later Soviet–German neutrality pact.")
P2.ar(A, "Russia was not represented at the Paris Peace Conference of 1919.",
      "Russia had fought on the side of the Central Powers during the First World War.", AR_TF,
      "A is true, but R is false: Russia fought with the Allies. It was absent because the Bolsheviks had made a separate peace at Brest-Litovsk and were not recognised.")
P2.mcq(A, "The mandates system is set out in which Article of the Covenant of the League of Nations?",
       ["Article 10", "Article 16", "Article 8", "Article 22"], 3,
       "Article 22. Article 10 guarantees territorial integrity, Article 16 provides for sanctions, and Article 8 deals with disarmament.")
P2.stm(A, "Which of the following statements about the League of Nations mandates are correct?",
       ["Syria and Lebanon were French mandates.", "Iraq was a British mandate.",
        "Palestine was a French mandate.", "South West Africa was a Class C mandate administered by South Africa."],
       ["A, B and D only", "A, B, C and D", "A and B only", "B, C and D only"], 0,
       "Palestine (with Transjordan) was a British mandate, so C is wrong. The others are correct.")

A = "Strategic Studies, Conflict & Security"
P2.match(A, "List-I (Strategist)", "List-II (Work)",
         ["Bernard Brodie", "Albert Wohlstetter", "Herman Kahn", "Henry Kissinger"],
         ["On Thermonuclear War", "Nuclear Weapons and Foreign Policy", "The Absolute Weapon", "The Delicate Balance of Terror"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-I, C-IV, D-II"], 2,
         "Brodie edited The Absolute Weapon (1946); Wohlstetter wrote 'The Delicate Balance of Terror' (1959); Kahn wrote On Thermonuclear War (1960); Kissinger wrote Nuclear Weapons and Foreign Policy (1957).")
P2.mcq(A, "Which strategist argued in 1946 that the chief purpose of military establishments must henceforth be to avert wars rather than to win them?",
       ["Bernard Brodie", "Herman Kahn", "Thomas Schelling", "Albert Wohlstetter"], 0,
       "Brodie made this argument in The Absolute Weapon (1946). Kahn and Wohlstetter's major works came in 1959–60, and Schelling's in 1960–66.")
P2.stm(A, "Which of the following statements about Albert Wohlstetter's 'The Delicate Balance of Terror' (1959) are correct?",
       ["It argued that nuclear deterrence is not automatic.",
        "It stressed the vulnerability of retaliatory forces to a surprise first strike.",
        "It drew on RAND studies of the basing of Strategic Air Command bombers.",
        "It argued that a stable balance of terror arises automatically once both sides possess nuclear weapons."],
       ["A and B only", "A, B, C and D", "A, B and C only", "B, C and D only"], 2,
       "A, B and C are correct. D states the very complacency Wohlstetter attacked: for him, stable deterrence depended on survivable second-strike forces.")
P2.mcq(A, "Herman Kahn's 'escalation ladder' in On Escalation (1965) consists of how many rungs?",
       ["16", "32", "44", "60"], 2,
       "Forty-four rungs, from 'ostensible crisis' to 'spasm or insensate war'.")
P2.si(A, "Counterforce targeting aims primarily at an adversary's cities and population centres.",
      "Countervalue targeting aims primarily at an adversary's missile silos and bomber bases.", 1,
      "Both are false because the definitions are swapped: counterforce targets military forces (silos, bases), and countervalue targets cities and economic assets.")
P2.mcq(A, "The doctrine of 'massive retaliation' was announced in January 1954 by:",
       ["Robert McNamara", "Dean Acheson", "James Schlesinger", "John Foster Dulles"], 3,
       "Dulles, Eisenhower's Secretary of State. Schlesinger is linked to 'limited nuclear options' (1974), and McNamara to flexible response and assured destruction.")
P2.ar(A, "Stable mutual deterrence requires that each side possess a survivable second-strike force.",
      "If one side could disarm the other with a first strike, it would have an incentive to strike first in a crisis.", AR_EXPL,
      "Both are true, and R explains A. A vulnerable force invites a disarming first strike, so only survivable forces remove the incentive to strike first.")
P2.stm(A, "Arrange the following in chronological order:",
       ["Launch of Sputnik", "McNamara's 'no-cities' speech at Ann Arbor", "First Soviet atomic test",
        "Dulles announces 'massive retaliation'", "NSC-68 submitted"],
       ["E, C, D, A, B", "C, E, D, A, B", "C, E, A, D, B", "C, D, E, A, B"], 1,
       "First Soviet test August 1949, NSC-68 April 1950, massive retaliation January 1954, Sputnik October 1957, Ann Arbor speech June 1962.")
P2.mcq(A, "The criterion of 'assured destruction' as the measure of US strategic sufficiency was developed under Secretary of Defense:",
       ["Harold Brown", "Melvin Laird", "Robert McNamara", "Caspar Weinberger"], 2,
       "It was developed under McNamara in the 1960s. Harold Brown is associated with the 'countervailing strategy' (PD-59, 1980).")
P2.mcq(A, "The 'stability–instability paradox' holds that:",
       ["Stability at the strategic nuclear level can make lower-level conflict more likely",
        "Nuclear stability eliminates conventional conflict altogether",
        "Instability at the nuclear level encourages arms control",
        "Arms races always end in war"], 0,
       "Because all-out war is too dangerous, adversaries may feel freer to engage in limited or sub-conventional conflict. The idea is associated with Glenn Snyder.")

A = "UN, International Organisations & Global Governance"
P2.stm(A, "Arrange the following Secretaries-General in the order in which they took office:",
       ["U Thant", "Kurt Waldheim", "Dag Hammarskjöld", "Javier Pérez de Cuéllar", "Boutros Boutros-Ghali"],
       ["A, C, B, D, E", "C, A, D, B, E", "C, B, A, D, E", "C, A, B, D, E"], 3,
       "Hammarskjöld 1953, U Thant 1961, Waldheim 1972, Pérez de Cuéllar 1982, Boutros-Ghali 1992.")
P2.match(A, "List-I (Secretary-General)", "List-II (Peace-operations initiative)",
         ["Boutros Boutros-Ghali", "Kofi Annan", "Ban Ki-moon", "António Guterres"],
         ["Action for Peacekeeping (A4P), 2018", "An Agenda for Peace, 1992",
          "Panel on UN Peace Operations (Brahimi Report), 2000", "High-level Independent Panel on Peace Operations (HIPPO), 2015"],
         ["A-II, B-III, C-IV, D-I", "A-III, B-II, C-IV, D-I", "A-II, B-IV, C-III, D-I", "A-II, B-III, C-I, D-IV"], 0,
         "Boutros-Ghali: An Agenda for Peace. Annan: Brahimi Report. Ban: HIPPO. Guterres: A4P.")
P2.mcq(A, "The first UN peacekeeping operation, established in 1948, was:",
       ["UNMOGIP", "UNEF I", "UNTSO", "ONUC"], 2,
       "UNTSO (May 1948) in the Middle East. UNMOGIP began in 1949, UNEF I in 1956 and ONUC in 1960.")
P2.stm(A, "Which of the following statements about Dag Hammarskjöld are correct?",
       ["He was a Swedish national.", "He was awarded the Nobel Peace Prize posthumously in 1961.",
        "He died in 1961 in an air crash near Ndola, in present-day Zambia.", "He was the first Secretary-General of the United Nations."],
       ["A, B, C and D", "A, B and C only", "A and C only", "B, C and D only"], 1,
       "A, B and C are correct. The first Secretary-General was Trygve Lie of Norway; Hammarskjöld was the second.")
P2.mcq(A, "UN Peacekeeping Forces were collectively awarded the Nobel Peace Prize in:",
       ["1961", "1965", "1988", "2001"], 2,
       "1988. In 1961 the prize went to Hammarskjöld, in 1965 to UNICEF, and in 2001 to the UN and Kofi Annan jointly.")
P2.mcq(A, "Which Secretary-General was denied a second term in 1996 because of a United States veto?",
       ["Kurt Waldheim", "Javier Pérez de Cuéllar", "U Thant", "Boutros Boutros-Ghali"], 3,
       "Boutros-Ghali is the only Secretary-General denied a second term. Waldheim's bid for a third term failed in 1981 because of Chinese vetoes.")
P2.mcq(A, "The customary five-year term of office of the UN Secretary-General was laid down by:",
       ["Article 97 of the UN Charter", "General Assembly resolution 11 (I) of 1946",
        "Article 101 of the UN Charter", "Security Council resolution 1 of 1946"], 1,
       "The Charter itself fixes no term. Article 97 only says the Secretary-General is appointed by the General Assembly on the Security Council's recommendation; the five-year term comes from GA resolution 11 (I) of January 1946.")
P2.ar(A, "The withdrawal of UNEF I from Egyptian territory was ordered in May 1967.",
      "Traditional peacekeeping deployments rest on the consent of the host state, and Egypt withdrew its consent.", AR_EXPL,
      "Both are true, and R explains A. U Thant withdrew UNEF I when Nasser withdrew consent, shortly before the Six-Day War.")
P2.mcq(A, "The 'Capstone Doctrine' (2008) names three basic principles of UN peacekeeping: consent of the parties, impartiality and:",
       ["Prior approval of the General Assembly", "Neutrality of the Secretary-General",
        "Universal participation of troop-contributing countries", "Non-use of force except in self-defence and defence of the mandate"], 3,
       "The third principle is non-use of force except in self-defence and defence of the mandate. Peacekeeping does not require prior General Assembly approval.")
P2.mcq(A, "The UN Department of Peacekeeping Operations (DPKO) was created in 1992, under Secretary-General:",
       ["Javier Pérez de Cuéllar", "Kofi Annan", "Boutros Boutros-Ghali", "Ban Ki-moon"], 2,
       "Under Boutros-Ghali. Kofi Annan headed the department before becoming Secretary-General in 1997.")

A = "India's Foreign Policy & Bilateral Relations"
P2.stm(A, "Arrange the following India–US milestones in chronological order:",
       ["India–US civil nuclear (123) agreement signed", "Next Steps in Strategic Partnership (NSSP) announced",
        "Logistics Exchange Memorandum of Agreement (LEMOA) signed", "Basic Exchange and Cooperation Agreement (BECA) signed",
        "Communications Compatibility and Security Agreement (COMCASA) signed"],
       ["B, A, C, E, D", "B, A, E, C, D", "A, B, C, E, D", "B, C, A, E, D"], 0,
       "NSSP January 2004, 123 Agreement October 2008, LEMOA 2016, COMCASA 2018, BECA 2020.")
P2.match(A, "List-I (India–US agreement)", "List-II (Subject)",
         ["LEMOA", "COMCASA", "BECA", "GSOMIA (2002)"],
         ["Sharing of geospatial information", "Protection of classified military information",
          "Reciprocal logistics support", "Secure, encrypted military communications"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 1,
         "LEMOA: logistics. COMCASA: encrypted communications. BECA: geospatial information. GSOMIA: protection of classified military information.")
P2.mcq(A, "The United States designated India a 'Major Defense Partner' in:", ["2014", "2016", "2018", "2020"], 1,
       "June 2016. India was moved to Strategic Trade Authorization Tier 1 in 2018.")
P2.mcq(A, "In 2018 the United States eased high-technology exports to India by placing it in:",
       ["Strategic Trade Authorization Tier 1 (STA-1)", "Country Group E", "'NATO-plus' status", "The Wassenaar Arrangement's core group"], 0,
       "STA-1, until then mostly given to NATO allies and a few close partners. 'NATO-plus' has been proposed in Congress but never granted.")
P2.si(A, "The Hyde Act (2006) enabled US civil nuclear cooperation with India despite India not being a party to the NPT.",
      "The Nuclear Suppliers Group granted India a 'clean waiver' from its full-scope safeguards requirement in September 2008.", SI_TT,
      "Both are true. The Hyde Act was passed in December 2006, and the NSG waiver of 6 September 2008 cleared the way for the 123 Agreement.")
P2.mcq(A, "After the Pokhran-II tests of 1998, the United States imposed sanctions on India mainly under the:",
       ["Pressler Amendment", "Symington Amendment", "Glenn Amendment", "Brown Amendment"], 2,
       "The Glenn Amendment mandates sanctions on non-NPT states that test nuclear devices. The Pressler Amendment applied specifically to Pakistan.")
P2.stm(A, "Which of the following statements about the 1971 crisis are correct?",
       ["The US sent a naval task force led by the USS Enterprise into the Bay of Bengal in December 1971.",
        "Henry Kissinger's secret visit to Beijing in July 1971 was facilitated by Pakistan.",
        "India signed a Treaty of Peace, Friendship and Cooperation with the USSR in August 1971.",
        "The United States formally allied itself with India during the war."],
       ["A, B and C only", "A, B, C and D", "A and C only", "B, C and D only"], 0,
       "A, B and C are correct. The Nixon administration 'tilted' towards Pakistan; it never allied with India.")
P2.mcq(A, "The India–US strategic dialogue held between 1998 and 2000 after the Pokhran-II tests was conducted by Strobe Talbott and:",
       ["Jaswant Singh", "Brajesh Mishra", "Yashwant Sinha", "K. Natwar Singh"], 0,
       "Jaswant Singh. The talks are described in his memoir and in Talbott's Engaging India. Brajesh Mishra was the National Security Adviser.")
P2.ar(A, "Under the 2008 civil nuclear deal, India placed all its nuclear facilities, civilian and military, under IAEA safeguards.",
      "India's 2006 separation plan identified which of its nuclear facilities would be designated as civilian.", 3,
      "A is false: only the facilities designated civilian came under safeguards, and military facilities stayed outside. R is true, as the separation plan drew that line.")
P2.mcq(A, "The joint vision document signed during President Bill Clinton's visit to India in March 2000 was titled:",
       ["New Framework for the India–US Defence Relationship", "Next Steps in Strategic Partnership",
        "Joint Strategic Vision for the Asia-Pacific and Indian Ocean Region", "India–US Relations: A Vision for the 21st Century"], 3,
       "'A Vision for the 21st Century' (2000). The New Framework dates from 2005, the NSSP from 2004, and the Joint Strategic Vision from Obama's 2015 visit.")
P2.mcq(A, "The first India–US '2+2' ministerial dialogue was held in:", ["2016", "2018", "2019", "2020"], 1,
       "September 2018 in New Delhi, when COMCASA was signed. BECA was signed at the third round in 2020.")
P2.mcq(A, "The Tarapur Atomic Power Station was built under a 1963 agreement with:",
       ["Canada", "The Soviet Union", "The United States", "France"], 2,
       "The 1963 India–US agreement covered Tarapur. Canada supplied the CIRUS research reactor, and Kudankulam is a Russian project.")

A = "South Asia"
P2.stm(A, "Arrange the following in chronological order:",
       ["Sheikh Mujibur Rahman announces the Six-Point programme", "Assassination of Sheikh Mujibur Rahman",
        "Police firing on Language Movement demonstrators in Dhaka", "Awami League wins the Pakistan general election",
        "Surrender of Pakistani forces in Dhaka"],
       ["A, C, D, E, B", "C, A, D, E, B", "C, A, E, D, B", "C, D, A, E, B"], 1,
       "Language Movement February 1952, Six Points 1966, election December 1970, surrender 16 December 1971, Mujib's assassination August 1975.")
P2.match(A, "List-I (Leader)", "List-II (Associated with)",
         ["Ziaur Rahman", "Sheikh Mujibur Rahman", "H. M. Ershad", "Sheikh Hasina (first term)"],
         ["Founded the Jatiya Party", "Ganges Water Treaty with India (1996)", "Founded the Bangladesh Nationalist Party", "The Six-Point programme"],
         ["A-III, B-IV, C-I, D-II", "A-I, B-IV, C-III, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-II, C-I, D-IV"], 0,
         "Zia founded the BNP (1978); Mujib announced the Six Points (1966); Ershad founded the Jatiya Party (1986); Hasina signed the Ganges treaty in December 1996.")
P2.mcq(A, "The India–Bangladesh Land Boundary Agreement of 1974 was signed by Indira Gandhi and:",
       ["Ziaur Rahman", "Tajuddin Ahmad", "Sheikh Mujibur Rahman", "Khondaker Mostaq Ahmad"], 2,
       "Indira Gandhi and Mujibur Rahman signed it in May 1974. It was fully implemented only in 2015.")
P2.mcq(A, "The 2014 award of an arbitral tribunal under the Permanent Court of Arbitration delimited the maritime boundary between:",
       ["Bangladesh and Myanmar", "India and Sri Lanka", "India and Myanmar", "India and Bangladesh"], 3,
       "India and Bangladesh (July 2014). The Bangladesh–Myanmar boundary was settled by ITLOS in 2012.")
P2.si(A, "The Farakka Barrage, commissioned in 1975, is located on the Ganga in West Bengal.",
      "The 1996 Ganges Water Treaty between India and Bangladesh was concluded for a term of 50 years.", SI_TF,
      "Statement I is correct. Statement II is false: the treaty was concluded for 30 years.")
P2.stm(A, "Which of the following statements about the 2015 implementation of the India–Bangladesh Land Boundary Agreement are correct?",
       ["111 Indian enclaves in Bangladesh were transferred to Bangladesh.", "51 Bangladeshi enclaves in India were transferred to India.",
        "The exchange of enclaves took effect at midnight on 31 July 2015.", "It included a treaty on sharing the waters of the Teesta."],
       ["A, B, C and D", "A and B only", "A, B and C only", "B, C and D only"], 2,
       "A, B and C are correct. No Teesta water-sharing treaty has been concluded, and it was never part of the LBA.")
P2.mcq(A, "In the Mujibnagar government-in-exile formed in April 1971, Tajuddin Ahmad served as:",
       ["Prime Minister", "President", "Foreign Minister", "Commander-in-Chief"], 0,
       "Tajuddin was Prime Minister. Mujib was named President in absentia, Syed Nazrul Islam was acting President, and M. A. G. Osmani was Commander-in-Chief.")
P2.mcq(A, "The 2017 influx of Rohingya refugees into Bangladesh came mainly from Myanmar's:",
       ["Shan State", "Kachin State", "Chin State", "Rakhine State"], 3,
       "Northern Rakhine State, across the Naf river from Cox's Bazar. Shan and Kachin are sites of other ethnic conflicts.")

A = "Southeast Asia & Indo-Pacific"
P2.match(A, "List-I (Feature)", "List-II (Description)",
         ["Spratly Islands", "Paracel Islands", "Scarborough Shoal", "Second Thomas Shoal"],
         ["Site of the BRP Sierra Madre, grounded by the Philippines in 1999", "Seized by China from South Vietnam in 1974",
          "Came under effective Chinese control after a 2012 standoff with the Philippines", "Claimed wholly or partly by six parties"],
         ["A-II, B-IV, C-III, D-I", "A-IV, B-II, C-III, D-I", "A-IV, B-II, C-I, D-III", "A-IV, B-III, C-II, D-I"], 1,
         "Spratlys: six claimants (China, Taiwan, Vietnam, the Philippines, Malaysia and Brunei). Paracels: taken in 1974. Scarborough: 2012 standoff. Second Thomas Shoal: the Sierra Madre.")
P2.stm(A, "Which of the following statements about the 2016 South China Sea arbitration (Philippines v. China) are correct?",
       ["The Philippines initiated the proceedings in 2013.",
        "The tribunal found no legal basis for China to claim historic rights to resources within the nine-dash line.",
        "The tribunal held that none of the high-tide features in the Spratly Islands is entitled to an exclusive economic zone.",
        "China participated fully in the proceedings.", "The award was delivered by the International Court of Justice."],
       ["A, B, C and D only", "A, B and C only", "A, B, C and E only", "A and B only"], 1,
       "A, B and C are correct. China refused to participate, and the tribunal was set up under Annex VII of UNCLOS with the PCA as registry; it was not the ICJ.")
P2.mcq(A, "The 2002 document signed by ASEAN and China on conduct in the South China Sea is the:",
       ["Declaration on the Conduct of Parties in the South China Sea", "Code of Conduct in the South China Sea",
        "Treaty of Amity and Cooperation", "Manila Declaration on the South China Sea"], 0,
       "The 2002 Declaration on the Conduct of Parties (DOC) is non-binding. A binding Code of Conduct is still under negotiation, and the 1992 ASEAN declaration was issued in Manila.")
P2.si(A, "Under UNCLOS, an artificial island generates its own territorial sea.",
      "Under UNCLOS, rocks that cannot sustain human habitation or economic life of their own have no exclusive economic zone or continental shelf.", SI_FT,
      "Statement I is false: under Article 60(8), artificial islands have no territorial sea, only safety zones. Statement II reproduces Article 121(3) and is true.")
P2.ar(A, "The 2016 tribunal found that China's large-scale land reclamation had caused severe harm to the coral reef environment.",
      "The tribunal was constituted under Annex VII of UNCLOS.", AR_NOEXPL,
      "Both are true, but how the tribunal was constituted does not explain its environmental finding, which rested on the evidence of reef damage.")
P2.mcq(A, "The 'Kalayaan Island Group' is the name used for its claim in the Spratlys by:",
       ["Vietnam", "Malaysia", "The Philippines", "Brunei"], 2,
       "The Philippines administers its Spratly claim as the Kalayaan municipality of Palawan. Vietnam calls the Spratlys Truong Sa.")
P2.mcq(A, "The Johnson South Reef skirmish of 1988 in the Spratlys was fought between:",
       ["China and the Philippines", "Vietnam and the Philippines", "China and Malaysia", "China and Vietnam"], 3,
       "China and Vietnam (March 1988); dozens of Vietnamese sailors were killed.")
P2.mcq(A, "Vietnam officially refers to the South China Sea as the:",
       ["West Philippine Sea", "North Natuna Sea", "East Sea", "South Sea"], 2,
       "Vietnam calls it Biển Đông, the East Sea. 'West Philippine Sea' is the Philippine term, and Indonesia renamed the waters of its EEZ the North Natuna Sea.")

A = "West Asia"
P2.stm(A, "Arrange the following in chronological order:",
       ["JCPOA concluded", "Ceasefire ending the Iran–Iraq War", "Coup overthrowing Prime Minister Mossadegh",
        "Islamic Revolution in Iran", "Release of the US embassy hostages"],
       ["D, C, E, B, A", "C, D, B, E, A", "C, D, E, B, A", "C, E, D, B, A"], 2,
       "Mossadegh coup 1953, revolution February 1979, hostages released January 1981, Iran–Iraq ceasefire August 1988, JCPOA July 2015.")
P2.match(A, "List-I (Iranian leader)", "List-II (Associated with)",
         ["Mohammad Mossadegh", "Mohammad Khatami", "Mahmoud Ahmadinejad", "Hassan Rouhani"],
         ["President when the JCPOA was concluded", "Nationalisation of the Anglo-Iranian Oil Company (1951)",
          "'Dialogue Among Civilizations'", "Succeeded Khatami as President in 2005"],
         ["A-II, B-III, C-IV, D-I", "A-III, B-II, C-IV, D-I", "A-II, B-III, C-I, D-IV", "A-II, B-IV, C-III, D-I"], 0,
         "Mossadegh: oil nationalisation. Khatami: Dialogue Among Civilizations (the UN year was 2001). Ahmadinejad: President 2005–13. Rouhani: President in 2015.")
P2.mcq(A, "UN Security Council Resolution 598 (1987) concerned:",
       ["A ceasefire in the Iran–Iraq War", "Sanctions on Iran's nuclear programme",
        "Endorsement of the JCPOA", "Iraq's invasion of Kuwait"], 0,
       "Resolution 598 demanded an Iran–Iraq ceasefire, which Iran accepted in 1988. The JCPOA was endorsed by 2231, nuclear sanctions began with 1737, and Kuwait was Resolution 660.")
P2.si(A, "The United States withdrew from the JCPOA in May 2018.",
      "The JCPOA was endorsed by UN Security Council Resolution 2231.", SI_TT,
      "Both are true. Resolution 2231 (July 2015) endorsed the deal, and the Trump administration withdrew on 8 May 2018.")
P2.mcq(A, "The Shah's programme of land reform and modernisation launched in 1963 was known as the:",
       ["Green Movement", "Constitutional Revolution", "White Revolution", "Cultural Revolution"], 2,
       "The White Revolution (1963). The Constitutional Revolution dates from 1905–11, and the Green Movement was the protest wave after the 2009 election.")
P2.stm(A, "Which of the following statements about the political system of the Islamic Republic of Iran are correct?",
       ["The Supreme Leader is chosen by the Assembly of Experts.", "The Guardian Council vets candidates standing for election.",
        "Ali Khamenei became Supreme Leader in 1989 after Ayatollah Khomeini's death.", "The Expediency Discernment Council is directly elected by the people."],
       ["A, B and C only", "A, B, C and D", "A and B only", "B, C and D only"], 0,
       "A, B and C are correct. The Expediency Council is appointed by the Supreme Leader, not elected.")
P2.mcq(A, "The 1953 coup in Iran is known in US records by the code name:",
       ["Operation Eagle Claw", "Operation Praying Mantis", "Operation Desert Fox", "Operation Ajax"], 3,
       "Operation Ajax. Eagle Claw was the failed 1980 hostage rescue, Praying Mantis the 1988 US naval action against Iran, and Desert Fox the 1998 strikes on Iraq.")

A = "Africa"
P2.match(A, "List-I (AU or African body)", "List-II (Seat)",
         ["Pan-African Parliament", "African Court on Human and Peoples' Rights", "African Commission on Human and Peoples' Rights", "African Union Commission"],
         ["Addis Ababa", "Banjul", "Midrand", "Arusha"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-II, C-IV, D-I", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II"], 2,
         "Pan-African Parliament: Midrand, South Africa. African Court: Arusha, Tanzania. African Commission: Banjul, The Gambia. AU Commission: Addis Ababa.")
P2.stm(A, "Which of the following statements about the African Union's peace and security architecture are correct?",
       ["The Peace and Security Council has 15 members.", "The Protocol establishing the Peace and Security Council was adopted at Durban in 2002.",
        "Article 4(h) of the Constitutive Act gives the Union the right to intervene in a member state in respect of war crimes, genocide and crimes against humanity.",
        "Members of the Peace and Security Council hold a veto over its decisions."],
       ["A, B, C and D", "A and C only", "A, B and C only", "B, C and D only"], 2,
       "A, B and C are correct. Unlike the UN Security Council, the PSC has no permanent members and no veto.")
P2.mcq(A, "The Constitutive Act of the African Union was adopted in 2000 at:",
       ["Sirte", "Durban", "Lomé", "Lusaka"], 2,
       "Lomé (July 2000). The Sirte Declaration (1999) called for the Union, Lusaka (2001) hosted the last OAU summit, and the AU was launched at Durban in 2002.")
P2.mcq(A, "The African Peer Review Mechanism, a voluntary self-monitoring instrument, was established in:",
       ["1999", "2003", "2008", "2013"], 1,
       "2003, under the NEPAD framework. Accession is voluntary for AU member states.")
P2.mcq(A, "The Secretariat of the African Continental Free Trade Area (AfCFTA) is located in:",
       ["Kigali", "Addis Ababa", "Nairobi", "Accra"], 3,
       "Accra, Ghana. The AfCFTA agreement was signed in Kigali in March 2018, which is the usual trap.")

A = "Europe, Russia & Former Soviet Region"
P2.match(A, "List-I (EU institution)", "List-II (Seat)",
         ["European Central Bank", "Court of Justice of the European Union", "European Parliament (official seat)", "European Commission"],
         ["Brussels", "Strasbourg", "Frankfurt", "Luxembourg"],
         ["A-III, B-II, C-IV, D-I", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I"], 3,
         "ECB: Frankfurt. CJEU: Luxembourg. Parliament's official seat: Strasbourg, although committees meet in Brussels. Commission: Brussels.")
P2.stm(A, "Which of the following statements about EU institutions are correct?",
       ["The European Council became a formal EU institution under the Treaty of Lisbon.",
        "The President of the European Council is elected for two and a half years, renewable once.",
        "The Council of the European Union and the Council of Europe are the same body.",
        "Members of the European Parliament have been directly elected since 1979.",
        "The Commission currently has one Commissioner from each member state."],
       ["A, B, D and E only", "A, B and D only", "A, B, C, D and E", "B, C, D and E only"], 0,
       "Only C is wrong. The Council of Europe (1949, Strasbourg) is a separate organisation that is not part of the EU.")
P2.mcq(A, "Under the 'double majority' rule for qualified majority voting in the Council of the EU, a Commission proposal needs 55% of member states representing at least:",
       ["50% of the EU population", "55% of the EU population", "65% of the EU population", "72% of the EU population"], 2,
       "65% of the population. The 72% figure applies to member states, not population, when the proposal does not come from the Commission.")
P2.mcq(A, "The European External Action Service was established under the:",
       ["Treaty of Maastricht", "Treaty of Amsterdam", "Treaty of Nice", "Treaty of Lisbon"], 3,
       "The Treaty of Lisbon created the EEAS (operational from 2011). The Treaty of Amsterdam created the earlier post of High Representative for CFSP, first held by Javier Solana.")
P2.mcq(A, "Which EU institution has the general right of initiative for EU legislation?",
       ["European Commission", "European Council", "European Parliament", "Council of the European Union"], 0,
       "The Commission has the near-monopoly on initiative. Parliament and the Council co-legislate but can only request proposals, and the European Council does not legislate.")
P2.mcq(A, "Article 50 of the Treaty on European Union deals with:",
       ["Accession of new member states", "Suspension of rights for serious breach of EU values",
        "Withdrawal of a member state from the Union", "Enhanced cooperation"], 2,
       "Withdrawal (invoked by the UK in 2017). Accession is Article 49, suspension Article 7, and enhanced cooperation Article 20.")

A = "Americas"
P2.stm(A, "Arrange the following in chronological order:",
       ["UNASUR Constitutive Treaty signed", "Treaty of Asunción establishing Mercosur", "Pacific Alliance launched by the Lima Declaration",
        "Latin American Free Trade Association (Treaty of Montevideo)", "Andean Pact (Cartagena Agreement)"],
       ["E, D, B, A, C", "D, E, A, B, C", "D, E, B, A, C", "D, B, E, A, C"], 2,
       "LAFTA 1960, Andean Pact 1969, Mercosur 1991, UNASUR 2008, Pacific Alliance 2011.")
P2.match(A, "List-I (Grouping)", "List-II (Members / founders)",
         ["Mercosur (founding members)", "Pacific Alliance", "ALBA (founders, 2004)", "Andean Community (current full members)"],
         ["Venezuela and Cuba", "Chile, Colombia, Mexico and Peru", "Argentina, Brazil, Paraguay and Uruguay", "Bolivia, Colombia, Ecuador and Peru"],
         ["A-III, B-IV, C-I, D-II", "A-II, B-III, C-I, D-IV", "A-III, B-II, C-IV, D-I", "A-III, B-II, C-I, D-IV"], 3,
         "Mercosur: Argentina, Brazil, Paraguay, Uruguay. Pacific Alliance: Chile, Colombia, Mexico, Peru. ALBA: Venezuela and Cuba. Andean Community: Bolivia, Colombia, Ecuador, Peru (Chile left in 1976, Venezuela in 2006).")
P2.si(A, "Venezuela was a founding member of Mercosur.", "Venezuela was suspended from Mercosur in 2016.", SI_FT,
      "Statement I is false: Venezuela joined as a full member only in 2012, while the founders were Argentina, Brazil, Paraguay and Uruguay. Statement II is true.")
P2.mcq(A, "The Caribbean Community (CARICOM) was established by the Treaty of Chaguaramas (1973), signed in:",
       ["Guyana", "Jamaica", "Barbados", "Trinidad and Tobago"], 3,
       "Chaguaramas is in Trinidad and Tobago. Guyana is the trap: the CARICOM Secretariat is in Georgetown.")

A = "Thinkers, Books & Authors"
P2.match(A, "List-I (Author)", "List-II (Work)",
         ["Robert O. Keohane", "G. John Ikenberry", "Bruce Russett", "Joseph S. Nye"],
         ["Grasping the Democratic Peace", "Bound to Lead", "After Hegemony", "After Victory"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-I, C-IV, D-II"], 2,
         "Keohane: After Hegemony (1984). Ikenberry: After Victory (2001). Russett: Grasping the Democratic Peace (1993). Nye: Bound to Lead (1990).")
P2.mcq(A, "The classic definition of international regimes as principles, norms, rules and decision-making procedures around which actors' expectations converge was given by:",
       ["Robert Keohane", "Oran Young", "John Ruggie", "Stephen Krasner"], 3,
       "It comes from Krasner's 1982 introduction to the volume International Regimes. Keohane and Ruggie contributed to the debate but did not write this definition.")
P2.si(A, "John Ruggie introduced the term 'embedded liberalism' to describe the post-1945 international economic order.",
      "Embedded liberalism combined multilateral trade liberalisation with governments' freedom to intervene domestically for stability and welfare.", SI_TT,
      "Both are true. Ruggie's 1982 article described this compromise underlying the Bretton Woods and GATT order.")
P2.mcq(A, "The claim that liberal states have created a 'separate peace' among themselves while remaining war-prone towards non-liberal states was set out in a two-part 1983 article by:",
       ["Bruce Russett", "Rudolph Rummel", "Michael Doyle", "John M. Owen"], 2,
       "Michael Doyle, 'Kant, Liberal Legacies, and Foreign Affairs' (1983). Russett and Owen wrote on the democratic peace later, and Rummel argued that democracies are generally less violent.")

A = "Contemporary International Developments"
P2.match(A, "List-I (Climate conference)", "List-II (Notable outcome)",
         ["COP26, Glasgow (2021)", "COP27, Sharm el-Sheikh (2022)", "COP28, Dubai (2023)", "COP29, Baku (2024)"],
         ["New collective finance goal of at least USD 300 billion a year by 2035", "Call for transitioning away from fossil fuels in energy systems",
          "Agreement to establish a fund for responding to loss and damage", "'Phase-down' of unabated coal power"],
         ["A-III, B-IV, C-II, D-I", "A-IV, B-III, C-II, D-I", "A-IV, B-II, C-III, D-I", "A-IV, B-III, C-I, D-II"], 1,
         "Glasgow: coal 'phase-down'. Sharm el-Sheikh: loss-and-damage fund agreed. Dubai: transitioning away from fossil fuels (Global Stocktake). Baku: the NCQG of USD 300 billion.")
P2.stm(A, "Which of the following statements about COP29 (November 2024) are correct?",
       ["It was held in Azerbaijan.", "It set a new goal of at least USD 300 billion a year by 2035 for developing countries.",
        "It called for scaling up finance from all sources to at least USD 1.3 trillion a year by 2035.",
        "India welcomed the new finance goal as adequate."],
       ["A, B, C and D", "A, B and C only", "A and B only", "B, C and D only"], 1,
       "A, B and C are correct. India objected strongly to the adoption of the goal, calling the sum far too small.")
P2.mcq(A, "When the Loss and Damage Fund was operationalised at COP28 (2023), which institution was designated as its interim host?",
       ["Green Climate Fund", "UNDP", "World Bank", "Asian Development Bank"], 2,
       "The World Bank, as a financial intermediary fund for an initial period. The Green Climate Fund is a separate operating entity of the financial mechanism.")
P2.mcq(A, "The President of COP28 was:",
       ["Sultan Ahmed Al Jaber", "Mukhtar Babayev", "Sameh Shoukry", "Alok Sharma"], 0,
       "Sultan Al Jaber (UAE). Babayev presided over COP29, Shoukry over COP27 and Sharma over COP26.")

GROUPS1 = {"reading": READING, "di": DI}
GROUPS2 = {"irp": IR_PASSAGE}
