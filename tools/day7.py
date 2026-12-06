"""Day 7 (10 Dec 2026) — HARD paper. Focus slices: blended/flipped pedagogy, parametric vs non-parametric tests,
7 Cs, interest & averages, fallacies, cyber security, energy, constitutional provisions on education; IPE/green/feminist IR,
détente, human security, human rights regime, India–Pakistan, Bhutan & Maldives, Indo-Pacific strategies, Turkey,
India–Africa, NATO enlargement, US–China, Indian strategic thinkers, India's recent diplomatic initiatives."""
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
        "India's cities are growing less through the expansion of factory employment than through the multiplication of "
        "small, precarious livelihoods. A migrant who arrives on a metropolitan periphery is far more likely to find work as "
        "a construction labourer, street vendor, domestic worker or delivery rider than on a payroll with a written contract. "
        "Economists once treated such informal work as a waiting room: a temporary stage that would empty out as "
        "industrialisation absorbed surplus labour from the countryside. The waiting room, however, has become a permanent "
        "residence. Informal enterprises persist not merely because regulation is weak but because they are woven into the "
        "formal economy itself — supplying components to registered firms, carrying goods for e-commerce platforms and "
        "cleaning the offices of multinational companies. To call this sector 'unorganised' is therefore misleading; it is "
        "highly organised, but by networks of kinship, caste, contractors and apps rather than by labour law. Policy "
        "responses have swung between two errors. One treats informality as illegality, clearing vendors from pavements in "
        "the name of order and thereby destroying the very livelihoods that keep the urban poor afloat. The other "
        "romanticises informality as entrepreneurial freedom, ignoring the absence of sick leave, pensions and protection "
        "against injury. A better starting point would recognise informal workers as workers: count them accurately, extend "
        "portable social security that follows them across jobs and cities, and give them a voice in the planning of the "
        "spaces they use. Cities that learn to plan with their informal economies, rather than against them, may find that "
        "they are planning for the majority of their residents."
    ),
}
DI = {
    "title": "Study the table and answer the questions that follow. Production and sales of four firms (in thousand units).",
    "table": {
        "headers": ["Firm", "Production 2023", "Sales 2023", "Production 2024", "Sales 2024"],
        "rows": [["P", "250", "200", "300", "270"], ["Q", "180", "162", "225", "180"],
                 ["R", "320", "240", "360", "306"], ["S", "150", "135", "200", "150"]],
    },
}

A = "Teaching Aptitude"
P1.stm(A, "Which of the following statements about the flipped classroom are correct?",
       ["Instructional content such as short video lectures is usually studied by learners before the class session.",
        "Class time is mainly reserved for problem-solving, discussion and other active-learning tasks.",
        "Jonathan Bergmann and Aaron Sams are widely credited with popularising the model among school teachers.",
        "It removes the need for the teacher to monitor learners' progress during class.",
        "It shifts higher-order tasks such as analysis and evaluation to homework done alone."],
       ["A and B only", "A, B, C and E only", "A, B and C only", "B, C and D only"], 2,
       "Flipping moves direct instruction before class and uses class time for active, teacher-supported work. It does not end monitoring, "
       "and it moves the lower-order tasks (not the higher-order ones) out of class, so D and E are wrong.")
P1.match(A, "List-I (Framework / theory)", "List-II (Associated with)",
         ["TPACK", "SAMR model", "Connectivism", "Community of Inquiry framework"],
         ["Ruben Puentedura", "D. Randy Garrison, Terry Anderson and Walter Archer", "Punya Mishra and Matthew Koehler",
          "George Siemens and Stephen Downes"],
         ["A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-III, B-I, C-IV, D-II", "A-IV, B-I, C-III, D-II"], 2,
         "TPACK: Mishra and Koehler. SAMR (Substitution, Augmentation, Modification, Redefinition): Puentedura. Connectivism: Siemens and Downes. "
         "Community of Inquiry (teaching, social and cognitive presence): Garrison, Anderson and Archer.")
P1.mcq(A, "In the Clayton Christensen Institute's classification of blended learning, the flipped classroom is treated as a sub-model of the:",
       ["Rotation model", "Flex model", "Enriched virtual model", "À la carte model"], 0,
       "The Rotation model includes station rotation, lab rotation, the flipped classroom and individual rotation. In the Flex model online "
       "learning is the backbone with a fluid, individually customised schedule, which is a different category.")
P1.mcq(A, "The acronym 'MOOC' was coined in 2008 for the open online course 'Connectivism and Connective Knowledge'. It is credited to:",
       ["George Siemens", "Stephen Downes", "Dave Cormier", "Sebastian Thrun"], 2,
       "Dave Cormier (with Bryan Alexander) coined the term. Siemens and Downes taught that course, and Thrun later co-founded Udacity, an xMOOC provider.")
P1.ar(A, "In a flipped classroom, the teacher's role shifts from 'sage on the stage' towards 'guide on the side'.",
      "Because direct instruction is moved outside class, class time can be spent supporting learners as they apply and analyse ideas.",
      AR_EXPL,
      "Both are true, and R explains A: once lecturing moves before class, the teacher's in-class role becomes facilitating application and analysis.")

A = "Research Aptitude"
P1.match(A, "List-I (Non-parametric test)", "List-II (Parametric counterpart)",
         ["Mann–Whitney U test", "Wilcoxon signed-rank test", "Kruskal–Wallis H test", "Friedman test"],
         ["One-way ANOVA (independent groups)", "Paired-samples t-test", "Repeated-measures ANOVA", "Independent-samples t-test"],
         ["A-II, B-IV, C-I, D-III", "A-IV, B-II, C-I, D-III", "A-IV, B-II, C-III, D-I", "A-IV, B-I, C-II, D-III"], 1,
         "Mann–Whitney: two independent groups (independent t). Wilcoxon signed-rank: paired data (paired t). Kruskal–Wallis: three or more "
         "independent groups (one-way ANOVA). Friedman: repeated measures. The common trap is swapping the two Wilcoxon-type tests.")
P1.stm(A, "Which of the following are assumptions typically underlying a parametric test such as the independent-samples t-test?",
       ["The dependent variable is measured on an interval or ratio scale.",
        "Scores in each population are approximately normally distributed.",
        "The variances of the populations are approximately equal.",
        "The data must consist of ranks or frequency counts.",
        "Observations are independent of one another."],
       ["A, B and C only", "B, C, D and E only", "A, B, C, D and E", "A, B, C and E only"], 3,
       "Interval/ratio data, normality, homogeneity of variance and independence are the classic parametric assumptions. Ranks and "
       "frequency counts are the kind of data that call for non-parametric tests, so D is wrong.")
P1.mcq(A, "A researcher compares satisfaction ratings, measured on a five-point ordinal scale, of students from three different (independent) colleges. "
          "The most appropriate test is the:",
       ["One-way ANOVA", "Friedman test", "Kruskal–Wallis H test", "Mann–Whitney U test"], 2,
       "Ordinal data from three or more independent groups calls for Kruskal–Wallis. Friedman is for related (repeated) samples, Mann–Whitney "
       "handles only two groups, and ANOVA assumes interval data.")
P1.si(A, "When the assumptions of a parametric test are satisfied, the corresponding non-parametric test generally has lower statistical power.",
      "Spearman's rank correlation coefficient can take values only between 0 and +1.", SI_TF,
      "Statement I is true: non-parametric tests discard some information and are less powerful when parametric assumptions hold. "
      "Statement II is false: Spearman's rho ranges from −1 to +1, just like Pearson's r.")
P1.mcq(A, "In a one-way ANOVA comparing four groups with 10 subjects in each group, the degrees of freedom for the between-groups and "
          "within-groups sums of squares are, respectively:",
       ["3 and 36", "4 and 36", "3 and 39", "4 and 40"], 0,
       "Between-groups df = k − 1 = 3; within-groups df = N − k = 40 − 4 = 36. 39 is the total df (N − 1), a common trap.")

A = "Comprehension"
P1.mcq(A, "The central argument of the passage is that urban informal work:",
       ["Is a temporary phase that will disappear as industrialisation proceeds",
        "Is a durable part of the urban economy and its workers should be recognised and protected",
        "Should be celebrated as a form of entrepreneurial freedom",
        "Exists mainly because labour regulation is weak"], 1,
       "The author says the 'waiting room' has become permanent and calls for recognising informal workers as workers. Romanticising "
       "informality is explicitly named as one of the two errors.", group="reading")
P1.mcq(A, "The 'waiting room' metaphor refers to the earlier belief that informal work was:",
       ["A permanent feature of all cities", "A transitional stage before absorption into formal industrial employment",
        "A space where migrants waited for government jobs", "A form of disguised unemployment in agriculture"], 1,
       "Economists 'once treated' informal work as a temporary stage that would empty out as industrialisation absorbed surplus labour. "
       "The passage says this expectation has failed.", group="reading")
P1.mcq(A, "According to the passage, describing the informal sector as 'unorganised' is misleading because:",
       ["Most informal workers belong to registered trade unions",
        "The sector is regulated mainly by labour law",
        "It is organised through networks of kinship, caste, contractors and apps rather than by labour law",
        "Informal enterprises are owned by multinational companies"], 2,
       "The author says the sector is 'highly organised, but by networks of kinship, caste, contractors and apps rather than by labour law'. "
       "The option about labour law reverses this.", group="reading")
P1.mcq(A, "Which of the following is NOT recommended in the passage?",
       ["Counting informal workers accurately", "Extending portable social security across jobs and cities",
        "Giving informal workers a voice in planning the spaces they use",
        "Clearing vendors from pavements to restore urban order"], 3,
       "Clearing vendors 'in the name of order' is criticised as one of the two policy errors. The other three are the author's recommendations.",
       group="reading")
P1.mcq(A, "Which of the following can be inferred from the passage?",
       ["Informal enterprises are linked to formal firms through supply and service chains",
        "Informality results only from weak regulation",
        "Platform-based delivery work is a form of formal, contracted employment",
        "Most migrants to metropolitan peripheries find salaried factory jobs"], 0,
       "The passage says informal enterprises supply registered firms, carry goods for platforms and clean multinational offices. It says "
       "informality persists 'not merely' because of weak regulation, so 'only' is wrong.", group="reading")

A = "Communication"
P1.stm(A, "Which of the following are among the seven Cs of business communication as listed by Murphy and Hildebrandt?",
       ["Consideration", "Credibility", "Concreteness", "Courtesy", "Continuity"],
       ["A, B, C and D only", "A, C and D only", "A and C only", "A, B, C, D and E"], 1,
       "Their seven Cs are completeness, conciseness, consideration, concreteness, clarity, courtesy and correctness. Credibility and continuity "
       "belong to Cutlip and Center's separate list of 7 Cs for public-relations communication.")
P1.match(A, "List-I (C of communication)", "List-II (Illustration)",
         ["Conciseness", "Consideration", "Concreteness", "Completeness"],
         ["Answering every question the receiver asked and supplying any extra information needed",
          "Replacing 'at this point in time' with 'now'",
          "Writing 'You will enjoy faster delivery' instead of 'We have introduced faster delivery'",
          "Writing 'Sales rose 18% in May' instead of 'Sales rose substantially'"],
         ["A-III, B-II, C-IV, D-I", "A-II, B-III, C-I, D-IV", "A-II, B-IV, C-III, D-I", "A-II, B-III, C-IV, D-I"], 3,
         "Cutting wordy phrases is conciseness; the 'you-attitude' is consideration; specific figures are concreteness; answering all questions "
         "is completeness. Concreteness and consideration are the pair most often confused.")
P1.mcq(A, "A manager revises 'Kindly do the needful at the earliest' to 'Please send the signed form by 5 p.m. on Friday.' The revision mainly improves:",
       ["Courtesy", "Concreteness", "Conciseness", "Correctness"], 1,
       "The change replaces a vague request with a specific action and a definite deadline, which is concreteness. The revised sentence is not "
       "shorter, so conciseness is the trap.")
P1.ar(A, "A concise message is not necessarily a short message.",
      "Conciseness means conveying all the necessary content in the fewest words without sacrificing completeness or courtesy.", AR_EXPL,
      "Both are true and R explains A: because conciseness must not sacrifice completeness, a concise message can still be long if much information is needed.")

A = "Mathematical Reasoning"
P1.mcq(A, "What is the difference between the compound interest and the simple interest on ₹10,000 for 3 years at 10% per annum (compounded annually)?",
       ["₹300", "₹310", "₹331", "₹3,310"], 1,
       "CI = 10,000 × (1.1³ − 1) = ₹3,310 and SI = ₹3,000, so the difference is ₹310. ₹3,310 is the CI itself, and ₹300 comes from wrongly using 3 × 100 for the interest-on-interest.")
P1.mcq(A, "The average of 11 numbers is 50. The average of the first six is 49 and the average of the last six is 52. What is the sixth number?",
       ["51", "54", "56", "58"], 2,
       "The sixth number is counted twice: 6 × 49 + 6 × 52 − 11 × 50 = 294 + 312 − 550 = 56.")
P1.mcq(A, "What is the compound interest on ₹8,000 for 1 year at 10% per annum, compounded half-yearly?",
       ["₹820", "₹800", "₹840", "₹882"], 0,
       "Half-yearly compounding uses 5% for 2 periods: 8,000 × 1.05² = ₹8,820, so CI = ₹820. ₹800 is the answer for annual compounding.")
P1.mcq(A, "A person travels from A to B at 40 km/h and returns over the same route at 60 km/h. The average speed for the whole journey is:",
       ["50 km/h", "45 km/h", "52 km/h", "48 km/h"], 3,
       "For equal distances the average speed is the harmonic mean: 2 × 40 × 60 / (40 + 60) = 48 km/h. 50 km/h is the arithmetic mean trap.")
P1.mcq(A, "A sum of money at simple interest amounts to ₹7,800 in 3 years and to ₹9,000 in 5 years. The rate of interest per annum is:",
       ["8%", "7.5%", "10%", "12%"], 2,
       "Interest for 2 years = ₹1,200, so ₹600 a year. Principal = 7,800 − 1,800 = ₹6,000. Rate = 600/6,000 = 10%.")

A = "Logical Reasoning"
P1.match(A, "List-I (Fallacy)", "List-II (Example)",
         ["Ad hominem", "Straw man", "Post hoc ergo propter hoc", "Slippery slope"],
         ["Since the new principal joined, results have fallen; the principal must have caused the fall.",
          "If we let students retake one test, they will demand to retake every test, and soon degrees will be worthless.",
          "Her proposal on water tariffs can be ignored; she has never paid her own bills on time.",
          "My opponent wants to review the defence budget, so he obviously wants to leave the country defenceless."],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-I, C-IV, D-II"], 2,
         "Attacking the person is ad hominem; distorting the opponent's view is a straw man; 'after this, therefore because of this' is post hoc; "
         "an unsupported chain of consequences is a slippery slope.")
P1.stm(A, "Which of the following statements about deductive and inductive arguments are correct?",
       ["A valid deductive argument with all true premises cannot have a false conclusion.",
        "A deductive argument can be valid even if all its premises are false.",
        "Inductive arguments are assessed as strong or weak rather than as valid or invalid.",
        "An inductive argument with true premises guarantees the truth of its conclusion.",
        "Every argument with a true conclusion is valid."],
       ["A, B and C only", "A and C only", "A, B, C and D only", "A, C and E only"], 0,
       "Validity concerns form, so a valid argument may have false premises (B). Inductive conclusions are only probable, so D is wrong, and a "
       "true conclusion does not make an argument valid, so E is wrong.")
P1.mcq(A, "'Either we ban all private cars in the city centre or we accept that the city will choke to death.' This argument commits the fallacy of:",
       ["Hasty generalisation", "Begging the question", "False dilemma", "Red herring"], 2,
       "It presents only two options when others exist (for example congestion pricing or better public transport). That is a false dilemma, not a hasty generalisation from too few cases.")
P1.mcq(A, "'Rohan is trustworthy because he is an honest person.' This reasoning is an example of:",
       ["Equivocation", "Begging the question", "Hasty generalisation", "Appeal to pity"], 1,
       "The premise ('he is honest') simply restates the conclusion ('he is trustworthy'), so the argument is circular: begging the question. "
       "Equivocation would need a shift in the meaning of a word.")
P1.mcq(A, "Which of the following arguments is deductively valid?",
       ["If it rains, the match is cancelled. The match was cancelled. So it rained.",
        "If it rains, the match is cancelled. It did not rain. So the match was not cancelled.",
        "Every match this month was cancelled after rain. So the next match will be cancelled if it rains.",
        "If it rains, the match is cancelled. The match was not cancelled. So it did not rain."], 3,
       "The last option is modus tollens, which is valid. The first affirms the consequent, the second denies the antecedent (both invalid), and the third is an inductive generalisation.")

A = "Data Interpretation"
P1.mcq(A, "Which firm sold the highest percentage of its own production in 2024?",
       ["P", "Q", "R", "S"], 0,
       "2024 sales as a share of production: P 90%, R 85%, Q 80%, S 75%. R has the highest absolute sales, which is the trap.", group="di")
P1.mcq(A, "What is the total unsold stock (production minus sales) of Firm R over 2023 and 2024 together, in thousand units?",
       ["120", "134", "144", "154"], 1,
       "(320 − 240) + (360 − 306) = 80 + 54 = 134 thousand units.", group="di")
P1.mcq(A, "By approximately what percentage did the combined production of the four firms increase from 2023 to 2024?",
       ["17.1%", "18.5%", "20.6%", "22.5%"], 2,
       "Totals are 900 (2023) and 1,085 (2024). The increase of 185 is 20.6% of 900. 17.1% wrongly divides by the 2024 total.", group="di")
P1.mcq(A, "Which firm recorded the highest percentage growth in production from 2023 to 2024?",
       ["P", "Q", "R", "S"], 3,
       "Growth: P 20%, Q 25%, R 12.5%, S 33.3%. P and S both added 50 thousand units, but S grew from the smaller base.", group="di")
P1.mcq(A, "What is the ratio of Firm Q's total sales to Firm S's total sales over the two years?",
       ["5 : 6", "6 : 5", "9 : 8", "4 : 3"], 1,
       "Q: 162 + 180 = 342; S: 135 + 150 = 285. 342 : 285 = 6 : 5 (both divisible by 57). 5 : 6 is the reversed ratio.", group="di")

A = "ICT"
P1.match(A, "List-I (Threat)", "List-II (Description)",
         ["Phishing", "Ransomware", "Trojan horse", "Worm"],
         ["Self-replicating program that spreads across networks without needing to attach itself to a host file",
          "Fraudulent messages imitating a trusted source to trick users into revealing credentials",
          "Malicious program disguised as useful, legitimate software",
          "Encrypts the victim's files and demands payment for the decryption key"],
         ["A-II, B-III, C-IV, D-I", "A-IV, B-II, C-III, D-I", "A-II, B-IV, C-III, D-I", "A-II, B-IV, C-I, D-III"], 2,
         "Phishing deceives users into revealing data; ransomware encrypts files for ransom; a Trojan masquerades as legitimate software; a worm "
         "self-replicates across networks without a host file (unlike a virus).")
P1.mcq(A, "CERT-In serves as India's national agency for cyber-incident response under which section of the Information Technology Act, 2000?",
       ["Section 70A", "Section 70B", "Section 69A", "Section 66F"], 1,
       "Section 70B. Section 70A designates the national nodal agency for critical information infrastructure (NCIIPC), 69A deals with blocking "
       "access to information, and 66F defines cyber terrorism.")
P1.stm(A, "Which of the following statements are correct?",
       ["HTTPS secures web traffic using the TLS protocol.",
        "In public-key encryption, data encrypted with the recipient's public key is decrypted with the recipient's private key.",
        "Symmetric encryption uses two different keys, one public and one private.",
        "Two-factor authentication combines factors from two different categories, such as something you know and something you have.",
        "A firewall filters network traffic according to predefined security rules."],
       ["A, B and D only", "A, B, C, D and E", "A, D and E only", "A, B, D and E only"], 3,
       "Symmetric encryption uses a single shared secret key; the public/private key pair belongs to asymmetric encryption, so C is false. All the others are correct.")
P1.si(A, "The WannaCry attack of 2017 was a ransomware outbreak that spread by exploiting a vulnerability in the SMB protocol of Microsoft Windows.",
      "Stuxnet, discovered in 2010, was a worm designed to sabotage industrial control systems, notably centrifuges in Iran's uranium-enrichment programme.",
      SI_TT,
      "Both are true. WannaCry used the 'EternalBlue' SMB exploit in May 2017, and Stuxnet targeted Siemens controllers at Natanz.")

A = "People, Development & Environment"
P1.stm(A, "Which of the following are part of India's updated Nationally Determined Contribution (NDC) submitted to the UNFCCC in August 2022?",
       ["Reduce the emissions intensity of GDP by 45% from the 2005 level by 2030.",
        "About 50% of cumulative electric power installed capacity from non-fossil-fuel sources by 2030.",
        "Achieve net-zero emissions by 2050.",
        "Create an additional carbon sink of 2.5–3 billion tonnes of CO2-equivalent through additional forest and tree cover by 2030."],
       ["A, B and D only", "A and B only", "A, B, C and D", "B, C and D only"], 0,
       "The 2022 update raised the intensity target to 45% and the non-fossil capacity share to about 50%, and retained the carbon-sink goal. "
       "India's net-zero target year is 2070, not 2050, and it is not part of the NDC.")
P1.match(A, "List-I (Solar project)", "List-II (State)",
         ["Bhadla Solar Park", "Pavagada Solar Park", "Rewa Ultra Mega Solar", "Kamuthi Solar Power Project"],
         ["Madhya Pradesh", "Tamil Nadu", "Rajasthan", "Karnataka"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 1,
         "Bhadla is in Jodhpur district, Rajasthan; Pavagada in Tumakuru, Karnataka; Rewa in Madhya Pradesh; Kamuthi in Ramanathapuram, Tamil Nadu.")
P1.mcq(A, "The International Solar Alliance, launched by India and France at COP21 in 2015, has its headquarters in:",
       ["New Delhi", "Gurugram", "Paris", "Abu Dhabi"], 1,
       "The ISA secretariat is at Gwal Pahari, Gurugram (Haryana). Abu Dhabi hosts IRENA, a different renewable-energy body.")
P1.si(A, "The National Green Hydrogen Mission, approved in January 2023, aims at a green hydrogen production capacity of at least 5 million "
         "metric tonnes per annum by 2030.",
      "Hydrogen produced from natural gas by steam methane reforming, with the carbon dioxide captured and stored, is termed green hydrogen.",
      SI_TF,
      "Statement I is true. Statement II is false: that is 'blue' hydrogen. Green hydrogen is produced by electrolysis of water using renewable electricity.")
P1.mcq(A, "Puga Valley in Ladakh is being developed as a site for which form of energy?",
       ["Tidal", "Small hydro", "Concentrated solar", "Geothermal"], 3,
       "Puga's hot springs make it India's best-known geothermal prospect. Tidal potential in India lies mainly in the Gulfs of Khambhat and Kutch.")
P1.mcq(A, "PM Surya Ghar: Muft Bijli Yojana (2024) aims to install rooftop solar for one crore households, providing up to how many units of free electricity per month?",
       ["100", "200", "300", "500"], 2,
       "The scheme provides up to 300 units of free electricity per month through rooftop solar, with central financial assistance for installation.")

A = "Higher Education System"
P1.match(A, "List-I (Article)", "List-II (Provision)",
         ["Article 21A", "Article 45", "Article 51A(k)", "Article 30(1)"],
         ["Right of minorities to establish and administer educational institutions of their choice",
          "Duty of a parent or guardian to provide opportunities for education to a child between six and fourteen years",
          "Free and compulsory education for all children of six to fourteen years as a fundamental right",
          "Early childhood care and education for all children until they complete the age of six years"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I"], 2,
         "21A is the fundamental right to education, 45 (as substituted in 2002) covers early childhood care, 51A(k) is the parental duty, and 30(1) protects minority institutions.")
P1.stm(A, "Which of the following were brought about by the Constitution (Eighty-sixth Amendment) Act, 2002?",
       ["Insertion of Article 21A", "Substitution of Article 45 to deal with early childhood care and education",
        "Addition of a fundamental duty in Article 51A(k)", "Transfer of 'education' from the State List to the Concurrent List"],
       ["A and C only", "A, B and C only", "A, B, C and D", "B, C and D only"], 1,
       "The 86th Amendment did A, B and C. Education moved to the Concurrent List under the 42nd Amendment (1976), not the 86th.")
P1.mcq(A, "Which Article of the Constitution directs every State to provide adequate facilities for instruction in the mother tongue at the primary stage "
          "to children belonging to linguistic minority groups?",
       ["Article 350B", "Article 29(1)", "Article 46", "Article 350A"], 3,
       "Article 350A. Article 350B provides for a Special Officer for linguistic minorities, and 29(1) protects a section's distinct language, script or culture.")
P1.stm(A, "Which of the following statements about Articles 28 to 30 of the Constitution are correct?",
       ["No religious instruction shall be provided in any educational institution wholly maintained out of State funds.",
        "No citizen shall be denied admission into an educational institution maintained by the State or receiving State aid on grounds only of religion, race, caste or language.",
        "The rights under Article 30 extend to both religious and linguistic minorities.",
        "The bar on religious instruction applies even to a State-administered institution established under an endowment or trust that requires such instruction."],
       ["A, B, C and D", "A and C only", "A, B and C only", "B, C and D only"], 2,
       "A is Art. 28(1), B is Art. 29(2) and C is Art. 30(1). D is false: Art. 28(2) exempts institutions administered by the State but "
       "established under an endowment or trust requiring religious instruction.")
P1.mcq(A, "The Right of Children to Free and Compulsory Education Act, 2009 came into force on:",
       ["26 August 2009", "1 April 2010", "12 December 2002", "1 April 2009"], 1,
       "It came into force on 1 April 2010. 26 August 2009 is when the Act received presidential assent, and 12 December 2002 is the date of the 86th Amendment.")
P1.mcq(A, "Which of the following is NOT one of the four 'pillars of learning' in the Delors Report, Learning: The Treasure Within (1996)?",
       ["Learning to live together", "Learning to be", "Learning to compete", "Learning to do"], 2,
       "The four pillars are learning to know, to do, to live together and to be. 'Learning to compete' runs against the report's emphasis on cooperation.")


# =====================================================================================
# PAPER II
# =====================================================================================
P2 = Paper()

IR_PASSAGE = {
    "title": "Read the passage carefully and answer the questions that follow.",
    "text": (
        "For much of the post-war period the study of international relations and the study of international economics "
        "developed as if they concerned different worlds. Susan Strange described this as a case of mutual neglect and set "
        "out to repair it. In her account, the central question of international political economy was not whether states "
        "or markets mattered more, but who gains and who loses from the interaction between political authority and markets. "
        "She distinguished relational power — the ability of A to get B to do something it would not otherwise do — from "
        "structural power, the power to shape the frameworks within which others must operate. Structural power, she argued, "
        "rested on four interconnected structures: security, production, finance and knowledge. A state that controls the "
        "creation of credit or the direction of technological change need not issue commands; others adjust because the terms "
        "of choice have already been set. This led Strange to reject the fashionable thesis of American hegemonic decline in "
        "the 1980s. Measured by relational indicators such as share of world trade, the United States appeared to be slipping; "
        "measured by its structural position in finance and knowledge, it remained dominant. At the same time, she warned that "
        "the retreat of the state before global markets was creating a vacuum of authority, in which firms, banks and even "
        "criminal networks exercised power without accountability. Her work thus combined a realist attention to power with a "
        "deep scepticism about the capacity of states alone to govern the world economy."
    ),
}

A = "IR Theories, Concepts & Approaches"
P2.mcq(A, "According to the passage, structural power differs from relational power in that structural power:",
       ["Depends on the direct use of military force", "Is the ability to shape the frameworks within which others make choices",
        "Is measured mainly by a state's share of world trade", "Is held only by multinational firms"], 1,
       "Structural power sets 'the frameworks within which others must operate'. Share of world trade is cited in the passage as a relational indicator.",
       group="irp")
P2.mcq(A, "Which of the following is NOT one of the four structures on which, according to the passage, structural power rests?",
       ["Security", "Finance", "Trade", "Knowledge"], 2,
       "The four structures are security, production, finance and knowledge. Trade is not one of them; it appears only as a relational measure.", group="irp")
P2.mcq(A, "Strange rejected the thesis of American hegemonic decline in the 1980s because:",
       ["The US share of world trade was rising rapidly",
        "She regarded hegemony as irrelevant to the world economy",
        "The Soviet economy was collapsing",
        "Decline arguments relied on relational indicators while US structural power in finance and knowledge persisted"], 3,
       "The passage contrasts slipping relational indicators with continuing US dominance in the finance and knowledge structures.", group="irp")
P2.mcq(A, "The 'vacuum of authority' mentioned in the passage refers to:",
       ["Power exercised without accountability by firms, banks and criminal networks as states retreat before markets",
        "The absence of a world government under international anarchy",
        "The collapse of the Bretton Woods institutions",
        "The decline of US military alliances"], 0,
       "The vacuum is created by 'the retreat of the state before global markets', which lets non-state actors exercise unaccountable power. It is not the realist idea of anarchy.",
       group="irp")
P2.mcq(A, "The argument about the 'retreat of the state' and the diffusion of authority to non-state actors is developed most fully in Strange's book:",
       ["States and Markets (1988)", "Casino Capitalism (1986)", "The Retreat of the State (1996)", "Mad Money (1998)"], 2,
       "The Retreat of the State (1996) analyses the diffusion of power to non-state actors. States and Markets set out the four structures, and Casino Capitalism and Mad Money examine financial volatility.",
       group="irp")
P2.match(A, "List-I (Author)", "List-II (Work)",
         ["Robert O. Keohane", "J. Ann Tickner", "Robert Gilpin", "Robert W. Cox"],
         ["Production, Power, and World Order", "The Political Economy of International Relations", "After Hegemony",
          "Gender in International Relations"],
         ["A-II, B-IV, C-III, D-I", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I"], 1,
         "Keohane: After Hegemony (1984). Tickner: Gender in International Relations (1992). Gilpin: The Political Economy of International Relations (1987). "
         "Cox: Production, Power, and World Order (1987). Gilpin and Cox, both 1987 IPE books, are the pair most often swapped.")
P2.stm(A, "Which of the following statements about J. Ann Tickner's feminist critique of realism are correct?",
       ["She offered a feminist reformulation of Hans Morgenthau's six principles of political realism.",
        "She argued that the 'objectivity' claimed by realism is culturally associated with masculinity.",
        "She treated security in multidimensional terms, including economic and ecological security.",
        "She accepted Morgenthau's claim that the national interest is best defined solely in terms of power."],
       ["A and B only", "A, B, C and D", "B, C and D only", "A, B and C only"], 3,
       "Tickner's 1988 essay reformulated Morgenthau's principles and challenged realism's masculinised 'objectivity' and its power-only "
       "definition of national interest. So D is false.")
P2.mcq(A, "The Limits to Growth (1972), a foundational text for green political thought, was a report commissioned by:",
       ["The Brundtland Commission", "The Club of Rome", "UNEP", "The Stockholm Conference secretariat"], 1,
       "The Club of Rome commissioned the MIT team led by Donella and Dennis Meadows. The Brundtland Commission produced Our Common Future (1987).")
P2.mcq(A, "'The Tragedy of the Commons' (1968), which argued that freely accessible shared resources tend to be over-exploited, was written by:",
       ["Elinor Ostrom", "Paul Ehrlich", "Herman Daly", "Garrett Hardin"], 3,
       "Garrett Hardin wrote it in Science (1968). Elinor Ostrom challenged its pessimism in Governing the Commons (1990), and Ehrlich wrote The Population Bomb.")
P2.si(A, "Elinor Ostrom shared the 2009 Nobel Memorial Prize in Economic Sciences for her analysis of economic governance, especially of the commons.",
      "Ostrom concluded that common-pool resources can be sustained only through privatisation or central state control.", SI_TF,
      "Statement I is true. Statement II is false: Ostrom showed that communities often manage commons successfully through self-designed "
      "institutions, rejecting the claim that only markets or the state can do so.")
P2.match(A, "List-I (Scholar)", "List-II (Contribution)",
         ["Carol Cohn", "R. W. (Raewyn) Connell", "Christine Sylvester", "Cynthia Enloe"],
         ["The Curious Feminist (2004)", "'Sex and Death in the Rational World of Defense Intellectuals' (1987)",
          "The concept of 'hegemonic masculinity'", "Feminist Theory and International Relations in a Postmodern Era (1994)"],
         ["A-III, B-II, C-IV, D-I", "A-II, B-III, C-I, D-IV", "A-II, B-III, C-IV, D-I", "A-II, B-IV, C-III, D-I"], 2,
         "Cohn analysed the gendered language of nuclear strategists; Connell developed hegemonic masculinity; Sylvester wrote on feminist theory "
         "in a postmodern era; Enloe wrote The Curious Feminist.")
P2.ar(A, "Under the post-war 'embedded liberalism' compromise, governments could pursue domestic full-employment and welfare policies while taking part "
         "in a liberal multilateral economic order.",
      "The Bretton Woods system permitted states to impose controls on international capital movements.", AR_EXPL,
      "Both are true and R explains A. Capital controls protected domestic policy autonomy, which is the core of John Ruggie's 'embedded liberalism'.")

A = "International History & Chronology"
P2.stm(A, "Arrange the following in chronological order:",
       ["Helsinki Final Act signed", "Partial Test Ban Treaty signed", "SALT II signed", "Nuclear Non-Proliferation Treaty opened for signature",
        "SALT I agreements signed"],
       ["D, B, E, A, C", "B, D, A, E, C", "B, D, E, A, C", "B, E, D, A, C"], 2,
       "PTBT 1963, NPT 1968, SALT I 1972, Helsinki 1975, SALT II 1979.")
P2.stm(A, "Arrange the following in chronological order:",
       ["Basic Treaty between the two German states signed", "Willy Brandt becomes West German Chancellor",
        "FRG and GDR admitted to the United Nations", "Quadripartite Agreement on Berlin signed", "Treaty of Warsaw between West Germany and Poland signed"],
       ["B, E, D, A, C", "B, D, E, A, C", "B, E, A, D, C", "E, B, D, A, C"], 0,
       "Brandt became Chancellor in 1969, the Warsaw Treaty followed in 1970, the Berlin agreement in 1971, the Basic Treaty in 1972 and UN admission in 1973.")
P2.match(A, "List-I (Agreement)", "List-II (Year signed / opened for signature)",
         ["Seabed Arms Control Treaty", "Biological Weapons Convention", "Threshold Test Ban Treaty", "Peaceful Nuclear Explosions Treaty"],
         ["1974", "1971", "1976", "1972"],
         ["A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-I, C-IV, D-III", "A-II, B-IV, C-I, D-III"], 3,
         "Seabed Treaty 1971, BWC 1972, Threshold Test Ban Treaty 1974, Peaceful Nuclear Explosions Treaty 1976.")
P2.stm(A, "Which of the following statements about the Helsinki Final Act (1975) are correct?",
       ["It was signed by 35 states, including the United States and Canada.",
        "One of its ten guiding principles concerned respect for human rights and fundamental freedoms.",
        "It was a legally binding treaty registered with the UN Secretariat.",
        "Albania declined to take part in the conference."],
       ["A, B, C and D", "A, B and D only", "A and D only", "B, C and D only"], 1,
       "The Final Act was a politically, not legally, binding document, so C is wrong. Principle VII covered human rights, and Albania was the notable European absentee.")
P2.mcq(A, "The SALT I agreements (the ABM Treaty and the Interim Agreement) were signed in May 1972 in:",
       ["Helsinki", "Vienna", "Moscow", "Geneva"], 2,
       "Nixon and Brezhnev signed them in Moscow. The SALT talks had opened in Helsinki in 1969, and SALT II was signed in Vienna in 1979.")
P2.si(A, "SALT II was signed in Vienna in June 1979 by Jimmy Carter and Leonid Brezhnev.",
      "The US Senate ratified SALT II in early 1980.", SI_TF,
      "Statement I is true. Statement II is false: after the Soviet invasion of Afghanistan, Carter asked the Senate to set the treaty aside and it was never ratified.")
P2.mcq(A, "In July 1971 Henry Kissinger made his secret trip to Beijing by flying in from:",
       ["Pakistan", "Romania", "Japan", "Hong Kong"], 0,
       "He flew from Pakistan, whose leadership served as the main channel. Romania was also used as a back channel, but the flight left from Pakistan.")
P2.mcq(A, "The Nixon–Kissinger practice of making progress in one area of US–Soviet relations conditional on Soviet conduct in another is known as:",
       ["Containment", "Linkage", "Rollback", "Triangular diplomacy"], 1,
       "That is linkage. Triangular diplomacy, the near-miss, means exploiting the Sino-Soviet split to gain leverage over both powers.")
P2.ar(A, "The Jackson–Vanik Amendment (1974) strained US–Soviet détente.",
      "It tied normal trade relations for non-market economies to the freedom of their citizens to emigrate.", AR_EXPL,
      "Both are true and R explains A. Linking trade benefits to Jewish emigration angered Moscow and contributed to its rejection of the 1972 trade agreement.")
P2.mcq(A, "The NATO report that defined the Alliance's twin tasks as maintaining adequate defence while seeking a relaxation of tensions with the East was the:",
       ["Report of the Committee of Three", "Harmel Report", "Ottawa Declaration on Atlantic Relations", "London Declaration"], 1,
       "The Harmel Report (1967). The Committee of Three (1956) dealt with non-military cooperation, Ottawa (1974) reaffirmed Atlantic ties, and London (1990) marked the end of the Cold War.")

A = "Strategic Studies, Conflict & Security"
P2.mcq(A, "The concept of 'human security' was popularised by UNDP's Human Development Report of:",
       ["1990", "1992", "1994", "2003"], 2,
       "The 1994 HDR, shaped by Mahbub ul Haq. 1990 was the first HDR, and 2003 was the Commission on Human Security's report Human Security Now.")
P2.stm(A, "Which of the following are among the seven components of human security identified in UNDP's Human Development Report 1994?",
       ["Economic security", "Military security", "Community security", "Environmental security", "Ideological security"],
       ["A, B, C and D only", "A, C and D only", "A and D only", "A, C, D and E only"], 1,
       "The seven are economic, food, health, environmental, personal, community and political security. Military and ideological security are not on the list.")
P2.match(A, "List-I (Report)", "List-II (Produced by)",
         ["Human Security Now (2003)", "The Responsibility to Protect (2001)", "A More Secure World: Our Shared Responsibility (2004)",
          "In Larger Freedom (2005)"],
         ["UN Secretary-General Kofi Annan", "Commission co-chaired by Sadako Ogata and Amartya Sen",
          "International Commission on Intervention and State Sovereignty", "High-level Panel on Threats, Challenges and Change"],
         ["A-II, B-III, C-IV, D-I", "A-III, B-II, C-IV, D-I", "A-II, B-III, C-I, D-IV", "A-II, B-IV, C-III, D-I"], 0,
         "Ogata and Sen: Human Security Now. ICISS: R2P. High-level Panel: A More Secure World. Annan's own 2005 report: In Larger Freedom.")
P2.mcq(A, "Member countries of the International Energy Agency are required to hold emergency oil stocks equal to at least how many days of the previous year's net oil imports?",
       ["60", "90", "120", "30"], 1,
       "90 days. The IEA was set up in 1974 after the 1973 oil crisis, and this stockholding obligation is central to its energy-security role.")
P2.si(A, "The UN Convention on the Law of the Non-Navigational Uses of International Watercourses (1997) entered into force in 2014.",
      "The convention codifies the principle of equitable and reasonable utilisation of international watercourses.", SI_TT,
      "Both are true. It entered into force in August 2014 after the 35th ratification, and equitable and reasonable utilisation together with the no-significant-harm rule are its core principles.")
P2.mcq(A, "The Helsinki Rules on the Uses of the Waters of International Rivers (1966) were adopted by the:",
       ["International Law Commission", "Institut de Droit International", "UN Environment Programme", "International Law Association"], 3,
       "The International Law Association adopted them. The ILC's work later produced the 1997 UN Watercourses Convention.")
P2.match(A, "List-I (Cyber instrument)", "List-II (Description)",
         ["Budapest Convention (2001)", "Tallinn Manual", "2015 report of the UN Group of Governmental Experts", "UN Open-Ended Working Group (set up 2018)"],
         ["Set out eleven voluntary, non-binding norms of responsible state behaviour in cyberspace",
          "First international treaty on cybercrime, drawn up within the Council of Europe",
          "Open to all UN member states, created by a General Assembly resolution",
          "Expert study of how existing international law applies to cyber operations, prepared at the invitation of a NATO centre of excellence"],
         ["A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-I, C-IV, D-III"], 2,
         "Budapest: Council of Europe cybercrime treaty. Tallinn Manual: NATO CCDCOE-sponsored expert study. 2015 GGE: eleven norms. OEWG: "
         "open-membership process (unlike the limited-membership GGE).")
P2.mcq(A, "Which of the following is NOT one of the five sectors of security identified by Buzan, Wæver and de Wilde in Security: A New Framework for Analysis (1998)?",
       ["Societal", "Environmental", "Technological", "Economic"], 2,
       "The five sectors are military, political, economic, societal and environmental. Technology is not a separate sector.")
P2.mcq(A, "The widely used definition of food security — all people, at all times, having physical and economic access to sufficient, safe and nutritious food — was adopted at the:",
       ["World Food Conference, 1974", "World Food Summit, 1996", "UN Conference on Environment and Development, 1992", "Millennium Summit, 2000"], 1,
       "The 1996 World Food Summit in Rome. The 1974 conference used a narrower, supply-oriented definition focused on food availability.")
P2.mcq(A, "The Strait of Hormuz, a key energy chokepoint, connects the Persian Gulf with the:",
       ["Gulf of Aden", "Red Sea", "Gulf of Oman", "Mediterranean Sea"], 2,
       "Hormuz links the Persian Gulf to the Gulf of Oman and the Arabian Sea. The Bab-el-Mandeb links the Red Sea to the Gulf of Aden.")

A = "UN, International Organisations & Global Governance"
P2.match(A, "List-I (Convention)", "List-II (Year adopted by the UN General Assembly)",
         ["Convention on the Elimination of All Forms of Racial Discrimination", "Convention on the Elimination of All Forms of Discrimination against Women",
          "Convention against Torture", "Convention on the Rights of the Child"],
         ["1984", "1989", "1965", "1979"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 1,
         "CERD 1965, CEDAW 1979, CAT 1984, CRC 1989.")
P2.stm(A, "Arrange the following in chronological order:",
       ["UN Human Rights Council established", "Universal Declaration of Human Rights adopted", "Vienna Declaration and Programme of Action adopted",
        "ICCPR and ICESCR adopted", "Rome Statute of the International Criminal Court adopted"],
       ["D, B, C, E, A", "B, D, E, C, A", "B, C, D, E, A", "B, D, C, E, A"], 3,
       "UDHR 1948, the two Covenants 1966, Vienna 1993, Rome Statute 1998, Human Rights Council 2006.")
P2.stm(A, "Which of the following statements about the Universal Declaration of Human Rights are correct?",
       ["It was adopted at the Palais de Chaillot in Paris.", "It was adopted with 48 votes in favour, none against and 8 abstentions.",
        "Eleanor Roosevelt chaired the Commission on Human Rights during its drafting.", "The Soviet Union voted against it."],
       ["A, B, C and D", "A and C only", "A, B and C only", "B, C and D only"], 2,
       "The Soviet Union and its allies abstained rather than voting against, which is why there were no votes against. A, B and C are correct.")
P2.mcq(A, "The Second Optional Protocol to the ICCPR (1989) aims at:",
       ["Allowing individual complaints to the Human Rights Committee", "Abolition of the death penalty",
        "A system of preventive visits to places of detention", "Allowing individual complaints under the ICESCR"], 1,
       "The Second Optional Protocol concerns abolition of the death penalty. Individual complaints come under the First Optional Protocol (1966), and preventive visits under OPCAT.")
P2.mcq(A, "Unlike most UN human-rights treaty bodies, the Committee on Economic, Social and Cultural Rights was established not by its treaty but by:",
       ["The Economic and Social Council, in 1985", "The General Assembly, in 1966", "The Commission on Human Rights, in 1976", "The Human Rights Council, in 2006"], 0,
       "ECOSOC created the Committee by a 1985 resolution. The ICESCR itself had entrusted monitoring to ECOSOC; 1966 is when the Covenant was adopted.")
P2.si(A, "The UN Human Rights Council replaced the Commission on Human Rights in 2006 and has 47 member states.",
      "The Universal Periodic Review examines only those states that have ratified both International Covenants.", SI_TF,
      "Statement I is true. Statement II is false: the UPR reviews the human-rights record of every UN member state, whatever treaties it has ratified.")
P2.ar(A, "India has signed but not ratified the UN Convention against Torture.",
      "India has not become a party to the International Covenant on Civil and Political Rights.", AR_TF,
      "A is true: India signed CAT in 1997 but has not ratified it. R is false: India acceded to the ICCPR (and the ICESCR) in 1979.")
P2.mcq(A, "The first UN High Commissioner for Human Rights, whose office was created after the 1993 Vienna Conference, was:",
       ["Mary Robinson", "José Ayala-Lasso", "Sérgio Vieira de Mello", "Louise Arbour"], 1,
       "José Ayala-Lasso of Ecuador took office in 1994. Mary Robinson was the second High Commissioner (1997–2002).")
P2.mcq(A, "The classification of human rights into three 'generations' — civil-political, socio-economic and solidarity rights — is associated with:",
       ["René Cassin", "Hersch Lauterpacht", "Louis Henkin", "Karel Vasak"], 3,
       "Karel Vasak proposed it in 1977, linking the generations to liberty, equality and fraternity. Cassin was a principal drafter of the UDHR.")
P2.stm(A, "Which of the following statements about regional human-rights systems are correct?",
       ["The European Convention on Human Rights was signed in Rome in 1950.",
        "The American Convention on Human Rights is also known as the Pact of San José.",
        "The African Charter on Human and Peoples' Rights (Banjul Charter) was adopted in 1981.",
        "The European Court of Human Rights sits in Brussels."],
       ["A, B and C only", "A, B, C and D", "A and C only", "B, C and D only"], 0,
       "The European Court of Human Rights sits in Strasbourg; Brussels hosts EU institutions. The other three statements are correct.")

A = "India's Foreign Policy & Bilateral Relations"
P2.stm(A, "Arrange the following in chronological order:",
       ["Simla Agreement", "Indus Waters Treaty", "Lahore Declaration", "Karachi Agreement establishing the ceasefire line in Kashmir", "Tashkent Declaration"],
       ["B, D, E, A, C", "D, B, E, A, C", "D, E, B, A, C", "D, B, A, E, C"], 1,
       "Karachi Agreement 1949, Indus Waters Treaty 1960, Tashkent 1966, Simla 1972, Lahore 1999.")
P2.match(A, "List-I (Operation)", "List-II (Context)",
         ["Operation Gibraltar", "Operation Meghdoot", "Operation Vijay", "Operation Parakram"],
         ["Military mobilisation after the attack on India's Parliament (2001–02)", "Pakistani infiltration into Jammu and Kashmir (1965)",
          "Indian operation to evict intruders from the Kargil heights (1999)", "Securing the Siachen Glacier (1984)"],
         ["A-II, B-IV, C-III, D-I", "A-IV, B-II, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-III, C-IV, D-I"], 0,
         "Gibraltar was Pakistan's 1965 infiltration plan, Meghdoot the 1984 Siachen operation, Vijay the 1999 Kargil operation, and Parakram the 2001–02 mobilisation.")
P2.match(A, "List-I (India–Pakistan agreement)", "List-II (Year signed)",
         ["Nehru–Liaquat Pact", "Agreement on the Prohibition of Attack against Nuclear Installations and Facilities",
          "Agreement on Reducing the Risk from Accidents Relating to Nuclear Weapons", "Kartarpur Sahib Corridor agreement"],
         ["2007", "1950", "2019", "1988"],
         ["A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-I, C-IV, D-III", "A-II, B-IV, C-I, D-III"], 3,
         "Nehru–Liaquat 1950 (minorities), nuclear installations 1988 (lists exchanged every 1 January), nuclear accidents 2007, Kartarpur 2019.")
P2.si(A, "Under the Indus Waters Treaty, the waters of the eastern rivers (Ravi, Beas and Sutlej) were allocated to India.",
      "The treaty was brokered by the World Bank and signed in Karachi in 1960 by Jawaharlal Nehru and Ayub Khan.", SI_TT,
      "Both are true. The western rivers (Indus, Jhelum, Chenab) went mainly to Pakistan, with limited Indian uses permitted.")
P2.stm(A, "Which of the following statements about the Simla Agreement (1972) are correct?",
       ["It was signed in July 1972.",
        "It converted the ceasefire line resulting from the ceasefire of 17 December 1971 into the Line of Control.",
        "Both countries resolved to settle their differences by peaceful means through bilateral negotiations.",
        "It provided for a plebiscite in Jammu and Kashmir under UN supervision."],
       ["A, B, C and D", "B and C only", "A, B and C only", "A, C and D only"], 2,
       "Simla stressed bilateralism and created the LoC. It contains no plebiscite provision, so D is false.")
P2.mcq(A, "The UN mission set up in 1965 to supervise the ceasefire along the India–Pakistan border outside Jammu and Kashmir was:",
       ["UNMOGIP", "UNIPOM", "UNTEA", "UNEF"], 1,
       "UNIPOM (1965–66). UNMOGIP, created in 1949, observes the ceasefire in Jammu and Kashmir itself.")
P2.mcq(A, "The Tashkent Declaration (January 1966) was mediated by Soviet Premier:",
       ["Leonid Brezhnev", "Nikita Khrushchev", "Alexei Kosygin", "Andrei Gromyko"], 2,
       "Kosygin hosted Shastri and Ayub Khan at Tashkent. Brezhnev was party leader then, but the mediation was Kosygin's.")
P2.ar(A, "India withdrew Most-Favoured-Nation status from Pakistan in February 2019.",
      "India had granted MFN status to Pakistan in 1996.", AR_NOEXPL,
      "Both are true, but the 1996 grant does not explain the 2019 withdrawal, which followed the Pulwama attack.")
P2.mcq(A, "The Kargil Review Committee, set up after the 1999 conflict, was chaired by:",
       ["Naresh Chandra", "K. Subrahmanyam", "Arun Singh", "N. N. Vohra"], 1,
       "K. Subrahmanyam chaired it. Naresh Chandra later headed the 2011 Task Force on National Security.")
P2.mcq(A, "The India–Pakistan dispute over the Rann of Kutch was settled by an international tribunal award delivered in:",
       ["1966", "1968", "1965", "1972"], 1,
       "The award came in February 1968. Fighting in the Rann took place in 1965, and the tribunal was set up under the agreement that followed.")
P2.mcq(A, "Which of the following was NOT one of the eight subjects of the India–Pakistan Composite Dialogue?",
       ["Siachen", "Sir Creek", "Wular Barrage / Tulbul Navigation Project", "Renegotiation of the Indus Waters Treaty"], 3,
       "The eight subjects included Siachen, Sir Creek and Wular/Tulbul (a specific water dispute). Renegotiating the Indus Waters Treaty was never on the agenda.")
P2.mcq(A, "The Lahore Declaration (February 1999) was signed by Atal Bihari Vajpayee and Pakistan's Prime Minister:",
       ["Nawaz Sharif", "Benazir Bhutto", "Pervez Musharraf", "Zafarullah Khan Jamali"], 0,
       "Nawaz Sharif. Musharraf, then army chief, overthrew Sharif in October 1999 and later met Vajpayee at Agra in 2001.")

A = "South Asia"
P2.mcq(A, "Bhutan's first written Constitution was formally adopted in:",
       ["2005", "2006", "2007", "2008"], 3,
       "It was adopted in July 2008, after the first parliamentary elections. The draft was released in 2005, and the fourth King abdicated in 2006.")
P2.match(A, "List-I (King of Bhutan)", "List-II (Associated event)",
         ["Ugyen Wangchuck", "Jigme Dorji Wangchuck", "Jigme Singye Wangchuck", "Jigme Khesar Namgyel Wangchuck"],
         ["Crowned in 2008 as the fifth King", "Became the first hereditary monarch in 1907",
          "Reign during which Bhutan joined the United Nations (1971)", "Associated with the idea of 'Gross National Happiness'"],
         ["A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-II, B-IV, C-III, D-I", "A-II, B-III, C-I, D-IV"], 1,
         "Ugyen Wangchuck founded the dynasty in 1907; Bhutan joined the UN under the third King; the fourth King coined GNH; the fifth King was crowned in 2008.")
P2.stm(A, "Which of the following statements about the Maldives are correct?",
       ["It gained independence from British protection in 1965.", "It became a republic in 1968.",
        "Maumoon Abdul Gayoom was President from 1978 to 2008.", "It left the Commonwealth in 2016 and has not rejoined."],
       ["A, B, C and D", "A and C only", "B, C and D only", "A, B and C only"], 3,
       "The Maldives left the Commonwealth in 2016 but rejoined in 2020, so D is false.")
P2.mcq(A, "The first President of the Maldives elected in a multi-party election (2008) was:",
       ["Abdulla Yameen", "Mohamed Nasheed", "Ibrahim Mohamed Solih", "Mohamed Waheed Hassan"], 1,
       "Mohamed Nasheed defeated Gayoom in 2008. Waheed, his deputy, succeeded him after his resignation in 2012.")
P2.si(A, "The India–Bhutan Treaty of Friendship was signed at Darjeeling in 1949.",
      "Bhutan has established formal diplomatic relations with all five permanent members of the UN Security Council.", SI_TF,
      "Statement I is true. Statement II is false: Bhutan has no formal diplomatic relations with any of the P5, China included.")
P2.mcq(A, "Bhutan's Gelephu Mindfulness City project lies on Bhutan's southern border with which Indian state?",
       ["West Bengal", "Sikkim", "Assam", "Arunachal Pradesh"], 2,
       "Gelephu, in Sarpang district, borders Assam. Phuentsholing is the main border town facing West Bengal.")
P2.mcq(A, "Bhutan graduated from the UN category of Least Developed Countries in:",
       ["2011", "2018", "2020", "2023"], 3,
       "Bhutan graduated in December 2023. 2011 is when the Maldives graduated, and 2020 is Vanuatu's graduation.")
P2.mcq(A, "The India-financed Greater Malé Connectivity Project is designed to link Malé with:",
       ["Hulhulé and Hulhumalé", "Villingili, Gulhifalhu and Thilafushi", "Addu and Gan", "Hanimaadhoo and Kulhudhuffushi"], 1,
       "It links Malé westwards to Villingili, Gulhifalhu and Thilafushi. The China-built Sinamalé Bridge already links Malé to the airport island, Hulhulé.")

A = "Southeast Asia & Indo-Pacific"
P2.stm(A, "Which of the following statements about Japan's Indo-Pacific vision are correct?",
       ["Shinzo Abe's 'Confluence of the Two Seas' speech was delivered to the Indian Parliament in 2007.",
        "Abe set out the idea of 'Asia's Democratic Security Diamond' in 2012.",
        "The Free and Open Indo-Pacific was announced at TICAD VI in Nairobi in 2016.",
        "The 'Democratic Security Diamond' envisaged Australia, India, Japan and South Korea jointly safeguarding the maritime commons."],
       ["A, B and C only", "A, B, C and D", "A and C only", "B, C and D only"], 0,
       "The security diamond comprised Australia, India, Japan and the US state of Hawaii, not South Korea, so D is false.")
P2.mcq(A, "The ASEAN Outlook on the Indo-Pacific (AOIP) was adopted in June 2019 at the ASEAN Summit held in:",
       ["Jakarta", "Bangkok", "Singapore", "Hanoi"], 1,
       "It was adopted at the 34th ASEAN Summit in Bangkok under Thailand's chairmanship. Indonesia drove the idea, which makes Jakarta the trap.")
P2.stm(A, "Which of the following are features of the ASEAN Outlook on the Indo-Pacific (2019)?",
       ["Maritime cooperation as an area of cooperation", "Connectivity as an area of cooperation",
        "UN Sustainable Development Goals 2030 as an area of cooperation", "Creation of a joint ASEAN maritime defence force",
        "ASEAN centrality as an underlying principle"],
       ["A, B and C only", "A, C and E only", "A, B, C and E only", "A, B, C, D and E"], 2,
       "The AOIP lists maritime cooperation, connectivity, SDGs and economic cooperation, built on ASEAN centrality. It creates no military force.")
P2.match(A, "List-I (Indo-Pacific document)", "List-II (Year released)",
         ["India's Indo-Pacific Oceans Initiative", "EU Strategy for Cooperation in the Indo-Pacific", "Indo-Pacific Strategy of the United States (Biden administration)",
          "Germany's Policy Guidelines for the Indo-Pacific"],
         ["2021", "2019", "2022", "2020"],
         ["A-I, B-II, C-III, D-IV", "A-II, B-I, C-IV, D-III", "A-II, B-III, C-I, D-IV", "A-II, B-I, C-III, D-IV"], 3,
         "IPOI was announced at the East Asia Summit in 2019, Germany's guidelines came in 2020, the EU strategy in 2021 and the US strategy in February 2022.")
P2.mcq(A, "US Pacific Command was renamed US Indo-Pacific Command in:",
       ["2017", "2018", "2019", "2021"], 1,
       "May 2018. Trump spoke of a 'free and open Indo-Pacific' at APEC in Da Nang in November 2017, which makes 2017 the trap.")
P2.mcq(A, "Which of the following is NOT one of the seven pillars of India's Indo-Pacific Oceans Initiative (IPOI)?",
       ["Nuclear non-proliferation", "Maritime ecology", "Disaster risk reduction and management", "Trade connectivity and maritime transport"], 0,
       "The pillars are maritime security, maritime ecology, maritime resources, capacity building and resource sharing, disaster risk reduction, "
       "science-technology-academic cooperation, and trade connectivity and maritime transport.")
P2.mcq(A, "India joined the Indo-Pacific Economic Framework for Prosperity (IPEF), launched in Tokyo in May 2022, but stayed out of which pillar?",
       ["Supply chains", "Trade", "Clean economy", "Fair economy"], 1,
       "India joined the supply-chain, clean-economy and fair-economy pillars but stayed out of the trade pillar, keeping observer status there.")
P2.mcq(A, "Prime Minister Modi set out India's vision of a 'free, open and inclusive' Indo-Pacific in a keynote address in June 2018 at the:",
       ["Raisina Dialogue, New Delhi", "East Asia Summit, Bangkok", "Shangri-La Dialogue, Singapore", "Munich Security Conference"], 2,
       "Shangri-La Dialogue, 2018. The East Asia Summit in Bangkok (2019) is where India announced the IPOI.")

A = "West Asia"
P2.stm(A, "Arrange the following in chronological order:",
       ["Ankara Agreement associating Turkey with the EEC", "Treaty of Lausanne", "Turkish military intervention in Cyprus",
        "Turkey joins NATO", "EU accession negotiations with Turkey formally opened"],
       ["D, B, A, C, E", "B, A, D, C, E", "B, D, A, C, E", "B, D, C, A, E"], 2,
       "Lausanne 1923, NATO 1952, Ankara Agreement 1963, Cyprus 1974, EU accession talks 2005.")
P2.match(A, "List-I (Instrument)", "List-II (Significance)",
         ["Treaty of Sèvres (1920)", "Treaty of Lausanne (1923)", "Montreux Convention (1936)", "EU–Turkey Customs Union (1995)"],
         ["Regime governing passage through the Turkish Straits", "Partition of Ottoman territories; never fully implemented",
          "Customs union with the EU covering industrial goods", "Recognised the sovereignty and borders of the new Turkish state, replacing an earlier treaty"],
         ["A-II, B-IV, C-I, D-III", "A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-I, C-IV, D-III"], 0,
         "Sèvres partitioned the Ottoman lands but was overturned by the nationalist struggle and replaced by Lausanne. Montreux governs the Straits, and the 1995 decision created the customs union.")
P2.mcq(A, "Turkey joined NATO in 1952 together with:",
       ["West Germany", "Greece", "Spain", "Portugal"], 1,
       "Greece and Turkey joined together in 1952. West Germany joined in 1955 and Spain in 1982, while Portugal was a founding member.")
P2.mcq(A, "Turkey was officially recognised as a candidate for EU membership at the European Council held in:",
       ["Luxembourg (1997)", "Copenhagen (2002)", "Brussels (2004)", "Helsinki (1999)"], 3,
       "Helsinki, December 1999. Luxembourg in 1997 had left Turkey out of the enlargement process, and the December 2004 Brussels summit decided to open talks in 2005.")
P2.ar(A, "The United States removed Türkiye from the F-35 fighter programme in 2019.",
      "In December 2020 the United States imposed CAATSA sanctions on Türkiye's Presidency of Defence Industries.", AR_NOEXPL,
      "Both are true, but the 2020 sanctions came after the removal and cannot explain it. Both measures responded to Türkiye's purchase of the Russian S-400 system.")
P2.mcq(A, "The EU–Turkey Statement of March 2016 dealt mainly with:",
       ["Immediate visa-free travel for Turkish citizens", "Return of irregular migrants from the Greek islands to Türkiye, with EU funding for refugees",
        "Reunification of Cyprus", "Modernisation of the Customs Union"], 1,
       "It addressed the refugee crisis: returns from the Greek islands and EU financial support for refugees in Türkiye. Visa liberalisation was discussed but never delivered.")
P2.mcq(A, "The Black Sea Grain Initiative of July 2022, brokered by Türkiye and the UN, was signed in:",
       ["Ankara", "Geneva", "Istanbul", "Doha"], 2,
       "It was signed in Istanbul, which also hosted the Joint Coordination Centre. Russia withdrew in July 2023.")

A = "Africa"
P2.stm(A, "Which of the following statements about the India–Africa Forum Summit (IAFS) are correct?",
       ["The first summit was held in New Delhi in 2008.", "The second summit was held in Addis Ababa in 2011.",
        "The third summit (2015) in New Delhi invited all 54 African states.", "The summit is held every year."],
       ["A, B, C and D", "A, B and C only", "A and C only", "B, C and D only"], 1,
       "The summits were held in 2008, 2011 and 2015, so D is false. The 2015 summit was the first to invite every African state.")
P2.mcq(A, "The Pan-African e-Network project for tele-education and tele-medicine was first proposed in 2004, at the Pan-African Parliament, by:",
       ["A. P. J. Abdul Kalam", "Manmohan Singh", "Atal Bihari Vajpayee", "K. R. Narayanan"], 0,
       "President Kalam proposed it in his 2004 address. The network itself was launched in 2009.")
P2.match(A, "List-I (Initiative)", "List-II (Description)",
         ["TEAM-9", "Asia–Africa Growth Corridor", "Duty Free Tariff Preference scheme", "e-VidyaBharati and e-ArogyaBharati (e-VBAB)"],
         ["Successor network to the Pan-African e-Network for online education and medical services", "India–Japan vision document released in 2017",
          "Initiative launched in 2004 with eight West African countries", "Unilateral market access for Least Developed Countries, announced in 2008"],
         ["A-II, B-III, C-IV, D-I", "A-III, B-II, C-I, D-IV", "A-III, B-II, C-IV, D-I", "A-III, B-IV, C-II, D-I"], 2,
         "TEAM-9 (2004) covered eight West African states, the AAGC was an India–Japan vision, DFTP for LDCs was announced at the 2008 IAFS, and e-VBAB succeeded the e-Network.")
P2.si(A, "The African Union became a permanent member of the G20 at the New Delhi summit in September 2023.",
      "Before this, South Africa was the only African member of the G20.", SI_TT,
      "Both are true. AU membership, pushed by India's presidency, gave the continent a second seat alongside South Africa.")
P2.mcq(A, "Prime Minister Modi set out ten guiding principles for India's engagement with Africa (the 'Kampala Principles') in July 2018 in an address to the:",
       ["Pan-African Parliament, Midrand", "Parliament of Uganda", "African Union Assembly, Addis Ababa", "National Assembly of Kenya"], 1,
       "He set them out in an address to the Ugandan Parliament in Kampala, not at a pan-African or AU forum.")

A = "Europe, Russia & Former Soviet Region"
P2.stm(A, "Arrange the following NATO accessions in chronological order:",
       ["Spain", "West Germany", "Albania and Croatia", "Poland, Hungary and the Czech Republic", "Seven states including Estonia, Latvia and Lithuania"],
       ["B, A, D, E, C", "A, B, D, E, C", "B, D, A, E, C", "B, A, E, D, C"], 0,
       "West Germany 1955, Spain 1982, Poland/Hungary/Czech Republic 1999, the 'big bang' enlargement of 2004, and Albania and Croatia in 2009.")
P2.match(A, "List-I (Country)", "List-II (Year of joining NATO)",
         ["Finland", "Sweden", "North Macedonia", "Montenegro"],
         ["2017", "2020", "2024", "2023"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-II, C-III, D-I"], 0,
         "Finland April 2023, Sweden March 2024, North Macedonia 2020, Montenegro 2017. Sweden and Finland applied together, but Finland joined first.")
P2.si(A, "Article 5 of the North Atlantic Treaty has been invoked only once, after the attacks of 11 September 2001.",
      "NATO's Membership Action Plan was launched at the Madrid Summit in 1997.", SI_TF,
      "Statement I is true. Statement II is false: the MAP was launched at the Washington Summit in 1999. Madrid (1997) invited Poland, Hungary and the Czech Republic.")
P2.mcq(A, "At which NATO summit did the Alliance declare that Georgia and Ukraine 'will become members of NATO'?",
       ["Riga (2006)", "Bucharest (2008)", "Strasbourg–Kehl (2009)", "Wales (2014)"], 1,
       "Bucharest, April 2008, though without granting either a Membership Action Plan. The Russia–Georgia war followed that August.")
P2.mcq(A, "Which Article of the North Atlantic Treaty provides for inviting other European states to accede (the 'open door')?",
       ["Article 4", "Article 5", "Article 10", "Article 13"], 2,
       "Article 10. Article 4 provides for consultations, Article 5 for collective defence, and Article 13 for withdrawal.")
P2.ar(A, "The NATO–Russia Founding Act was signed in 1997.",
      "The Founding Act created the NATO–Russia Council.", AR_TF,
      "A is true (Paris, May 1997). R is false: the Act created the Permanent Joint Council. The NATO–Russia Council replaced it in 2002 under the Rome Declaration.")

A = "Americas"
P2.stm(A, "Arrange the following in chronological order:",
       ["China joins the WTO", "Shanghai Communiqué issued", "August 17 Communiqué on US arms sales to Taiwan",
        "US–China diplomatic relations established", "Tiananmen Square crackdown and US sanctions"],
       ["B, D, C, E, A", "D, B, C, E, A", "B, C, D, E, A", "B, D, E, C, A"], 0,
       "Shanghai Communiqué 1972, diplomatic relations 1979, August 17 Communiqué 1982, Tiananmen 1989, WTO accession 2001.")
P2.mcq(A, "The 1979 US law that governs unofficial relations with Taiwan is the:",
       ["Taiwan Travel Act", "Formosa Resolution", "Taiwan Relations Act", "Six Assurances"], 2,
       "The Taiwan Relations Act (1979). The Taiwan Travel Act dates from 2018, the Formosa Resolution from 1955, and the Six Assurances (1982) are policy statements, not a law.")
P2.mcq(A, "The US–China 'Phase One' trade agreement was signed in:",
       ["January 2020", "December 2018", "May 2019", "November 2020"], 0,
       "It was signed on 15 January 2020. December 2018 was only the Buenos Aires tariff truce, and talks collapsed in May 2019.")
P2.mcq(A, "The US 'pivot' (rebalance) to Asia was set out in the 2011 Foreign Policy article 'America's Pacific Century' by:",
       ["Condoleezza Rice", "John Kerry", "Robert Gates", "Hillary Clinton"], 3,
       "Secretary of State Hillary Clinton wrote it. Kerry succeeded her in 2013, and Gates was Secretary of Defense.")

A = "Thinkers, Books & Authors"
P2.match(A, "List-I (Author)", "List-II (Book)",
         ["Jaswant Singh", "C. Raja Mohan", "Shivshankar Menon", "S. Jaishankar"],
         ["The India Way: Strategies for an Uncertain World", "Choices: Inside the Making of India's Foreign Policy", "Defending India",
          "Crossing the Rubicon: The Shaping of India's New Foreign Policy"],
         ["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-II, C-IV, D-I"], 1,
         "Jaswant Singh: Defending India (1999). Raja Mohan: Crossing the Rubicon (2003). Menon: Choices (2016). Jaishankar: The India Way (2020).")
P2.mcq(A, "Who wrote 'Asia and Western Dominance' (1953), which called the period from 1498 to 1945 the 'Vasco da Gama epoch'?",
       ["K. P. S. Menon", "K. M. Panikkar", "V. K. Krishna Menon", "Tara Chand"], 1,
       "K. M. Panikkar, who also wrote India and the Indian Ocean (1945). K. P. S. Menon was India's first Foreign Secretary.")
P2.si(A, "K. Subrahmanyam was convenor of the National Security Advisory Board that prepared India's draft nuclear doctrine, released in 1999.",
      "Bharat Karnad has argued that India needs only a minimal nuclear deterrent without thermonuclear weapons.", SI_TF,
      "Statement I is true. Statement II is false: Karnad is a leading advocate of a large, thermonuclear-armed Indian deterrent.")
P2.mcq(A, "The RAND study 'Indian Strategic Thought: An Interpretive Essay' (1992), which argued that India lacked a tradition of systematic strategic planning, was written by:",
       ["Stephen P. Cohen", "Bharat Karnad", "Kanti Bajpai", "George K. Tanham"], 3,
       "George Tanham. Cohen, Karnad and Bajpai have written widely on Indian security, but the 1992 RAND essay is Tanham's.")

A = "Contemporary International Developments"
P2.match(A, "List-I (Operation)", "List-II (Purpose)",
         ["Operation Ganga", "Operation Kaveri", "Operation Ajay", "Operation Dost"],
         ["Return of Indian nationals from Israel (2023)", "Evacuation of Indian nationals from Ukraine (2022)",
          "Earthquake relief to Türkiye and Syria (2023)", "Evacuation of Indian nationals from Sudan (2023)"],
         ["A-IV, B-II, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-I, C-IV, D-III"], 2,
         "Ganga: Ukraine 2022. Kaveri: Sudan 2023. Ajay: Israel after 7 October 2023. Dost: earthquake relief to Türkiye and Syria, February 2023.")
P2.mcq(A, "Which alliance was launched on the sidelines of the G20 New Delhi Summit (September 2023), with India, the US and Brazil among its founding members?",
       ["International Solar Alliance", "Global Biofuels Alliance", "Coalition for Disaster Resilient Infrastructure", "International Big Cat Alliance"], 1,
       "The Global Biofuels Alliance. The ISA was launched in 2015 and CDRI in 2019, and the Big Cat Alliance was an India-led conservation initiative unrelated to the G20.")
P2.stm(A, "Which of the following statements about India's recent diplomatic initiatives are correct?",
       ["India chaired the Shanghai Cooperation Organisation in 2023 and hosted its summit in virtual format.",
        "Mission LiFE was launched in October 2022 at Ekta Nagar, Gujarat, in the presence of UN Secretary-General António Guterres.",
        "The G20 Leaders' Summit of September 2023 was held at Bharat Mandapam, New Delhi.",
        "India hosted the 2023 Quad Leaders' Summit in New Delhi."],
       ["A, B, C and D", "A and C only", "B, C and D only", "A, B and C only"], 3,
       "The 2023 Quad leaders met in Hiroshima on the sidelines of the G7, not in New Delhi. The other three statements are correct.")
P2.mcq(A, "India signed a Trade and Economic Partnership Agreement (TEPA) with the European Free Trade Association in March 2024. Which of the following is NOT an EFTA member?",
       ["Iceland", "Liechtenstein", "Norway", "Denmark"], 3,
       "EFTA comprises Iceland, Liechtenstein, Norway and Switzerland. Denmark left EFTA when it joined the European Communities in 1973.")

GROUPS1 = {"reading": READING, "di": DI}
GROUPS2 = {"irp": IR_PASSAGE}
