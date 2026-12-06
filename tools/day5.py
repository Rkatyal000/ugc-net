"""Day 5 (8 Dec 2026) — HARD paper. Focus slices: classroom management, sampling, surveillance & privacy, mass media,
time–speed–distance, analogy & classification, budget shares, internet & e-mail, Stockholm→Rio→Rio+20, HE regulators;
Paper II: Marxism/dependency/critical theory, interwar & WWII conferences, arms control, specialised agencies,
India–China, Sri Lanka, Japan & the Koreas, Gulf & GCC, African conflicts, Russian foreign policy, Cuba."""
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
        "When people defend themselves against surveillance by saying that they have nothing to hide, they assume that "
        "privacy matters only to those who have done something wrong. The assumption misunderstands what privacy protects. "
        "Privacy is not mainly a shield for secrets; it is the condition under which people can try out ideas, change their "
        "minds and form relationships without an audience keeping score. A citizen who knows that every search, purchase and "
        "movement may be recorded does not need to be punished in order to be disciplined. The mere expectation of being "
        "watched encourages caution, and caution, multiplied across millions of people, quietly narrows the range of what is "
        "said and attempted in public life. Digital surveillance intensifies this effect in two ways. First, data collected "
        "for one purpose can be combined with data collected for another, so that harmless fragments assemble into a detailed "
        "portrait that no single disclosure would have revealed. Second, records do not fade as memories do; an opinion "
        "expressed at twenty may be retrieved and judged at fifty. None of this means that every collection of data is "
        "sinister. Public health systems, transport planners and fraud investigators all rely on information that individuals "
        "generate. The relevant question is not whether data should be gathered but under what conditions: for which declared "
        "purpose, for how long, with what independent oversight, and with what remedies when the rules are broken. Consent, on "
        "its own, cannot carry this burden, because few people can read, let alone negotiate, the terms on which countless "
        "services operate. Privacy therefore has to be secured partly through institutions, not left entirely to individual choice."
    ),
}
DI = {
    "title": "Study the table and answer the questions that follow. Percentage share of each head in a state's education "
             "budget, and the total budget (₹ crore), 2021–22 to 2024–25.",
    "table": {
        "headers": ["Head", "2021–22", "2022–23", "2023–24", "2024–25"],
        "rows": [["School education (%)", "45", "44", "40", "38"],
                 ["Higher education (%)", "25", "24", "26", "25"],
                 ["Technical education (%)", "15", "16", "18", "20"],
                 ["Research (%)", "5", "6", "8", "9"],
                 ["Others (%)", "10", "10", "8", "8"],
                 ["Total budget (₹ crore)", "800", "900", "1000", "1200"]],
    },
}

A = "Teaching Aptitude"
P1.stm(A, "Which of the following statements about Jacob Kounin's work on classroom management are correct?",
       ["'Withitness' refers to the teacher's awareness of what is happening in every part of the classroom, communicated to the students.",
        "The 'ripple effect' refers to the way a reprimand addressed to one student influences other students who witness it.",
        "'Momentum' refers to keeping a lesson moving without slowdowns or needless delays.",
        "Kounin concluded that the way a teacher reacts to misbehaviour after it occurs is the main factor separating effective from ineffective classroom managers."],
       ["A, B and C only", "A, B, C and D", "A and C only", "B, C and D only"], 0,
       "A, B and C are Kounin's concepts. D is the trap: Kounin found that preventive skills such as withitness and momentum, "
       "not the way teachers punish misbehaviour afterwards, distinguished effective managers.")
P1.match(A, "List-I (Approach to classroom discipline)", "List-II (Proponent)",
         ["Choice theory", "Logical consequences", "Teacher Effectiveness Training", "Discipline with Dignity"],
         ["Thomas Gordon", "Richard Curwin and Allen Mendler", "William Glasser", "Rudolf Dreikurs"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 1,
         "Choice theory: Glasser. Logical consequences: Dreikurs. Teacher Effectiveness Training (I-messages, active listening): Gordon. "
         "Discipline with Dignity: Curwin and Mendler. Swapping Glasser and Dreikurs is the usual mistake.")
P1.stm(A, "Which of the following are learner-related (rather than teacher-related or support-related) factors affecting teaching?",
       ["Learner's motivation and readiness", "Learner's prior knowledge", "Teacher's command of the subject",
        "Learner's family and socio-economic background", "Availability of audio-visual aids in the classroom"],
       ["A and B only", "A, B and D only", "A, B, D and E only", "A, B, C and D only"], 1,
       "Motivation, prior knowledge and home background belong to the learner. Subject mastery is a teacher factor, and audio-visual aids "
       "are a support-material or institutional factor.")
P1.mcq(A, "In Lee and Marlene Canter's Assertive Discipline, a teacher who states expectations clearly and follows through "
          "consistently, without sarcasm or threats, displays which response style?",
       ["Assertive", "Hostile", "Non-assertive", "Permissive"], 0,
       "The Canters contrasted the assertive style with two ineffective ones: hostile (threats, sarcasm) and non-assertive (passive, "
       "inconsistent). Assertive teachers state rules and follow through calmly.")
P1.mcq(A, "While helping one group with an experiment, a teacher notices two students at the back passing notes and, without "
          "leaving the group, signals them to stop and carries on with the group. In Kounin's terms this best illustrates:",
       ["Overlapping", "Momentum", "Ripple effect", "Group alerting"], 0,
       "Overlapping is attending to two matters at the same time. Momentum concerns pacing, the ripple effect concerns the impact of a "
       "reprimand on onlookers, and group alerting means keeping the whole class attentive.")

A = "Research Aptitude"
P1.mcq(A, "In simple random sampling, if the sample size is increased from 100 to 400 (other things remaining the same), the "
          "standard error of the mean becomes:",
       ["One-quarter of its original value", "One-half of its original value", "Twice its original value", "Unchanged"], 1,
       "The standard error varies as 1/√n. Quadrupling n halves it. One-quarter is the trap of treating the error as proportional to 1/n.")
P1.match(A, "List-I (Term)", "List-II (Meaning)",
         ["Sampling frame", "Sampling error", "Non-sampling error", "Sampling fraction"],
         ["Ratio of sample size to population size (n/N)",
          "Errors from faulty measurement, non-response or processing, which can occur even in a census",
          "The list or source of units from which the sample is actually drawn",
          "Chance difference between a sample statistic and the population parameter"],
         ["A-III, B-II, C-IV, D-I", "A-I, B-IV, C-II, D-III", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II"], 2,
         "Frame: the list sampled from. Sampling error: chance deviation of a statistic from the parameter. Non-sampling error: measurement, "
         "non-response and processing errors, which a census can also suffer. Sampling fraction: n/N.")
P1.stm(A, "Which of the following statements about sampling error are correct?",
       ["It can be reduced by increasing the sample size.",
        "It does not arise in a complete enumeration (census) of the population.",
        "Non-response bias is a form of sampling error.",
        "It arises because only a part of the population is observed.",
        "It can be completely eliminated by using stratified sampling."],
       ["A and D only", "A, B, C and D only", "A, B and D only", "A, B, D and E only"], 2,
       "Sampling error comes from observing only part of the population, so it shrinks with larger n and vanishes in a census. "
       "Non-response bias is a non-sampling error, and stratification reduces sampling error but cannot eliminate it.")
P1.si(A, "Quota sampling is a probability sampling method because each subgroup is represented in proportion to its size in the population.",
      "In stratified random sampling, strata should be as homogeneous as possible internally and as different as possible from one another.",
      SI_FT,
      "Statement I is false: in quota sampling the interviewer chooses who fills each quota, so selection is non-random. "
      "Statement II correctly states the principle of good stratification.")
P1.mcq(A, "A university has 6,000 undergraduates, 3,000 postgraduates and 1,000 research scholars. A proportionate stratified sample "
          "of 500 is to be drawn. How many postgraduates should be included?",
       ["300", "167", "150", "50"], 2,
       "Postgraduates are 3,000/10,000 = 30% of the population, and 30% of 500 is 150. 167 is the equal-allocation answer (500/3), "
       "and 300 is the undergraduate figure.")

A = "Comprehension"
P1.mcq(A, "The central argument of the passage is that:",
       ["Collection of personal data by public bodies should be prohibited",
        "Privacy matters mainly to people who have something to hide",
        "Privacy is a condition of free thought and public life that needs institutional safeguards, not just individual consent",
        "Informed consent is the most effective safeguard against surveillance"], 2,
       "The passage rejects the 'nothing to hide' view, accepts that some data collection is legitimate, and concludes that privacy "
       "must be secured partly through institutions. It explicitly says consent alone cannot carry the burden.", group="reading")
P1.mcq(A, "The statement that a watched citizen 'does not need to be punished in order to be disciplined' means that:",
       ["Surveillance is always followed by punishment",
        "The expectation of being observed is itself enough to make people restrain themselves",
        "Disciplined citizens are rarely placed under surveillance",
        "Punishment is a more effective deterrent than surveillance"], 1,
       "The next sentence explains it: 'the mere expectation of being watched encourages caution'. Self-restraint follows without any penalty.",
       group="reading")
P1.mcq(A, "According to the passage, digital records differ from human memory in that they:",
       ["Are more accurate", "Are controlled by the individual", "Do not fade over time", "Cannot be combined with other data"], 2,
       "'Records do not fade as memories do'. The passage makes the opposite point about combination, saying that data can be combined "
       "into a detailed portrait.", group="reading")
P1.mcq(A, "Why does the author consider consent insufficient as a safeguard?",
       ["Because people rarely care about privacy",
        "Because consent is legally invalid for digital services",
        "Because few people can read, let alone negotiate, the terms of the many services they use",
        "Because public health systems do not seek consent"], 2,
       "The author says consent 'cannot carry this burden' because few people can read, let alone negotiate, the terms. Nothing is said "
       "about consent being legally invalid.", group="reading")
P1.mcq(A, "Which of the following is NOT mentioned in the passage as a legitimate user of individually generated data?",
       ["Public health systems", "Transport planners", "Fraud investigators", "Political campaign advertisers"], 3,
       "The passage names public health systems, transport planners and fraud investigators. Political advertisers are not mentioned.",
       group="reading")

A = "Communication"
P1.mcq(A, "In Marshall McLuhan's classification in 'Understanding Media' (1964), which of the following is a 'cool' medium?",
       ["Radio", "Film", "Photograph", "Television"], 3,
       "McLuhan called television (and the telephone) cool because they are low in definition and demand audience participation. "
       "Radio, film and the photograph are high-definition 'hot' media.")
P1.stm(A, "Which of the following are characteristics of mass communication?",
       ["The audience is large, heterogeneous and largely anonymous to the communicator.",
        "Feedback is typically delayed and indirect.",
        "Messages are produced by organisations and pass through gatekeepers.",
        "Communicator and audience usually interact face to face."],
       ["A and B only", "A, B and C only", "A, B, C and D", "A, C and D only"], 1,
       "A, B and C describe mass communication. Face-to-face interaction is a feature of interpersonal communication, not mass communication.")
P1.match(A, "List-I (Scholar)", "List-II (Contribution)",
         ["Marshall McLuhan", "David Manning White", "Elisabeth Noelle-Neumann", "George Gerbner"],
         ["Cultivation of a shared view of social reality through heavy television viewing", "'The medium is the message'",
          "Spiral of silence", "Gatekeeping study of a newspaper wire editor ('Mr. Gates')"],
         ["A-II, B-IV, C-III, D-I", "A-IV, B-II, C-III, D-I", "A-II, B-III, C-IV, D-I", "A-II, B-IV, C-I, D-III"], 0,
         "McLuhan: the medium is the message. White (1950): the 'Mr. Gates' gatekeeping study. Noelle-Neumann: spiral of silence. "
         "Gerbner: cultivation theory.")
P1.si(A, "India's Satellite Instructional Television Experiment (SITE) ran in 1975–76 to beam educational programmes to villages.",
      "SITE used India's first satellite, Aryabhata, to transmit its programmes.", SI_TF,
      "Statement I is true. Statement II is false: SITE used NASA's ATS-6 satellite. Aryabhata (1975) was a scientific satellite, not a "
      "broadcasting one.")

A = "Mathematical Reasoning"
P1.mcq(A, "A car travels from P to Q at 40 km/h and returns along the same road at 60 km/h. Its average speed for the whole journey is:",
       ["50 km/h", "48 km/h", "52 km/h", "45 km/h"], 1,
       "For equal distances the average speed is 2 × 40 × 60 / (40 + 60) = 48 km/h. 50 km/h is the trap of averaging the two speeds.")
P1.mcq(A, "A train 240 m long passes a signal post in 12 seconds. How long will it take to cross a platform 360 m long?",
       ["18 seconds", "30 seconds", "24 seconds", "36 seconds"], 1,
       "Speed = 240/12 = 20 m/s. To cross the platform the train covers 240 + 360 = 600 m, which takes 30 s. 18 s ignores the train's own length.")
P1.mcq(A, "Two trains, 150 m and 100 m long, run on parallel tracks in opposite directions at 54 km/h and 36 km/h. How long do they "
          "take to cross each other completely?",
       ["50 seconds", "12.5 seconds", "10 seconds", "25 seconds"], 2,
       "Relative speed = 54 + 36 = 90 km/h = 25 m/s, and the distance is 150 + 100 = 250 m, so 10 s. 50 s would be the answer if they "
       "ran in the same direction (relative speed 5 m/s).")
P1.mcq(A, "A boat covers 30 km downstream in 2 hours and 18 km upstream in 3 hours. The speed of the boat in still water is:",
       ["4.5 km/h", "9 km/h", "12 km/h", "10.5 km/h"], 3,
       "Downstream 15 km/h, upstream 6 km/h. Still-water speed = (15 + 6)/2 = 10.5 km/h. 4.5 km/h is the speed of the stream.")
P1.mcq(A, "Walking at 5 km/h a student reaches college 6 minutes late; walking at 6 km/h she reaches 4 minutes early. The distance to college is:",
       ["5 km", "6 km", "10 km", "4 km"], 0,
       "The two times differ by 10 minutes = 1/6 h. d/5 − d/6 = d/30 = 1/6, so d = 5 km.")

A = "Logical Reasoning"
P1.mcq(A, "Odometer : Distance :: Anemometer : ?",
       ["Wind speed", "Atmospheric pressure", "Humidity", "Rainfall"], 0,
       "An anemometer measures wind speed. Pressure is measured by a barometer, humidity by a hygrometer and rainfall by a rain gauge.")
P1.mcq(A, "Choose the odd one out: 121, 169, 225, 289",
       ["121", "169", "225", "289"], 2,
       "121, 169 and 289 are squares of the primes 11, 13 and 17. 225 is the square of 15, which is not prime. All four are odd squares, "
       "so oddness does not separate them.")
P1.mcq(A, "ACE : FHJ :: KMO : ?",
       ["PQT", "PRT", "QSU", "PRS"], 1,
       "Each letter moves five places forward: A→F, C→H, E→J. So K→P, M→R, O→T, giving PRT.")
P1.mcq(A, "3 : 28 :: 5 : ?",
       ["124", "26", "130", "126"], 3,
       "28 = 3³ + 1, so the answer is 5³ + 1 = 126. 124 applies n³ − 1, and 26 applies n² + 1.")
P1.match(A, "List-I (Pair)", "List-II (Relationship)",
         ["Bird : Flock", "Petal : Flower", "Drought : Famine", "Chisel : Sculptor"],
         ["Cause and effect", "Tool and its user", "Member and collective", "Part and whole"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II", "A-III, B-IV, C-I, D-II"], 3,
         "A bird is a member of a flock, a petal is a part of a flower, drought causes famine, and a chisel is the sculptor's tool. "
         "The trap is to treat Bird : Flock as part and whole, which leaves no fit for Petal : Flower.")

A = "Data Interpretation"
P1.mcq(A, "Although its percentage share declined every year, the absolute allocation to School education:",
       ["Rose every year", "Fell every year", "Fell only in 2023–24", "Fell only in 2024–25"], 0,
       "Allocations: 360, 396, 400 and 456 crore. A falling share of a growing total can still mean a rising amount.", group="di")
P1.mcq(A, "By what percentage did the allocation to Research increase from 2021–22 to 2024–25?",
       ["80%", "170%", "270%", "4%"], 1,
       "Research rose from 5% of 800 = 40 crore to 9% of 1,200 = 108 crore, an increase of 68/40 = 170%. 80% compares only the shares "
       "(5 to 9), and 270% confuses the ratio 2.7 with the increase.", group="di")
P1.mcq(A, "In 2022–23, by how many crore did the allocation to Higher education exceed that to Technical education?",
       ["80", "64", "8", "72"], 3,
       "Higher education 24% of 900 = 216 and Technical 16% of 900 = 144, a gap of 72 crore. 80 is the gap in 2023–24, and 8 is the gap "
       "in percentage points.", group="di")
P1.mcq(A, "The average annual allocation to 'Others' over the four years is:",
       ["85.0 crore", "86.5 crore", "88.0 crore", "9.0 crore"], 1,
       "Allocations: 80, 90, 80 and 96, totalling 346; 346/4 = 86.5 crore. 9.0 is the average share in per cent, not an amount.", group="di")
P1.mcq(A, "The ratio of the allocation to Higher education in 2021–22 to that in 2024–25 is:",
       ["1 : 1", "3 : 2", "2 : 3", "5 : 6"], 2,
       "200 : 300 = 2 : 3. 1 : 1 is the trap of comparing the equal shares (25% each) instead of the amounts.", group="di")

A = "ICT"
P1.match(A, "List-I (Term)", "List-II (Meaning)", ["Cookie", "Cache", "URL", "Bookmark"],
         ["Saved link that lets a user return quickly to a web page",
          "Small piece of data a website stores in the browser to remember the user",
          "Address that specifies the location of a resource on the web",
          "Locally stored copies of previously loaded web content that speed up reloading"],
         ["A-IV, B-II, C-III, D-I", "A-II, B-IV, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-III, C-IV, D-I"], 1,
         "A cookie is site data that remembers the user, the cache stores copies of content for faster reloading, a URL is a resource address, "
         "and a bookmark is a saved link. Cookie and cache are the pair most often swapped.")
P1.stm(A, "Which of the following statements about e-mail are correct?",
       ["Recipients in the BCC field are not visible to the other recipients.",
        "SMTP is the protocol a mail client uses to retrieve messages from a mailbox.",
        "IMAP keeps messages on the server and synchronises them across devices.",
        "In an e-mail address, the part after the @ sign identifies the domain."],
       ["A and C only", "A, B, C and D", "B, C and D only", "A, C and D only"], 3,
       "SMTP sends and relays mail. Retrieval uses POP3 or IMAP, so B is false. A, C and D are correct.")
P1.mcq(A, "The World Wide Web was proposed in 1989 at CERN by:",
       ["Vint Cerf", "Ray Tomlinson", "Marc Andreessen", "Tim Berners-Lee"], 3,
       "Tim Berners-Lee proposed the Web at CERN. Vint Cerf co-designed TCP/IP, Ray Tomlinson sent the first networked e-mail, and Marc "
       "Andreessen co-created the Mosaic browser.")
P1.si(A, "HTTPS encrypts the data exchanged between a browser and a web server using TLS.",
      "A padlock icon showing that a site uses HTTPS guarantees that the site is not a phishing site.", SI_TF,
      "HTTPS secures the connection, but anyone, including a phishing site, can obtain a certificate. The padlock shows encryption, not honesty.")

A = "People, Development & Environment"
P1.stm(A, "Arrange the following in chronological order:",
       ["World Summit on Sustainable Development, Johannesburg", "UN Conference on the Human Environment, Stockholm",
        "UN Conference on Sustainable Development (Rio+20)", "Publication of 'Our Common Future' (Brundtland Report)",
        "UN Conference on Environment and Development, Rio de Janeiro"],
       ["B, E, D, A, C", "D, B, E, A, C", "B, D, E, A, C", "B, D, A, E, C"], 2,
       "Stockholm 1972, Brundtland Report 1987, Rio Earth Summit 1992, Johannesburg 2002, Rio+20 2012.")
P1.match(A, "List-I (Conference)", "List-II (Outcome)",
         ["Stockholm Conference (1972)", "Earth Summit, Rio (1992)", "World Summit on Sustainable Development (2002)", "Rio+20 (2012)"],
         ["'The Future We Want'", "Agenda 21", "Recommendation that led to the creation of UNEP", "Johannesburg Plan of Implementation"],
         ["A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-III, B-II, C-I, D-IV", "A-III, B-IV, C-II, D-I"], 0,
         "Stockholm led to UNEP, Rio 1992 adopted Agenda 21, Johannesburg the Plan of Implementation, and Rio+20 'The Future We Want'.")
P1.stm(A, "Which of the following took place at the Earth Summit in Rio de Janeiro (1992)?",
       ["The UN Framework Convention on Climate Change was opened for signature.",
        "The Convention on Biological Diversity was opened for signature.",
        "The Rio Declaration on Environment and Development, with 27 principles, was adopted.",
        "Non-binding Forest Principles were adopted.",
        "The Kyoto Protocol was adopted."],
       ["A, B, C and D only", "A, B, C, D and E", "A, B and C only", "A, B and D only"], 0,
       "A to D are Rio outcomes. The Kyoto Protocol was adopted at COP3 in 1997, five years later.")
P1.mcq(A, "The Rio+20 conference (2012) decided to replace the Commission on Sustainable Development with the:",
       ["High-level Political Forum on Sustainable Development", "UN Environment Assembly", "Green Climate Fund", "Global Environment Facility"], 0,
       "The HLPF replaced the CSD. Rio+20 also strengthened UNEP, which led to the UN Environment Assembly, but that body replaced UNEP's "
       "Governing Council, not the CSD.")
P1.stm(A, "Which of the following statements about the Stockholm Conference (1972) are correct?",
       ["Its formal title was the UN Conference on the Human Environment.",
        "It led to the creation of the UN Environment Programme.",
        "UNEP was given its headquarters in Geneva.",
        "Its opening day, 5 June, is now observed as World Environment Day."],
       ["A and B only", "A, B, C and D", "A, B and D only", "B, C and D only"], 2,
       "UNEP is headquartered in Nairobi, so C is wrong. The other three statements are correct.")
P1.mcq(A, "The Brundtland Report, 'Our Common Future' (1987), was produced by the:",
       ["UN Conference on Environment and Development", "World Commission on Environment and Development",
        "UN Conference on the Human Environment", "Commission on Sustainable Development"], 1,
       "The WCED, chaired by Gro Harlem Brundtland. UNCED is the 1992 Rio conference, and UNCHE is Stockholm 1972.")

A = "Higher Education System"
P1.match(A, "List-I (Provision of the UGC Act, 1956)", "List-II (Subject)",
         ["Section 2(f)", "Section 3", "Section 12B", "Section 22"],
         ["Right to confer or grant degrees", "Institutions declared 'deemed to be universities'",
          "Definition of 'University' (recognition of universities)", "Eligibility of an institution to receive grants from the Central Government or UGC"],
         ["A-II, B-III, C-IV, D-I", "A-III, B-II, C-I, D-IV", "A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I"], 3,
         "2(f) defines a university, Section 3 covers deemed universities, 12B governs eligibility for central grants, and Section 22 "
         "restricts the right to confer degrees.")
P1.stm(A, "Which of the following statements about NAAC are correct?",
       ["It was established in 1994 as an autonomous body of the UGC.", "It is headquartered in Bengaluru.",
        "It was created by a separate Act of Parliament.",
        "It accredits institutions, while the National Board of Accreditation accredits programmes, especially in technical education."],
       ["A, B and D only", "A, B, C and D", "A and D only", "B, C and D only"], 0,
       "NAAC was set up by the UGC, not by its own statute, so C is false. A, B and D are correct.")
P1.mcq(A, "Which of the following is NOT one of the five broad parameter groups used in the National Institutional Ranking Framework (NIRF)?",
       ["Graduation Outcomes", "International Outlook", "Outreach and Inclusivity", "Perception"], 1,
       "NIRF uses Teaching, Learning and Resources; Research and Professional Practice; Graduation Outcomes; Outreach and Inclusivity; "
       "and Perception. 'International Outlook' is a pillar of the Times Higher Education ranking.")
P1.mcq(A, "The Bar Council of India, which also lays down standards of legal education, is a statutory body constituted under the:",
       ["Legal Practitioners Act, 1879", "Indian Bar Councils Act, 1926", "Legal Services Authorities Act, 1987", "Advocates Act, 1961"], 3,
       "It was constituted under the Advocates Act, 1961. The 1926 Act created earlier bar councils but not the BCI, and the 1987 Act "
       "concerns legal aid.")
P1.mcq(A, "The National Commission for Indian System of Medicine, set up under an Act of 2020, replaced the:",
       ["Medical Council of India", "Central Council of Indian Medicine", "Central Council of Homoeopathy", "Pharmacy Council of India"], 1,
       "NCISM replaced the CCIM. The MCI was replaced by the National Medical Commission, and the CCH by the National Commission for Homoeopathy.")
P1.stm(A, "Arrange the following in chronological order:",
       ["NAAC established", "UGC Act passed by Parliament", "National Medical Commission Act", "AICTE Act", "NCTE Act"],
       ["B, D, A, E, C", "B, D, E, A, C", "D, B, E, A, C", "B, E, D, A, C"], 1,
       "UGC Act 1956, AICTE Act 1987, NCTE Act 1993, NAAC 1994, NMC Act 2019. The trap swaps NCTE (1993) and NAAC (1994).")


# =====================================================================================
# PAPER II
# =====================================================================================
P2 = Paper()

IR_PASSAGE = {
    "title": "Read the passage carefully and answer the questions that follow.",
    "text": (
        "In a much-cited article of 1981, Robert Cox drew a line between two kinds of theory. Problem-solving theory takes the "
        "world as it finds it, with its prevailing social and power relationships and the institutions into which they are "
        "organised, and asks how these can be made to work smoothly. Its strength lies in precision: by holding most things "
        "constant it can isolate a problem and propose a remedy. Critical theory, by contrast, stands apart from the prevailing "
        "order and asks how that order came about and whether it might be changing. It is historical rather than timeless, and "
        "it treats the framework that problem-solving theory accepts as itself an object of inquiry. Cox's well-known remark that "
        "theory is always for someone and for some purpose was not a charge of bad faith; it was a claim that every theory "
        "emerges from a particular standpoint in time and space. To study change, Cox proposed the method of historical "
        "structures, in which material capabilities, ideas and institutions interact without any one of them being treated as "
        "automatically decisive. He applied the method at three levels — the organisation of production, forms of state and "
        "world orders — and argued that a stable world order rests on hegemony, a fit between power, consensual ideas and "
        "institutions, rather than on coercion alone. Critics have replied that by refusing to privilege any single force, the "
        "framework becomes difficult to test, but its defenders see that refusal as the price of taking history seriously."
    ),
}

A = "IR Theories, Concepts & Approaches"
P2.mcq(A, "According to the passage, the main strength of problem-solving theory is that it:",
       ["Explains how the prevailing order came into being", "Achieves precision by holding most things constant",
        "Reveals whose interests a theory serves", "Identifies forces of historical change"], 1,
       "The passage says its strength 'lies in precision: by holding most things constant it can isolate a problem'. The other options "
       "describe critical theory.", group="irp")
P2.mcq(A, "As interpreted in the passage, Cox's remark that 'theory is always for someone and for some purpose' was meant to:",
       ["Accuse problem-solving theorists of bad faith", "Show that all theories are equally false",
        "Claim that every theory emerges from a particular standpoint in time and space", "Argue that theory should serve the state"], 2,
       "The passage says the remark 'was not a charge of bad faith' but a claim about the situatedness of every theory.", group="irp")
P2.mcq(A, "In Cox's method of historical structures, as described in the passage, the three interacting forces are:",
       ["Production, forms of state and world orders", "Power, consent and coercion",
        "Material capabilities, ideas and institutions", "Classes, states and markets"], 2,
       "Material capabilities, ideas and institutions are the forces. Production, forms of state and world orders are the three levels at "
       "which Cox applied the method, which is the trap.", group="irp")
P2.mcq(A, "According to the passage, Cox held that a stable world order rests on:",
       ["The military preponderance of a single state", "Hegemony understood as a fit between power, consensual ideas and institutions",
        "A balance of power among the great powers", "Coercion exercised through international institutions"], 1,
       "Cox's hegemony combines power with consensual ideas and institutions, 'rather than … coercion alone'. Military preponderance by "
       "itself is the realist reading he rejects.", group="irp")
P2.mcq(A, "The critics mentioned at the end of the passage object that Cox's framework:",
       ["Privileges material capabilities over ideas", "Ignores the role of institutions",
        "Is difficult to test because it does not privilege any single force", "Is ahistorical"], 2,
       "Critics say that 'by refusing to privilege any single force, the framework becomes difficult to test'. The framework is explicitly "
       "historical, and it does not privilege material capabilities.", group="irp")
P2.match(A, "List-I (Concept)", "List-II (Scholar)",
         ["Development of underdevelopment", "Unequal exchange", "Associated dependent development", "Structural theory of imperialism"],
         ["Johan Galtung", "Fernando Henrique Cardoso", "Andre Gunder Frank", "Arghiri Emmanuel"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I"], 2,
         "Frank: the development of underdevelopment. Emmanuel: unequal exchange. Cardoso (with Faletto): associated dependent development. "
         "Galtung: 'A Structural Theory of Imperialism' (1971).")
P2.stm(A, "Which of the following statements about critical theory in IR and its Frankfurt School roots are correct?",
       ["Andrew Linklater wrote 'The Transformation of Political Community' (1998).",
        "Linklater's 'Men and Citizens in the Theory of International Relations' explored the tension between obligations to fellow citizens and to humanity.",
        "Max Horkheimer's essay 'Traditional and Critical Theory' appeared in 1937.",
        "The Institute for Social Research, home of the Frankfurt School, was founded in Berlin."],
       ["A, B and C only", "A, B, C and D", "A and C only", "B, C and D only"], 0,
       "The Institute for Social Research was founded in Frankfurt in 1923, which gave the school its name, so D is false. A, B and C are correct.")
P2.si(A, "Lenin characterised imperialism as the monopoly stage of capitalism, marked by the dominance of finance capital and the export of capital.",
      "Lenin's 'Imperialism, the Highest Stage of Capitalism' drew on the earlier work of J. A. Hobson and Rudolf Hilferding.", SI_TT,
      "Both are true. Lenin openly built on Hobson's 'Imperialism: A Study' (1902) and Hilferding's 'Finance Capital' (1910), though he "
      "rejected Hobson's reformist conclusions.")
P2.ar(A, "Dependency theorists rejected the modernisation-theory view that all societies pass through the same sequence of stages towards development.",
      "Dependency theorists held that underdevelopment in the periphery was produced by its historical incorporation into the capitalist "
      "world economy, not by an original state of backwardness.", AR_EXPL,
      "Both are true, and R explains A: if underdevelopment is produced by incorporation into the world economy, the periphery cannot "
      "simply repeat the stages through which the core developed.")
P2.mcq(A, "In Gramsci's thought, later adopted by Robert Cox, the term for a durable social order in which material structures and "
          "ideological superstructures are bound together is:",
       ["Passive revolution", "Historic bloc", "War of position", "Trasformismo"], 1,
       "The historic bloc is the fit between structure and superstructure. Passive revolution is change imposed from above, war of position "
       "is gradual struggle within civil society, and trasformismo is the co-optation of opposition leaders.")
P2.mcq(A, "Andre Gunder Frank described the chain of exploitation running from the world capitalist centre down to the Latin American "
          "countryside as a chain of:",
       ["Core–semi-periphery–periphery relations", "Centre–periphery terms-of-trade relations", "Metropolis–satellite relations",
        "Bridgehead relations"], 2,
       "Frank wrote of metropolis–satellite chains. The core/semi-periphery/periphery scheme is Wallerstein's, the centre–periphery "
       "terms-of-trade thesis is Prebisch's (ECLA), and 'bridgeheads' come from Galtung.")
P2.stm(A, "Which of the following statements about Immanuel Wallerstein's world-systems analysis are correct?",
       ["The capitalist world-economy is divided into core, semi-periphery and periphery.",
        "A world-empire has a single political centre, whereas a world-economy does not.",
        "The modern world-system emerged in the 'long sixteenth century'.",
        "The nation-state is the basic unit of analysis."],
       ["A and C only", "A, B and C only", "A, B, C and D", "A, C and D only"], 1,
       "Wallerstein made the world-system, not the nation-state, the unit of analysis, so D is false. A, B and C are correct.")

A = "International History & Chronology"
P2.stm(A, "Arrange the following in chronological order:",
       ["Munich Agreement", "Locarno Treaties", "Nazi–Soviet Non-Aggression Pact", "Washington Naval Treaty", "Kellogg–Briand Pact"],
       ["B, D, E, A, C", "D, B, E, A, C", "D, E, B, A, C", "D, B, E, C, A"], 1,
       "Washington 1922, Locarno 1925, Kellogg–Briand 1928, Munich September 1938, Nazi–Soviet Pact August 1939.")
P2.stm(A, "Arrange the following in chronological order:",
       ["Yalta Conference", "Tehran Conference", "Atlantic Charter", "Dumbarton Oaks Conference", "Declaration by United Nations"],
       ["E, C, B, D, A", "C, E, D, B, A", "C, B, E, D, A", "C, E, B, D, A"], 3,
       "Atlantic Charter August 1941, Declaration by United Nations 1 January 1942, Tehran late 1943, Dumbarton Oaks 1944, Yalta February 1945.")
P2.match(A, "List-I (Conference)", "List-II (Associated outcome)",
         ["Tehran Conference", "Yalta Conference", "Potsdam Conference", "Dumbarton Oaks Conference"],
         ["Draft proposals for a general post-war international organisation", "Declaration calling on Japan to surrender unconditionally",
          "Commitment to open a second front in France in 1944", "Security Council voting formula and Soviet entry into the war against Japan"],
         ["A-III, B-IV, C-II, D-I", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-II, C-IV, D-I"], 0,
         "Tehran (1943): the second front (Operation Overlord). Yalta (1945): the veto formula and Soviet entry against Japan. Potsdam (1945): "
         "the Potsdam Declaration to Japan. Dumbarton Oaks (1944): the draft proposals that became the UN Charter.")
P2.si(A, "The League of Nations' sanctions against Italy in 1935 included an embargo on oil.",
      "Italy's invasion of Abyssinia began in October 1935.", SI_FT,
      "Statement I is false: oil was left out of the sanctions, which is a main reason they failed. Statement II is true.")
P2.mcq(A, "Under the Washington Naval Treaty (1922), the capital-ship tonnage ratio for the US : UK : Japan : France : Italy was:",
       ["5 : 5 : 3 : 1.75 : 1.75", "5 : 3 : 5 : 1.75 : 1.75", "5 : 5 : 3.5 : 1.75 : 1.75", "5 : 5 : 3 : 2 : 1.75"], 0,
       "5 : 5 : 3 : 1.75 : 1.75. Japan had pressed for 10 : 10 : 7 (that is, 3.5), which was refused. France and Italy received equal ratios.")
P2.mcq(A, "The Stresa Front of April 1935, formed against German rearmament, brought together:",
       ["Britain, France and the USSR", "Britain, France and Italy", "France, Italy and Czechoslovakia", "Britain, Italy and Germany"], 1,
       "Britain, France and Italy met at Stresa. The front collapsed after the Anglo-German Naval Agreement (June 1935) and Italy's invasion of Abyssinia.")
P2.mcq(A, "Which 1929 plan revised German reparations downwards and led to the creation of the Bank for International Settlements?",
       ["Dawes Plan", "Hoover Moratorium", "Young Plan", "Lausanne Agreement"], 2,
       "The Young Plan. The Dawes Plan (1924) rescheduled payments but created no BIS, the Hoover Moratorium (1931) suspended payments for "
       "a year, and Lausanne (1932) virtually ended them.")
P2.mcq(A, "Which of the following was NOT a signatory to the Munich Agreement of September 1938?",
       ["France", "Italy", "Czechoslovakia", "Britain"], 2,
       "Germany, Britain, France and Italy signed. Czechoslovakia, whose Sudetenland was transferred, was excluded from the negotiations.")
P2.mcq(A, "The Anti-Comintern Pact of November 1936 was originally concluded between:",
       ["Germany and Italy", "Germany and Japan", "Italy and Japan", "Germany, Italy and Japan"], 1,
       "Germany and Japan signed it in 1936, and Italy joined in 1937. The three-power grouping is the trap, which recalls the Tripartite Pact of 1940.")
P2.mcq(A, "The informal 'percentages agreement' on spheres of influence in the Balkans (Moscow, October 1944) was reached between:",
       ["Churchill and Stalin", "Roosevelt and Stalin", "Churchill and Roosevelt", "Churchill and Tito"], 0,
       "Churchill and Stalin, at the Fourth Moscow Conference. Roosevelt was not present.")

A = "Strategic Studies, Conflict & Security"
P2.stm(A, "Arrange the following arms-control treaties in chronological order of signature:",
       ["Seabed Arms Control Treaty", "Partial Test Ban Treaty", "Biological Weapons Convention", "Outer Space Treaty", "Nuclear Non-Proliferation Treaty"],
       ["B, E, D, A, C", "D, B, E, A, C", "B, D, E, A, C", "B, D, E, C, A"], 2,
       "PTBT 1963, Outer Space Treaty 1967, NPT 1968, Seabed Treaty 1971, BWC 1972.")
P2.match(A, "List-I (Treaty)", "List-II (Year signed)",
         ["INF Treaty", "START I", "CTBT (opened for signature)", "New START"],
         ["2010", "1996", "1987", "1991"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-II, C-IV, D-I", "A-III, B-IV, C-II, D-I"], 3,
         "INF 1987, START I 1991, CTBT 1996, New START 2010.")
P2.stm(A, "Which of the following statements about the Intermediate-Range Nuclear Forces (INF) Treaty are correct?",
       ["It was signed by Reagan and Gorbachev in 1987.",
        "It eliminated all ground-launched ballistic and cruise missiles with ranges between 500 and 5,500 km.",
        "It also covered sea-launched cruise missiles.",
        "The United States withdrew from it in 2019."],
       ["A, B and D only", "A, B, C and D", "A and D only", "B, C and D only"], 0,
       "The INF Treaty applied only to ground-launched missiles, so C is false. A, B and D are correct.")
P2.si(A, "The CTBT can enter into force only after all 44 states listed in its Annex 2 have ratified it.",
      "India is one of the Annex 2 states that has signed but not yet ratified the CTBT.", SI_TF,
      "Statement I is true. Statement II is false: India has not signed the CTBT at all, and neither have Pakistan or North Korea. "
      "The United States and China, for example, have signed but not ratified it.")
P2.mcq(A, "Which treaty prohibits placing nuclear weapons or other weapons of mass destruction in orbit around the Earth and installing them on celestial bodies?",
       ["Partial Test Ban Treaty", "Registration Convention", "Seabed Arms Control Treaty", "Outer Space Treaty"], 3,
       "The Outer Space Treaty (1967). The PTBT bans nuclear test explosions in outer space but does not bar stationing weapons there.")
P2.mcq(A, "The Ottawa Convention (1997) prohibits the use, stockpiling, production and transfer of:",
       ["Anti-personnel landmines", "Cluster munitions", "Blinding laser weapons", "Incendiary weapons"], 0,
       "Anti-personnel mines. Cluster munitions are covered by the 2008 Convention on Cluster Munitions, and blinding lasers and incendiary "
       "weapons by Protocols IV and III of the CCW.")
P2.ar(A, "The SALT I Interim Agreement (1972) froze the number of land-based ICBM launchers at existing levels.",
      "SALT I placed no limits on MIRVs, that is, multiple independently targetable warheads on a single missile.", AR_NOEXPL,
      "Both are true, but R does not explain A. The freeze applied to launchers, and the lack of MIRV limits is a separate gap that allowed "
      "warhead numbers to grow despite the freeze.")
P2.mcq(A, "In February 2023, Russia announced that it was:",
       ["Withdrawing from the Open Skies Treaty", "Revoking its ratification of the CTBT", "Withdrawing from the INF Treaty",
        "Suspending its participation in New START"], 3,
       "Russia suspended (did not formally leave) New START. It left Open Skies in 2021, revoked its CTBT ratification in November 2023, and "
       "the INF Treaty had already ended in 2019.")
P2.mcq(A, "The Treaty on the Prohibition of Nuclear Weapons entered into force in:",
       ["2017", "2019", "2021", "2023"], 2,
       "It was adopted in July 2017 and entered into force on 22 January 2021, ninety days after the 50th ratification.")
P2.mcq(A, "The Treaty on Open Skies (signed 1992) provides for:",
       ["Limits on conventional armed forces in Europe", "Unarmed aerial observation flights over the territory of states parties",
        "A ban on anti-satellite weapons", "A prohibition on nuclear tests in the atmosphere"], 1,
       "Open Skies allows unarmed observation flights. Limits on conventional forces in Europe belong to the CFE Treaty (1990).")

A = "UN, International Organisations & Global Governance"
P2.match(A, "List-I (Specialised agency)", "List-II (Headquarters)", ["ILO", "FAO", "UNESCO", "ICAO"],
         ["Montreal", "Paris", "Geneva", "Rome"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-II, B-IV, C-III, D-I"], 1,
         "ILO in Geneva, FAO in Rome, UNESCO in Paris and ICAO in Montreal.")
P2.stm(A, "Which of the following are specialised agencies of the United Nations?",
       ["World Health Organization", "UNICEF", "UN Industrial Development Organization", "International Atomic Energy Agency", "Universal Postal Union"],
       ["A, C, D and E only", "A, C and E only", "A and E only", "A, B, C and E only"], 1,
       "WHO, UNIDO and UPU are specialised agencies. UNICEF is a UN fund created by the General Assembly, and the IAEA is a related "
       "organisation with its own reporting relationship rather than a specialised agency.")
P2.mcq(A, "Which of the following pairs of specialised agency and headquarters is correctly matched?",
       ["UPU – Geneva", "IMO – London", "IFAD – Vienna", "UNIDO – Rome"], 1,
       "The IMO is in London. The UPU is in Bern, IFAD in Rome and UNIDO in Vienna.")
P2.mcq(A, "Which UN specialised agency is the oldest, tracing its origin to 1865?",
       ["Universal Postal Union", "International Labour Organization", "International Telecommunication Union", "World Meteorological Organization"], 2,
       "The ITU began as the International Telegraph Union in 1865. The UPU dates from 1874 and the ILO from 1919.")
P2.mcq(A, "Which UN specialised agency has a tripartite structure in which governments, employers and workers are all represented in its organs?",
       ["International Labour Organization", "International Fund for Agricultural Development", "UN Industrial Development Organization",
        "World Health Organization"], 0,
       "The ILO's tripartism dates from 1919. IFAD groups its member states into lists, but all are governments.")
P2.mcq(A, "Which UN specialised agency is headquartered in Madrid?",
       ["World Intellectual Property Organization", "World Tourism Organization (UN Tourism)", "World Meteorological Organization",
        "International Telecommunication Union"], 1,
       "The World Tourism Organization (now branded UN Tourism) is in Madrid. WIPO, WMO and ITU are all in Geneva.")
P2.stm(A, "Which of the following statements about the World Health Organization are correct?",
       ["Its Constitution entered into force on 7 April 1948, a date now marked as World Health Day.",
        "The World Health Assembly is its supreme decision-making body.",
        "The World Health Assembly declared smallpox eradicated in 1980.",
        "Its Regional Office for South-East Asia is located in Manila."],
       ["A and C only", "A, B, C and D", "A, B and C only", "B, C and D only"], 2,
       "The South-East Asia Regional Office is in New Delhi. Manila hosts the Western Pacific office, so D is false.")
P2.ar(A, "Rome hosts the headquarters of FAO, IFAD and the World Food Programme.",
      "The World Food Programme is a specialised agency of the United Nations.", AR_TF,
      "A is true: these are the three Rome-based agencies. R is false: the WFP is a joint subsidiary programme of the UN and FAO, not a "
      "specialised agency. FAO and IFAD are specialised agencies.")
P2.mcq(A, "Which organisation administers the Paris Convention for the Protection of Industrial Property and the Berne Convention for "
          "the Protection of Literary and Artistic Works?",
       ["UNESCO", "World Trade Organization", "UNCTAD", "World Intellectual Property Organization"], 3,
       "WIPO administers both. The WTO's TRIPS Agreement incorporates their substantive rules but does not administer them, and UNESCO "
       "administered the separate Universal Copyright Convention.")
P2.mcq(A, "Which UN specialised agency succeeded the International Meteorological Organization, founded in 1873?",
       ["International Maritime Organization", "World Meteorological Organization", "International Telecommunication Union", "Universal Postal Union"], 1,
       "The WMO succeeded it in 1950. The trap is the shared abbreviation: today 'IMO' means the International Maritime Organization.")

A = "India's Foreign Policy & Bilateral Relations"
P2.stm(A, "Arrange the following in chronological order:",
       ["Doklam standoff", "Sino-Indian War", "Galwan Valley clash", "Nathu La clashes",
        "Agreement on Confidence-Building Measures in the Military Field along the LAC"],
       ["D, B, E, A, C", "B, E, D, A, C", "B, D, E, C, A", "B, D, E, A, C"], 3,
       "Sino-Indian War 1962, Nathu La 1967, CBM agreement 1996, Doklam 2017, Galwan 2020.")
P2.match(A, "List-I (India–China agreement or meeting)", "List-II (Year)",
         ["Agreement on Political Parameters and Guiding Principles", "Border Defence Cooperation Agreement",
          "Wuhan informal summit", "Mamallapuram (Chennai) informal summit"],
         ["2019", "2013", "2005", "2018"],
         ["A-II, B-III, C-IV, D-I", "A-III, B-II, C-I, D-IV", "A-III, B-II, C-IV, D-I", "A-III, B-IV, C-II, D-I"], 2,
         "Political Parameters 2005, BDCA 2013, Wuhan 2018, Mamallapuram 2019.")
P2.si(A, "The McMahon Line was drawn at the Simla Conference of 1913–14.",
      "China's representative initialled the draft convention, but the Chinese government repudiated it.", SI_TT,
      "Both are true. Ivan Chen initialled the draft, but Beijing refused to ratify it, and China has rejected the McMahon Line ever since.")
P2.mcq(A, "The 'Colombo Proposals' (December 1962) on the India–China conflict were put forward by:",
       ["The UN Secretary-General", "The United States and the Soviet Union jointly", "The Commonwealth Secretariat",
        "Six non-aligned states at a conference convened by Sri Lanka's Sirimavo Bandaranaike"], 3,
       "Six non-aligned states (Sri Lanka, Burma, Cambodia, Indonesia, the UAR and Ghana) drafted them at Colombo. The superpowers and the UN "
       "did not author them.")
P2.stm(A, "Which of the following statements about India's position on China's connectivity projects are correct?",
       ["India did not attend the first Belt and Road Forum in Beijing in 2017.",
        "India objects to CPEC because it passes through territory India claims in Jammu and Kashmir.",
        "India is a founding member of the Asian Infrastructure Investment Bank.",
        "India formally joined the Belt and Road Initiative in 2019."],
       ["A and B only", "A, B and C only", "A, B, C and D", "B, C and D only"], 1,
       "India has never joined the BRI, so D is false. It boycotted the 2017 forum over CPEC but is a founding member and major shareholder of the AIIB.")
P2.mcq(A, "Which Chinese leader began a state visit to India in September 2014 in Ahmedabad?",
       ["Li Keqiang", "Wen Jiabao", "Hu Jintao", "Xi Jinping"], 3,
       "Xi Jinping. Li Keqiang visited in 2013, Wen Jiabao in 2005 and 2010, and Hu Jintao in 2006.")
P2.ar(A, "The Doklam plateau lies at the trijunction of India, China and Nepal.",
      "In 2017 Indian troops obstructed Chinese road construction on the Doklam plateau.", 3,
      "A is false: Doklam is near the India–Bhutan–China trijunction and is disputed between China and Bhutan. R is true: the 73-day standoff "
      "began when Indian troops stopped the road-building.")
P2.mcq(A, "The Chinese premier who came to New Delhi in April 1960 for boundary talks with Nehru was:",
       ["Zhou Enlai", "Liu Shaoqi", "Chen Yi", "Deng Xiaoping"], 0,
       "Zhou Enlai. Chen Yi was foreign minister, Liu Shaoqi was head of state, and Deng was not premier.")
P2.mcq(A, "Which pass in Sikkim was reopened for India–China border trade in 2006 after 44 years?",
       ["Lipulekh", "Shipki La", "Bum La", "Nathu La"], 3,
       "Nathu La in Sikkim. Lipulekh is in Uttarakhand, Shipki La in Himachal Pradesh, and Bum La in Arunachal Pradesh.")
P2.mcq(A, "The Indian Army's internal operational review of the 1962 war, which the government never officially released, was prepared by:",
       ["Henderson Brooks and P. S. Bhagat", "K. Subrahmanyam", "Naresh Chandra", "N. N. Vohra"], 0,
       "The Henderson Brooks–Bhagat report. K. Subrahmanyam chaired the Kargil Review Committee (1999), and Naresh Chandra led a 2011 task force on national security.")
P2.match(A, "List-I (Indian Prime Minister)", "List-II (Year of visit to China)",
         ["Rajiv Gandhi", "P. V. Narasimha Rao", "Atal Bihari Vajpayee", "Narendra Modi (first visit as PM)"],
         ["2003", "2015", "1988", "1993"],
         ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 0,
         "Rajiv Gandhi 1988, Rao 1993 (Peace and Tranquillity Agreement), Vajpayee 2003 (Special Representatives), Modi 2015.")
P2.mcq(A, "The Shaksgam Valley (Trans-Karakoram Tract), claimed by India, was ceded to China by Pakistan under a boundary agreement of:",
       ["1959", "1963", "1965", "1972"], 1,
       "The China–Pakistan boundary agreement of March 1963, which India does not recognise.")

A = "South Asia"
P2.stm(A, "Arrange the following events in Sri Lanka's history in chronological order:",
       ["Republican constitution adopted and the name 'Sri Lanka' taken", "Indo-Sri Lanka Accord", "Ceylon becomes independent",
        "Military defeat of the LTTE", "Official Language Act ('Sinhala Only')"],
       ["E, C, A, B, D", "C, A, E, B, D", "C, E, A, B, D", "C, E, B, A, D"], 2,
       "Independence 1948, Sinhala Only Act 1956, republic 1972, Indo-Sri Lanka Accord 1987, defeat of the LTTE 2009.")
P2.match(A, "List-I (India–Sri Lanka instrument)", "List-II (Subject)",
         ["Sirima–Shastri Pact (1964)", "Maritime boundary agreement (1974)", "Indo-Sri Lanka Accord (1987)",
          "India–Sri Lanka Free Trade Agreement (signed 1998)"],
         ["Entered into force in 2000", "Recognised Katchatheevu island as part of Sri Lanka",
          "Deployment of the IPKF and devolution to the provinces", "Status and repatriation of stateless persons of Indian origin"],
         ["A-II, B-IV, C-III, D-I", "A-IV, B-II, C-III, D-I", "A-IV, B-II, C-I, D-III", "A-IV, B-III, C-II, D-I"], 1,
         "Sirima–Shastri: stateless plantation Tamils. 1974 agreement: Katchatheevu. 1987 Accord: IPKF and provincial devolution. ISFTA: signed 1998, in force 2000.")
P2.mcq(A, "Who became the world's first woman prime minister, in 1960?",
       ["Indira Gandhi", "Golda Meir", "Sirimavo Bandaranaike", "Chandrika Kumaratunga"], 2,
       "Sirimavo Bandaranaike of Ceylon. Indira Gandhi became PM in 1966 and Golda Meir in 1969. Chandrika Kumaratunga is her daughter.")
P2.mcq(A, "The Indo-Sri Lanka Accord of July 1987 was signed by Rajiv Gandhi and Sri Lankan President:",
       ["R. Premadasa", "J. R. Jayewardene", "Chandrika Kumaratunga", "Ranil Wickremesinghe"], 1,
       "J. R. Jayewardene. Premadasa, his successor, later demanded the IPKF's withdrawal.")
P2.mcq(A, "The IPKF completed its withdrawal from Sri Lanka in March 1990 after its departure had been demanded by President:",
       ["J. R. Jayewardene", "D. B. Wijetunga", "Chandrika Kumaratunga", "R. Premadasa"], 3,
       "Premadasa, who took office in January 1989. Jayewardene had invited the IPKF under the 1987 Accord.")
P2.stm(A, "Which of the following statements about Sri Lanka's ethnic conflict are correct?",
       ["The Vaddukoddai Resolution (1976) called for a separate state of Tamil Eelam.",
        "The anti-Tamil riots of 'Black July' took place in 1983.",
        "The Thimphu talks (1985) between the government and Tamil groups were held in Bhutan.",
        "Norway facilitated the ceasefire agreement of 2002.",
        "The LTTE was militarily defeated in 2009 under President Chandrika Kumaratunga."],
       ["A, B, C and D only", "A, B, C, D and E", "A, B and D only", "B, C, D and E only"], 0,
       "The LTTE was defeated under President Mahinda Rajapaksa, so E is false. Kumaratunga's term ended in 2005.")
P2.mcq(A, "Amid Sri Lanka's 2022 economic crisis and the 'Aragalaya' protests, which President resigned in July 2022?",
       ["Mahinda Rajapaksa", "Gotabaya Rajapaksa", "Maithripala Sirisena", "Ranil Wickremesinghe"], 1,
       "Gotabaya Rajapaksa resigned as President. His brother Mahinda had resigned as Prime Minister in May 2022, and Ranil Wickremesinghe succeeded Gotabaya.")
P2.mcq(A, "Sri Lanka's 1978 Constitution is best known for introducing:",
       ["Republican status and the name Sri Lanka", "Sinhala as the sole official language", "Provincial councils", "An executive presidency"], 3,
       "The 1978 Constitution created the executive presidency. The republic dates from 1972, Sinhala Only from 1956, and provincial councils "
       "from the Thirteenth Amendment (1987).")

A = "Southeast Asia & Indo-Pacific"
P2.stm(A, "Arrange the following in chronological order:",
       ["Japan–China Treaty of Peace and Friendship", "Korean War armistice", "First inter-Korean summit", "Treaty of San Francisco",
        "Japan–South Korea Treaty on Basic Relations"],
       ["B, D, E, A, C", "D, B, E, A, C", "D, B, A, E, C", "D, E, B, A, C"], 1,
       "San Francisco 1951, Korean armistice 1953, Japan–ROK normalisation 1965, Japan–China treaty 1978, first inter-Korean summit 2000.")
P2.match(A, "List-I (Japanese doctrine or principle)", "List-II (Core idea)",
         ["Yoshida Doctrine", "Fukuda Doctrine", "Article 9 of the 1947 Constitution", "Three Non-Nuclear Principles"],
         ["Not possessing, not producing and not permitting the introduction of nuclear weapons", "Renunciation of war as a sovereign right",
          "Reliance on the US alliance for security while concentrating on economic recovery",
          "'Heart-to-heart' partnership with Southeast Asia and rejection of a military-power role"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-II, C-IV, D-I", "A-III, B-IV, C-II, D-I"], 3,
         "Yoshida: rely on the US and focus on economic recovery. Fukuda (1977): heart-to-heart ties with Southeast Asia. Article 9: renunciation of war. "
         "Non-nuclear principles: Sato, 1967.")
P2.si(A, "The Korean War armistice was signed at Panmunjom in July 1953.",
      "South Korea was one of the signatories to the armistice agreement.", SI_TF,
      "Statement I is true. Statement II is false: the armistice was signed by the UN Command, the North Korean army and the Chinese People's "
      "Volunteers. Syngman Rhee's South Korea refused to sign.")
P2.mcq(A, "The 'Sunshine Policy' of engagement with North Korea is associated with South Korean President:",
       ["Kim Young-sam", "Roh Moo-hyun", "Lee Myung-bak", "Kim Dae-jung"], 3,
       "Kim Dae-jung (1998–2003), who held the first inter-Korean summit in 2000. Roh Moo-hyun continued the policy, and Lee Myung-bak abandoned it.")
P2.stm(A, "Which of the following statements about the Six-Party Talks on North Korea's nuclear programme are correct?",
       ["They began in 2003.", "They were hosted in Beijing.",
        "The participants were the two Koreas, the US, China, Japan and Russia.",
        "India took part as an observer.",
        "They followed North Korea's announcement, earlier in 2003, of its withdrawal from the NPT."],
       ["A, B and C only", "A, B, C, D and E", "B, C, D and E only", "A, B, C and E only"], 3,
       "India had no role in the talks, so D is false. A, B, C and E are correct: North Korea announced its NPT withdrawal in January 2003, "
       "and the talks began in August 2003.")
P2.mcq(A, "North Korea conducted its first nuclear test in:",
       ["2003", "2006", "2009", "2013"], 1,
       "October 2006. 2003 was its NPT withdrawal announcement, and 2009 and 2013 were its second and third tests.")
P2.ar(A, "Japan's security legislation of 2015 permits the limited exercise of the right of collective self-defence.",
      "In 2014 the Abe cabinet reinterpreted Article 9 to allow collective self-defence under specified conditions.", AR_EXPL,
      "Both are true, and the 2014 cabinet reinterpretation is the basis on which the 2015 laws were enacted.")
P2.mcq(A, "Which of the following pairs of disputed territory and disputing parties is correctly matched?",
       ["Senkaku/Diaoyu Islands – Japan and Russia", "Socotra Rock (Ieodo) – Japan and North Korea",
        "Dokdo/Takeshima – Japan and South Korea", "Northern Territories/Southern Kurils – Japan and China"], 2,
       "Dokdo/Takeshima is disputed by Japan and South Korea. The Senkakus involve Japan and China, the Kurils Japan and Russia, and Socotra "
       "Rock South Korea and China.")

A = "West Asia"
P2.stm(A, "Arrange the following in chronological order:",
       ["Qatar diplomatic crisis begins", "Iraq invades Kuwait", "Gulf Cooperation Council founded", "Abraham Accords signed",
        "US-led invasion of Iraq"],
       ["B, C, E, A, D", "C, E, B, A, D", "C, B, E, A, D", "C, B, E, D, A"], 2,
       "GCC 1981, invasion of Kuwait 1990, invasion of Iraq 2003, Qatar crisis 2017, Abraham Accords 2020.")
P2.match(A, "List-I (Waterway)", "List-II (Connects)",
         ["Strait of Hormuz", "Bab-el-Mandeb", "Strait of Tiran", "Suez Canal"],
         ["Mediterranean Sea and Red Sea", "Gulf of Aqaba and Red Sea", "Red Sea and Gulf of Aden", "Persian Gulf and Gulf of Oman"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I", "A-IV, B-II, C-III, D-I", "A-IV, B-III, C-I, D-II"], 0,
         "Hormuz links the Persian Gulf and the Gulf of Oman, Bab-el-Mandeb the Red Sea and the Gulf of Aden, Tiran the Gulf of Aqaba and the "
         "Red Sea, and Suez the Mediterranean and the Red Sea.")
P2.si(A, "Bahrain and Qatar joined the United Arab Emirates when the federation was formed in 1971.",
      "Ras al-Khaimah joined the UAE in February 1972, after the federation had been proclaimed.", SI_FT,
      "Statement I is false: Bahrain and Qatar took part in talks but became separate independent states in 1971. Statement II is true: "
      "Ras al-Khaimah was the seventh emirate to join.")
P2.mcq(A, "The joint military force of the Gulf Cooperation Council is called the:",
       ["Arab Deterrent Force", "Islamic Military Counter Terrorism Coalition", "Peninsula Shield Force", "Operation Desert Shield"], 2,
       "The Peninsula Shield Force. The Arab Deterrent Force was the Arab League force in Lebanon (1976), the counter-terrorism coalition is a "
       "Saudi-led body formed in 2015, and Desert Shield was the US-led build-up of 1990.")
P2.mcq(A, "The Al-Ula Declaration of January 2021 ended:",
       ["The Saudi-led blockade of Qatar", "The civil war in Yemen", "The rupture of Saudi–Iran diplomatic ties", "The Iraq–Kuwait border dispute"], 0,
       "It ended the 2017–21 rift with Qatar. Saudi–Iran ties were restored separately in 2023.")
P2.mcq(A, "The agreement of March 2023 restoring diplomatic relations between Saudi Arabia and Iran was brokered by:",
       ["Oman", "Iraq", "Russia", "China"], 3,
       "China brokered it and it was announced in Beijing. Iraq and Oman had hosted earlier rounds of talks in 2021–22, which is the trap.")
P2.mcq(A, "Which UN Security Council resolution (November 1990) authorised member states to use 'all necessary means' to expel Iraq from Kuwait?",
       ["678", "660", "687", "1441"], 0,
       "Resolution 678. Resolution 660 condemned the invasion, 687 set the 1991 ceasefire terms, and 1441 (2002) dealt with Iraqi disarmament.")

A = "Africa"
P2.stm(A, "Which of the following statements about the Rwandan genocide of 1994 are correct?",
       ["It began in April 1994 after the aircraft carrying President Juvénal Habyarimana was shot down.",
        "The force commander of UNAMIR was Roméo Dallaire.",
        "The International Criminal Tribunal for Rwanda sat in Kigali.",
        "The Rwandan Patriotic Front was led by Paul Kagame."],
       ["A, B and D only", "A, B, C and D", "A and D only", "B, C and D only"], 0,
       "The ICTR sat in Arusha, Tanzania, not Kigali, so C is false. A, B and D are correct.")
P2.match(A, "List-I (UN or AU–UN mission)", "List-II (Location)", ["UNAMIR", "UNAMID", "MONUSCO", "UNMISS"],
         ["South Sudan", "Democratic Republic of the Congo", "Darfur (Sudan)", "Rwanda"],
         ["A-III, B-IV, C-II, D-I", "A-IV, B-III, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-II, C-III, D-I"], 1,
         "UNAMIR: Rwanda. UNAMID (the AU–UN hybrid): Darfur. MONUSCO: DRC. UNMISS: South Sudan. UNAMIR and UNAMID are easily confused.")
P2.si(A, "In 2009 the International Criminal Court issued an arrest warrant for Sudan's President Omar al-Bashir, the first against a sitting head of state.",
      "The situation in Darfur had been referred to the ICC by the UN Security Council.", SI_TT,
      "Both are true. Resolution 1593 (2005) referred Darfur to the ICC even though Sudan was not a party to the Rome Statute.")
P2.mcq(A, "The Lusaka Ceasefire Agreement of 1999 sought to end the war in:",
       ["Angola", "Democratic Republic of the Congo", "Mozambique", "Sudan"], 1,
       "It concerned the Second Congo War. The trap is the Lusaka Protocol of 1994, which concerned Angola.")
P2.mcq(A, "Which armed group captured the eastern Congolese city of Goma in November 2012?",
       ["Interahamwe", "Janjaweed", "Lord's Resistance Army", "M23"], 3,
       "The M23 rebellion took Goma in 2012. The Interahamwe were Rwandan Hutu militias, the Janjaweed operated in Darfur, and the LRA originated in northern Uganda.")

A = "Europe, Russia & Former Soviet Region"
P2.stm(A, "Arrange the following in chronological order:",
       ["Russia annexes Crimea", "Putin's speech at the Munich Security Conference", "Russia–Georgia war",
        "Yevgeny Primakov becomes Foreign Minister", "Russia begins military operations in Syria"],
       ["D, C, B, A, E", "D, B, C, A, E", "B, D, C, A, E", "D, B, C, E, A"], 1,
       "Primakov 1996, Munich speech February 2007, Georgia war August 2008, Crimea 2014, Syria September 2015.")
P2.match(A, "List-I (Russian leader)", "List-II (Associated position)",
         ["Andrei Kozyrev", "Yevgeny Primakov", "Dmitry Medvedev", "Vladimir Putin"],
         ["Speech at the Munich Security Conference attacking a unipolar world (2007)",
          "Regions of 'privileged interests' among five foreign-policy principles (2008)",
          "Multipolarity and a Russia–China–India 'strategic triangle'", "Pro-Western 'Atlanticist' orientation of the early 1990s"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-II, D-I", "A-IV, B-II, C-III, D-I"], 2,
         "Kozyrev: Atlanticism. Primakov: multipolarity and the strategic triangle. Medvedev: 'privileged interests' (after the 2008 Georgia war). "
         "Putin: the Munich speech.")
P2.mcq(A, "Russia's participation in the G8 was suspended in:",
       ["2008", "2014", "2018", "2022"], 1,
       "In March 2014, after the annexation of Crimea. The war with Georgia in 2008 did not lead to suspension.")
P2.mcq(A, "The Collective Security Treaty, later the basis of the CSTO, was signed in May 1992 in:",
       ["Minsk", "Moscow", "Tashkent", "Alma-Ata"], 2,
       "Tashkent, which is why it is also called the Tashkent Treaty. Minsk hosts the CIS headquarters, and Alma-Ata saw the 1991 protocol that expanded the CIS.")
P2.ar(A, "Russia regards NATO's eastward enlargement as a threat to its security.",
      "The NATO–Russia Founding Act was signed in 1997.", AR_NOEXPL,
      "Both are true, but the Founding Act, which was meant to reassure Moscow, does not explain Russia's threat perception.")
P2.mcq(A, "The Russia–China Treaty of Good-Neighbourliness and Friendly Cooperation was signed in:",
       ["1996", "2001", "2008", "2014"], 1,
       "July 2001. 1996 saw the Shanghai Five's first agreement, and 2008 the final settlement of the eastern boundary.")

A = "Americas"
P2.stm(A, "Arrange the following in chronological order:",
       ["Mariel boatlift", "Bay of Pigs invasion", "Restoration of US–Cuba diplomatic relations", "Triumph of the Cuban Revolution",
        "Cuban Missile Crisis"],
       ["D, E, B, A, C", "B, D, E, A, C", "D, B, E, C, A", "D, B, E, A, C"], 3,
       "Revolution January 1959, Bay of Pigs April 1961, Missile Crisis October 1962, Mariel 1980, restoration of relations 2015.")
P2.match(A, "List-I (US measure)", "List-II (Content)",
         ["Teller Amendment (1898)", "Platt Amendment (1901)", "Cuban Democracy Act (1992)", "Helms–Burton Act (1996)"],
         ["Penalised foreign firms 'trafficking' in property confiscated after 1959",
          "Barred foreign subsidiaries of US firms from trading with Cuba",
          "Gave the US a right to intervene in Cuba and to naval stations on the island",
          "Disclaimed any US intention to annex Cuba"],
         ["A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-II, C-III, D-I", "A-IV, B-III, C-II, D-I"], 3,
         "Teller: no annexation. Platt: right of intervention and bases. Cuban Democracy (Torricelli) Act: the ban on foreign subsidiaries. "
         "Helms–Burton: action against 'trafficking' in confiscated property.")
P2.si(A, "The United States obtained its lease of Guantánamo Bay under an agreement with Cuba in 1903.",
      "After the revolution, Cuba's cancellation of the lease forced the US to vacate the base by 1962.", SI_TF,
      "Statement I is true. Statement II is false: Cuba regards the lease as illegitimate, but the US has never vacated the base.")
P2.mcq(A, "In Cuban history, the 'Special Period in Time of Peace' refers to:",
       ["The economic crisis that followed the collapse of the Soviet Union", "The months after the 1962 Missile Crisis",
        "The Mariel emigration of 1980", "The thaw in relations with the US after 2014"], 0,
       "The 1990s crisis that followed the loss of Soviet subsidies and trade.")

A = "Thinkers, Books & Authors"
P2.match(A, "List-I (Author)", "List-II (Work)",
         ["Robert W. Cox", "Stephen Gill", "Immanuel Wallerstein", "Andre Gunder Frank"],
         ["Capitalism and Underdevelopment in Latin America", "The Modern World-System", "Production, Power and World Order",
          "American Hegemony and the Trilateral Commission"],
         ["A-III, B-IV, C-II, D-I", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-II, C-IV, D-I"], 0,
         "Cox: Production, Power and World Order (1987). Gill: American Hegemony and the Trilateral Commission (1990). Wallerstein: The Modern "
         "World-System. Frank: Capitalism and Underdevelopment in Latin America (1967).")
P2.mcq(A, "The strategy of 'delinking' from the world capitalist system is associated with:",
       ["Arghiri Emmanuel", "Raúl Prebisch", "Walter Rodney", "Samir Amin"], 3,
       "Samir Amin argued that peripheral states should subordinate external relations to internal development. Prebisch advocated "
       "import-substituting industrialisation, not delinking.")
P2.mcq(A, "'How Europe Underdeveloped Africa' (1972) was written by:",
       ["Kwame Nkrumah", "Frantz Fanon", "Walter Rodney", "Samir Amin"], 2,
       "Walter Rodney, a Guyanese historian. Nkrumah wrote 'Neo-Colonialism: The Last Stage of Imperialism' (1965), and Fanon wrote 'The Wretched of the Earth'.")
P2.stm(A, "Which of the following statements about classical Marxist theories of imperialism are correct?",
       ["Rosa Luxemburg argued in 'The Accumulation of Capital' (1913) that capitalism needs non-capitalist areas in order to realise surplus value.",
        "Karl Kautsky's 'ultra-imperialism' thesis suggested that capitalist powers might cooperate rather than fight.",
        "Nikolai Bukharin wrote 'Imperialism and World Economy'.",
        "Lenin endorsed Kautsky's ultra-imperialism thesis in 'Imperialism, the Highest Stage of Capitalism'.",
        "Justin Rosenberg's 'The Empire of Civil Society' (1994) offered a historical-materialist critique of realism."],
       ["A, B and C only", "A, B, C and E only", "B, C, D and E only", "A, B, C, D and E"], 1,
       "Lenin attacked Kautsky's ultra-imperialism, insisting that uneven development made inter-imperialist war inevitable, so D is false. "
       "The rest are correct.")

A = "Contemporary International Developments"
P2.stm(A, "Which of the following statements about the Russia–Ukraine war are correct?",
       ["Russia launched its full-scale invasion of Ukraine on 24 February 2022.",
        "The Black Sea Grain Initiative was brokered by Türkiye and the UN in July 2022.",
        "Russia withdrew from the Black Sea Grain Initiative in July 2023.",
        "Ukraine became a member of NATO in 2023."],
       ["A and B only", "A, B, C and D", "A, B and C only", "B, C and D only"], 2,
       "Ukraine is not a NATO member, so D is false. Finland joined NATO in 2023, which may be the source of the confusion.")
P2.mcq(A, "The Israel–Hamas ceasefire and hostage-release deal that took effect in January 2025 was mediated by:",
       ["Qatar, Egypt and the United States", "Türkiye, Iran and Russia", "Saudi Arabia, the UAE and the UK", "Norway, Jordan and the EU"], 0,
       "Qatar, Egypt and the US mediated it, as they had the brief truce of November 2023.")
P2.mcq(A, "The 44-day war over Nagorno-Karabakh in 2020 ended with a ceasefire statement brokered by:",
       ["Russia", "Türkiye", "The OSCE Minsk Group", "The European Union"], 0,
       "Russia brokered the November 2020 statement and deployed peacekeepers. The OSCE Minsk Group had co-chaired the peace process for decades without settling it.")
P2.mcq(A, "The ceasefire brokered by the United States and France that took effect in November 2024 was between Israel and:",
       ["Hamas in Gaza", "Hezbollah in Lebanon", "The Houthis in Yemen", "Iran"], 1,
       "The 27 November 2024 ceasefire covered Israel and Hezbollah in Lebanon. The Gaza ceasefire came in January 2025, through Qatari, Egyptian and US mediation.")

GROUPS1 = {"reading": READING, "di": DI}
GROUPS2 = {"irp": IR_PASSAGE}
