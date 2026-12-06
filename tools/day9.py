"""Day 9 (12 Dec 2026) — HARD paper. Slices: models of teaching, research ethics/IPR, philosophy of science, media-effects
theories, number system & counting, blood relations/direction/coding, population density DI, networking/cloud/AI, SDGs,
open & distance learning; power & systems theory, decolonisation & NAM, classical geopolitics, UN reform & UNFCCC,
diaspora/Gulf/Africa, SAARC/BIMSTEC & rivers, Australia & the Pacific, energy & OPEC, China in Africa & the Horn,
OSCE/Council of Europe/ECHR, Latin American thought, the English School, and technology governance."""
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
        "For much of the twentieth century, philosophers pictured science as a uniquely rational enterprise that advanced "
        "by steadily accumulating tested truths. Karl Popper complicated this picture by arguing that no number of "
        "confirming instances can prove a universal theory, whereas a single well-established counter-instance can refute "
        "it. Science, on his account, is distinguished not by its certainty but by its willingness to expose bold "
        "conjectures to the risk of falsification. Thomas Kuhn, writing as a historian rather than a logician, found that "
        "working scientists rarely behave this way. During periods of 'normal science' they solve puzzles within a shared "
        "paradigm, and they tend to treat anomalous results as tests of their own ingenuity rather than as refutations of "
        "the paradigm itself. Only when anomalies accumulate and resist solution does a crisis open the way to a "
        "revolution, after which the new paradigm reorganises not merely the answers but the questions considered worth "
        "asking. Critics accused Kuhn of reducing theory choice to mob psychology, since he denied that any neutral "
        "algorithm could compel every rational scientist to switch paradigms. Imre Lakatos sought a middle path. He "
        "proposed that scientists work within research programmes whose 'hard core' is protected by a belt of auxiliary "
        "hypotheses; a programme is progressive if its adjustments predict novel facts, and degenerating if they merely "
        "accommodate failures after the event. The lesson that emerges from this debate is not that science is "
        "irrational, but that its rationality is historical: it can be judged only by following how communities of "
        "inquirers respond to evidence over time, rather than by inspecting a single experiment in isolation."
    ),
}
DI = {
    "title": "Study the table and answer the questions that follow. Population (in lakh) of five districts in 2001 and 2011, and their area (sq km).",
    "table": {
        "headers": ["District", "Population 2001 (lakh)", "Population 2011 (lakh)", "Area (sq km)"],
        "rows": [["P", "40", "50", "2,000"], ["Q", "25", "30", "1,500"], ["R", "60", "66", "4,000"],
                 ["S", "16", "24", "800"], ["T", "50", "56", "3,500"]],
    },
}

A = "Teaching Aptitude"
P1.match(A, "List-I (Model of teaching)", "List-II (Joyce and Weil family)",
         ["Concept attainment model", "Jurisprudential inquiry model", "Non-directive teaching model", "Mastery learning"],
         ["Personal family", "Behavioural systems family", "Information-processing family", "Social family"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 1,
         "Concept attainment is information-processing, jurisprudential inquiry (Oliver and Shaver) is social, Rogers' "
         "non-directive teaching is personal, and mastery learning is behavioural. Swapping the first two families is the main trap.")
P1.stm(A, "Which of the following pairs of a model of teaching and its proponent are correctly matched?",
       ["Inquiry training model – Richard Suchman", "Inductive thinking model – Hilda Taba",
        "Group investigation model – Herbert Thelen", "Synectics – Carl Rogers", "Advance organizer model – Jerome Bruner"],
       ["A, B, C and D only", "A, C and E only", "A, B and C only", "B, C and E only"], 2,
       "Suchman, Taba and Thelen are correctly paired. Synectics was developed by William J. J. Gordon, and the advance "
       "organizer model by David Ausubel (Bruner is linked to concept attainment).")
P1.mcq(A, "Which of the following gives the correct sequence of the components of Robert Glaser's Basic Teaching Model?",
       ["Entering behaviour → Instructional objectives → Instructional procedures → Performance assessment",
        "Instructional objectives → Instructional procedures → Entering behaviour → Performance assessment",
        "Instructional objectives → Entering behaviour → Instructional procedures → Performance assessment",
        "Instructional objectives → Entering behaviour → Performance assessment → Instructional procedures"], 2,
       "Glaser's model runs from instructional objectives to entering behaviour, then instructional procedures and finally "
       "performance assessment, which feeds back into the earlier components. Starting with entering behaviour reverses the first two.")
P1.stm(A, "Which of the following statements about Ausubel's advance organizer model are correct?",
       ["It aims at meaningful verbal (reception) learning.",
        "The organizer is presented before the learning material at a higher level of abstraction and inclusiveness.",
        "Ausubel held that reception learning is necessarily rote.",
        "Joyce and Weil place it in the information-processing family."],
       ["A, B and C only", "A, B and D only", "B and D only", "A, B, C and D"], 1,
       "Ausubel argued that reception learning can be meaningful if new material is anchored in existing cognitive structure, "
       "so C is false. The other three statements describe the model correctly.")
P1.mcq(A, "In Joyce and Weil's description of a model of teaching, 'principles of reaction' refer to:",
       ["The sequence of phases or activities of the model",
        "How the teacher regards and responds to what the learner does",
        "The roles and relationships of teacher and students",
        "The materials and facilities needed to support the model"], 1,
       "Principles of reaction tell the teacher how to respond to learner behaviour. The phases are the syntax, roles and "
       "relationships are the social system, and materials form the support system.")

A = "Research Aptitude"
P1.match(A, "List-I (Similarity level, UGC Regulations 2018)", "List-II (Consequence for a student's thesis)",
         ["Up to 10%", "Above 10% and up to 40%", "Above 40% and up to 60%", "Above 60%"],
         ["Registration for the programme cancelled", "No penalty (minor similarity)",
          "Debarred from submitting a revised script for one year", "Revised script to be submitted within six months"],
         ["A-II, B-IV, C-III, D-I", "A-II, B-III, C-IV, D-I", "A-IV, B-II, C-III, D-I", "A-II, B-IV, C-I, D-III"], 0,
         "Level 0 (up to 10%) carries no penalty; Level 1 (10–40%) requires a revised script within six months; Level 2 (40–60%) "
         "debars the student from submitting a revised script for one year; Level 3 (above 60%) leads to cancellation. Swapping Levels 1 and 2 is the trap.")
P1.stm(A, "Which of the following pairs of INFLIBNET initiatives and their purposes are correctly matched?",
       ["Shodhganga – repository of full-text Indian doctoral theses",
        "Shodhgangotri – repository of synopses of approved research proposals",
        "ShodhShuddhi – access to plagiarism-detection software for universities",
        "Vidwan – consortium for subscription to e-journals"],
       ["A, B, C and D", "A and C only", "A, B and C only", "B, C and D only"], 2,
       "Vidwan is INFLIBNET's database of experts and faculty profiles. The e-journal consortium is e-ShodhSindhu.")
P1.stm(A, "With reference to intellectual property law in India, which of the following statements are correct?",
       ["Copyright in a published literary work generally lasts for the author's lifetime plus 60 years.",
        "A patent is granted for 20 years from the date of filing of the application.",
        "Copyright protects ideas as such, independent of their expression.",
        "Geographical indications are governed by the Geographical Indications of Goods (Registration and Protection) Act, 1999.",
        "Registration of a trade mark is valid for five years and cannot be renewed."],
       ["A, B and D only", "A, B, C and D only", "A, B, D and E only", "B, D and E only"], 0,
       "Copyright protects the expression of ideas, not ideas themselves, so C is false. A trade mark registration lasts ten "
       "years and can be renewed indefinitely, so E is false.")
P1.mcq(A, "Splitting the results of a single study into several thin papers to increase one's publication count is known as:",
       ["Duplicate publication", "Text recycling", "Gift authorship", "Salami slicing"], 3,
       "Salami slicing divides one study into 'least publishable units'. Duplicate publication publishes the same paper twice, "
       "and text recycling reuses one's own earlier text.")
P1.si(A, "The Belmont Report (1979) identifies respect for persons, beneficence and justice as basic ethical principles for research with human subjects.",
      "In the Belmont Report, informed consent is presented as the application of the principle of justice.", SI_TF,
      "Statement I is correct. Informed consent applies respect for persons; justice is applied through the fair selection of subjects.")

A = "Comprehension"
P1.mcq(A, "The central lesson the author draws from the debate is that:",
       ["Science is ultimately an irrational activity governed by group psychology",
        "The rationality of science is best judged by how communities respond to evidence over time",
        "A single decisive experiment can settle disputes between rival theories",
        "Kuhn's account has fully replaced Popper's"], 1,
       "The passage ends by saying science's rationality is historical and must be judged over time 'rather than by inspecting "
       "a single experiment in isolation'. It explicitly denies that science is irrational.", group="reading")
P1.mcq(A, "According to the passage, Popper held that:",
       ["Repeated confirmation can establish a universal theory as certain",
        "Scientists should protect their theories with auxiliary hypotheses",
        "A single well-established counter-instance can refute a universal theory",
        "Theory choice cannot be governed by any rational rule"], 2,
       "Popper's asymmetry: no number of confirmations proves a universal theory, but one counter-instance can refute it. "
       "Auxiliary hypotheses belong to Lakatos's account.", group="reading")
P1.mcq(A, "In the passage, scientists engaged in 'normal science' treat anomalous results mainly as:",
       ["Refutations of the paradigm", "Challenges to their own ingenuity within the paradigm",
        "Signals that a revolution has already occurred", "Evidence to be ignored entirely"], 1,
       "Normal scientists treat anomalies 'as tests of their own ingenuity rather than as refutations of the paradigm'. "
       "Only accumulated, resistant anomalies produce a crisis.", group="reading")
P1.mcq(A, "As described in the passage, a research programme is 'degenerating' when:",
       ["Its hard core is abandoned", "Its adjustments predict novel facts",
        "Its adjustments merely accommodate failures after the event", "It lacks a protective belt of auxiliary hypotheses"], 2,
       "For Lakatos, a degenerating programme only patches failures after the event; predicting novel facts makes it progressive.",
       group="reading")
P1.mcq(A, "Critics accused Kuhn of reducing theory choice to 'mob psychology' because he:",
       ["Denied that any neutral algorithm could compel every rational scientist to switch paradigms",
        "Argued that a single counter-instance refutes a theory",
        "Claimed that anomalies never accumulate",
        "Treated science as a steady accumulation of truths"], 0,
       "The passage links the charge to Kuhn's denial of a neutral algorithm for paradigm choice. The second option is Popper's view.",
       group="reading")

A = "Communication"
P1.match(A, "List-I (Theory)", "List-II (Associated with)",
         ["Agenda-setting", "Cultivation theory", "Spiral of silence", "Uses and gratifications"],
         ["Elisabeth Noelle-Neumann", "Elihu Katz and Jay Blumler", "Maxwell McCombs and Donald Shaw", "George Gerbner"],
         ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 0,
         "Agenda-setting: McCombs and Shaw. Cultivation: Gerbner. Spiral of silence: Noelle-Neumann. Uses and gratifications: Katz and Blumler.")
P1.stm(A, "Which of the following statements about agenda-setting are correct?",
       ["McCombs and Shaw's original study examined voters in Chapel Hill during the 1968 US presidential campaign.",
        "The theory holds that the media are chiefly successful in telling people what to think.",
        "The idea that the press tells people 'what to think about' is associated with Bernard Cohen (1963).",
        "Attribute agenda-setting is also called second-level agenda-setting."],
       ["A, B and C only", "A, C and D only", "A and C only", "A, B, C and D"], 1,
       "Agenda-setting claims the media shape what people think ABOUT, not what they think, so B is false. The other three are correct.")
P1.si(A, "The two-step flow hypothesis emerged from 'The People's Choice', a study of the 1940 US presidential election.",
      "According to the hypothesis, opinion leaders are generally less exposed to mass media than their followers.", SI_TF,
      "Statement I is correct (Lazarsfeld, Berelson and Gaudet). Opinion leaders are MORE exposed to the media and pass ideas on to others.")
P1.mcq(A, "The uses and gratifications approach shifted the central research question of media studies to:",
       ["What do media do to people?", "How does noise distort a message?",
        "Who controls the ownership of media?", "What do people do with media?"], 3,
       "It treats audiences as active users who select media to satisfy needs. 'What do media do to people?' is the older effects question it replaced.")

A = "Mathematical Reasoning"
P1.mcq(A, "What is the smallest number that leaves a remainder of 7 when divided by 12, 15 or 20, and is exactly divisible by 11?",
       ["67", "127", "187", "247"], 2,
       "LCM(12, 15, 20) = 60, so the number is 60k + 7. For k = 3 this is 187 = 11 × 17. 67 (k = 1) and 127 (k = 2) leave the right remainders but are not divisible by 11.")
P1.mcq(A, "How many unordered pairs of natural numbers have HCF 12 and LCM 360?",
       ["2", "4", "6", "8"], 1,
       "Write the numbers as 12a and 12b with a, b coprime and ab = 30 = 2 × 3 × 5. The coprime splits are (1,30), (2,15), (3,10), (5,6), "
       "giving 4 unordered pairs. 8 counts ordered pairs.")
P1.mcq(A, "How many three-digit numbers are divisible by 7?",
       ["127", "128", "129", "142"], 1,
       "The smallest is 105 (7 × 15) and the largest is 994 (7 × 142), so there are 142 − 15 + 1 = 128. Forgetting the +1 gives 127.")
P1.mcq(A, "In how many distinct ways can the letters of the word BALLOON be arranged?",
       ["5040", "2520", "1260", "630"], 2,
       "7! / (2! × 2!) = 5040 / 4 = 1260, since L and O each occur twice. Dividing by only one 2! gives 2520.")
P1.mcq(A, "What is the unit digit of 7^95 × 3^58?",
       ["1", "3", "7", "9"], 2,
       "Powers of 7 end in 7, 9, 3, 1 and 95 leaves remainder 3 on division by 4, so 7^95 ends in 3. Powers of 3 end in 3, 9, 7, 1 and "
       "58 leaves remainder 2, so 3^58 ends in 9. 3 × 9 = 27, so the unit digit is 7.")

A = "Logical Reasoning"
P1.mcq(A, "A man walks 4 km north, turns right and walks 3 km, turns right again and walks 10 km, then turns left and walks 5 km. How far is he from his starting point, and in which direction?",
       ["10 km, North-East", "14 km, South-East", "10 km, South-East", "8 km, South-East"], 2,
       "He ends 8 km east and 6 km south of the start, so the distance is √(64 + 36) = 10 km to the south-east. 14 km simply adds 8 and 6.")
P1.mcq(A, "Shortly after sunrise, Ravi and Mohan stand facing each other. Ravi's shadow falls exactly to his right. Which direction is Mohan facing?",
       ["North", "South", "East", "West"], 0,
       "In the morning shadows fall to the west. If west is on Ravi's right, Ravi faces south, so Mohan, facing him, faces north.")
P1.mcq(A, "If 'A + B' means A is the mother of B, 'A − B' means A is the brother of B, 'A × B' means A is the father of B and 'A ÷ B' means A is the sister of B, which expression means that P is the maternal uncle of Q?",
       ["P − M × Q", "P ÷ M + Q", "P − M + Q", "P × M + Q"], 2,
       "P − M + Q: P is the brother of M, and M is the mother of Q. P − M × Q makes P a paternal uncle, and P ÷ M + Q a maternal aunt.")
P1.mcq(A, "Pointing to a man, Neha says: 'His only brother is the father of my daughter's father.' How is the man related to Neha?",
       ["Her father-in-law", "Her brother-in-law", "Her husband's grandfather", "Her husband's paternal uncle"], 3,
       "Neha's daughter's father is Neha's husband, and his father is Neha's father-in-law. The man is the father-in-law's only brother, so he is her husband's paternal uncle.")
P1.mcq(A, "In a certain code, MONKEY is written as XDJMNL. How is TIGER written in that code?",
       ["SHFDQ", "QDFHS", "QDGHS", "SDFHQ"], 1,
       "The word is reversed and each letter moved one step back: MONKEY → YEKNOM → XDJMNL. TIGER → REGIT → QDFHS. "
       "SHFDQ shifts the letters without reversing them.")

A = "Data Interpretation"
P1.mcq(A, "Which district recorded the largest absolute increase in population between 2001 and 2011?",
       ["P", "R", "S", "T"], 0,
       "The increases are P 10, Q 5, R 6, S 8 and T 6 lakh. S has the highest growth rate (50%) but not the largest absolute increase.", group="di")
P1.mcq(A, "The combined population of the five districts grew between 2001 and 2011 by approximately:",
       ["15.5%", "18.3%", "20.0%", "23.4%"], 1,
       "The total rose from 191 to 226 lakh: 35/191 ≈ 18.3%. 23.4% is the simple average of the five growth rates, and 15.5% wrongly uses 226 as the base.",
       group="di")
P1.mcq(A, "The overall population density of the five districts taken together in 2011 was approximately (persons per sq km):",
       ["1,619", "1,915", "2,150", "2,260"], 1,
       "226 lakh / 11,800 sq km ≈ 1,915. 2,150 is the unweighted average of the five district densities, and 1,619 is the 2001 figure.", group="di")
P1.mcq(A, "In how many districts did population density increase by more than 400 persons per sq km between 2001 and 2011?",
       ["1", "2", "3", "4"], 1,
       "Density increases: P 500, Q about 333, R 150, S 1,000 and T about 171. Only P and S exceed 400.", group="di")
P1.mcq(A, "If district Q grows during 2011–2021 at the same decadal rate as during 2001–2011, its population density in 2021 will be (persons per sq km):",
       ["2,000", "2,333", "2,400", "2,500"], 2,
       "Q grew by 20%, so 30 × 1.2 = 36 lakh, and 36,00,000 / 1,500 = 2,400. Adding the same absolute increase (5 lakh) gives 2,333.", group="di")

A = "ICT"
P1.match(A, "List-I (Protocol or feature)", "List-II (OSI layer)",
         ["HTTP", "TCP", "IP", "MAC addressing"],
         ["Network layer", "Data link layer", "Application layer", "Transport layer"],
         ["A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-III, B-I, C-IV, D-II", "A-III, B-IV, C-I, D-II"], 3,
         "HTTP works at the application layer, TCP at the transport layer, IP at the network layer, and MAC addresses at the data link layer.")
P1.stm(A, "Which of the following statements about computer networks are correct?",
       ["A LAN typically covers a single building or campus.",
        "In a star topology, failure of the central hub or switch disrupts the whole network.",
        "In a bus topology, every node has a dedicated link to every other node.",
        "A MAN typically covers a larger area than a WAN."],
       ["A, B and C only", "A and B only", "A, B and D only", "B and C only"], 1,
       "Dedicated links between every pair of nodes describe a mesh topology, not a bus. A WAN is larger than a MAN.")
P1.stm(A, "Which of the following statements about artificial intelligence are correct?",
       ["The term 'artificial intelligence' was coined by John McCarthy in connection with the 1956 Dartmouth workshop.",
        "Supervised learning trains a model on labelled data.",
        "Clustering is typically an unsupervised learning task.",
        "Reinforcement learning requires a fully labelled dataset of correct actions."],
       ["A, B, C and D", "B and C only", "A, B and C only", "A, C and D only"], 2,
       "Reinforcement learning learns from rewards and penalties through interaction, not from labelled correct actions, so D is false.")
P1.mcq(A, "Alan Turing proposed the 'imitation game', later called the Turing Test, in his 1950 paper:",
       ["On Computable Numbers", "Computing Machinery and Intelligence",
        "A Logical Calculus of the Ideas Immanent in Nervous Activity", "Perceptrons"], 1,
       "'Computing Machinery and Intelligence' appeared in Mind in 1950. 'On Computable Numbers' (1936) introduced the Turing machine, "
       "and the third title is McCulloch and Pitts (1943).")

A = "People, Development & Environment"
P1.match(A, "List-I (Sustainable Development Goal)", "List-II (Focus)",
         ["SDG 6", "SDG 11", "SDG 12", "SDG 14"],
         ["Responsible consumption and production", "Life below water", "Clean water and sanitation", "Sustainable cities and communities"],
         ["A-II, B-IV, C-I, D-III", "A-III, B-I, C-IV, D-II", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I"], 2,
         "SDG 6 is clean water and sanitation, SDG 11 sustainable cities, SDG 12 responsible consumption and production, and SDG 14 life below water. "
         "Confusing the two water goals (6 and 14) is the main trap.")
P1.stm(A, "Which of the following statements about the Sustainable Development Goals are correct?",
       ["They were adopted by the UN General Assembly in September 2015.",
        "They comprise 17 goals and 169 targets.",
        "They succeeded the Millennium Development Goals, which had eight goals.",
        "Their target year is 2030.",
        "They apply only to developing countries."],
       ["A, B and C only", "A, B, C and D only", "A, B, D and E only", "A, B, C, D and E"], 1,
       "Unlike the MDGs, the SDGs are universal and apply to all countries, so E is false. The rest are correct.")
P1.mcq(A, "'Stop-and-go determinism' (neo-determinism) in human–environment relations is associated with:",
       ["Paul Vidal de la Blache", "Ellen Churchill Semple", "Griffith Taylor", "Carl Sauer"], 2,
       "Griffith Taylor proposed this middle position. Vidal de la Blache is the founder of possibilism, and Semple was a leading environmental determinist.")
P1.mcq(A, "In the equation I = P × A × T, used to describe human impact on the environment, 'A' stands for:",
       ["Area", "Adaptation", "Agriculture", "Affluence"], 3,
       "Impact = Population × Affluence (consumption per person) × Technology, from the work of Ehrlich and Holdren.")
P1.ar(A, "Elinor Ostrom challenged the view that common-pool resources are inevitably over-exploited.",
      "She documented many communities that sustained shared resources over long periods through rules they devised themselves.", AR_EXPL,
      "Both are true, and her evidence of successful self-governance (Governing the Commons, 1990) is the basis of her challenge to Hardin's 'tragedy of the commons'.")
P1.mcq(A, "The 'planetary boundaries' framework (2009), which identifies nine Earth-system processes within which humanity can operate safely, is associated with:",
       ["Donella Meadows and colleagues", "Garrett Hardin", "Herman Daly", "Johan Rockström and colleagues"], 3,
       "Rockström and colleagues at the Stockholm Resilience Centre proposed it. Meadows co-authored The Limits to Growth (1972).")

A = "Higher Education System"
P1.stm(A, "Arrange the following in chronological order:",
       ["Indira Gandhi National Open University established", "SWAYAM launched",
        "University of Delhi begins correspondence courses", "National Open School set up",
        "Andhra Pradesh Open University established"],
       ["C, A, E, D, B", "C, E, A, D, B", "E, C, A, D, B", "C, E, D, A, B"], 1,
       "Delhi University correspondence courses 1962, Andhra Pradesh Open University 1982, IGNOU 1985, National Open School 1989, SWAYAM 2017.")
P1.mcq(A, "SWAYAM stands for:",
       ["Study Webs of Active-Learning for Young Aspiring Minds", "Scheme for Web-based Academic Youth Mentoring",
        "Study Website for Advanced Youth Aspiring Minds", "System of Web-based Active Youth Academic Modules"], 0,
       "SWAYAM is Study Webs of Active-Learning for Young Aspiring Minds, India's MOOC platform launched in 2017.")
P1.match(A, "List-I (Initiative)", "List-II (Feature)",
         ["IGNOU", "NIOS", "SWAYAM PRABHA", "NPTEL"],
         ["DTH channels telecasting educational content", "Joint initiative of the IITs and IISc",
          "Open schooling at secondary and senior secondary level", "Central open university set up by an Act of Parliament"],
         ["A-IV, B-III, C-I, D-II", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I", "A-IV, B-I, C-III, D-II"], 0,
         "IGNOU is the central open university (1985 Act), NIOS offers open schooling, SWAYAM PRABHA is a group of DTH channels, and NPTEL is run by the IITs and IISc.")
P1.si(A, "IGNOU was established by an Act of Parliament in 1985.",
      "IGNOU was the first open university in India.", SI_TF,
      "Statement I is correct. The first open university was the Andhra Pradesh Open University (now Dr. B. R. Ambedkar Open University), set up in 1982.")
P1.mcq(A, "After the Distance Education Council (DEC) of IGNOU was dissolved in 2012, regulation of open and distance learning passed to:",
       ["AICTE", "NAAC", "UGC (Distance Education Bureau)", "NCERT"], 2,
       "The UGC took over the regulation of distance education through its Distance Education Bureau. AICTE regulates technical education, not ODL generally.")
P1.mcq(A, "The Commonwealth of Learning, an intergovernmental organisation that promotes open and distance learning, is headquartered in:",
       ["Milton Keynes, UK", "New Delhi, India", "Burnaby (Metro Vancouver), Canada", "London, UK"], 2,
       "COL is based in Burnaby, Canada. Milton Keynes is the home of the UK's Open University, a common source of confusion.")


# =====================================================================================
# PAPER II
# =====================================================================================
P2 = Paper()

IR_PASSAGE = {
    "title": "Read the passage carefully and answer the questions that follow.",
    "text": (
        "Few concepts are as central to international relations, or as contested, as power. In a classic formulation, "
        "Robert Dahl defined power relationally: A has power over B to the extent that A can get B to do something B "
        "would not otherwise do. This 'first face' is visible in observable conflicts over decisions, and it invites the "
        "analyst to record who prevails when preferences clash. Peter Bachrach and Morton Baratz objected that such a view "
        "ignores how issues are kept off the agenda altogether. Through 'non-decision-making', powerful actors can confine "
        "debate to safe questions, so that some of the most consequential exercises of power leave no record of open "
        "conflict. Steven Lukes pushed the argument further. His third dimension of power operates by shaping people's "
        "perceptions and preferences so that they accept an order that may run against their real interests; the absence "
        "of grievance, on this view, can itself be evidence of power. Joseph Nye's notion of soft power belongs to a "
        "different lineage. Rather than asking how power is hidden, Nye asks how a state can obtain the outcomes it wants "
        "through attraction — its culture, political values and foreign policies — rather than through coercion or "
        "payment. Critics note that attraction is hard to measure and is not wholly under a government's control, since "
        "popular culture and civil society generate much of a country's appeal. Even so, the debate has encouraged "
        "scholars to treat power less as a stock of resources than as a relationship whose effects depend on context."
    ),
}

A = "IR Theories, Concepts & Approaches"
P2.mcq(A, "According to the passage, Dahl's 'first face' of power directs the analyst's attention to:",
       ["Issues kept off the political agenda", "Observable conflicts over decisions in which preferences clash",
        "The shaping of preferences against real interests", "Attraction generated by culture and values"], 1,
       "The first face is about who prevails in observable decision-making conflicts. Agenda control is the second face (Bachrach and Baratz).",
       group="irp")
P2.mcq(A, "The contribution of Bachrach and Baratz, as described in the passage, was to highlight:",
       ["The role of attraction in foreign policy", "The shaping of perceptions through ideology",
        "Non-decision-making that confines debate to safe questions", "The counting of resources such as GDP and armed forces"], 2,
       "They pointed to non-decision-making, which keeps issues off the agenda. Shaping perceptions and preferences is Lukes's further step.",
       group="irp")
P2.mcq(A, "On the view attributed to Lukes in the passage, the absence of grievance:",
       ["Proves that a genuine consensus exists", "Can itself be evidence of power",
        "Shows that power is not being exercised", "Is irrelevant to the analysis of power"], 1,
       "Lukes's third dimension holds that power can prevent grievances from arising, so their absence 'can itself be evidence of power'.",
       group="irp")
P2.mcq(A, "According to the passage, the sources of soft power identified by Nye are a state's:",
       ["Military strength, economic sanctions and alliances", "Culture, political values and economic payments",
        "Culture, political values and foreign policies", "Agenda control and non-decision-making"], 2,
       "Nye names culture, political values and foreign policies. Payments are explicitly contrasted with attraction, which is the near-miss in the second option.",
       group="irp")
P2.mcq(A, "Which conclusion does the passage draw from the debate on power?",
       ["Power should be measured mainly as a stock of national resources",
        "Soft power has replaced coercion in world politics",
        "Power is better understood as a context-dependent relationship",
        "Only observable decisions can reveal power"], 2,
       "The final sentence says scholars now treat power 'less as a stock of resources than as a relationship whose effects depend on context'.",
       group="irp")
P2.match(A, "List-I (Concept)", "List-II (Scholar)",
         ["Sovereignty as 'organized hypocrisy'", "Six models of the international system",
          "The radical (three-dimensional) view of power", "Structural power in the international political economy"],
         ["Susan Strange", "Morton Kaplan", "Steven Lukes", "Stephen Krasner"],
         ["A-IV, B-II, C-III, D-I", "A-II, B-IV, C-III, D-I", "A-IV, B-II, C-I, D-III", "A-IV, B-III, C-II, D-I"], 0,
         "Krasner: Sovereignty: Organized Hypocrisy (1999). Kaplan: System and Process in International Politics (1957). Lukes: Power: A Radical View. Strange: States and Markets.")
P2.stm(A, "Which of the following are among the four meanings of sovereignty distinguished by Stephen Krasner?",
       ["International legal sovereignty", "Westphalian sovereignty", "Interdependence sovereignty",
        "Popular sovereignty", "Domestic sovereignty"],
       ["A, B, D and E only", "A, B, C and E only", "A, B and E only", "A, B, C, D and E"], 1,
       "Krasner's four are international legal, Westphalian, domestic and interdependence sovereignty. Popular sovereignty is not one of them.")
P2.mcq(A, "Which of the following is NOT one of the six international systems modelled by Morton Kaplan?",
       ["Unit veto system", "Loose bipolar system", "Hierarchical system", "Concert of great powers system"], 3,
       "Kaplan's six are the balance of power, loose bipolar, tight bipolar, universal, hierarchical and unit veto systems.")
P2.mcq(A, "In Morton Kaplan's 'balance of power' system, the minimum number of essential national actors required is:",
       ["Three", "Four", "Five", "Seven"], 2,
       "Kaplan held that the balance-of-power system needs at least five essential national actors to operate according to its rules.")
P2.ar(A, "Kenneth Waltz expected states in an anarchic system to balance more often than they bandwagon.",
      "Bandwagoning with the strongest state always maximises a weaker state's security.", AR_TF,
      "(A) is true: Waltz argued that balancing, not bandwagoning, is the behaviour the system induces. (R) is false, because joining the strongest side leaves a state at the mercy of the most powerful actor.")
P2.mcq(A, "Joseph Nye first introduced the term 'soft power' in:",
       ["Power and Interdependence (1977)", "Bound to Lead (1990)",
        "The Paradox of American Power (2002)", "Soft Power: The Means to Success in World Politics (2004)"], 1,
       "The term first appeared in Bound to Lead (1990). The 2004 book developed the concept fully but came later.")
P2.si(A, "Steven Lukes's 'Power: A Radical View' was first published in 1974.",
      "Lukes described Robert Dahl's approach as the 'two-dimensional' view of power.", SI_TF,
      "Statement I is correct. Lukes called Dahl's approach one-dimensional; the two-dimensional view is that of Bachrach and Baratz.")

A = "International History & Chronology"
P2.match(A, "List-I (NAM summit)", "List-II (Venue)",
         ["First summit (1961)", "Third summit (1970)", "Seventh summit (1983)", "Sixteenth summit (2012)"],
         ["Tehran", "Lusaka", "New Delhi", "Belgrade"],
         ["A-IV, B-III, C-II, D-I", "A-II, B-IV, C-III, D-I", "A-IV, B-II, C-III, D-I", "A-IV, B-II, C-I, D-III"], 2,
         "Belgrade 1961, Lusaka 1970, New Delhi 1983 and Tehran 2012.")
P2.stm(A, "Arrange the following Non-Aligned summits in chronological order:",
       ["Harare summit", "Algiers summit", "Durban summit", "Colombo summit", "Jakarta summit"],
       ["D, B, A, E, C", "B, D, A, E, C", "B, D, E, A, C", "B, A, D, E, C"], 1,
       "Algiers 1973, Colombo 1976, Harare 1986, Jakarta 1992, Durban 1998.")
P2.stm(A, "Which of the following statements about the Bandung Conference are correct?",
       ["It was held in Indonesia in April 1955.", "Twenty-nine Asian and African countries took part.",
        "It adopted a ten-point declaration on world peace and cooperation.", "The Soviet Union participated as a full member.",
        "China was represented by Zhou Enlai."],
       ["A, B, C and D only", "A, C and E only", "A, B, C and E only", "A, B, C, D and E"], 2,
       "The USSR did not take part; Bandung was an Afro-Asian conference. The other statements are correct.")
P2.mcq(A, "The Brioni meeting of July 1956, often seen as a precursor of the Non-Aligned Movement, brought together Nehru, Nasser and:",
       ["Sukarno", "Kwame Nkrumah", "Josip Broz Tito", "U Nu"], 2,
       "Tito hosted Nehru and Nasser at Brioni. Sukarno hosted Bandung (1955) but was not at Brioni.")
P2.si(A, "UN General Assembly Resolution 1514 (XV) of 1960 is the Declaration on the Granting of Independence to Colonial Countries and Peoples.",
      "The Special Committee on Decolonization was established in 1961 to monitor the implementation of that Declaration.", SI_TT,
      "Both are true. The committee began with 17 members and was enlarged to 24 in 1962, which is why it is known as the C-24.")
P2.stm(A, "Arrange the following by the year in which they became independent:",
       ["Namibia", "Libya", "Burma (Myanmar)", "Nigeria", "Mozambique"],
       ["B, C, D, E, A", "C, B, E, D, A", "C, D, B, E, A", "C, B, D, E, A"], 3,
       "Burma 1948, Libya 1951, Nigeria 1960, Mozambique 1975, Namibia 1990.")
P2.mcq(A, "1960 is often called the 'Year of Africa' because in that year:",
       ["The Organisation of African Unity was founded", "Seventeen African countries became independent",
        "The first Non-Aligned summit was held in Africa", "Apartheid was declared a crime against humanity"], 1,
       "Seventeen African states gained independence in 1960. The OAU was founded in 1963.")
P2.mcq(A, "The UN General Assembly adopted the Declaration on the Establishment of a New International Economic Order in:",
       ["1964", "1973", "1974", "1980"], 2,
       "At its Sixth Special Session in May 1974. 1973 was the year of the Algiers NAM summit that pressed for it, and 1964 the founding of UNCTAD.")
P2.mcq(A, "Which of the following pairs of a decolonisation-era leader and country is correctly matched?",
       ["Patrice Lumumba – Guinea", "Sékou Touré – Congo", "Habib Bourguiba – Tunisia", "Tunku Abdul Rahman – Indonesia"], 2,
       "Bourguiba led Tunisia. Lumumba led Congo, Sékou Touré Guinea, and Tunku Abdul Rahman Malaya.")
P2.ar(A, "India hosted the seventh NAM summit in New Delhi in 1983 at relatively short notice.",
      "Iraq, the originally designated host, could not hold the summit because of the Iran–Iraq War.", AR_EXPL,
      "Both are true, and the war that ruled out Baghdad is why the summit moved to New Delhi.")

A = "Strategic Studies, Conflict & Security"
P2.match(A, "List-I (Thinker)", "List-II (Idea)",
         ["Halford Mackinder", "Nicholas Spykman", "Friedrich Ratzel", "Rudolf Kjellén"],
         ["Coined the term 'geopolitics'", "Rimland", "Heartland", "The state as a living organism"],
         ["A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-III, B-II, C-I, D-IV", "A-III, B-IV, C-II, D-I"], 0,
         "Mackinder: Heartland. Spykman: Rimland. Ratzel: the organic state. Kjellén coined 'geopolitics' (1899).")
P2.stm(A, "Which of the following statements about Halford Mackinder are correct?",
       ["He presented 'The Geographical Pivot of History' to the Royal Geographical Society in 1904.",
        "'Democratic Ideals and Reality' (1919) contains the dictum beginning 'Who rules East Europe commands the Heartland'.",
        "He used the term 'Rimland' for the inner crescent of Eurasia.",
        "He published 'The Round World and the Winning of the Peace' in Foreign Affairs in 1943."],
       ["A, B and C only", "A, B and D only", "A and B only", "A, B, C and D"], 1,
       "Mackinder spoke of an 'inner or marginal crescent'. 'Rimland' is Spykman's term.")
P2.mcq(A, "Complete Spykman's dictum: 'Who controls the Rimland rules ______; who rules ______ controls the destinies of the world.'",
       ["the Heartland", "the World-Island", "Eurasia", "the oceans"], 2,
       "Spykman's version replaces Mackinder's 'Heartland/World-Island' with 'Eurasia'.")
P2.mcq(A, "Which of the following was NOT among the six conditions that Alfred Thayer Mahan said affect the sea power of nations?",
       ["Geographical position", "Character of the government", "Number of population", "Size of the standing army"], 3,
       "Mahan's six conditions were geographical position, physical conformation, extent of territory, number of population, "
       "character of the people and character of the government.")
P2.mcq(A, "Karl Haushofer founded and edited which journal, the main vehicle of German Geopolitik between the wars?",
       ["The Geographical Journal", "Zeitschrift für Geopolitik", "Foreign Affairs", "Political Geography Quarterly"], 1,
       "Zeitschrift für Geopolitik (from 1924). The Geographical Journal is published by Britain's Royal Geographical Society.")
P2.mcq(A, "The idea of dividing the world into a few north–south 'pan-regions', each dominated by a core power, is most associated with:",
       ["Halford Mackinder", "Alfred Thayer Mahan", "Nicholas Spykman", "Karl Haushofer"], 3,
       "Haushofer's pan-regions linked each industrial core power to a southern hinterland, such as Pan-America and Eur-Africa.")
P2.mcq(A, "Mackinder argued in 1904 that the 'Columbian epoch' of sea-power dominance was ending mainly because:",
       ["Air power had made navies obsolete", "Nuclear weapons had equalised great powers",
        "The Panama Canal had unified the world's oceans", "Transcontinental railways were transforming the mobility of land power"], 3,
       "Railways could move armies across Eurasia as freely as ships moved by sea. Air power became central only in later debates.")
P2.stm(A, "Arrange the following works in chronological order of publication:",
       ["Mahan, The Influence of Sea Power upon History", "Mackinder, 'The Geographical Pivot of History'",
        "Spykman, The Geography of the Peace", "Ratzel, Politische Geographie", "Mackinder, Democratic Ideals and Reality"],
       ["A, D, B, E, C", "D, A, B, E, C", "A, B, D, E, C", "A, D, E, B, C"], 0,
       "Mahan 1890, Ratzel 1897, Mackinder 1904, Mackinder 1919, Spykman 1944.")
P2.mcq(A, "The concept of 'shatterbelts', strategically important regions that are internally divided and caught between competing great powers, is especially associated with:",
       ["Saul B. Cohen", "Isaiah Bowman", "Nicholas Spykman", "Halford Mackinder"], 0,
       "Saul Cohen developed the idea of shatterbelts in his work on geostrategic regions. Bowman wrote The New World (1921).")
P2.mcq(A, "In Mackinder's terminology, the 'World-Island' refers to:",
       ["Eurasia alone", "Eurasia and Africa together", "Europe and North Africa", "The Americas"], 1,
       "The World-Island is the joined continents of Europe, Asia and Africa. The Heartland lies in its interior.")

A = "UN, International Organisations & Global Governance"
P2.stm(A, "Which of the following statements about the 1965 enlargement of the UN Security Council are correct?",
       ["It is the only enlargement of the Council so far.", "Non-permanent members were increased from six to ten.",
        "Total membership rose from 11 to 15.", "The number of affirmative votes needed for decisions rose from seven to nine.",
        "One new permanent member was added."],
       ["A, B and C only", "A, B, C and D only", "A, C and D only", "A, B, C, D and E"], 1,
       "No permanent member was added in 1965; the amendments enlarged only the non-permanent category and changed Article 27's voting threshold.")
P2.mcq(A, "The G4 group, which seeks permanent membership of the Security Council, consists of India, Brazil, Japan and:",
       ["South Africa", "Italy", "Nigeria", "Germany"], 3,
       "The G4 is Brazil, Germany, India and Japan. Italy leads the rival Uniting for Consensus group, which opposes new permanent seats.")
P2.mcq(A, "Which body was established in 2005 by concurrent resolutions of the General Assembly and the Security Council as part of UN reform?",
       ["Human Rights Council", "Peacebuilding Commission", "UN Women", "Department of Peace Operations"], 1,
       "The Peacebuilding Commission was set up in December 2005 by concurrent GA and SC resolutions. The Human Rights Council was created in 2006 by the General Assembly alone.")
P2.mcq(A, "The Human Rights Council, which replaced the Commission on Human Rights in 2006, is a subsidiary body of the:",
       ["Economic and Social Council", "Security Council", "General Assembly", "Office of the High Commissioner for Human Rights"], 2,
       "It reports to the General Assembly. Its predecessor, the Commission on Human Rights, was a functional commission of ECOSOC, which is the main trap.")
P2.match(A, "List-I (UNFCCC COP)", "List-II (Outcome)",
         ["COP13, Bali", "COP15, Copenhagen", "COP16, Cancún", "COP17, Durban"],
         ["Platform for Enhanced Action launched", "Green Climate Fund established",
          "Action Plan and roadmap for negotiations", "Accord 'taken note of' rather than adopted"],
         ["A-III, B-IV, C-II, D-I", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-II, C-IV, D-I"], 0,
         "Bali (2007): Bali Action Plan. Copenhagen (2009): the Accord was only 'taken note of'. Cancún (2010): Green Climate Fund. Durban (2011): Durban Platform.")
P2.stm(A, "Which of the following statements about the UN Framework Convention on Climate Change are correct?",
       ["It was opened for signature at the Rio Earth Summit in 1992.", "It entered into force in 1994.",
        "Its secretariat is located in Bonn.", "It recognises common but differentiated responsibilities and respective capabilities.",
        "It set legally binding emission-reduction targets for Annex I parties."],
       ["A, B, C, D and E", "A, B, C and D only", "A, C and D only", "B, C, D and E only"], 1,
       "The Convention itself has no binding targets; binding targets for Annex I (Annex B) parties came with the Kyoto Protocol.")
P2.mcq(A, "The Paris Agreement entered into force in:", ["December 2015", "November 2016", "January 2018", "January 2020"], 1,
       "4 November 2016. It was adopted at COP21 in December 2015, which is the usual trap.")
P2.ar(A, "The Kyoto Protocol, adopted in 1997, entered into force only in 2005.",
      "Entry into force required ratification by at least 55 parties accounting for at least 55% of Annex I carbon dioxide emissions in 1990, a threshold met only after Russia ratified.",
      AR_EXPL, "Both are true. With the US outside the Protocol, Russia's ratification in late 2004 was needed to meet the emissions threshold, so it came into force in February 2005.")
P2.mcq(A, "The UN Environment Programme, created after the 1972 Stockholm Conference, is headquartered in:",
       ["Geneva", "Bonn", "Nairobi", "Gland"], 2,
       "Nairobi. Bonn hosts the UNFCCC secretariat, and Gland hosts IUCN.")
P2.mcq(A, "The Intergovernmental Panel on Climate Change was established in 1988 by:",
       ["UNEP and UNDP", "WMO and UNEP", "WMO and UNESCO", "The UNFCCC Conference of the Parties"], 1,
       "The World Meteorological Organization and UNEP set up the IPCC. The UNFCCC came four years later, in 1992.")

A = "India's Foreign Policy & Bilateral Relations"
P2.mcq(A, "Pravasi Bharatiya Divas is observed on 9 January because on that date:",
       ["The first indentured labourers arrived in Mauritius", "The L. M. Singhvi Committee submitted its report",
        "The Overseas Citizenship of India scheme was launched", "Mahatma Gandhi returned to India from South Africa in 1915"], 3,
       "It marks Gandhi's return from South Africa on 9 January 1915. The arrival of indentured labourers in Mauritius is commemorated on 2 November.")
P2.stm(A, "Which of the following statements about India's diaspora policy are correct?",
       ["The High Level Committee on the Indian Diaspora was chaired by L. M. Singhvi.",
        "The first Pravasi Bharatiya Divas was held in 2003.",
        "Since 2015 the full Pravasi Bharatiya Divas convention has been held every two years.",
        "The Ministry of Overseas Indian Affairs was merged into the Ministry of External Affairs in 2016.",
        "Overseas Citizens of India have the right to vote in Indian elections."],
       ["A, B and D only", "A, B, C and D only", "A, C, D and E only", "A, B, C, D and E"], 1,
       "OCI cardholders do not have voting rights. The other four statements are correct.")
P2.match(A, "List-I (Gulf partner)", "List-II (Development in relations with India)",
         ["UAE", "Saudi Arabia", "Oman", "Iran"],
         ["Strategic Partnership Council agreement (2019)", "Comprehensive Economic Partnership Agreement (2022)",
          "Access to Duqm port for the Indian Navy", "Development of the Shahid Beheshti terminal at Chabahar"],
         ["A-II, B-I, C-III, D-IV", "A-I, B-II, C-III, D-IV", "A-II, B-I, C-IV, D-III", "A-II, B-III, C-I, D-IV"], 0,
         "UAE: CEPA (2022). Saudi Arabia: Strategic Partnership Council (2019). Oman: Duqm access. Iran: Chabahar's Shahid Beheshti terminal.")
P2.mcq(A, "The third India–Africa Forum Summit (2015), the first to which all 54 African states were invited, was held in:",
       ["Addis Ababa", "New Delhi", "Nairobi", "Johannesburg"], 1,
       "New Delhi, October 2015. Addis Ababa hosted the second summit, in 2011.")
P2.stm(A, "Arrange the following in chronological order:",
       ["The African Union becomes a permanent member of the G20", "India launches the Team-9 initiative with West African states",
        "First India–Africa Forum Summit", "Prime Minister Modi sets out ten guiding principles for India–Africa engagement in Uganda's Parliament",
        "Third India–Africa Forum Summit"],
       ["C, B, E, D, A", "B, C, D, E, A", "B, C, E, D, A", "B, E, C, D, A"], 2,
       "Team-9 2004, IAFS-I 2008, IAFS-III 2015, Kampala speech July 2018, AU joins the G20 at New Delhi in September 2023.")
P2.si(A, "The India–UAE Comprehensive Economic Partnership Agreement was signed in February 2022 and entered into force in May 2022.",
      "In 2023 India and the UAE agreed on a framework to promote the use of their local currencies in cross-border transactions.", SI_TT,
      "Both are true. The local-currency settlement framework (rupee–dirham) was agreed in July 2023.")
P2.mcq(A, "India's Indian Technical and Economic Cooperation (ITEC) programme was launched in:",
       ["1955", "1964", "1971", "1991"], 1,
       "ITEC was launched on 15 September 1964 and is a mainstay of India's development partnership with Africa and other regions.")
P2.ar(A, "The Gulf region is one of the largest sources of remittances received by India.",
      "A large share of non-resident Indians live and work in the countries of the Gulf Cooperation Council.", AR_EXPL,
      "Both are true, and the large Indian workforce in the GCC states is the reason the region is a major source of remittances.")
P2.mcq(A, "Operation Kaveri (2023) evacuated Indian nationals from:",
       ["Yemen", "Ukraine", "Sudan", "Israel"], 2,
       "Operation Kaveri covered Sudan. Yemen was Operation Rahat (2015), Ukraine Operation Ganga (2022) and Israel Operation Ajay (2023).")
P2.mcq(A, "The 'Know India Programme' of the Ministry of External Affairs is aimed at:",
       ["Foreign diplomats posted in India", "Non-resident Indian investors",
        "African students under ITEC scholarships", "Young people of Indian origin living abroad"], 3,
       "It familiarises diaspora youth of Indian origin with contemporary India. ITEC training is a separate programme.")
P2.mcq(A, "The Asia-Africa Growth Corridor vision document was launched in 2017 by India and:",
       ["China", "France", "the UAE", "Japan"], 3,
       "India and Japan unveiled it at the African Development Bank annual meeting in Gandhinagar (Gujarat) in May 2017. It is often contrasted with China's BRI.")
P2.mcq(A, "When Narendra Modi visited the UAE in August 2015, he was the first Indian Prime Minister to do so in 34 years. The previous visit had been made by:",
       ["Rajiv Gandhi", "Indira Gandhi", "Morarji Desai", "P. V. Narasimha Rao"], 1,
       "Indira Gandhi visited in 1981. Rajiv Gandhi became Prime Minister only in 1984, after that 1981 visit.")

A = "South Asia"
P2.match(A, "List-I (SAARC body)", "List-II (Location)",
         ["SAARC Secretariat", "South Asian University", "SAARC Development Fund", "SAARC Arbitration Council"],
         ["Islamabad", "Thimphu", "New Delhi", "Kathmandu"],
         ["A-IV, B-II, C-III, D-I", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II"], 1,
         "Secretariat: Kathmandu. South Asian University: New Delhi. SAARC Development Fund: Thimphu. Arbitration Council: Islamabad.")
P2.stm(A, "Which of the following statements about BIMSTEC are correct?",
       ["It was formed in 1997 through the Bangkok Declaration.", "It was originally known as BIST-EC.",
        "Its permanent secretariat is in Dhaka.", "Its Charter was adopted at the fifth summit, hosted by Sri Lanka in 2022.",
        "Afghanistan is a member."],
       ["A, B and C only", "A, C and D only", "A, B, C and D only", "B, C, D and E only"], 2,
       "Afghanistan is a SAARC member, not a BIMSTEC member. BIMSTEC has seven members around the Bay of Bengal.")
P2.mcq(A, "Which of the following countries is a member of BIMSTEC but NOT of SAARC?",
       ["Maldives", "Pakistan", "Afghanistan", "Thailand"], 3,
       "Thailand (like Myanmar) is in BIMSTEC but not SAARC. The Maldives, Afghanistan and Pakistan belong to SAARC only.")
P2.si(A, "The Indus Waters Treaty was signed at Karachi in 1960 with the World Bank's assistance.",
      "Under the treaty, the eastern rivers — the Ravi, Beas and Sutlej — were allocated to India.", SI_TT,
      "Both are true. The western rivers (Indus, Jhelum and Chenab) were allocated mainly to Pakistan.")
P2.mcq(A, "The proposed 2011 interim water-sharing agreement on which river between India and Bangladesh could not be signed, largely because of objections from West Bengal?",
       ["Ganga", "Teesta", "Feni", "Kushiyara"], 1,
       "The Teesta deal stalled in 2011. A memorandum on the Kushiyara was signed in 2022, and the Ganga treaty dates from 1996.")
P2.ar(A, "The India–Bangladesh Ganga Waters Treaty of 1996 was concluded for a fixed term rather than in perpetuity.",
      "The treaty specifies a term of thirty years, renewable by mutual consent.", AR_EXPL,
      "Both are true, and the thirty-year term written into the treaty is exactly what makes it a fixed-term arrangement.")
P2.mcq(A, "The most recent SAARC summit, the 18th, was held in 2014 at:",
       ["Islamabad", "Malé", "Kathmandu", "Thimphu"], 2,
       "Kathmandu, November 2014. The 19th summit planned for Islamabad in 2016 was postponed after several members withdrew.")
P2.stm(A, "Arrange the following in chronological order:",
       ["Ganga Waters Treaty", "India–Nepal Kosi Agreement", "Farakka Barrage commissioned", "Indus Waters Treaty",
        "India–Bangladesh MoU on the Kushiyara"],
       ["D, B, C, A, E", "B, D, C, A, E", "B, C, D, A, E", "B, D, A, C, E"], 1,
       "Kosi Agreement 1954, Indus Waters Treaty 1960, Farakka 1975, Ganga treaty 1996, Kushiyara MoU 2022.")

A = "Southeast Asia & Indo-Pacific"
P2.match(A, "List-I (Development)", "List-II (Year)",
         ["ANZUS Treaty signed", "South Pacific Forum (now Pacific Islands Forum) founded", "Treaty of Rarotonga signed", "AUKUS announced"],
         ["2021", "1985", "1971", "1951"],
         ["A-IV, B-II, C-III, D-I", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I"], 3,
         "ANZUS 1951, South Pacific Forum 1971, Rarotonga (South Pacific Nuclear Free Zone) 1985, AUKUS 2021.")
P2.stm(A, "Which of the following statements about the Pacific Islands Forum are correct?",
       ["Its secretariat is in Suva, Fiji.", "Australia is a member, but New Zealand is not.",
        "Its leaders adopted the Boe Declaration on regional security in 2018.",
        "It endorsed the 2050 Strategy for the Blue Pacific Continent in 2022.", "The United States is a full member."],
       ["A, B, C and D only", "A, C and D only", "C and D only", "A, C, D and E only"], 1,
       "Both Australia and New Zealand are full members, and the US is a dialogue partner, not a member.")
P2.mcq(A, "In 2022, which Pacific island state signed a security cooperation agreement with China that caused concern in Australia?",
       ["Fiji", "Papua New Guinea", "Solomon Islands", "Vanuatu"], 2,
       "The Solomon Islands, which had switched diplomatic recognition from Taiwan to China in 2019.")
P2.mcq(A, "The Forum for India–Pacific Islands Cooperation (FIPIC) was launched in 2014 at:",
       ["Port Moresby", "Jaipur", "Suva", "Apia"], 2,
       "Suva, Fiji, during PM Modi's November 2014 visit. Jaipur hosted the second summit (2015) and Port Moresby the third (2023).")
P2.mcq(A, "The India–Australia Economic Cooperation and Trade Agreement (ECTA) entered into force in:",
       ["November 2021", "April 2022", "December 2022", "May 2023"], 2,
       "It entered into force on 29 December 2022. April 2022 was when it was signed.")
P2.mcq(A, "The 'Pacific Step-up' is the name given to the Pacific policy of:",
       ["New Zealand", "Japan", "the United States", "Australia"], 3,
       "Australia's Pacific Step-up. New Zealand's comparable policy was called the 'Pacific Reset' (2018).")
P2.mcq(A, "The Falepili Union treaty (2023) between Australia and Tuvalu provides for:",
       ["Tuvalu's accession to AUKUS", "A free trade area between the two countries",
        "Australian administration of Tuvalu's exclusive economic zone", "A special migration pathway for Tuvaluans and an Australian security commitment"], 3,
       "It creates a mobility pathway for Tuvaluans facing climate change and commits Australia to help Tuvalu in security crises.")
P2.mcq(A, "The Australia Group, an export-control regime, was set up in 1985 mainly in response to:",
       ["India's 1974 nuclear test", "The use of chemical weapons in the Iran–Iraq War",
        "Ballistic missile proliferation", "Cold War trade in conventional arms"], 1,
       "Chemical weapons use in the Iran–Iraq War prompted it. India's 1974 test led to the NSG, and missiles are covered by the MTCR (1987).")

A = "West Asia"
P2.match(A, "List-I (Event)", "List-II (Year)",
         ["Arab oil embargo", "OPEC+ 'Declaration of Cooperation'", "US WTI crude futures trade below zero", "OAPEC founded"],
         ["1968", "1973", "2016", "2020"],
         ["A-II, B-III, C-IV, D-I", "A-II, B-IV, C-III, D-I", "A-I, B-III, C-IV, D-II", "A-II, B-III, C-I, D-IV"], 0,
         "The embargo began in October 1973, OPEC+ was formed in December 2016, WTI went negative in April 2020, and OAPEC was founded in January 1968.")
P2.stm(A, "Which of the following statements are correct?",
       ["The Organization of Arab Petroleum Exporting Countries (OAPEC) is headquartered in Kuwait.",
        "The 1973 oil embargo targeted the United States and the Netherlands, among others.",
        "Saudi Aramco's initial public offering took place on the Saudi stock exchange in 2019.",
        "Iran is not a member of OPEC.", "Russia is a full member of OPEC."],
       ["A, B and C only", "A, B, C and E only", "B and C only", "A, B, C and D only"], 0,
       "Iran is a founding member of OPEC. Russia cooperates through OPEC+ but is not an OPEC member.")
P2.mcq(A, "The Bab-el-Mandeb strait connects the Red Sea with the:",
       ["Gulf of Oman", "Gulf of Aden", "Persian Gulf", "Mediterranean Sea"], 1,
       "Bab-el-Mandeb links the Red Sea to the Gulf of Aden. The Strait of Hormuz links the Persian Gulf to the Gulf of Oman.")
P2.si(A, "Saudi Arabia's East–West (Petroline) pipeline allows crude to be exported from Yanbu on the Red Sea, bypassing the Strait of Hormuz.",
      "The UAE's Habshan–Fujairah pipeline allows crude to be exported from Fujairah on the Gulf of Oman, bypassing the Strait of Hormuz.", SI_TT,
      "Both are true. These are the two main pipelines that reduce Gulf exporters' dependence on Hormuz.")
P2.mcq(A, "Before moving to Vienna in 1965, OPEC's Secretariat was located in:",
       ["Baghdad", "Geneva", "Riyadh", "Kuwait City"], 1,
       "Geneva (1961–65). Baghdad was where OPEC was founded in 1960, which is the usual trap.")
P2.mcq(A, "The 1973 Arab oil embargo was proclaimed by the Arab oil producers acting through:",
       ["OPEC", "OAPEC", "The Arab League Council", "The Gulf Cooperation Council"], 1,
       "Arab producers acted through OAPEC; non-Arab OPEC members such as Iran and Venezuela did not join the embargo. The GCC did not exist until 1981.")
P2.mcq(A, "In March 2023 Saudi Arabia and Iran agreed to restore diplomatic relations under an agreement brokered by:",
       ["Oman", "Iraq", "China", "Russia"], 2,
       "The agreement was announced in Beijing. Iraq and Oman had hosted earlier rounds of talks, which makes them the near-miss options.")

A = "Africa"
P2.match(A, "List-I (Place or project)", "List-II (Significance)",
         ["Djibouti", "Eritrea", "Grand Ethiopian Renaissance Dam", "Berbera"],
         ["Blue Nile dam at the centre of a dispute with Egypt and Sudan", "Port in self-declared Somaliland",
          "Site of China's first overseas military base", "Became independent from Ethiopia in 1993"],
         ["A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II"], 0,
         "China opened its first overseas base in Djibouti in 2017. Eritrea became independent in 1993, GERD is on the Blue Nile, and Berbera is in Somaliland.")
P2.stm(A, "Which of the following statements about China–Africa relations are correct?",
       ["The first ministerial conference of the Forum on China–Africa Cooperation (FOCAC) was held in Addis Ababa in 2000.",
        "A FOCAC summit was held in Johannesburg in 2015.", "A FOCAC summit was held in Beijing in 2006.",
        "The Addis Ababa–Djibouti railway was built with Chinese financing.", "FOCAC ministerial conferences are held every two years."],
       ["A, B, C and D only", "B, C and D only", "B and C only", "B, C, D and E only"], 1,
       "The first FOCAC ministerial was in Beijing in 2000 (Addis Ababa hosted the second, in 2003), and FOCAC meets every three years.")
P2.mcq(A, "Ethiopian Prime Minister Abiy Ahmed received the 2019 Nobel Peace Prize mainly for:",
       ["Ending the war in Tigray", "Mediating peace in South Sudan",
        "Concluding an agreement on the GERD", "Resolving the border conflict with Eritrea"], 3,
       "The prize recognised the 2018 rapprochement with Eritrea. The Tigray war began only in November 2020.")
P2.si(A, "Somaliland declared its independence from Somalia in 1991.",
      "Somaliland is a member state of the African Union.", SI_TF,
      "Statement I is correct. Somaliland is not recognised by the AU or the UN; Somalia is the AU member.")
P2.mcq(A, "The Intergovernmental Authority on Development (IGAD), the regional organisation of the Horn of Africa, is headquartered in:",
       ["Addis Ababa", "Nairobi", "Djibouti", "Arusha"], 2,
       "IGAD is based in Djibouti. Addis Ababa hosts the AU Commission, and Arusha the East African Community.")

A = "Europe, Russia & Former Soviet Region"
P2.match(A, "List-I (Body)", "List-II (Seat)",
         ["OSCE Secretariat", "OSCE Office for Democratic Institutions and Human Rights", "OSCE High Commissioner on National Minorities",
          "Council of Europe"],
         ["Strasbourg", "The Hague", "Warsaw", "Vienna"],
         ["A-III, B-IV, C-II, D-I", "A-IV, B-II, C-III, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I"], 3,
         "OSCE Secretariat: Vienna. ODIHR: Warsaw. HCNM: The Hague. Council of Europe: Strasbourg.")
P2.stm(A, "Which of the following statements about the Council of Europe are correct?",
       ["It was founded in 1949 by the Treaty of London.", "It was founded by six states.",
        "Russia was expelled from it in March 2022.", "The European Convention on Human Rights was signed under its auspices in Rome in 1950.",
        "It is an institution of the European Union."],
       ["A, B, C and D only", "A, C and D only", "A and D only", "A, C, D and E only"], 1,
       "The Council of Europe had ten founding states (six founded the ECSC). It is entirely separate from the EU, whose European Council and Council of the EU are often confused with it.")
P2.si(A, "The European Convention on Human Rights entered into force in 1953.",
      "Protocol No. 11, which took effect in 1998, abolished the European Commission of Human Rights and created a full-time Court.", SI_TT,
      "Both are true. Protocol 11 also gave individuals direct access to the Court.")
P2.mcq(A, "Which of the following European states is NOT a member of the Council of Europe?",
       ["Azerbaijan", "Belarus", "Türkiye", "Armenia"], 1,
       "Belarus has never been admitted. Azerbaijan, Türkiye and Armenia are members.")
P2.mcq(A, "The Charter of Paris for a New Europe (November 1990) was adopted at a summit of the:",
       ["Conference on Security and Co-operation in Europe", "North Atlantic Treaty Organization",
        "European Community", "Council of Europe"], 0,
       "It was a CSCE summit that proclaimed the end of the era of confrontation in Europe and began institutionalising the CSCE.")
P2.mcq(A, "The decision to rename the CSCE as the OSCE (with effect from 1995) was taken at the summit held in:",
       ["Helsinki, 1992", "Budapest, 1994", "Paris, 1990", "Istanbul, 1999"], 1,
       "The Budapest Summit of December 1994. Helsinki 1992 created posts such as the High Commissioner on National Minorities, and Istanbul 1999 adopted the Charter for European Security.")

A = "Americas"
P2.match(A, "List-I (Thinker)", "List-II (Idea or work)",
         ["Raúl Prebisch", "F. H. Cardoso and Enzo Faletto", "André Gunder Frank", "Guillermo O'Donnell"],
         ["Bureaucratic-authoritarianism", "The 'development of underdevelopment'", "Dependency and Development in Latin America",
          "Long-run decline in the terms of trade of primary-commodity exporters"],
         ["A-IV, B-II, C-III, D-I", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II"], 1,
         "Prebisch: declining terms of trade (Prebisch–Singer). Cardoso and Faletto: Dependency and Development. Frank: development of underdevelopment. O'Donnell: bureaucratic-authoritarianism.")
P2.stm(A, "Which of the following statements about the UN Economic Commission for Latin America (ECLA) are correct?",
       ["It was established in 1948.", "Its headquarters is in Mexico City.",
        "Raúl Prebisch served as its executive secretary.", "It advocated import-substituting industrialisation."],
       ["A, B, C and D", "A and C only", "A, C and D only", "B, C and D only"], 2,
       "ECLA's headquarters is in Santiago, Chile; Mexico City hosts a subregional office.")
P2.mcq(A, "Raúl Prebisch served as the first Secretary-General of:",
       ["the Inter-American Development Bank", "UNCTAD", "the Organization of American States", "ECLA"], 1,
       "Prebisch led UNCTAD from 1964. He headed ECLA as executive secretary, but he was not its first head, and its post is not called Secretary-General.")
P2.si(A, "Fernando Henrique Cardoso later served as President of Brazil.",
      "Cardoso and Faletto argued that dependency made any industrial development in Latin America impossible.", SI_TF,
      "Statement I is correct (1995–2002). Cardoso and Faletto argued that 'associated-dependent development' was possible, rejecting Frank's stagnationist view.")

A = "Thinkers, Books & Authors"
P2.match(A, "List-I (Author)", "List-II (Work)",
         ["Adam Watson", "Martin Wight", "Hedley Bull", "Barry Buzan"],
         ["The Evolution of International Society", "From International to World Society?",
          "International Theory: The Three Traditions", "The Anarchical Society"],
         ["A-I, B-III, C-IV, D-II", "A-III, B-I, C-IV, D-II", "A-I, B-IV, C-III, D-II", "A-I, B-III, C-II, D-IV"], 0,
         "Watson 1992, Wight (lectures published 1991), Bull 1977, Buzan 2004.")
P2.stm(A, "Which of the following statements about the English School are correct?",
       ["Martin Wight distinguished realist, rationalist and revolutionist traditions of international thought.",
        "The British Committee on the Theory of International Politics was first chaired by Hedley Bull.",
        "'Diplomatic Investigations' (1966) was edited by Herbert Butterfield and Martin Wight.",
        "The label 'English School' was popularised by Roy Jones's critical article of 1981."],
       ["A, B, C and D", "A, C and D only", "A and C only", "B, C and D only"], 1,
       "The British Committee (founded 1959) was first chaired by Herbert Butterfield, not Hedley Bull. The other three statements are correct.")
P2.mcq(A, "'The Expansion of International Society' (1984) was edited by:",
       ["Herbert Butterfield and Martin Wight", "Martin Wight and Hedley Bull", "Barry Buzan and Richard Little", "Hedley Bull and Adam Watson"], 3,
       "Bull and Watson edited it. Butterfield and Wight edited Diplomatic Investigations, and Buzan and Little wrote International Systems in World History.")
P2.mcq(A, "'Systems of States' (1977), a posthumously published English School study, was written by:",
       ["Hedley Bull", "Adam Watson", "Martin Wight", "Herbert Butterfield"], 2,
       "Martin Wight wrote it; Hedley Bull edited it after Wight's death in 1972.")

A = "Contemporary International Developments"
P2.stm(A, "Which of the following statements about recent international summits on artificial intelligence are correct?",
       ["The first AI Safety Summit was held at Bletchley Park, UK, in November 2023.",
        "Both India and China signed the Bletchley Declaration.",
        "A follow-up summit was co-hosted by South Korea and the UK in Seoul in May 2024.",
        "The AI Action Summit in Paris (February 2025) was co-chaired by France and India.",
        "The United States and the United Kingdom signed the Paris summit's declaration."],
       ["A, B, C, D and E", "A, B, C and D only", "A, C and D only", "A, B and D only"], 1,
       "The US and UK declined to sign the Paris AI Action Summit declaration. The other statements are correct.")
P2.mcq(A, "Chandrayaan-3's lander touched down near the Moon's south polar region on:",
       ["14 July 2023", "23 August 2023", "7 September 2019", "22 July 2019"], 1,
       "23 August 2023. 14 July 2023 was the launch date, and the 2019 dates relate to Chandrayaan-2's launch and failed landing.")
P2.mcq(A, "India signed the US-led Artemis Accords on space exploration in:",
       ["2020", "2021", "2023", "2025"], 2,
       "June 2023, during Prime Minister Modi's state visit to the US. The Accords were first signed by eight countries in 2020.")
P2.mcq(A, "The European Union's Artificial Intelligence Act, the first comprehensive horizontal law on AI, entered into force in:",
       ["December 2023", "March 2024", "August 2024", "February 2025"], 2,
       "1 August 2024. December 2023 was the political agreement, March 2024 the Parliament vote, and February 2025 the date its first prohibitions began to apply.")

GROUPS1 = {"reading": READING, "di": DI}
GROUPS2 = {"irp": IR_PASSAGE}
