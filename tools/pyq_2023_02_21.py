"""UGC-NET December 2022 cycle · 2023-02-21 · Shift 2 — real UGC-NET Politics incl. IR (090) paper, transcribed verbatim."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyqformat import PYQPaper

META = {"exam": "UGC-NET December 2022 cycle", "date": "2023-02-21", "shift": "Shift 2",
        "source_pdf": "90_politics_ir_feb_2023_qp_sh2.pdf", "key": "data/pyq/pyq-2023-02-21.key.json"}
P1 = PYQPaper("paper1")
P2 = PYQPaper("paper2")

# This is a response-style PDF ("Test Date / Test Slot / SI. No. / QBID"). The QBID is the Question Id.
# Paper I QBIDs 3201001-3201050 = NTA Q1-50; Paper II QBIDs 190001-190100 = NTA Q51-150.
# Each question prints numbered items 1.-4. and then the answer choices "(1) 1 ... (4) 4", so option k = item k.
# NTA option IDs (read from the page images) run consecutively: Paper I QBID 32010nn -> 8601+4(nn-1) ...,
# Paper II QBID 1900nn -> 7801+4(nn-1) ...


def ids(first):
    return [str(first + i) for i in range(4)]


def Q1(n, area, text, options, mine, expl, **kw):
    """Paper I question with QBID 3201000+n (= NTA Q n)."""
    P1.q(n, str(3201000 + n), area, text, options, mine, expl, option_ids=ids(8601 + 4 * (n - 1)), **kw)


def Q2(n, area, text, options, mine, expl, **kw):
    """Paper II question with QBID 190000+n (= NTA Q 50+n)."""
    P2.q(50 + n, str(190000 + n), area, text, options, mine, expl, option_ids=ids(7801 + 4 * (n - 1)), **kw)


SC = "Choose the correct answer from the options given below :"

GROUPS1 = {}
GROUPS2 = {}

# ---------------------------------------------------------------- Paper II (QBID 190001-190100 = Q51-150)
IH, IRT, IFP = "International History & Chronology", "IR Theories, Concepts & Approaches", "India's Foreign Policy & Bilateral Relations"
Q2(1, IH, "Who was the Indian king who had captured parts of Afghanistan ?",
   ["Maharaja Ranjit Singh", "Chhatrapati Shivaji", "Maharaja Gulab Singh", "Maharana Pratap"], 1,
   "Maharaja Ranjit Singh's Sikh Empire took Peshawar and other areas west of the Indus that were part of the Afghan (Durrani) domains.")
Q2(2, IH, "Battle of Haldi Ghati was fought between :-",
   ["Babar and Maharana Pratap", "Akbar and Maharana Pratap", "Aurangzeb and Maharana Pratap", "Adil Shah and Maharana Pratap"], 2,
   "The battle of Haldighati (1576) was fought between Akbar's Mughal army (led by Man Singh) and Maharana Pratap of Mewar.")
Q2(3, IH, "Which Treaty ended the Thirty years war in Europe ?",
   ["Treaty of Versailles", "Treaty of Geneva", "Treaty of Westphalia", "Disarmament Treaty"], 3,
   "The Peace of Westphalia (1648) ended the Thirty Years' War and is taken as the origin of the modern sovereign state system.")
Q2(4, IRT, "Which school considers 'Balance of power' essential for International peace ?",
   ["Realist school", "Liberal School", "Marxist", "Post Marxist"], 1,
   "Realists treat the balance of power as the main mechanism that preserves peace and the independence of states in an anarchic system.")
Q2(5, IRT, "Morgenthau defined 'National interest' as",
   ["War", "Power", "Economic development", "None of the above"], 2,
   "Morgenthau's first principle of political realism is the concept of interest defined in terms of power.")
Q2(6, IRT, "Who introduced the concept of 'Structural Realism'?",
   ["Kenneth Waltz", "Morgenthau", "Mearsheimer", "Marx"], 1,
   "Kenneth Waltz's Theory of International Politics (1979) founded structural (neo-) realism.")
Q2(7, IRT, "Who proposed the notion of 'Collective Security System' : -",
   ["Morgenthao", "Cardinal Richelieu", "Kenneth Waltz", "Karl Marx"], 2,
   "The official key gives Cardinal Richelieu, to whom an early scheme of collective security in Europe (1629) is attributed; Woodrow Wilson, who later embodied the idea in the League, is not among the options.")
Q2(8, IRT, "The Non-western theories had been marginalised in the discourse of International relations due to : -",
   ["Hegemonic Status of the West", "Russian Supremacy", "Emergence of Global South", "World Wars"], 1,
   "Non-Western IR theory was marginalised because the discipline grew out of the hegemonic position of the West, whose experience was treated as universal.")
Q2(9, IRT, "Which of the following can be understood as positivist approaches to International Relations ?",
   ["Realism, Neo realism, Neo liberalism", "Marxist, Post Marxist", "Modernist and Post Modernist", "Critical approaches"], 1,
   "Realism, neorealism and neoliberalism are rationalist/positivist theories; critical and postmodern approaches are post-positivist.")
Q2(10, IRT, "The role of Non-state actors and global social movements have",
   ["Widened the scope of study of International relations", "Discontinued the study of International relations",
    "Restricted the scope of study of International relations", "Blocked the role of international agencies only"], 1,
   "Bringing in non-state actors and transnational social movements widened IR beyond a purely state-centric study.")
Q2(11, IH, "The contribution of India in the First and Second World War had been marginalised because",
   ["International Relations were Eurocentric", "India was Non-aligned", "India was encircled by Pakistan and China",
    "India's contribution was not effective"], 1,
   "The Eurocentric writing of IR and war history overlooked the very large Indian contribution of soldiers and resources to both world wars.")
Q2(12, IH, "What was the positive impact of First World War on the colonised Global South ?",
   ["Increased poverty in the Global South", "It strengthened anti-imperialist struggles", "Weakened the countries of Global South",
    "Britain refused to grant independence to the countries of Global South"], 2,
   "The war weakened the imperial powers and raised expectations of self-determination, strengthening anti-imperialist movements in the colonies.")
Q2(13, IH, "When was League of Nations established ?", ["1919", "1920", "1921", "1923"], 2,
   "The Covenant was adopted in 1919 at Versailles, but the League of Nations formally came into existence on 10 January 1920, when the Treaty of Versailles entered into force.")
Q2(14, IFP, "India has adopted the policy of polycentricism due to",
   ["Changing Balance of Power at systemic level", "Stay away from Pakistan", "Keep friendship with Russia only", "To start a war with China"], 1,
   "India's multi-alignment/polycentric policy responds to the changing systemic balance of power and the rise of several centres of power.")
Q2(15, IRT, "Unipolarity in International system can be defind as",
   ["One state exercising most of cultural, economic and military influence",
    "Distribution of power in which one state allows others to be partners in hegemonic structure",
    "Distribution of power among allies of a hegemon", "Distribution of power among countries of Global North"], 1,
   "Unipolarity is a distribution of capabilities in which a single state exercises most of the cultural, economic and military influence.")
Q2(16, IFP, "India is demanding the restructuring of international organisations",
   ["For democratic World Order in which interest of Global South should also be represented", "Pakistan domination and hegemony",
    "To promote Western hegemony", "India does not want seat in the UN"], 1,
   "India seeks reform of the UN and other bodies so that a more democratic order also represents the interests of the Global South.")
Q2(17, IFP, "India's Act East policy aims to",
   ["Develop cultural relations with Africa", "Develop trade route connectivity with Central Asia",
    "Develop economic and security relations with ASEAN and East Asian nations", "Create military bases in East Africa"], 3,
   "Act East (2014), successor to Look East, deepens economic, strategic and security ties with ASEAN and East Asia.")
Q2(18, IH, "The World started moving towards multipolarity after",
   ["The Second World War", "Korean War", "India-Pakistan War (1965)", "The end of the Cold War"], 4,
   "With the end of bipolar Cold War rivalry, power began to diffuse among several centres, a move towards multipolarity.")
Q2(19, "Contemporary International Developments", "Uighur Muslims in China are inhabitants of",
   ["Xinjiang", "Hong Kong", "Taiwan", "Hainan"], 1,
   "The Uighurs are a Turkic Muslim people living mainly in the Xinjiang Uyghur Autonomous Region of north-west China.")
Q2(20, IRT, "In globalising world, the scope of discipline of International relations is",
   ["Contracting", "Maintaining status quo", "Expanding", "Blocking relations"], 3,
   "Globalisation adds new actors and issues (economy, environment, migration, terrorism), so the scope of IR keeps expanding.")
Q2(21, IFP, "Indo-US nuclear deal was signed in the year", ["2005", "2006", "2007", "2008"], 4,
   "The India-US civil nuclear (123) agreement was signed in October 2008 after the NSG waiver of September 2008 (the framework had been announced in July 2005).")
Q2(22, "Europe, Russia & Former Soviet Region", "European Coal and Steel Community was established in the year ?",
   ["1950", "1951", "1952", "1953"], 2,
   "The official key gives 1952: the ECSC Treaty of Paris was signed in April 1951 but entered into force and the Community began functioning in July 1952.")
Q2(23, IFP, "In 2010, India elevated its relationship to “Special and Privileged Strategic Partnership” with which country ?",
   ["France", "US", "Japan", "Russia"], 4,
   "During President Medvedev's December 2010 visit, the India-Russia strategic partnership was elevated to a Special and Privileged Strategic Partnership.")
Q2(24, "Europe, Russia & Former Soviet Region", "Which of the following countries is generally not considered as a part of Central Asia ?",
   ["Iran", "Tajikistan", "Kazakhstan", "Uzbekistan"], 1,
   "Central Asia conventionally means the five former Soviet republics (Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan, Uzbekistan); Iran is West Asian.")
Q2(25, "UN, International Organisations & Global Governance", "Concept of non-refoulment applies to",
   ["Wild animals", "NGOs", "Refugees", "Trade"], 3,
   "Non-refoulement (Art. 33, 1951 Refugee Convention) forbids returning refugees to a country where they face persecution.")
Q2(26, IFP, "Which one of the following cannot be described as India's “Extended neighbourhood”?",
   ["West Asia", "Central Asia", "Europe", "South East Asia"], 3,
   "India's extended neighbourhood covers West Asia/Gulf, Central Asia, South-East Asia and the Indian Ocean region, not Europe.")
Q2(27, "Europe, Russia & Former Soviet Region", "Which of the following is a double landlocked country ?",
   ["Bangladesh", "Iran", "Pakistan", "Uzbekistan"], 4,
   "Uzbekistan is landlocked and surrounded only by landlocked states; it and Liechtenstein are the world's two doubly landlocked countries.")
Q2(28, "UN, International Organisations & Global Governance", "The main aim of G-77 countires is",
   ["To support terrorism", "To change international economic order in favour of developing and under developed countries",
    "To undermine climate change", "To decrease energy cooperation"], 2,
   "The Group of 77 (1964) articulates the collective economic interests of developing countries and pressed for a New International Economic Order.")
Q2(29, IFP, "India is not a member of", ["APEC", "SCO", "SAARC", "QUAD"], 1,
   "India is in the SCO, SAARC and the Quad, but its application to join APEC has not been accepted.")
Q2(30, "UN, International Organisations & Global Governance", "Which country is not a part of G-4 ?",
   ["Argentina", "India", "Germany", "Japan"], 1,
   "The G-4 seeking permanent UNSC seats are Brazil, Germany, India and Japan; Argentina belongs to the rival Uniting for Consensus group.")
Q2(31, "Strategic Studies, Conflict & Security", "AUKUS will :-",
   ["Increare economic cooperation between Australia, UK & Uganda", "Work for climate change",
    "Help Australia to acquire nuclear submarines", "Help Australia to acquire aircraft carrier"], 3,
   "AUKUS (2021) is a trilateral pact of Australia, the UK and the US whose first pillar helps Australia acquire nuclear-powered submarines.")


def L(*texts):
    return [[chr(65 + i), t] for i, t in enumerate(texts)]


def O(*codes):
    """Option strings in NTA's style, e.g. O('ABCD', 'BCDE', ...) -> '(A), (B), (C), (D) only'; 5 letters = no 'only'."""
    out = []
    for c in codes:
        s = ", ".join(f"({x})" for x in c)
        out.append(s if c.endswith("*") is False and len(c) == 5 and c == "ABCDE" else s + " only")
    return out


UN = "UN, International Organisations & Global Governance"
Q2(32, "South Asia", "BIMSTEC's area of focus is",
   ["Indo-Pacific", "Bay of Bengal", "South East Asia", "Western Indian Ocean"], 2,
   "BIMSTEC (Bay of Bengal Initiative for Multi-Sectoral Technical and Economic Cooperation) links the littoral and adjacent states of the Bay of Bengal.")
Q2(33, "Strategic Studies, Conflict & Security", "NATO was established in the year", ["1947", "1949", "1950", "1951"], 2,
   "The North Atlantic Treaty was signed in Washington on 4 April 1949, creating NATO.")
Q2(34, IFP, "India is an observer in", ["GCC", "OIC", "Arab League", "SCO"], 3,
   "India was granted observer status in the Arab League in 2007; it is not a member or observer of the GCC or the OIC, and it is a full member of the SCO.")
Q2(35, "Europe, Russia & Former Soviet Region", "Ukraine is also called the",
   ["Sickman of Europe", "Energy house of Europe", "Bread basket of Europe", "None of the above"], 3,
   "Ukraine's fertile black-earth (chernozem) soils and grain exports earn it the name Bread basket of Europe.")
Q2(36, "Europe, Russia & Former Soviet Region", "Tulip revolution occured in", ["Georgia", "Russia", "Egypt", "Kyrgyzstan"], 4,
   "The Tulip Revolution of 2005 toppled President Askar Akayev of Kyrgyzstan (Georgia had the Rose Revolution of 2003).")
Q2(37, IFP, "Which one of the following cannot be a 'natural partner' of India ?",
   ["European Union", "Japan", "France", "China"], 4,
   "Given the border dispute and strategic rivalry, China is not described as a natural partner, unlike the EU, Japan and France.")
Q2(38, "Contemporary International Developments", "Belt and Road Initiative was started by :-",
   ["China", "Brazil", "Urugway", "Antartic"], 1,
   "The Belt and Road Initiative was launched by Chinese President Xi Jinping in 2013.")
Q2(39, "South Asia", "BBIN is an example of",
   ["Sub-regional cooperation", "Trade barrier", "Military Alliance", "Maritime security"], 1,
   "BBIN (Bangladesh, Bhutan, India, Nepal) is a sub-regional cooperation framework, e.g. the 2015 Motor Vehicles Agreement.")
Q2(40, "West Asia", "Which one of the following is not a member of I2U2 ?", ["India", "Israel", "UAE", "Uzbekistan"], 4,
   "I2U2 groups India, Israel, the UAE and the USA; Uzbekistan is not a member.")
Q2(41, IH, "King Rudradaman captured following states :-", O("ABCD", "BCDE", "ACDE", "ABCDE"), 4,
   "Rudradaman's Junagadh inscription lists his conquests including Akaravanti, Anupa, Anarta, Surashtra and Maru, so all five are correct.",
   items=L("Akaravanti", "Anupa", "Anarta", "Surashtra", "Maru"))
Q2(42, "South Asia", "Which of the following countries are members of SAARC?", O("ABCD", "ACDE", "ABDE", "ABCDE"), 1,
   "India, Bhutan, Bangladesh and Nepal are SAARC members; China is only an observer.",
   items=L("India", "Bhutan", "Bangladesh", "Nepal", "China"))
Q2(43, IRT, "Which of the following relate to 'Theory of Political Realism'", O("ABCD", "ABDE", "ACDE", "ABCDE"), 2,
   "Realism deals with international politics, national interest, balance of power and hegemonic states; promotion of naxalism has nothing to do with it.",
   items=L("International politics", "National Interests", "Promotion of naxalism", "Balance of power", "Hegemonic state"))
Q2(44, IRT, "Non-criminal / Non-violent/Non-State Actors include following", O("ABCD", "ABDE", "ABC", "ABE"), 3,
   "NGOs, MNCs and super-empowered philanthropic individuals are non-state actors; the government sector and public-sector organisations are part of the state.",
   items=L("Non-Governmental Organisations (NGOs)", "Multi-National Corporations (MNCs)", "Philanthropic Super-empowered individuals",
           "Government sector", "Public-Sector Organisations (PSUs)"))
Q2(45, UN, "Which of the following relate to Article-5, WTO on GATTS?", O("ABCD", "ABCE", "ABDE", "ABCDE"), 2,
   "GATS Article V permits economic-integration agreements: countries may form preferential trade agreements and customs-union-type arrangements, and agreements such as APEC and NAFTA fall within it; NASA is irrelevant, so A, B, C and E.",
   items=L("Countries can enter into Preferential Trade Agreements", "Countries can enter into Custom Unions",
           "Asia-Pacific Economic Cooperation was permitted", "Creation of NASA", "NAFTA creation"))
Q2(46, UN, "Which of the following are components of Global governance?", O("ABCD", "ACDE", "ABDE", "ABCDE"), 4,
   "Democratic interdependence, peace, financial institutions, nuclear regulation and sustainable development are all components of global governance.",
   items=L("Democratic interdependence", "Peace", "Financial institutions", "Nuclear regulation", "Sustainable development"))
Q2(47, UN, "International Monetary Fund aims at", O("ABCD", "BCDE", "ACDE", "ABCDE"), 2,
   "The IMF aims to foster global monetary cooperation, secure financial stability, facilitate international trade and promote sustainable growth; preventing nuclear war is not its aim.",
   items=L("Prevent nuclear war", "Global monetary cooperation", "Secure financial stability", "Facilitate international trade",
           "Sustain economic growth"))
Q2(48, "Contemporary International Developments", "Which are elements of 'culture'?", O("ABCD", "ACDE", "BCDE", "ABCDE"), 1,
   "Values, beliefs, religion and customs are elements of culture; space wars are not.",
   items=L("Values", "Belief", "Religion", "Customs", "Space wars"))
Q2(49, "Contemporary International Developments", "Major contributors of Global CO2 emissions are", O("ABCD", "ACDE", "BCDE", "ABCDE"), 2,
   "China, the US, India and Russia are the largest CO2 emitters; Bhutan is carbon-negative.",
   items=L("China", "Bhutan", "US", "India", "Russia"))
Q2(50, "Contemporary International Developments", "Impact of climate change includes:-", O("ABCD", "BCDE", "ACDE", "ABCDE"), 4,
   "Global warming, melting glaciers and sea ice, sea-level rise and changes in biodiversity are all impacts of climate change.",
   items=L("Global warning", "Melting of glaciers", "Rise in sea level", "Change in biological diversity", "Melting of sea ice"))
Q2(51, "Strategic Studies, Conflict & Security", "Nuclear weapons were not used in :-", O("ABCD", "BCDE", "ABDE", "ABCDE"), 3,
   "Nuclear weapons were used only in the Second World War (Hiroshima and Nagasaki), not in Korea, Vietnam, the Cuban Missile Crisis or Kargil.",
   items=L("Korean war", "Vietnam war", "Second world war", "Cuban Missile crisis", "Kargil war"))
MATCH = "Match List I with List II\nChoose the correct answer from the options given below:"


def M(*opts):
    """'(A)-(II), (B)-(I), ...' -> 'A-II, B-I, ...'"""
    return [o.replace("(", "").replace(")", "") for o in opts]


SS, TB, ICH = "Strategic Studies, Conflict & Security", "Thinkers, Books & Authors", "Contemporary International Developments"
Q2(52, SS, "Nuclear weapons have been tested by", O("ABCD", "BCDE", "ACDE", "ABCDE"), 4,
   "All five recognised nuclear-weapon states - USA, Russia (USSR), UK, France and China - have tested nuclear weapons.",
   items=L("USA", "Russia", "UK", "France", "China"))
Q2(53, SS, "Which are the Non-State Actors and Terrorist organisations?", O("ABC", "BCD", "CDE", "ABCDE"), 1,
   "Hamas, Al Qaeda and ISIS are armed non-state groups designated as terrorist organisations; HelpAge India and Wildlife Trust of India are NGOs.",
   items=L("Hamas", "Al Qaeda", "ISIS", "Help Age India", "Wild Life Trust of India"))
Q2(54, ICH, "UNDP classifies Migration in following ways :", O("ABCD", "BCDE", "ACDE", "ABCDE"), 1,
   "The official key accepts all five: UNDP (HDR 2009) analyses South-South, South-North, North-North and North-South flows, and the key also counts migration anywhere on the planet as part of its classification.",
   items=L("South-South Migration", "South-North Migration", "North- North Migration", "North-South Migration", "Anywhere on the planet"))
Q2(55, "Europe, Russia & Former Soviet Region", "Brexit is likely to impact", O("ABCD", "BCDE", "ACDE", "ABCDE"), 1,
   "Brexit directly affects the UK and the EU and, through trade and investment links, the US and India; the Arctic is not a party affected.",
   items=L("UK", "EU", "US", "India", "Arctic"))
Q2(56, "Southeast Asia & Indo-Pacific", "Statements true for Myanmar and Rohingya Muslims :", O("ABC", "ABCD", "BCD", "BCDE"), 1,
   "Rohingyas are a Muslim minority denied citizenship (1982 law), and ARSA insurgents attacked police posts in August 2017; the UN did not prevent their exodus and they are not a majority.",
   items=L("Rohingya Muslims are religious minorities in Myanmar.", "Myanmar Government has denied them citizenships.",
           "Rohingya Muslim insurgents attacked police posts in 2017 in Myanmar.",
           "UN intervened and prevented exodus of Rohingya Muslims from Myanmar.", "Rohingya Muslims are in majority in Myanmar."))
Q2(57, SS, "Human security includes following", ["(B), (C), (D), (E) only", "(B), (C), (D) only", "(A), (B), (C), (D) only", "(A), (B), (C) only"], 4,
   "Human security covers the security of individuals (and states), freedom from direct and indirect violence, and human development; child labour and conscription are not part of it.",
   items=L("Security of indivdiuals and states", "Security from direct and indirect violence", "Promotion of human development",
           "Permission for child labour", "Conscription in the defence forces"))
Q2(58, IFP, "2017 India-China stand off in Doklam refers to", O("ABCD", "BCDE", "ACDE", "ABCDE"), 3,
   "Doklam (June-August 2017) was a military border stand-off in which Indian troops stopped Chinese road construction; both sides announced disengagement on 28 August 2017. It was not a trade stand-off.",
   items=L("Military border stand off", "Economic trade stand off", "Chinese soldiers constructing road in Doklam",
           "Indian soldiers prevented Chinese soldiers", "Both countries announced withdrawal of troops on 20 Aug 2017"))
Q2(59, TB, "Which the following are thinkers supporting Feminism :-", O("ABCD", "BCDE", "ABCE", "ABCDE"), 3,
   "Wollstonecraft, Betty Friedan, Cynthia Enloe and Eva Figes are feminist thinkers; Hans Morgenthau is a classical realist.",
   items=L("Mary Wollstonecraft", "Betty Friedan", "Cynthia Enloe", "Hans Morgenthau", "Eva Figes"))
Q2(60, "Political Theory & Thought", "Following are correct on Ancient Indian Knowledge system", O("ABCD", "BCDE", "ACDE", "ABCDE"), 1,
   "Statements A-D on dharmasutras, the four ashramas and varna duties are correct; ahimsa means non-violence, not promoting war.",
   items=L("Dharma sutras connected Dharma with appropriate way of life", "Ashramas described four stages of life",
           "Varnas described duties of life", "Ashramas included Brahmacharya, Grahasta, Vanprastha and Sanyasa Ashramas",
           "Ahimsa meant promoting war"))
Q2(61, IH, "Mauryan Dynasty had following kings", O("ABC", "BCD", "CDE", "ABCD"), 1,
   "Chandragupta Maurya, Bindusara and Ashoka were Mauryan kings; Rajendra was a Chola and Suryavarman a Khmer king.",
   items=L("Chandragupta Maurya", "Bindusar", "Ashoka", "King Rajendra", "Suryavarman"))
Q2(62, "Political Theory & Thought", "Which of the following are Indian Texts?", O("ABC", "BCD", "ACD", "ABCDE"), 3,
   "Arthashastra, Abhijnana Shakuntalam and Rajatarangini are Indian texts; The Prince (Machiavelli) and the Odyssey (Homer) are European.",
   items=L("Arthashastra", "The Prince", "Shakuntalam", "Rajtarangini", "Odessey"))
Q2(63, "Political Theory & Thought", "Rajdharma included following", O("ABCD", "BCDE", "ACDE", "ABCDE"), 4,
   "Rajdharma, the king's duty, embraced security of state and subjects, prosperity, welfare, environment-friendly rule and a peaceful order, so all five apply.",
   items=L("Security of State and Citizens", "Economic prosperity", "Welfare state", "Environment friendly rule", "Peaceful environment"))
Q2(64, IH, "Name the Pandava brothers", O("ABC", "ABD", "BCD", "CDE"), 2,
   "Yudhishthira, Arjuna and Bhima are Pandavas; Duryodhana and Dushasana are Kauravas.",
   items=L("Yudhisthira", "Arjun", "Duryodhan", "Bheema", "Dushashan"))
Q2(65, "Political Theory & Thought", "Kamandaka described following as causes of war", O("ABCD", "ABCE", "BCDE", "ABCDE"), 2,
   "Kamandaka's Nitisara lists causes of war such as usurpation of kingdom, abduction of women, killing of friends and allies, and luring away of learned men and soldiers; Kutayuddha is a method of warfare, not a cause.",
   items=L("Usurpation of Kingdom", "Abduction of women", "Killing of friends and political rivals", "Kutayuddha",
           "Luring away of learned men and soldiers"))
Q2(66, TB, MATCH, M("(A)-(II), (B)-(I), (C)-(IV), (D)-(III)", "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)",
                    "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)", "(A)-(III), (B)-(II), (C)-(IV), (D)-(I)"), 1,
   "Huntington - Clash of Civilizations; Brahma Chellaney - Asian Juggernaut; Shuja Nawaz - Crossed Swords; James Outram - Rough Notes on the Campaign in Sinde and Afghanistan.",
   lists={"heads": ["LIST I (Author)", "LIST II (Books)"],
          "left": ["Samuel P. Huntington", "Brahma Chellany", "Nawaz, Shuja", "Outram, James"],
          "right": ["Asian Juggernaut : The Rise of China, India and Japan", "Clash of Civilizations",
                    "Rough Notes on the Campaign in Sinde and Afghanistan", "Crossed Swords, Its Army and the Wars within"]})
Q2(67, TB, MATCH, M("(A)-(III), (B)-(IV), (C)-(I), (D)-(II)", "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)",
                    "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)", "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)"), 2,
   "Hobbes - Leviathan; E.H. Carr - The Twenty Years Crisis; Kenneth Waltz - Man, the State and War; Brian Robson - The Road to Kabul.",
   lists={"heads": ["LIST I (Author)", "LIST II (Books)"],
          "left": ["Thomas Hobbes", "E.H. Carr", "Waltz Kenneth", "Robertson Brian"],
          "right": ["The Twenty Years Crisis", "Leviathan", "The Road to Kabul, The Second Afghan War, 1878 – 1881",
                    "Man, The State and War : A Theoretical Analysis"]})
Q2(68, TB, MATCH, M("(A)-(II), (B)-(I), (C)-(IV), (D)-(III)", "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)",
                    "(A)-(III), (B)-(I), (C)-(II), (D)-(IV)", "(A)-(IV), (B)-(II), (C)-(I), (D)-(III)"), 3,
   "Ambedkar - Pakistan or the Partition of India; Sun Tzu - The Art of War; Muchkund Dubey - India's Foreign Policy; Norman Angell - The Great Illusion.",
   lists={"heads": ["LIST I (Author)", "LIST II (Books)"],
          "left": ["Dr. B.R. Ambedkar", "Sun Tzu", "Muchkund Dubey", "Angell Norman"],
          "right": ["The Art of War", "India's Foreign Policy in Contemporary International Scenario",
                    "Pakistan or the Partition of India", "The Great Illusion"]})
Q2(69, TB, MATCH, M("(A)-(II), (B)-(III), (C)-(IV), (D)-(I)", "(A)-(IV), (B)-(III), (C)-(II), (D)-(I)",
                    "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)", "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)"), 4,
   "Zakaria - The Post-American World; Fukuyama - America at the Crossroads; Peter Gowan - A Calculus of Power; J. Ann Tickner - Gender in International Relations.",
   lists={"heads": ["LIST I (Author)", "LIST II (Books)"],
          "left": ["Fareed Zakaria", "Francis Fukuyama", "Gowan Peter", "J. Ann Tickner"],
          "right": ["A Calculus of Power : Grand Strategy in the Twenty-first Century", "Gender in International Relations",
                    "The Post-American World", "America at the Crossroads : Democracy, Power and the Neo conservative legacy"]})
Q2(70, TB, MATCH, M("(A)-(II), (B)-(I), (C)-(IV), (D)-(III)", "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)",
                    "(A)-(I), (B)-(II), (C)-(III), (D)-(IV)", "(A)-(IV), (B)-(II), (C)-(III), (D)-(I)"), 1,
   "Gorbachev - Glasnost; Marx - Communism; George Kennan - Containment theory; Narendra Modi - Act East policy.",
   lists={"heads": ["LIST I", "LIST II"], "left": ["Mikhail Gorbachev", "Karl Marx", "George Kenon", "Narendra Modi"],
          "right": ["Communism", "Glasnost", "Act East policy", "Containment Theory"]})
Q2(71, IFP, MATCH, M("(A)-(III), (B)-(IV), (C)-(II), (D)-(I)", "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)",
                     "(A)-(I), (B)-(II), (C)-(III), (D)-(IV)", "(A)-(IV), (B)-(III), (C)-(II), (D)-(I)"), 2,
   "China claims Tawang; with Sri Lanka the issue is equality of the Tamil community; with Pakistan the Rann of Kutch (Sir Creek); with Nepal Lipulekh.",
   lists={"heads": ["LIST I", "LIST II"], "left": ["China", "Sri Lanka", "Pakistan", "Nepal"],
          "right": ["Equality of Tamil community", "Tawang", "Lipulekh", "Runn of Kuchh"]})
Q2(72, UN, MATCH, M("(A)-(IV), (B)-(III), (C)-(I), (D)-(II)", "(A)-(III), (B)-(II), (C)-(IV), (D)-(I)",
                    "(A)-(II), (B)-(IV), (C)-(I), (D)-(III)", "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)"), 3,
   "Headquarters: SAARC - Kathmandu; ASEAN - Jakarta; Asian Development Bank - Manila; African Development Bank - Abidjan.",
   lists={"heads": ["LIST I", "LIST II"], "left": ["SAARC", "ASEAN", "Asian Development Bank", "African Development Bank"],
          "right": ["Manila", "Kathmandu", "Abidjan", "Jakarta"]})
Q2(73, UN, MATCH, M("(A)-(IV), (B)-(III), (C)-(I), (D)-(II)", "(A)-(III), (B)-(II), (C)-(IV), (D)-(I)",
                    "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)", "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)"), 4,
   "BRICS took its present form in 2011 (South Africa joined); ASEAN 1967; WTO 1995; GATT 1947.",
   lists={"heads": ["LIST I", "LIST II"], "left": ["BRICS", "ASEAN", "WTO", "GATT"], "right": ["1967", "2011", "1947", "1995"]})
Q2(74, UN, MATCH, M("(A)-(II), (B)-(I), (C)-(IV), (D)-(III)", "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)",
                    "(A)-(IV), (B)-(III), (C)-(II), (D)-(I)", "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)"), 1,
   "World Bank - global economic development; African Development Bank - building a better Africa; Paris Climate Treaty - climate change mitigation; UN - global peace.",
   lists={"heads": ["LIST I", "LIST II"], "left": ["World bank", "African Development Bank", "Paris Climate Treaty", "United Nations"],
          "right": ["Building a Better Africa", "Promote Global Economic Development", "Promote Global Peace", "Climate Change Mitigation"]})
Q2(75, SS, MATCH, M("(A)-(III), (B)-(II), (C)-(IV), (D)-(I)", "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)",
                    "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)", "(A)-(I), (B)-(II), (C)-(III), (D)-(IV)"), 2,
   "Rafale is French, the F-16 American, the MiG-29 Russian and Tejas Indian.",
   lists={"heads": ["LIST I", "LIST II"], "left": ["Rafale", "F-16", "Mikoyan MIG-29", "Tejas"],
          "right": ["United States", "France", "India", "Russia"]})
Q2(76, "Africa", "Arrange African countries in chronological order of their year of Independence\n" + SC,
   ["(E), (D), (A), (B), (C)", "(B), (A), (C), (E), (D)", "(A), (C), (B), (D), (E)", "(D), (A), (C), (E), (B)"], 3,
   "South Africa (Union, 1910), Egypt (1922), Morocco (1956), Kenya (1963), Zimbabwe (1980): A, C, B, D, E.",
   items=L("South Africa", "Morocco", "Egypt", "Kenya", "Zimbabwe"))
Q2(77, IH, "Arrange the following events in order of their year of occurrence :-\n" + SC,
   ["(A), (B), (C), (E), (D)", "(D), (E), (A), (B), (C)", "(C), (A), (B), (D), (E)", "(E), (D), (A), (B), (C)"], 1,
   "Westphalia 1648, League of Nations 1919-20, World War II 1939, independence of the Central Asian republics 1991, split of Sudan 2011.",
   items=L("Treaty of Westphalia", "League of Nations", "World War-2", "Bifurcation of Sudan", "Liberation of Central Asian Republics"))
Q2(78, IH, "Arrange the following wars in chronological order :\n" + SC,
   ["(E), (D), (A), (B), (C)", "(C), (A), (B), (E), (D)", "(D), (E), (A), (B), (C)", "(A), (B), (C), (D), (E)"], 2,
   "Russo-Japanese war 1904-05, Sudanese civil war 1955 (first), Sino-Vietnamese war 1979, Iran-Iraq war 1980, Falklands war 1982: per the key, C, A, B, E, D.",
   items=L("Sino-Vietnam war", "Iran-Iraq war", "Russia-Japan war", "Sudanese civil war", "Falklands war"))
Q2(79, "Indian Government & Politics", "Arrange the following Indian Defence Ministers in chronological order :\n" + SC,
   ["(D), (E), (A), (B), (C)", "(A), (B), (C), (E), (D)", "(D), (C), (A), (B), (E)", "(C), (B), (A), (D), (E)"], 4,
   "Jagjivan Ram (1977-79), Jaswant Singh (2000-01, interim), George Fernandes (1998-2004), A.K. Antony (2006-14), Nirmala Sitharaman (2017-19); the key accepts C, B, A, D, E.",
   items=L("George Fernandes", "Jaswant Singh", "Jagjivan Ram", "A.K. Antony", "Nirmala Sitaraman"))
Q2(80, IH, "Arrange the following wars of China in chronological order\n" + SC,
   ["(A), (B), (C), (E), (D)", "(E), (D), (C), (A), (B)", "(D), (E), (A), (B), (C)", "(A), (B), (C), (D), (E)"], 2,
   "Sino-Tibetan war (1950), second war with Japan (1937-45), Sino-Indian war (1962), Sino-Vietnam war (1979), Doklam crisis (2017); the key accepts E, D, C, A, B.",
   items=L("Vietnam War", "Doklam crisis", "Sino-Indian War", "Second war with Japan", "Sino-Tibetan war"))
AR_STEM = "Given below are two statements : One is labelled as Assertion (A) and the other is labelled as Reason (R)."
AR_TAIL = "In the light of the above statements, choose the correct answer from the options given below :"
AR_T = ["Both (A) and (R) are true and (R) is the correct explanation of (A)",
        "Both (A) and (R) are true but (R) is NOT the correct explanation of (A)", "(A) is true but (R) is false",
        "(A) is false but (R) is true"]
SI_STEM = "Given below are two statements :"
SI_TAIL = "In the light of the above statements, choose the most appropriate answer from the options given below :"
SI_C = ["Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect",
        "Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct"]

Q2(81, IH, "Arrange the following in chronological order\n" + SC,
   ["(E), (D), (C), (A), (B)", "(A), (B), (C), (D), (E)", "(C), (D), (A), (E), (B)", "(D), (E), (A), (B), (C)"], 3,
   "South Africa's independence (Union 1910 / Republic 1961), Cuban missile crisis 1962, China's first nuclear test 1964, liberation of Bangladesh 1971, split of Sudan 2011.",
   items=L("China detonates Nuclear weapon", "Bifurcation of Sudan", "Independence of South Africa", "Cuba missile crisis",
           "Liberation of Bangladesh"))
Q2(82, "South Asia", "Arrange the following events between India and Pakistan by the year of their occurance :\n" + SC,
   ["(D), (E), (A), (B), (C)", "(E), (B), (C), (A), (D)", "(A), (B), (C), (D), (E)", "(E), (D), (A), (B), (C)"], 2,
   "Karachi Agreement 1949, Indus Waters Treaty 1960, Shimla Agreement 1972, Kargil 1999, Agra summit 2001.",
   items=L("Kargil conflict", "Indus water treaty", "Shimla agreement", "Agra summit", "Karachi agreement"))
Q2(83, SS, "Arrange the following terror attacks in Indian cities by the year of their occurrence\n" + SC,
   ["(D), (A), (B), (C), (E)", "(A), (B), (C), (D), (E)", "(D), (E), (A), (B), (C)", "(E), (D), (C), (A), (B)"], 1,
   "Jaunpur train bombing (July 2005), Varanasi (March 2006), Ahmedabad (July 2008), Guwahati (October 2008), Patna (2013).",
   items=L("Varanasi", "Ahmedabad", "Guwahati", "Jaunpur train bombing", "Patna"))
Q2(84, "Americas", "Arrange the Presidentship of the following American leaders in chronological order\n" + SC,
   ["(A), (B), (C), (D), (E)", "(C), (A), (B), (D), (E)", "(B), (A), (E), (D), (C)", "(E), (D), (A), (B), (C)"], 3,
   "Washington (1789), Lincoln (1861), Carter (1977), Reagan (1981), Clinton (1993).",
   items=L("Abraham Lincoln", "George Washington", "Bill Clinton", "Ronald Reagon", "Jimmy Carter"))
Q2(85, IFP, "Arrange the following strategic partnership agreements in chronological order.\n" + SC,
   ["(C), (D), (B), (A), (E)", "(D), (E), (A), (B), (C)", "(A), (B), (C), (D), (E)", "(C), (E), (B), (D), (A)"], 4,
   "India-France (1998), India-US (2004 NSSP/2005), India-Japan (2006), India-Australia (2009), India-Kyrgyzstan (2019); the key gives C, E, B, D, A.",
   items=L("India – Kyrgyzstan", "India – Japan", "India – France", "India – Australia", "India – United States"))
Q2(86, IFP, AR_STEM + "\n" + AR_TAIL, AR_T, 1,
   "Atma Nirbhar Bharat (2020) aims at self-reliance through vocal-for-local manufacturing and supply chains, and that is what equips India for global supply-chain competition, ease of doing business and FDI; both are true and R explains A.",
   items=[["Assertion (A)", "Atma Nirbhar Bharat aims at making the country self-reliant and the focus on local manufacturing, local market and supply chain"],
          ["Reason (R)", "Atma Nirbhar Bharat will prepare the country for tough competition in global supply chain, ease of doing business and FDI."]])
Q2(87, SS, AR_STEM + "\n" + AR_TAIL, AR_T, 3,
   "In April 2008 PSLV-C9 placed ten satellites (2 Indian, 8 foreign) in orbit, so A is true; R is false because PSLV has continued to launch foreign satellites successfully after 2014.",
   items=[["Assertion (A)", "In 2008, ISRO successfully demonstrated ability for simultaneous launch of ten different satellites (2 Indian + 8 Foreign) in different orbits."],
          ["Reason (R)", "PSLV III launched five satellites of foreign nations but failed in all its attempts after 2014."]])
Q2(88, ICH, AR_STEM + "\n" + "In the light of the above statements, choose the most appropriate answer from the options given below :",
   ["Both (A) and (R) are correct and (R) is the correct explanation of (A)",
    "Both (A) and (R) are correct but (R) is NOT the correct explanation of (A)", "(A) is correct but (R) is not correct",
    "(A) is not correct but (R) is correct"], 2,
   "The official key holds that both are correct and that R explains A: cyberspace links technology and international relations precisely because it is a new virtual dimension that has driven globalisation and global commerce.",
   items=[["Assertion (A)", "Cyber space is an area where technology and International relations are interwind and are interdependent."],
          ["Reason (R)", "Cyber space has proved to be a new dimension of virtual reality that has helped globalisation and new opportunities for global capitalism and commercialism"]])
Q2(89, SS, SI_STEM + "\n" + SI_TAIL, SI_C, 1,
   "China launched Dong Fang Hong I on 24 April 1970, and it acceded to the Outer Space Treaty in 1983; the key treats both statements as correct.",
   items=[["Statement I", "China launched first man-made satellite – 'Dong Fang Hong I' into outer space in 1970."],
          ["Statement II", "China signed space treaty with UN called 'Outer space treaty' in 1983."]])
Q2(90, SS, SI_STEM + "\n" + SI_TAIL, SI_C, 2,
   "Both are wrong: Al Qaeda is a designated terrorist organisation, and it was founded and led by Osama bin Laden (1988).",
   items=[["Statement I", "Al Qaeda is an Islamic organisation that is not related to terrorism."],
          ["Statement II", "Osama Bin Laden did not raise Al Qaeda."]])

GROUPS2["k1"] = {"title": "Read the following paragraph and answer the five questions that follow :",
                 "text": ("PROTECTION OF WEAKER SECTION BY KAUTILYA\n"
                          "Welfare of women are : spinnning work to be given to handicapped women, protection of women slaves from "
                          "exploitation, punishment for rape and protection of prostitutes against exploitation and physical injury.\n"
                          "Protection of children was emphasised, especially in the context of slavery and bonded labour. When an 'Arya' "
                          "man had bound himself and his family, the minors were to be redeemed first. A slave less than eight years old "
                          "was not to be compelled, against his wishes, to do menial job or work in a foreign country. The property of "
                          "minors was to be held in trust and looked after by village elders.")}
PT = "Political Theory & Thought"
Q2(91, PT, "Which statement was not part of welfare of women as per Chanakya ?",
   ["Spinning work for handicapped women", "Protection of women slaves", "Punishment for rape", "No education for women"], 4,
   "The passage lists spinning work for handicapped women, protection of women slaves and punishment for rape; denying education is not mentioned.", group="k1")
Q2(92, PT, "Protection of children was emphasised by Chanakya in the context of",
   ["Slavery and bonded Labour", "Employ children as soldiers", "National security", "Espionage in foreign country"], 1,
   "The passage says protection of children was emphasised especially in the context of slavery and bonded labour.", group="k1")
Q2(93, PT, "A slave was not to be compelled against his wishes for menial jobs under the age of",
   ["7 years", "8 years", "9 years", "10 years"], 2,
   "A slave less than eight years old was not to be compelled to do menial work or work abroad.", group="k1")
Q2(94, PT, "The property of minors was to be managed by",
   ["The King", "Friends of minors", "A trust and looked after by village elders", "Any one"], 3,
   "The property of minors was to be held in trust and looked after by village elders.", group="k1")
Q2(95, PT, "Who all were considered as weaker sections ?", ["Women", "Business people", "Ministers", "Enemy"], 1,
   "The passage on weaker sections deals with women (and children); business people, ministers and enemies are not mentioned.", group="k1")

GROUPS2["k2"] = {"title": "Read the following paragraph and answer the five questions that follow :",
                 "text": ("Chhatrapati Shivaji Maharaj – The Great Maratha Warrior\n"
                          "Young Shivaji reached Pune, a dying fort city with his mother Jija Bai and lighted the first lamp within its "
                          "ruins. While his father Shahaji Bhosle was away on a deputation by Adil Shah Sultanate and failed in a revolt "
                          "against it. Shivaji learnt how an empire is built from the scratch. Thus began the life of the Great Maratha.\n"
                          "What awaited Shivaji was nothing short of the vast scroll of history, and it took him from Surat to Thanjavur "
                          "and all the way to Aurangzeb's durbar in Agra. His dreams of freeing his land from the clutches of Mughal rule, "
                          "and though he suffered many defeats and personal losses along the way, he never gave up his vision of Hindavi Swaraj.\n"
                          "Shivaji became a leader, a warrior and a tactician par excellence driven by pride and love for his motherland.")}
Q2(96, IH, "Mother of Shivaji Maharaj was", ["Jija Bai", "Savita Bai", "Raji Bai", "Bija Bai"], 1,
   "The passage says young Shivaji reached Pune with his mother Jija Bai.", group="k2")
Q2(97, IH, "Shahaji Bhosle was working with", ["Adil Shah", "Mahmud Gaznvi", "Mohammed Rasu", "Sheikh Shaji"], 1,
   "Shahaji Bhosle was away on a deputation by the Adil Shah Sultanate (Bijapur).", group="k2")
Q2(98, IH, "Shivaji campaigned in India covering",
   ["Kashmir, Kannauj and Karnataka", "Delhi, Kannauj and Assam", "Surat, Thanjavur and Agra", "Surat, Punjab and Himachal"], 3,
   "History took Shivaji from Surat to Thanjavur and all the way to Aurangzeb's durbar in Agra.", group="k2")
Q2(99, IH, "Shivaji dreamt of freeing his land from clutches of",
   ["British rule", "Mughal rule", "Sikh rule", "Mauryan rule"], 2,
   "The passage speaks of his dreams of freeing his land from the clutches of Mughal rule.", group="k2")
Q2(100, IH, "Vision of Shivaji Maharaj was", ["Sabhya Bharat", "Sampurna Bharat", "Hindavi Swaraj", "Mandavi Swaraj"], 3,
   "He never gave up his vision of Hindavi Swaraj.", group="k2")

# ---------------------------------------------------------------- Paper I (QBID 3201001-3201050 = Q1-50)
DI, TA, RA, CO, CM = "Data Interpretation", "Teaching Aptitude", "Research Aptitude", "Comprehension", "Communication"
MR, LR, ICT, PDE, HE = ("Mathematical Reasoning", "Logical Reasoning", "ICT", "People, Development & Environment",
                        "Higher Education System")
GROUPS1["g1"] = {"title": ("The table below shows the number of males (M) and Females (F) working in six Nationalized Banks in India, "
                           "namely SBI, PNB, UCO, BOB, IOB and UBI located across six cities A-F. Based on the data in the table, "
                           "answer the question :"),
                 "text": "City-wise Distribution of Employees in Banks",
                 "table": {"headers": ["City", "SBI M", "SBI F", "PNB M", "PNB F", "UCO M", "UCO F", "BOB M", "BOB F",
                                       "IOB M", "IOB F", "UBI M", "UBI F"],
                           "rows": [["A", "553", "224", "673", "116", "443", "500", "534", "454", "256", "235", "556", "357"],
                                    ["B", "254", "456", "346", "256", "366", "345", "478", "285", "256", "166", "346", "287"],
                                    ["C", "457", "388", "346", "456", "124", "456", "235", "235", "574", "599", "589", "190"],
                                    ["D", "114", "378", "124", "235", "235", "388", "255", "175", "324", "198", "189", "256"],
                                    ["E", "234", "120", "241", "156", "350", "234", "124", "165", "124", "334", "155", "181"],
                                    ["F", "353", "325", "348", "174", "399", "439", "358", "234", "125", "235", "278", "192"]]}}
Q1(1, DI, "The ratio of the number of females to the number of males in City-E working in SBI, UCO and IOB together is :",
   ["173 : 175", "173 : 177", "172 : 177", "172 : 175"], 3,
   "City E females = 120 + 234 + 334 = 688; males = 234 + 350 + 124 = 708; 688 : 708 = 172 : 177.", group="g1")
Q1(2, DI, "The approximate percentage of the number of females with respect to the number of males across all the banks together in City-B is:",
   ["88%", "98%", "78%", "86%"], 1,
   "City B females = 456+256+345+285+166+287 = 1795; males = 254+346+366+478+256+346 = 2046; 1795/2046 = 87.7%, about 88%.", group="g1")
Q1(3, DI, "The number of females working in UCO from City-A is approximately _____% more than the number of females working in PNB from the same city.",
   ["278%", "182%", "180%", "331%"], 4,
   "UCO females in A = 500, PNB females in A = 116; (500 - 116)/116 = 3.31, i.e. about 331% more.", group="g1")
Q1(4, DI, "The total number of females working across all the six cities together is more than 1700 in:",
   ["all the six banks", "exactly three banks", "exactly four banks", "exactly two banks"], 2,
   "Female totals: SBI 1891, PNB 1393, UCO 2362, BOB 1548, IOB 1767, UBI 1463; only SBI, UCO and IOB exceed 1700, so exactly three banks.", group="g1")
Q1(5, DI, "The difference between the number of males working across all the six banks together in City-C and the number of males working across all the six banks together in City-D is:",
   ["1022", "1214", "1198", "1084"], 4,
   "City C males = 457+346+124+235+574+589 = 2325; City D males = 114+124+235+255+324+189 = 1241; difference = 1084.", group="g1")
Q1(6, TA, "Both students and teachers work harder and persist longer when they have a high sense efficacy. Which of the following does not enhance self-efficacy in both students and teachers?",
   ["Day to day success in achieving tasks", "Formal school relationships that focus solely on skills",
    "Assistance from more knowledgeable partners", "High expectations from those in the environment"], 2,
   "Mastery experiences, support from more capable others and high expectations raise self-efficacy; narrow, formal, skill-only relationships do not.")
Q1(7, TA, "Direct instruction is most suited when teachers:",
   ["teach basic skills", "have their students explore pathways to solve a mathematics problems",
    "encourage their students to refine their creativity in art", "assign critical thinking exercises"], 1,
   "Direct (explicit, teacher-led) instruction works best for well-structured content such as basic skills; exploration and creativity call for inquiry methods.")
Q1(8, TA, "Match List I with List II\nChoose the correct answer from the options given below:",
   ["A-III, B-IV, C-II, D-I", "A-III, B-I, C-IV, D-II", "A-IV, B-I, C-II, D-III", "A-IV, B-I, C-III, D-II"], 2,
   "In Kolb's model the converger combines abstract conceptualisation and active experimentation, the diverger concrete experience and reflective observation, the assimilator abstract conceptualisation and reflective observation, and the accommodator concrete experience and active experimentation.",
   lists={"heads": ["LIST I (learning style)", "LIST II (Learning characteristics)"],
          "left": ["Converger", "Diverger", "Assimilator", "Accommodator"],
          "right": ["Concrete experience and reflective observation", "Concrete experience and active experimentation",
                    "Abstract conceptualization and Active experimentation", "Abstract conceptualization and reflective observation"]})
Q1(9, TA, "Match List I with List II\nChoose the correct answer from the options given below:",
   ["A-III, B-IV, C-II, D-I", "A-II, B-IV, C-III, D-I", "A-III, B-II, C-IV, D-I", "A-III, B-I, C-II, D-IV"], 1,
   "Semantic memory holds general knowledge; episodic memory holds life events; autobiographical memory builds the sense of self and personal history; spatial memory holds routes such as the drive home.",
   lists={"heads": ["LIST I (Type of memory)", "LIST II (Meaning)"],
          "left": ["Semantic", "Episodic", "Autobiographical", "Spatial"],
          "right": ["Memory of remembering the route to drive home",
                    "Memory that contributes to your sense of self, your own history or identity", "Memory of General knowledge",
                    "Memory of life events that happened to you or around you"]})
Q1(10, ICT, "If you want to assess the students performance and want to give them immediate feedback, which software will you select?",
   ["Kahoot", "Animaker", "Plotagon", "Powtoon"], 1,
   "Kahoot is a game-based quiz platform that gives instant results and feedback; Animaker, Plotagon and Powtoon are animation/video tools.")
Q1(11, RA, "Arrange the following research components in correct sequence:\nChoose the correct answer from the options given below:",
   ["A, D, B, E, C", "D, A, B, E, C", "B, D, A, C, E", "A, B, D, C, E"], 2,
   "Research begins by formulating the question/objectives, then a research plan, data collection, data analysis and finally conclusions: D, A, B, E, C.",
   items=L("Preparing a research plan", "Collecting Data", "Drawing conclusion", "Formulating a research question/objectives", "Analyzing data"))
Q1(12, RA, "In a data set any extreme value, either very large or very small, compared to the rest of the data, is said to be:",
   ["Exceedance", "Outlier", "Extreme", "Outsider"], 2,
   "An observation that lies far from the rest of the data, very large or very small, is called an outlier.")
Q1(13, RA, "In online surveys, which of the following are sampling issues ?\nChoose the most appropriate answer from the options given below :",
   ["A, B and C only", "B, C and D only", "C, D and E only", "A, C and D only"], 1,
   "Shared household computers, multiple e-mail IDs per respondent and internet users being an unrepresentative (biased) sample are sampling problems of online surveys; cheap sampling frames and government restriction are not.",
   items=L("People in a household may use the same computer, as they have access to only one.",
           "Many respondents may have multiple email IDS.", "Internet users constitute a biased sample of the population",
           "Sampling frames for online surveys are cheap.", "The governments restrict online surveys."))
Q1(14, RA, "Mean of a data set is equivalent to:",
   ["First quartile of that data", "Second quartile of that data", "Third quartile of that data", "Interquartile range of that data"], 2,
   "NTA dropped this question; the mean is not in general equal to any quartile (the second quartile is the median, which equals the mean only for a symmetric distribution).")
Q1(15, RA, "Given below are two statements:\nIn the light of the above statements, choose the most appropriate answer from the options given below:",
   ["Both Statement I and Statement II are correct.", "Both Statement I and Statement II are incorrect.",
    "Statement I is correct but Statement II is incorrect.", "Statement I is incorrect but Statement II is correct."], 1,
   "Regression, like correlation, studies the relationship between variables, and its primary purpose is to predict the dependent variable from the independent one; both statements are correct.",
   items=[["Statement I", "Like correlation, statistical regression examines the association or relationship between variables."],
          ["Statement II", "The primary purpose of regression is prediction."]])
Q1(16, CM, "In governance, communication is normally used as a means of:",
   ["Gender division", "Preserving power", "Encouraging illegal actions", "Alienating the masses"], 2,
   "In governance, communication is used by those in authority to legitimise and preserve power.")
Q1(17, CM, "A good part of communication in human society is through:",
   ["Para language", "Infographics", "Formal language", "Hidden emotions"], 1,
   "The official key gives formal language: much of the communication in organised human society takes place through the formal, codified language of institutions, documents and instruction.")
Q1(18, CM, "Which of the following elements involving social positions are determinants of communication from the eastern perspectives?\nChoose the correct answer from the options given below:",
   ["A, B and C only", "B, C and D only", "A, C and E only", "C, D and E only"], 4,
   "Eastern (e.g. Asian) perspectives see communication as shaped by social position - role, status and power - rather than ego-centric individualism.",
   items=L("Absence of leadership", "Ego-centric individualism", "Role", "Status", "Power"))
Q1(19, CM, "Given below are two statements:\nIn the light of the above statements, choose the correct answer from the options given below:",
   ["Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
    "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"], 1,
   "The linear (one-way, sender-to-receiver) model aims at intended effects, and it underlay the mass propaganda of World War II; both statements are true.",
   items=[["Statement I", "The linear model of communication is used for generating intentional results."],
          ["Statement II", "The linear model of communication was the basis of propaganda during the World War II."]])
Q1(20, CM, "Given below are two statements:\nIn the light of the above statements, choose the correct answer from the options given below:",
   ["Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
    "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"], 2,
   "Coercive communication relies on force and is not ethical, and unethical propaganda does not genuinely promote national prestige and security; both statements are false.",
   items=[["Statement I", "Coercive communication is ethical, powerful and result-oriented."],
          ["Statement II", "In international power politics, unethical propagandist communication promotes national prestige and security."]])
Q1(21, MR, "Find the next term in the series given below:\n−7, −5, −1, 5, 13, ?", ["18", "20", "23", "17"], 3,
   "Differences are 2, 4, 6, 8, so the next difference is 10: 13 + 10 = 23.")
Q1(22, MR, "N men can complete a job in 12 days. The same job can be completed by (N+6) men in 8 days. Find the value of N",
   ["9", "11", "8", "12"], 4,
   "Work is constant: 12N = 8(N + 6), so 4N = 48 and N = 12.")
Q1(23, MR, "A beggar has Rs. 15 comprising of 50 coins of 25 paisa and 50 paisa. How many 25 paisa and 50 paisa coins are there with the beggar respectively?",
   ["40, 10", "30, 20", "35, 15", "36, 14"], 1,
   "x + y = 50 and 25x + 50y = 1500 give x + 2y = 60, so y = 10 and x = 40.")
Q1(24, MR, "If the price of sugar increases by 25%, determine the percentage by which its consumption be reduced so as not to increase the expenditure on it?",
   ["25%", "30%", "20%", "35%"], 3,
   "Reduction = 25/(100 + 25) x 100 = 20%.")
Q1(25, LR, "A lady while going to her college in a car drove 20 kms towards north and then 15 kms towards west. She then turned to the south and covered 10 kms. Further she turned to the east and moved 12 kms. Finally she turned right and drove 10 kms. How far and in which direction is the lady from her starting point ?",
   ["5 km, South", "5 km West", "3 km, West", "3 km, North"], 3,
   "Net north-south: 20 - 10 - 10 (right turn from east = south) = 0; net east-west: 15 west - 12 east = 3 km west. She is 3 km West of the start.")
Q1(26, LR, "\"Environmentalists are continually harping about the dangers of nuclear power. Unfortunately, electricity is dangerous no matter where it comes from. Every year hundreds of people are electrocuted by accident. Since most of these accidents are caused by carelessness they could be avoided if people would just exercise greater caution.\" Which fallacy is committed in the above argument?",
   ["Red Herring", "Slippery Sope", "Strawman", "Hasty Generalization"], 1,
   "The argument diverts attention from the dangers of nuclear power to accidental electrocution, an irrelevant issue - a red herring.")
Q1(27, LR, "Which of the following statement is logically equivalent to \"No birds are mammals\"?",
   ["Some birds are not mammals.", "Some non-birds are mammals.", "No mammals are birds.", "All non-birds are mammals."], 3,
   "An E proposition converts simply: No birds are mammals is equivalent to No mammals are birds.")
Q1(28, LR, "Which of the following is contrary to the statement \"No mammals are birds\"?",
   ["No birds are mammals.", "Some mammals are birds.", "All mammals are birds.", "Some birds are mammals."], 3,
   "The contrary of an E proposition (No S is P) is the A proposition with the same terms: All mammals are birds. (Some mammals are birds is its contradictory.)")
Q1(29, LR, "If the statement \"Some animals are birds\" is given as false then which of the following statements can be immediately inferred to be false?",
   ["Some birds fly.", "Some animals are not birds.", "No animals are birds.", "All animals are birds."], 4,
   "If the I proposition is false, its superaltern A (All animals are birds) must also be false.")
Q1(30, LR, "Given below are two statements:\nIn the light of the above statements, choose the most appropriate answer from the options given below:",
   ["Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect",
    "Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct"], 1,
   "Nyaya distinguishes svarthanumana (inference for oneself), a psychological process needing no formal five-membered syllogism, from pararthanumana (inference for others); both statements are correct.",
   items=[["Statement I", "According to Classical Indian School of logic (Nyaya) one can infer for oneself."],
          ["Statement II", "According to Nyaya school inferring for oneself is a psychological process and does not require the formal statement of the different members of a syllogism."]])
Q1(31, ICT, "______ is a set of rules that must be obeyed when transferring files across the Internet.",
   ["HTML", "URL", "HTTP", "ISP"], 3,
   "HTTP (HyperText Transfer Protocol) is a protocol, i.e. a set of rules for transferring files across the web; HTML is a markup language, a URL an address and an ISP a provider.")
Q1(32, ICT, "The action of sending emails to fraudulently obtain another person's bank details is called:",
   ["Phishing", "Pharming", "Spamming", "Smishing"], 1,
   "Phishing uses fraudulent e-mails to trick people into revealing bank details; smishing uses SMS and pharming redirects to fake sites.")
Q1(33, ICT, "Which of the following are the advantages in using Solid State Drives (SSDs) rather than Hard Disk Drives (HDDs) in Laptop computers?\nChoose the correct answer from the options given below:",
   ["A and B only", "A and C only", "B and C only", "A, B and C"], 1,
   "SSDs are lighter and use less power than HDDs; they are thinner, not thicker, because they have no moving parts, so C is wrong.",
   items=L("SSD is much lighter than HDD.", "SSD has a lower power consumption than HDD.",
           "SSDs are thick compared to HDDs due to no moving parts."))
Q1(34, ICT, "Match List I with List II\nChoose the correct answer from the options given below:",
   ["A-II, B-IV, C-I, D-III", "A-III, B-IV, C-I, D-II", "A-I, B-II, C-IV, D-III", "A-III, B-I, C-IV, D-II"], 2,
   "Binary 100000 = 32; 80 MB = 640 megabits at 80 Mbps = 8 s; 90% compression leaves 8 MB, so 800/8 = 100 files; hex E = 14. Hence A-III, B-IV, C-I, D-II.",
   lists={"heads": ["LIST I (Statement)", "LIST II (Value)"],
          "left": ["Base-10 (denary) value of the binary number: 100000",
                   "Internet service provider advertises a download speed of 80 megabits per second. What is the time taken in seconds to download an 80 megabyte file ?",
                   "A music file is 80 megabytes in size and MP3 file compression reduces the size of a music file by 90%. The number of MP3 files of the size after compression that can be stored on an 800 MB CD",
                   "What is the denary (base-10) equivalent to the hexadecimal digit E?"],
          "right": ["100", "14", "32", "8"]})
ST_GIVE = "Give below are two statements:\nIn the light of the above statements, choose the correct answer from the options given below:"
ST_T = ["Both Statement I and Statement II are true.", "Both Statement I and Statement II are false.",
        "Statement I is true but Statement II is false.", "Statement I is false but Statement II is true."]
Q1(35, ICT, ST_GIVE, ST_T, 2,
   "CDs and DVDs are optical, not magnetic, storage; laser printers use a laser drum and toner, while nozzles spraying ink describe an inkjet printer. Both statements are false.",
   items=[["Statement I", "CDs and DVDs are described as magnetic storage devices."],
          ["Statement II", "Laser printers are made up of a print head consisting of nozzles that sprays droplets of ink onto the paper to form characters."]])
Q1(36, PDE, ST_GIVE, ST_T, 1,
   "The Montreal Protocol (with the Vienna Convention) was the first UN treaty ratified by every country, so I is true; under Article 4.2 of the Paris Agreement preparing, communicating and maintaining an NDC is a binding obligation, not a voluntary commitment, so the key treats II as false.",
   items=[["Statement I", "The Montreal Protocol to protect the Earth's ozone layer is to date the only United Nations environment agreement to be ratified by every country in the world."],
          ["Statement II", "Paris agreement establishes voluntary commitments by all parties to prepare, communicate and maintain a Nationally Determined Contribution (NDC)."]])
Q1(37, PDE, ST_GIVE, ST_T, 1,
   "Thermal pollution arises from heated effluent of power plants and industries, and also from removal of shading vegetation and altered run-off; both statements are true.",
   items=[["Statement I", "Thermal pollution, usually effluent from cooling systems of power plants or other industries, alters water temperature in a lake or stream."],
          ["Statement II", "Humans also cause thermal pollution by altering vegetation cover and run-off patterns."]])
Q1(38, PDE, "Which of the following substances has the least Ozone Depleting Potential?",
   ["Chlorofluorocarbons", "Hydro chlorofluorocarbons", "Carbon tetrachloride", "Halons"], 2,
   "HCFCs, the transitional CFC substitutes, have ODPs of about 0.01-0.1, far below CFCs (about 1), carbon tetrachloride (about 1.1) and halons (3-10).")
Q1(39, PDE, "Potential regions of geothermal sites are:\nChoose the correct answer from the options given below:",
   ["A, B and C only", "B, C and D only", "A, B and D only", "A, D and E only"], 3,
   "Geothermal potential lies along tectonically active zones - the circum-Pacific belt, the Himalayan region and subduction zones - not deltas or the Rann of Kachchh.",
   items=L("Circum pacific belt", "Himalayan Region", "Delta", "Subduction zones", "Rann of Kachchh"))
Q1(40, PDE, "International Solar Alliance (ISA) has its head quarter in:", ["United States", "Switzerland", "India", "France"], 3,
   "The ISA, launched by India and France at COP21 (2015), is headquartered in Gurugram, India.")
Q1(41, HE, "National Council for Vocational Education and Training (NCVET), an overarching skills regulator, was notified in the year:",
   ["2018", "2015", "1956", "1961"], 1,
   "NCVET was notified by the Government of India on 5 December 2018 by merging NCVT and NSDA.")
Q1(42, HE, "Which of the following are the ancient Indian texts on Astronomy?\nChoose the most appropriate answer from the options given below:",
   ["A, B and C only", "B and C only", "A, B, C and D", "A, B and D only"], 2,
   "Siddhanta Shiromani (Bhaskara II) and Surya Siddhanta are astronomical texts; the Samkhyakarika is philosophy and the Grihya Sutras deal with domestic rites.",
   items=L("Sāṇkhyakārikā", "Siddhānta Siromaṇi", "Sūrja Siddhānta", "Gṛihya Sūtras"))
Q1(43, TA, "Which of the following are the characteristics of conventional learning?\nChoose the correct answer from the options given below:",
   ["C, D and E only", "B, D and E only", "A, D and E only", "A, B and D only"], 2,
   "Conventional learning is teacher-centred, follows a prescribed curriculum and requires regular attendance; it is not learner-oriented and is not especially cost-effective.",
   items=L("Cost-effective", "Teacher-centered learning", "Learner oriented", "Prescribed curriculum", "Require regular attendance."))
Q1(44, TA, "Higher order thinking skills can be promoted through:", ["Rote learning", "Active learning", "Passive learning", "Tutorials"], 2,
   "Active learning engages students in analysis, evaluation and creation, which are higher-order thinking skills; rote and passive learning do not.")
Q1(45, HE, "Who among the following was the Governor-General and the Viceroy who passed the acts of incorporation in January 1857, which provided for the establishment of universities at Calcutta, Bombay and Madras?",
   ["Lord Curzon", "Lord Dalhousie", "Lord Lansdowne", "Lord Canning"], 4,
   "The universities of Calcutta, Bombay and Madras were incorporated in 1857 under Lord Canning, Governor-General and (from 1858) the first Viceroy.")
GROUPS1["g2"] = {"title": "Read the following passage and answer the questions.",
                 "text": ("The progress of salt march can also be traced from another source: The American news magazine Time. This, to "
                          "begin with, wrote with disdain of Gandhi's \"Spindly frame\" and his \"spidery loins\". In its first report, Time "
                          "was deeply skeptical of the marchers reaching their destination. It claimed that Gandhi \"sank to the ground\" at "
                          "the end of the second day's walking; the magazine did not believe that \"the emaciated saint would be physically "
                          "able to much further\". Within a week, it had changed its mind. The massive popular following that the march had "
                          "gathered, wrote Time, had made the British rulers \"desperately anxious\". Gandhi himself they now saluted as a "
                          "\"saint\" and a \"statesman who was using \"Christian acts as a weapon against men with Christian beliefs\". The salt "
                          "march was notable for at least three reasons. First, it brought Gandhi to world attention, with the march being "
                          "widely covered by the European and American press. Second, it was the first nationalist activity in which women "
                          "participated in large numbers. The socialist Kamaladevi Chattopadhyay had persuaded Gandhi not to restrict the "
                          "protests to men alone. Kamaladevi was herself one of numerous women who courted arrest by breaking the salt or "
                          "liquor laws. Third, and perhaps, the most significant, it was the salt march that forced upon the British the "
                          "realization that their raj may not last for ever and that they would have to devolve some powers to Indians.")}
Q1(46, CO, "What was the initial response of western press to Ghandhiji's salt march ?",
   ["Skeptical", "Appreciative", "Deceptive", "Neutral"], 1,
   "In its first report Time was deeply skeptical of the marchers reaching their destination.", group="g2")
Q1(47, CO, "How did Time magazine describe Gandhi's salt march in its first report ?",
   ["People would reject the march.", "He would not be able to complete it.", "The British supported the march.",
    "Gandhiji had the physical strength to lead the march."], 2,
   "Time's first report doubted the marchers would reach their destination and that the emaciated saint could go much further.", group="g2")
Q1(48, CO, "What was the first effect of the salt March ?",
   ["People were confused.", "Gandhi's followers were reluctant.", "Gandhi was able to garner world attention",
    "Gandhiji's faith in Christianity got reinforced."], 3,
   "First, it brought Gandhi to world attention, with the march widely covered by the European and American press.", group="g2")
Q1(49, CO, "The salt march was the first nationalist movement to attract/incur",
   ["The attention of American press", "comments by the European press", "The wrath of the British Government",
    "A large number of women participants"], 4,
   "Second, it was the first nationalist activity in which women participated in large numbers.", group="g2")
Q1(50, CO, "According to the passage, the most significant outcome of the salt march was that",
   ["The British were able to nullify the effects of the movement.", "Gandhiji could not achieve his aim of breaking the salt law.",
    "The British realized the need for devolution of power with Indians.", "The salt march ended as a mere local movement of tokenism."], 3,
   "Most significant: the march forced on the British the realisation that their raj may not last for ever and that they would have to devolve some powers to Indians.", group="g2")
