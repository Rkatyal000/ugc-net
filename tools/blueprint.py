"""Syllabus blueprint for the mock: which PDF questions are kept in each area, plus the
supplementary questions written to fill areas the PDFs under-cover (comprehension passage,
data-interpretation table, regional and contemporary IR).

Each area lists `src` (question numbers from the PDF) and `extra` (new questions).
Extra questions: (question, [4 options], correct_index, explanation, group_key_or_None).
"""

READING = {
    "title": "Read the passage and answer the questions that follow.",
    "text": (
        "Universities have long been described as guardians of knowledge, but in a digital age the more important "
        "question is not who stores knowledge but who can reach it. When research is locked behind expensive "
        "subscriptions, scholars in well-funded institutions move ahead while others wait, even when public money paid "
        "for the original work. Open access publishing attempts to correct this imbalance by making peer-reviewed "
        "research freely available to anyone with an internet connection. Critics argue that open access merely shifts "
        "costs from readers to authors, since many journals now charge publication fees that poorer researchers cannot "
        "afford. This criticism is valid, yet it does not defeat the principle; it shows that access must be designed "
        "with equity at both ends of the process. Institutional repositories, publicly funded journals and fee waivers "
        "are attempts to do exactly this. The deeper lesson is that openness is not a technical switch but a policy "
        "choice. A library that opens its doors but charges an entry fee at the reading room has not truly opened at all."
    ),
}

DI_TABLE = {
    "title": "Study the table and answer the questions that follow. Enrolment in five universities (in hundreds of students).",
    "table": {
        "headers": ["University", "2021", "2022", "2023"],
        "rows": [["P", "40", "50", "60"], ["Q", "30", "36", "45"], ["R", "50", "45", "55"],
                 ["S", "20", "25", "32"], ["T", "60", "64", "70"]],
    },
}

GROUPS = {"reading": READING, "di": DI_TABLE}

PAPER1 = [
    ("Teaching Aptitude", {"src": [1, 2, 28, 29, 50]}),
    ("Research Aptitude", {"src": [3, 5, 31, 33, 44]}),
    ("Comprehension", {"src": [], "extra": [
        ("The central concern of the passage is:",
         ["Equitable access to research knowledge", "The history of university libraries",
          "The technical design of digital repositories", "Reducing the number of academic journals"], 0,
         "The passage repeatedly returns to who can reach knowledge and how access can be made fair.", "reading"),
        ("According to the passage, critics of open access argue that it:",
         ["Lowers the quality of peer review", "Shifts costs from readers to authors",
          "Makes libraries unnecessary", "Violates copyright law"], 1,
         "The passage states that critics say open access 'merely shifts costs from readers to authors' through publication fees.", "reading"),
        ("The author's attitude towards the critics' argument is best described as:",
         ["Complete agreement that open access should be abandoned", "Dismissal of the argument as irrelevant",
          "Acceptance that it is valid but not decisive against open access", "Indifference"], 2,
         "The author calls the criticism 'valid' but says it 'does not defeat the principle'.", "reading"),
        ("The example of a library that charges an entry fee at the reading room suggests that:",
         ["Libraries should charge for reading rooms", "Access with hidden barriers is not genuine openness",
          "Physical libraries are better than digital ones", "Reading rooms are no longer needed"], 1,
         "The analogy shows that formal openness with a cost barrier is not true openness.", "reading"),
        ("Which of the following does the passage mention as a way to build equity into access?",
         ["Higher subscription prices", "Restricting repositories to senior scholars", "Fee waivers",
          "Abolishing peer review"], 2,
         "Institutional repositories, publicly funded journals and fee waivers are named as equity measures.", "reading"),
    ]}),
    ("Communication", {"src": [7, 8, 35, 46]}),
    ("Mathematical Reasoning", {"src": [10, 11, 12, 13, 15]}),
    ("Logical Reasoning", {"src": [9, 38, 39], "extra": [
        ("In Nyaya philosophy, valid knowledge obtained through comparison or similarity is called:",
         ["Pratyaksha", "Anumana", "Upamana", "Shabda"], 2,
         "Upamana (comparison) is the pramana by which an unknown thing is known through its similarity to a known thing.", None),
        ("If CAT is coded as DBU, how is DOG coded in the same language?",
         ["EPH", "CNF", "EOH", "DPH"], 0,
         "Each letter moves one place forward: C→D, A→B, T→U; so D→E, O→P, G→H gives EPH.", None),
    ]}),
    ("Data Interpretation", {"src": [], "extra": [
        ("What was the total enrolment of all five universities in 2023?",
         ["25,200", "26,000", "26,200", "27,200"], 2,
         "60 + 45 + 55 + 32 + 70 = 262 hundred = 26,200 students.", "di"),
        ("Which university recorded the highest percentage increase in enrolment from 2021 to 2023?",
         ["P", "Q", "S", "T"], 2,
         "P 50%, Q 50%, R 10%, S (20→32) 60%, T 16.7%. S is highest.", "di"),
        ("Which university's enrolment fell in at least one year?",
         ["P", "Q", "R", "T"], 2,
         "R fell from 50 to 45 (hundred) between 2021 and 2022; all others rose every year.", "di"),
        ("What was the average annual enrolment of University Q over the three years?",
         ["3,500", "3,700", "3,900", "4,100"], 1,
         "(30 + 36 + 45) / 3 = 37 hundred = 3,700 students.", "di"),
        ("What is the ratio of University P's enrolment to University T's enrolment in 2022?",
         ["5 : 6", "25 : 32", "4 : 5", "16 : 25"], 1,
         "50 : 64 simplifies to 25 : 32.", "di"),
    ]}),
    ("ICT", {"src": [16, 17, 18, 36]}),
    ("People, Development & Environment", {"src": [20, 21, 22, 23, 24, 25]}),
    ("Higher Education System", {"src": [26, 27, 42], "extra": [
        ("NEP 2020 aims to raise the Gross Enrolment Ratio in higher education (including vocational education) to:",
         ["35% by 2030", "50% by 2035", "60% by 2040", "75% by 2047"], 1,
         "NEP 2020 sets a target of 50% GER in higher education, including vocational education, by 2035.", None),
        ("SWAYAM is best described as:",
         ["India's national platform for online courses (MOOCs)", "A teacher-recruitment examination",
          "A university ranking framework", "A research-funding agency"], 0,
         "SWAYAM, run by the Ministry of Education, hosts free online courses from school to postgraduate level.", None),
        ("The Academic Bank of Credits (ABC) is designed to:",
         ["Lend money to students for fees", "Digitally store academic credits earned by students so they can be transferred and counted",
          "Rank colleges by research output", "Replace university examinations"], 1,
         "ABC stores credits digitally, supporting multiple entry–exit and credit transfer as envisaged by NEP 2020.", None),
    ]}),
]

PAPER2 = [
    ("IR Theories, Concepts & Approaches", {"src": [1, 2, 3, 4, 5, 7, 8, 9, 10, 77, 78, 79]}),
    ("International History & Chronology", {"src": list(range(11, 21))}),
    ("Strategic Studies, Conflict & Security", {"src": [31, 32, 33, 34, 35, 36, 37, 38, 89, 90]}),
    ("UN, International Organisations & Global Governance", {"src": [39, 40, 41, 42, 43, 44, 46, 83, 84, 85]}),
    ("India's Foreign Policy & Bilateral Relations", {"src": [55, 56, 57, 58, 59, 60, 75, 94, 98, 99], "extra": [
        ("The Panchsheel principles were first formally set out in the 1954 agreement between India and:",
         ["Nepal", "China", "Sri Lanka", "Myanmar"], 1,
         "The five principles of peaceful coexistence appeared in the 1954 India–China agreement on trade with the Tibet region.", None),
        ("India's 'Connect Central Asia' policy was announced in:",
         ["2004", "2008", "2012", "2016"], 2,
         "It was outlined in 2012 (Bishkek) to deepen India's political, economic and connectivity links with Central Asia.", None),
    ]}),
    ("South Asia", {"src": [51, 53, 95], "extra": [
        ("The Indus Waters Treaty of 1960 between India and Pakistan was brokered by:",
         ["The United Nations", "The World Bank", "The Commonwealth", "The United States alone"], 1,
         "The World Bank facilitated the treaty and remains a signatory with defined roles in dispute settlement.", None),
        ("The India–Bangladesh Land Boundary Agreement was implemented in 2015 through the:",
         ["100th Constitutional Amendment", "73rd Constitutional Amendment", "Simla Agreement", "Farakka Accord"], 0,
         "The 100th Amendment Act, 2015 gave effect to the exchange of enclaves under the 1974 agreement and 2011 protocol.", None),
        ("The SAARC Secretariat is located in:",
         ["Dhaka", "Colombo", "Kathmandu", "New Delhi"], 2,
         "The SAARC Secretariat was set up in Kathmandu in 1987.", None),
        ("The Kartarpur Corridor, opened in 2019, connects India with a gurdwara in:",
         ["Bangladesh", "Pakistan", "Nepal", "Afghanistan"], 1,
         "It links Dera Baba Nanak in Punjab with Gurdwara Darbar Sahib, Kartarpur, in Pakistan.", None),
        ("Hambantota port, leased to a Chinese company in 2017, is located in:",
         ["Myanmar", "Maldives", "Sri Lanka", "Bangladesh"], 2,
         "Sri Lanka leased Hambantota on a 99-year arrangement after difficulty servicing debt on the project.", None),
    ]}),
    ("Southeast Asia & Indo-Pacific", {"src": [50, 61, 62, 76], "extra": [
        ("ASEAN was founded in 1967 through the:",
         ["Bali Concord", "Bangkok Declaration", "Manila Declaration", "Kuala Lumpur Declaration"], 1,
         "The Bangkok Declaration of 8 August 1967 established ASEAN.", None),
        ("The ASEAN Secretariat is located in:",
         ["Bangkok", "Singapore", "Jakarta", "Manila"], 2,
         "The ASEAN Secretariat is in Jakarta, Indonesia.", None),
        ("Which country withdrew from the Regional Comprehensive Economic Partnership (RCEP) negotiations in 2019?",
         ["India", "Japan", "Australia", "Vietnam"], 0,
         "India withdrew in November 2019, citing concerns about trade deficits and market access.", None),
        ("The 2016 South China Sea arbitration award under UNCLOS was in a case brought by:",
         ["Vietnam against China", "The Philippines against China", "Malaysia against China", "Indonesia against China"], 1,
         "The Philippines initiated the case; the tribunal ruled that China's 'nine-dash line' had no legal basis under UNCLOS.", None),
    ]}),
    ("West Asia", {"src": [52, 63, 64, 74], "extra": [
        ("The Camp David Accords of 1978 were concluded between Israel and:",
         ["Jordan", "Syria", "Egypt", "Lebanon"], 2,
         "The US-mediated Camp David Accords led to the 1979 Egypt–Israel peace treaty.", None),
        ("The Oslo Accords (1993) were signed between Israel and:",
         ["Egypt", "The Palestine Liberation Organization", "Jordan", "Hezbollah"], 1,
         "Oslo I established mutual recognition between Israel and the PLO and an interim self-government framework.", None),
        ("Chabahar port, developed with Indian participation, is located in:",
         ["Oman", "Iran", "Pakistan", "UAE"], 1,
         "Chabahar is on Iran's south-eastern coast and gives India a route to Afghanistan and Central Asia that bypasses Pakistan.", None),
    ]}),
    ("Africa", {"src": [49, 65, 66], "extra": [
        ("The headquarters of the African Union is in:",
         ["Nairobi", "Addis Ababa", "Pretoria", "Abuja"], 1,
         "The AU, like the OAU before it, is headquartered in Addis Ababa, Ethiopia.", None),
        ("Nelson Mandela became South Africa's first democratically elected president in:",
         ["1990", "1992", "1994", "1996"], 2,
         "The 1994 elections, the first held with universal franchise, ended apartheid rule.", None),
    ]}),
    ("Europe, Russia & Former Soviet Region", {"src": [69, 70, 71, 72, 73, 54]}),
    ("Americas", {"src": [67, 68], "extra": [
        ("The North American Free Trade Agreement (NAFTA) was replaced in 2020 by the:",
         ["USMCA", "CAFTA", "Mercosur", "Pacific Alliance"], 0,
         "The United States–Mexico–Canada Agreement entered into force on 1 July 2020.", None),
        ("Mercosur was established in 1991 by the:",
         ["Treaty of Asunción", "Treaty of Tlatelolco", "Treaty of Montevideo", "Treaty of Lima"], 0,
         "The Treaty of Asunción created Mercosur among Argentina, Brazil, Paraguay and Uruguay.", None),
    ]}),
    ("Thinkers, Books & Authors", {"src": [6, 23, 26, 28]}),
    ("Contemporary International Developments", {"src": [], "extra": [
        ("The African Union became a permanent member of the G20 at the summit held in 2023 in:",
         ["Bali", "New Delhi", "Rio de Janeiro", "Johannesburg"], 1,
         "The AU was admitted as a permanent G20 member at the New Delhi summit in September 2023.", None),
        ("Which country became NATO's 32nd member in March 2024?",
         ["Finland", "Sweden", "Ukraine", "Austria"], 1,
         "Sweden joined in March 2024, after Finland joined in April 2023.", None),
        ("Which of the following joined BRICS as a full member on 1 January 2024?",
         ["Ethiopia", "Argentina", "Mexico", "Nigeria"], 0,
         "Egypt, Ethiopia, Iran and the UAE joined in January 2024; Argentina declined its invitation.", None),
        ("The India–Middle East–Europe Economic Corridor (IMEC) was announced in 2023 on the sidelines of the:",
         ["G20 summit in New Delhi", "BRICS summit in Johannesburg", "SCO summit in Astana", "UN General Assembly"], 0,
         "IMEC was announced at the G20 New Delhi summit in September 2023 as a rail–shipping connectivity corridor.", None),
    ]}),
]

EXPECTED = {
    "paper1": [5, 5, 5, 4, 5, 5, 5, 4, 6, 6],
    "paper2": [12, 10, 10, 10, 12, 8, 8, 7, 5, 6, 4, 4, 4],
}
