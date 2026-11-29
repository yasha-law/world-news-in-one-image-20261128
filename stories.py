# News data for THE WORLD LEDGER — 28 November 2026 (UTC).
#
# Every story below was first reported on 28 November 2026 (UTC day) by the
# outlet named in its "source" field. Headlines, figures and quotes come
# only from the verified source list in BUILD_LOG.md; nothing is invented.
# Four items from the 40-item verified list were cut (see CUT below):
#   the Yaogan-50 04 satellite (launched 27 Nov 21:05, not a 28 Nov event),
#   the Kim Jong Un visit "signs" (speculation, no confirmed event),
#   the Russian air-show charter arrival (minor logistics),
#   the warm-up forecast (a forecast for next week, not 28 Nov news).
#
# Fields per story:
#   n       display number on the page (1..36) and on the map pin
#   region  one of: WORLD, EUROPE, AMERICAS, ASIA, CHINA, TECH, MONEY, SPORT
#   kicker  short section label shown above the headline
#   head    headline, title case here; the renderer uppercases it
#   deck    2-4 sentence summary (features and brief cards only)
#   line    one-line version for the numbered list
#   source  outlet that first reported it on 28 Nov 2026
#   lat/lon approximate place of the story, for the map pin
#   scene   keyword the renderer uses to pick a drawn illustration

DATE_LABEL = "SATURDAY, 28 NOVEMBER 2026"
EDITION = "THE WORLD LEDGER"
TAGLINE = "36 STORIES FROM ONE DAY, ON ONE PAGE"

STATS = [
    ("36", "STORIES IN THIS ISSUE"),
    ("1,200+", "DRONES RUSSIA SAYS IT DOWNED"),
    ("10", "PUPILS KILLED IN KUNAR BLAST"),
    ("34", "DEAD IN ECUADOR FLOODS"),
    ("29", "SEATS WON UNOPPOSED IN SARAWAK"),
    ("175bn", "YUAN IN DEALS AT SHENZHEN FAIR"),
]

# Approximate UTC times of first reports. All are marked approximate on the
# page; the hour is the best reading of the first report's timestamp.
TIMELINE = [
    ("00:30", 22, "Sarawak: GPS wins 29 seats"),
    ("03:00", 8, "Russia: 1,200+ drones downed"),
    ("05:00", 35, "NZ on top at stumps"),
    ("07:00", 4, "Uganda Ebola vaccine trial"),
    ("08:00", 19, "Taiwan polls close"),
    ("10:00", 13, "Depardieu to stand trial"),
    ("14:00", 34, "Bezzecchi takes pole"),
    ("17:00", 10, "France marches"),
]

CUT = [
    ("SATELLITE YAOGAN-50 04", "Launched 27 Nov 21:05 — a 27 Nov event, not 28 Nov."),
    ("KIM JONG UN 'VISIT SIGNS'", "Only 'signs being watched' — no confirmed event."),
    ("RUSSIAN AIR-SHOW CHARTER", "A cargo flight landing in Zhuhai — minor logistics."),
    ("WARM-UP FORECAST", "Next week's weather outlook — a forecast, not 28 Nov news."),
]

SOURCES_LINE = (
    "Sources: BBC · CNA · Al Jazeera · France 24 · SCMP · CGTN · CNBC · "
    "DW · NPR · Chinanews — all first reported 28 Nov 2026 (UTC)."
)

STORIES = [
    {
        "n": 1, "region": "ASIA", "kicker": "AFGHANISTAN",
        "head": "Blast near school kills 10 pupils in Kunar",
        "deck": "Ten pupils are killed and 100+ people hurt by a blast "
                "near a school in Kunar province. The interior ministry "
                "blames negligence at a nearby explosives store.",
        "line": "Blast near a Kunar school kills 10 pupils, hurts 100+",
        "source": "BBC", "lat": 35.0, "lon": 71.0, "scene": "blast",
    },
    {
        "n": 2, "region": "ASIA", "kicker": "GAZA",
        "head": "Strike on Gaza clinic kills two MSF staff",
        "deck": "Israeli strike hits a Gaza clinic, killing two MSF staff. "
                "Israel cites a Hamas target; WHO condemns it.",
        "line": "Israeli strike on Gaza clinic kills two MSF staff",
        "source": "BBC", "lat": 31.5, "lon": 34.45, "scene": "clinic",
    },
    {
        "n": 3, "region": "ASIA", "kicker": "RIYADH — SANA'A",
        "head": "Saudi Arabia and the Houthis trade fire on capitals",
        "deck": "Saudi Arabia says it intercepted a cruise missile bound "
                "for Riyadh, while Houthi media report Saudi air strikes "
                "on Yemen — a sharp exchange between the two capitals.",
        "line": "Saudi Arabia and Houthis strike at each other's capitals",
        "source": "CNA / Reuters", "lat": 24.7, "lon": 46.7, "scene": "skyline",
    },
    {
        "n": 4, "region": "WORLD", "kicker": "HEALTH",
        "head": "Uganda starts Africa's first mRNA Ebola vaccine trial",
        "deck": "",
        "line": "Uganda starts Africa's first mRNA Ebola vaccine trial",
        "source": "Al Jazeera", "lat": 0.3, "lon": 32.6, "scene": "vaccine",
    },
    {
        "n": 5, "region": "AMERICAS", "kicker": "PERU",
        "head": "Army helicopter crashes on rescue mission; 8 dead",
        "deck": "",
        "line": "Peru army helicopter crashes on rescue flight; 8 dead",
        "source": "BBC", "lat": -9.0, "lon": -75.0, "scene": "helicopter",
    },
    {
        "n": 6, "region": "AMERICAS", "kicker": "FLOODS",
        "head": "El Niño rains flood cities in Peru and Ecuador",
        "deck": "El Niño rains flood Peru and Ecuador: 2,000 homes hit in "
                "Piura; 47,000 affected, 34 dead in Ecuador.",
        "line": "El Niño floods hit Peru and Ecuador; 34 dead in Ecuador",
        "source": "Al Jazeera", "lat": -5.2, "lon": -80.6, "scene": "flood",
    },
    {
        "n": 7, "region": "WORLD", "kicker": "UNITED NATIONS",
        "head": "UN rapporteur freed after Costa Rica court ruling",
        "deck": "",
        "line": "UN's Albanese leaves Costa Rica airport after court ruling",
        "source": "Al Jazeera", "lat": 9.9, "lon": -84.1, "scene": "court",
    },
    {
        "n": 8, "region": "EUROPE", "kicker": "UKRAINE WAR",
        "head": "Russia says 1,200+ drones downed overnight",
        "deck": "Russia claims 1,200+ drones downed overnight; Kyiv says "
                "Russian drones killed 1 and hurt 5.",
        "line": "Russia says 1,200+ Ukrainian drones downed overnight",
        "source": "CNA / Reuters", "lat": 55.75, "lon": 37.6, "scene": "drones",
    },
    {
        "n": 9, "region": "EUROPE", "kicker": "UKRAINE WAR",
        "head": "Ukraine downs Russian jet drone with a laser",
        "deck": "Brave1 confirms the first laser kill of a Russian jet "
                "drone, but says the weapon is still experimental.",
        "line": "Ukraine downs Russian jet drone with a laser, a first",
        "source": "France 24", "lat": 50.45, "lon": 30.5, "scene": "laser",
    },
    {
        "n": 10, "region": "EUROPE", "kicker": "FRANCE",
        "head": "France marches against violence towards women",
        "deck": "",
        "line": "France holds nationwide marches against violence to women",
        "source": "France 24", "lat": 48.85, "lon": 2.35, "scene": "march",
    },
    {
        "n": 11, "region": "EUROPE", "kicker": "SPAIN",
        "head": "Spain decides: two visions collide on election eve",
        "deck": "",
        "line": "Spain's election eve: Sánchez seeks re-election; PP, Vox lead",
        "source": "Al Jazeera", "lat": 40.4, "lon": -3.7, "scene": "vote",
    },
    {
        "n": 12, "region": "EUROPE", "kicker": "TURKEY",
        "head": "Opposition TV boss says his station has been 'destroyed'",
        "deck": "",
        "line": "Halk TV boss says officials 'destroyed' the opposition channel",
        "source": "BBC", "lat": 41.0, "lon": 28.97, "scene": "tv",
    },
    {
        "n": 13, "region": "EUROPE", "kicker": "FRANCE",
        "head": "Depardieu to stand trial on rape charges",
        "deck": "Depardieu to stand trial on rape charges; Charlotte "
                "Arnould alleges a 2018 assault in Paris. He denies it.",
        "line": "Depardieu ordered to stand trial on rape charges",
        "source": "CNA", "lat": 48.9, "lon": 2.4, "scene": "court",
    },
    {
        "n": 14, "region": "EUROPE", "kicker": "BRITAIN",
        "head": "UK pensions and benefits services still down after 'cyber incident'",
        "deck": "",
        "line": "UK pensions and benefits services down after 'cyber incident'",
        "source": "BBC", "lat": 51.5, "lon": -0.12, "scene": "outage",
    },
    {
        "n": 15, "region": "EUROPE", "kicker": "BRITAIN",
        "head": "US forces 'repelled drone swarm' at UK airbase",
        "deck": "",
        "line": "US military 'repelled drones' at RAF Lakenheath, FT reports",
        "source": "CNA / Reuters", "lat": 52.4, "lon": 0.55, "scene": "drones",
    },
    {
        "n": 16, "region": "AMERICAS", "kicker": "UNITED STATES",
        "head": "Two American jets clip wings at Reagan airport",
        "deck": "Two American jets clip wings while taxiing at Reagan "
                "airport. No one hurt; the FAA will investigate.",
        "line": "Two American jets clip wings while taxiing at Reagan airport",
        "source": "BBC", "lat": 38.85, "lon": -77.04, "scene": "planes",
    },
    {
        "n": 17, "region": "AMERICAS", "kicker": "UNITED STATES",
        "head": "US military cloud 'Cloud One' reportedly hacked",
        "deck": "",
        "line": "US military cloud 'Cloud One' reportedly hacked, Pentagon vague",
        "source": "France 24", "lat": 38.87, "lon": -77.0, "scene": "cloud",
    },
    {
        "n": 18, "region": "AMERICAS", "kicker": "UNITED STATES",
        "head": "New Democratic attorneys general 'could reshape US justice'",
        "deck": "",
        "line": "New Democratic AGs 'could reshape' US justice, NPR reports",
        "source": "NPR", "lat": 31.0, "lon": -100.0, "scene": "court",
    },
    {
        "n": 19, "region": "ASIA", "kicker": "TAIWAN",
        "head": "Chiang holds Taipei as DPP challenger concedes",
        "deck": "Taipei stays with the KMT as Wayne Chiang fends off a "
                "fierce DPP challenge; Puma Shen concedes. In Kaohsiung, "
                "the DPP holds its southern stronghold.",
        "line": "KMT's Chiang holds Taipei; DPP challenger concedes",
        "source": "SCMP", "lat": 25.03, "lon": 121.56, "scene": "vote",
    },
    {
        "n": 20, "region": "ASIA", "kicker": "TAIWAN",
        "head": "DPP holds Kaohsiung as KMT falls short",
        "deck": "",
        "line": "DPP's Lai Jui-lung wins Kaohsiung; KMT challenger falls short",
        "source": "SCMP", "lat": 22.63, "lon": 120.3, "scene": "vote",
    },
    {
        "n": 21, "region": "ASIA", "kicker": "INDIA",
        "head": "India widens bottled-water crackdown; another Bisleri sample fails",
        "deck": "",
        "line": "Another Bisleri sample found with bacteria in India crackdown",
        "source": "CNA / Reuters", "lat": 19.07, "lon": 72.87, "scene": "bottle",
    },
    {
        "n": 22, "region": "ASIA", "kicker": "MALAYSIA",
        "head": "Sarawak ruling coalition wins 29 seats unopposed",
        "deck": "",
        "line": "Sarawak's GPS wins record 29 seats unopposed on nomination day",
        "source": "CNA", "lat": 1.55, "lon": 110.35, "scene": "vote",
    },
    {
        "n": 23, "region": "CHINA", "kicker": "PANDA DIPLOMACY",
        "head": "Giant panda Ran Ran leaves for Belgium",
        "deck": "Panda Ran Ran leaves for Belgium's Pairi Daiza under a "
                "China–Belgium conservation research programme.",
        "line": "Giant panda Ran Ran departs for Belgium's Pairi Daiza",
        "source": "CGTN", "lat": 30.6, "lon": 104.06, "scene": "panda",
    },
    {
        "n": 24, "region": "CHINA", "kicker": "ZHUHAI AIRSHOW",
        "head": "J-35A stealth jet lands for Zhuhai debut",
        "deck": "",
        "line": "J-35A stealth jet arrives in Zhuhai for first static display",
        "source": "SCMP", "lat": 22.27, "lon": 113.57, "scene": "jet",
    },
    {
        "n": 25, "region": "CHINA", "kicker": "SHENZHEN",
        "head": "Shenzhen hi-tech fair closes with ¥175bn in intended deals",
        "deck": "",
        "line": "Shenzhen hi-tech fair closes; intended deals top ¥175bn",
        "source": "Chinanews", "lat": 22.54, "lon": 114.06, "scene": "fair",
    },
    {
        "n": 26, "region": "CHINA", "kicker": "DALIAN",
        "head": "China names and delivers LNG carrier 'Hai Xie' in Dalian",
        "deck": "",
        "line": "Second-generation LNG carrier 'Hai Xie' named in Dalian",
        "source": "Chinanews", "lat": 38.9, "lon": 121.6, "scene": "ship",
    },
    {
        "n": 27, "region": "CHINA", "kicker": "HONG KONG",
        "head": "Hong Kong construction app hacked; 500,000 workers' data at risk",
        "deck": "",
        "line": "HK construction app hacked; ~500,000 workers' data at risk",
        "source": "SCMP", "lat": 22.32, "lon": 114.2, "scene": "outage",
    },
    {
        "n": 28, "region": "CHINA", "kicker": "HONG KONG",
        "head": "Scaffolding fire forces 200 from Hong Kong industrial block",
        "deck": "",
        "line": "Scaffolding fire in Tuen Mun forces about 200 to evacuate",
        "source": "SCMP", "lat": 22.39, "lon": 113.97, "scene": "fire",
    },
    {
        "n": 29, "region": "TECH", "kicker": "SILICON VALLEY",
        "head": "OpenAI countersues Apple over trade secrets",
        "deck": "OpenAI countersues Apple, saying Apple obtained its trade "
                "secrets through a former employee.",
        "line": "OpenAI countersues Apple, alleging trade-secret theft",
        "source": "BBC", "lat": 37.4, "lon": -122.08, "scene": "court",
    },
    {
        "n": 30, "region": "TECH", "kicker": "SPACE",
        "head": "Musk: Google wants more compute from SpaceX",
        "deck": "",
        "line": "Musk says Google wants to rent more compute from SpaceX",
        "source": "CNA / Reuters", "lat": 25.99, "lon": -97.16, "scene": "rocket",
    },
    {
        "n": 31, "region": "MONEY", "kicker": "NIGERIA",
        "head": "Dangote pushes refinery IPO that could top $47bn",
        "deck": "Dangote pushes an IPO of his refinery, valued at about "
                "$47bn — possibly Africa's largest listing ever.",
        "line": "Dangote pushes refinery IPO that could top $47bn",
        "source": "CNBC", "lat": 6.52, "lon": 3.37, "scene": "refinery",
    },
    {
        "n": 32, "region": "MONEY", "kicker": "SAUDI ARABIA",
        "head": "Saudi Arabia reins in Vision 2030 spending",
        "deck": "",
        "line": "Saudi Arabia shifts Vision 2030 to 'reasonable cost' spending",
        "source": "CNBC", "lat": 24.6, "lon": 46.6, "scene": "money",
    },
    {
        "n": 33, "region": "MONEY", "kicker": "GERMANY",
        "head": "German job market 'unlikely to recover before summer'",
        "deck": "",
        "line": "German jobs chief: market unlikely to recover before summer",
        "source": "DW", "lat": 52.52, "lon": 13.4, "scene": "jobs",
    },
    {
        "n": 34, "region": "SPORT", "kicker": "MOTOGP",
        "head": "Bezzecchi smashes lap record for Valencia pole",
        "deck": "Bezzecchi breaks the lap record for Valencia pole. "
                "Retiring Marc Márquez misses pole in his farewell race.",
        "line": "Bezzecchi breaks lap record for Valencia pole",
        "source": "CNA / Reuters", "lat": 39.47, "lon": -0.38, "scene": "bike",
    },
    {
        "n": 35, "region": "SPORT", "kicker": "CRICKET",
        "head": "New Zealand on top after day two in Christchurch",
        "deck": "",
        "line": "New Zealand on top after day two; India 116 for 6",
        "source": "Al Jazeera", "lat": -43.53, "lon": 172.64, "scene": "cricket",
    },
    {
        "n": 36, "region": "SPORT", "kicker": "WRESTLING",
        "head": "WWE star Bronson Reed dies, aged 38",
        "deck": "",
        "line": "WWE wrestler Bronson Reed dies, aged 38",
        "source": "BBC", "lat": -31.95, "lon": 115.86, "scene": "wrestling",
    },
]

FEATURES = [1, 3, 19]
BRIEFS = [2, 6, 8, 9, 13, 16, 23, 29, 31, 34]

REGION_COLORS = {
    "WORLD": (122, 90, 40),
    "EUROPE": (38, 70, 130),
    "AMERICAS": (140, 40, 40),
    "ASIA": (30, 110, 80),
    "CHINA": (170, 60, 30),
    "TECH": (80, 60, 130),
    "MONEY": (120, 95, 20),
    "SPORT": (20, 100, 120),
}
