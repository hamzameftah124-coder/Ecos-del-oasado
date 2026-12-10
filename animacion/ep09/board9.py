# storyboard: one list of shots per paragraph. S(scene, at=wordkey, **params)
from lib9 import CITIES, MONGOL, SILK
def S(sc, at=None, **p): return dict(sc=sc, at=at, p=p)
def T(key, txt, st="tag", x=960, y=150, size=56): return (key, txt, st, x, y, size)

ROUTE_EAST = [(35.3, 44.9), (32.5, 43.6), (29.6, 41.6), (28.9, 41.0), (27.0, 40.6), (26.3, 40.1), (25.4, 38.6), (24.6, 37.0), (22.8, 36.1), (20.5, 36.8), (17.8, 37.6), (15.75, 38.15)]
R_CAF_CON = [(35.4, 45.0), (32.0, 43.5), (29.6, 41.6), (28.98, 41.0)]
R_CON_MES = [(28.98, 41.0), (26.3, 40.1), (25.4, 38.6), (24.6, 37.0), (22.8, 36.1), (20.5, 36.8), (17.8, 37.6), (15.6, 38.2)]
R_MES_GEN = [(15.6, 38.3), (14.5, 39.5), (11.5, 41.5), (10.0, 43.0), (8.93, 44.3)]
R_MES_MAR = [(15.5, 38.3), (12.0, 39.0), (8.5, 40.5), (6.5, 42.5), (5.37, 43.2)]
R_MES_VEN = [(15.7, 38.0), (17.5, 39.5), (18.5, 40.2), (16.0, 42.0), (13.5, 44.5), (12.4, 45.3)]
EU_BOX = (-12, 46, 35.5, 64)
ORIG = [(15.55, 38.19, 0), (28.98, 41.0, 1), (5.37, 43.3, 3), (8.93, 44.4, 3)]
PLG = lambda x, **k: dict(dict(x=x, kind="plague", seed=0, face=-1, y=1100), **k)

PARAS = [
 # 0 hook arrival
 [S("map", m="eu", cam=[(30, 40, 40), (16, 38.5, 14)], camdur=6, title=("OCTOBER", "1347"),
    els=[("label", "THE EAST", (35.3, 46.2), "Twelve"), ("route", ROUTE_EAST, "Twelve", "Messina+0.3", {"icon": "ship", "dash": True, "color": "#111111", "w": 9}),
         ("dot", "Messina", "Messina", {"tcol": "#111111", "size": 56}), ("label", "SICILY", (14.0, 37.3), "Sicily", {"size": 44})]),
  S("port", at="people", pops=[("silk", "SILK", "tag", 600, 200, 56), ("spices", "SPICES", "tag", 960, 200, 56), ("news", "NEWS FROM THE EAST", "tag", 1380, 200, 56)])],
 # 1 deck
 [S("deck", cough_t="coughing", pops=[("dead", "MOST OF THEM: DEAD", "title", 960, 170, 80), ("black", "BLACK SWELLINGS", "red", 1480, 330, 54), ("fever", "FEVER", "tag", 1480, 460, 54), ("coughing", "COUGHING", "tag", 1480, 590, 54)])],
 # 2 storm + spread
 [S("storm", flash_t="late", rats_t="Something", pops=[("leave", "\"LEAVE!\"", "title", 960, 170, 96), ("late", "TOO LATE", "redtitle", 960, 170, 110)]),
  S("map", at="And", m="eu", cam=[(15.5, 38.5, 16), (16, 48, 55)], camdur=1.8, year=(1347, 1352, "And", "Europe"),
    els=[("spread", ORIG, EU_BOX, "next", "Europe"), ("dot", "Messina", "And", {"text": ""})], pops=[("one", "1 IN 3 PEOPLE DIED", "red", 1450, 890, 60)])],
 # 3 title
 [S("big", lines=[("THE BLACK DEATH", "Black", 140, "#E02424"), ("WHERE IT CAME FROM", "Where", 70, "#ffffff"), ("HOW IT TRAVELLED", "travelled", 70, "#ffffff"), ("HOW IT CHANGED HISTORY", "changed", 70, "#ffffff")], y0=330, dy=170)],
 # 4 world -> central asia
 [S("map", m="world", cam=[(30, 25, 330), (75, 42, 45)], camdur=7, els=[("label", "EUROPE", (12, 52), 0.3), ("label", "CENTRAL ASIA", (68, 48), "Central"),
    ("dot", "Kyrgyzstan", "Kyrgyzstan", {"pos": (75.3, 42.8), "text": "KYRGYZSTAN"})])],
 # 5 gravestones + DNA
 [S("mountains", pops=[("2022", "2022: SCIENTISTS", "tag", 960, 140, 54), ("1338", "BURIED IN 1338-1339", "tag", 960, 260, 54), ("pestilence", "\"PESTILENCE\"", "red", 960, 380, 60)]),
  S("big", at="inside", lines=[("INSIDE THEIR TEETH:", "inside", 70, "#ffffff"), ("YERSINIA PESTIS", "Yersinia", 120, "#E02424"), ("= THE PLAGUE", "plague", 80, "#ffffff")], y0=300, dy=190, icons="dna", ic_t="DNA")],
 # 6 marmots/fleas -> crossroads
 [S("cycle", marmot=True, title="WHERE IT LIVED", keys=["marmots", "fleas", 1e9, "fleas+0.6"]),
  S("map", at="But", m="asia", cam=[(75, 42, 40), (70, 42, 80)], els=[("dot", "Kyrgyzstan", "But", {"pos": (75.3, 42.8), "text": "MOUNTAINS"}), ("route", SILK, "busiest", "world+0.8", {"w": 12, "color": "#111111", "head": 0})])],
 # 7 silk road
 [S("map", m="asia", cam=[(70, 40, 120), (60, 42, 95)], els=[("label", "CHINA", (104, 33), 0.5), ("label", "BLACK SEA", (34, 43.2), "Black", {"size": 44}), ("label", "MEDITERRANEAN", (27, 34.5), "Mediterranean", {"size": 44}),
    ("route", SILK, "Silk", "Mediterranean", {"w": 12, "color": "#111111", "head": 34, "icon": "camel"})],
    pops=[("silk", "SILK", "tag", 360, 900, 50), ("spices", "SPICES", "tag", 620, 900, 50), ("furs", "FURS", "tag", 840, 900, 50), ("rats", "+ RATS", "red", 1100, 900, 50), ("fleas", "+ FLEAS", "red", 1360, 900, 50)])],
 # 8 mongols
 [S("map", m="asia", cam=[(70, 42, 110)], els=[("route", SILK, 0, 0.1, {"w": 12, "color": "#111111", "head": 0}), ("region", MONGOL, "Mongols", "#ffc93a", "MONGOL EMPIRE"),
    ("route", SILK, "plague", "caravan#2", {"w": 16, "color": "#E02424", "head": 40})], pops=[("largest", "LARGEST EMPIRE IN HISTORY", "tag", 960, 150, 54), ("safe", "SAFE ROADS = FAST TRADE", "tag", 960, 270, 50)])],
 # 9 caffa
 [S("map", m="eu", cam=[(34, 45, 12), (22, 44, 34)], camdur=9, els=[("dot", "Caffa", "Caffa"), ("label", "CRIMEA", (34.2, 46.2), "Crimea", {"size": 40}), ("label", "BLACK SEA", (34, 43.3), "Black", {"size": 40}),
    ("dot", "Genoa", "Genoa"), ("route", [CITIES["Genoa"], CITIES["Caffa"]], "merchants", "Genoa+1.2", {"curve": 0.2, "dash": True, "color": "#111111", "w": 7})], year=(1346, 1346, 0, 1))],
 # 10 mongol camp
 [S("camp", sick_t="plague", pops=[("Mongol", "MONGOL ARMY", "tag", 500, 150, 54), ("Caffa", "CAFFA", "tag", 1500, 150, 54), ("thousands", "THOUSANDS DIE", "red", 760, 280, 54)])],
 # 11 trebuchet
 [S("trebuchet", pops=[("Gabriele", "GABRIELE DE MUSSIS", "tag", 960, 140, 50), ("catapults", "BODIES OVER THE WALLS?", "red", 960, 260, 54)]),
  S("trebuchet", at="Historians", zoom=(1.25, 1.35, 1300, 600), pops=[("Historians", "TRUE? HISTORIANS DISAGREE", "tag", 960, 140, 50), ("rats", "OR... RATS?", "tag", 960, 260, 54), ("inside", "THE PLAGUE GOT INSIDE", "red", 960, 380, 58)])],
 # 12 ships leave caffa
 [S("map", m="eu", cam=[(33, 44, 14), (31, 43, 18)], els=[("ring", "Caffa", 0), ("dot", "Caffa", 0), ("ships_out", "Caffa", "escaped", [CITIES["Constantinople"], (31.0, 43.6), (37.5, 44.3)])],
    pops=[("knowing", "WITHOUT KNOWING IT...", "title", 960, 160, 70)])],
 # 13 ships of death
 [S("map", m="eu", cam=[(28, 41, 18), (13, 41, 30)], camdur=10, els=[("route", R_CAF_CON, 0.2, "Constantinople", {"dash": True, "color": "#111111", "w": 8, "icon": "ship"}),
    ("route", R_CON_MES, "Then", "Sicily+0.5", {"dash": True, "color": "#111111", "w": 8, "icon": "ship"}),
    ("route", R_MES_GEN, "Genoa", "Genoa+1", {"dash": True, "color": "#111111", "w": 8}), ("route", R_MES_VEN, "Venice", "Venice+1.2", {"dash": True, "color": "#111111", "w": 8}),
    ("route", R_MES_MAR, "Marseille", "Marseille+1", {"dash": True, "color": "#111111", "w": 8}),
    ("ports", [("Caffa", 0), ("Constantinople", "Constantinople"), ("Messina", "Sicily"), ("Genoa", "Genoa+1"), ("Venice", "Venice+1.2"), ("Marseille", "Marseille+1")])])],
 # 14 end of 1347
 [S("big", lines=[("END OF 1347", 0.1, 120, "#E02424"), ("ITALY  ·  GREECE", "Italy", 80, "#ffffff"), ("EGYPT  ·  SOUTH OF FRANCE", "Egypt", 80, "#ffffff")], y0=360, dy=200)],
 # 15 spread by years
 [S("map", m="eu", cam=[(14, 47, 58)], year=(1348, 1351, 0, "Russia"),
    els=[("spread", ORIG, EU_BOX, -4, "Russia+0.5"), ("dot", "Barcelona", "Spain", {"text": "SPAIN", "color": "#111111"}), ("dot", "Paris", "Paris", {"color": "#111111"}), ("dot", "London", "England", {"text": "ENGLAND", "color": "#111111"}),
         ("dot", "Hamburg", "Germany", {"text": "GERMANY", "color": "#111111"}), ("dot", "Bergen", "Bergen", {"text": "BERGEN", "color": "#111111"}), ("dot", "Moscow", "Russia", {"text": "RUSSIA", "color": "#111111"})],
    pops=[("four", "IN ABOUT 4 YEARS", "red", 1450, 890, 56)])],
 # 16 chain
 [S("cycle", title="A DEADLY CHAIN", keys=["Rat", "flea", "human", "human+0.5"])],
 # 17 chain animated
 [S("cycle", title="A DEADLY CHAIN", keys=[0, 0, 0, 0.1], loop=True, pops=[("killed", "THE RAT DIES", "red", 480, 790, 50), ("jumped", "FLEAS JUMP TO A PERSON", "red", 1440, 790, 46)])],
 # 18 dirty city
 [S("dirty", pops=[("single", "1 BITE WAS ENOUGH", "red", 960, 150, 64), ("rubbish", "RUBBISH", "tag", 500, 290, 50), ("animals", "ANIMALS", "tag", 960, 290, 50), ("washing", "NO WASHING", "tag", 1420, 290, 50)])],
 # 19 three forms
 [S("forms", keys=["bubonic", "septicaemic", "pneumonic"])],
 # 20 brothers arrive
 [S("rome", chars=[dict(who="J", x=1050, expr="shock"), dict(who="L", x=1200, expr="scared", face=-1)], glow=1110, fx=[], pops=[(0.0, "MEANWHILE...", "title", 960, 170, 90)]),
  S("rome", at="And#2", chars=[dict(who="J", x=1050, expr="scared"), dict(who="L", x=1200, expr="scared")], fx=[("rings", 1500, 300, "#ffe28a")], b0=(1150, 880, 900, 620), b1=(1200, 700, 1600, 900))],
 # 21 cart + doctor
 [S("rome", b0=(700, 900, 900, 600), b1=(800, 860, 1000, 680), chars=[], pops=[("bodies", "A CART OF BODIES", "tag", 960, 150, 54)]),
  S("rome", at="And", b0=(2000, 760, 1000, 700), b1=(2050, 700, 800, 560), ppl=[PLG(2100)], chars=[])],
 # 22 Rome 1656
 [S("rome", chars=[dict(who="J", x=1050, expr="neutral"), dict(who="L", x=1200, expr="whisper", face=-1)], b0=(1130, 900, 820, 560), b1=(1130, 900, 700, 480)),
  S("rome", at="They", chars=[dict(who="J", x=1050, expr="shock"), dict(who="L", x=1200, expr="shock")], pops=[("Rome", "ROME, 1656", "title", 960, 170, 100), ("More", "300+ YEARS LATER", "red", 960, 300, 64)]),
  S("timeline", at="Because", span=3, pops=[("Again", "AGAIN AND AGAIN", "red", 960, 880, 60)])],
 # 23 symptoms
 [S("body", steps=[("flea", "FLEA BITE"), ("Two", "2-6 DAYS LATER"), ("fever", "HIGH FEVER"), ("headaches", "HEADACHES"), ("weakness", "WEAKNESS")], fever_t="fever")],
 # 24 buboes
 [S("body", steps=[("buboes", "BUBOES"), ("egg", "AS BIG AS AN EGG"), ("bubonic", "\"BUBONIC\"")], nodes=[("neck", "neck"), ("armpits", "armpit"), ("groin", "groin")])],
 # 25 dark skin + name
 [S("body", steps=[("dark", "SKIN TURNED DARK"), ("fingers", "FINGERS, TOES, NOSE")], dark_t="dark", nodes=[(0, "neck"), (0, "armpit"), (0, "groin")]),
  S("big", at="Many", lines=[("\"BLACK DEATH\"?", "Black", 110, "#ffffff"), ("THEY SAID:", "called", 60, "#ffffff"), ("\"THE GREAT MORTALITY\"", "great", 90, "#E02424"), ("\"THE PESTILENCE\"", "pestilence", 90, "#E02424")], y0=280, dy=190)],
 # 26 death rates
 [S("big", lines=[("BUBONIC", "bubonic", 80, "#ffffff"), ("~50% DIED IN A WEEK", "half", 90, "#E02424"), ("PNEUMONIC", "pneumonic", 80, "#ffffff"), ("~100% · SOMETIMES IN 1 DAY", "almost", 90, "#E02424")], y0=280, dy=190)],
 # 27 nobody knew
 [S("scholar", pops=[("bacteria", "NO ONE KNEW BACTERIA EXISTED", "tag", 960, 150, 54)])],
 # 28 planets
 [S("scholar", robe="#2a3a6a", pops=[("University", "UNIVERSITY OF PARIS, 1348", "tag", 960, 150, 54), ("king", "REPORT FOR THE KING", "tag", 960, 270, 50)]),
  S("planets", at="planets", p_t=["Saturn", "Jupiter", "Mars"], line_t="lined", poison_t="poisoned", pops=[("1345", "1345", "title", 960, 150, 90), ("poisoned", "\"POISONED AIR\"", "red", 960, 860, 64)])],
 # 29 causes
 [S("causes", keys=[0.2, "miasma", "punishment"], x_t="punishment+1.6", pops=[("flowers", "CARRY FLOWERS + HERBS", "tag", 960, 900, 50)])],
 # 30 remedies
 [S("apothecary", pops=[("cut", "BLOODLETTING", "red", 960, 150, 56), ("vinegar", "DRINK VINEGAR", "tag", 960, 270, 50), ("onions", "ONIONS ON THE SWELLINGS", "tag", 960, 390, 50)])],
 # 31 pope
 [S("pope", fire_t="fires", pops=[("Clement", "POPE CLEMENT VI", "tag", 960, 150, 54), ("Avignon", "AVIGNON, FRANCE", "tag", 960, 270, 50)]),
  S("pope", at="sounds", fire_t=0, zoom=(1.2, 1.3, 960, 700), pops=[("fleas", "FLEAS HATE HEAT", "red", 960, 150, 60), ("survived", "HE SURVIVED", "tag", 960, 280, 60)])],
 # 32 collapse map
 [S("map", m="eu", cam=[(8, 47, 30), (6, 48, 34)], els=[("spread", ORIG, EU_BOX, -3, -2.9), ("dot", "Florence", "Florence", {"text": "FLORENCE: -50%", "color": "#111111", "size": 60}),
    ("dot", "Paris", "Paris", {"text": "PARIS: -1/3", "color": "#111111", "size": 60}), ("dot", "London", "English", {"text": "ENGLAND: EMPTY VILLAGES", "color": "#111111", "size": 60})])],
 # 33 pits
 [S("pit", pops=[("pits", "MASS GRAVES", "red", 960, 150, 60), ("London", "LONDON: BODIES IN ROWS", "tag", 960, 280, 50)])],
 # 34 empty village
 [S("village", pops=[("harvest", "NO ONE TO HARVEST", "tag", 960, 150, 54), ("Ships", "GHOST SHIPS", "tag", 960, 270, 54)])],
 # 35 flagellants
 [S("procession", pops=[("flagellants", "THE FLAGELLANTS", "tag", 960, 150, 60)])],
 # 36 blame
 [S("smoke", pops=[("blame", "LOOKING FOR SOMEONE TO BLAME", "tag", 960, 140, 50), ("falsely", "FALSELY ACCUSED", "red", 960, 260, 56), ("Strasbourg", "STRASBOURG, 1349", "tag", 960, 380, 50)]),
  S("smoke", at="Even", zoom=(1.2, 1.3, 960, 600), pops=[("Pope", "THE POPE: \"IT IS A LIE\"", "tag", 960, 150, 54), ("violence", "THE VIOLENCE DID NOT STOP", "red", 960, 280, 54)])],
 # 37 toll
 [S("pop", title="EUROPE BY 1351", off_t="killed", num_t="25", num="25 - 50 MILLION DEAD", pops=[("deadliest", "DEADLIEST PANDEMIC IN EUROPE", "red", 960, 300, 0)])],
 # 38 strange part
 [S("harvest", pops=[("better", "LIFE GOT BETTER", "title", 960, 170, 96)])],
 # 39 wages
 [S("wages", keys=["Before", "After"], law_t="1351", fail_t="work")],
 # 40 revolt
 [S("harvest", zoom=(1.15, 1.25, 600, 700), pops=[("leave", "PEASANTS LEAVE THEIR LORDS", "tag", 960, 150, 54)]),
  S("revolt", at="Thirty", pops=[("1381", "1381: PEASANTS' REVOLT", "red", 960, 150, 64)])],
 # 41 renaissance
 [S("renaissance", pops=[("doubt", "DOUBTING THE OLD BOOKS", "tag", 1250, 150, 50), ("Renaissance", "-> THE RENAISSANCE", "red", 1250, 280, 60)])],
 # 42 ragusa
 [S("map", m="eu", cam=[(15, 43, 10), (17.5, 42.3, 6)], els=[("dot", "Dubrovnik", "Ragusa", {"text": "RAGUSA (DUBROVNIK)"}), ("dot", "Venice", 0.2),
    ("route", [(20.2, 40.5), (19.3, 41.6), (18.6, 42.2)], "Ships", "infected", {"icon": "ship", "dash": True, "color": "#111111", "w": 7})],
    year=(1377, 1377, 0, 1), pops=[("thirty", "WAIT 30 DAYS", "red", 1400, 900, 64)])],
 # 43 venice 40 days
 [S("venice", pops=[("forty", "40 DAYS", "redtitle", 960, 180, 120), ("quaranta", "\"QUARANTA GIORNI\"", "tag", 960, 330, 60), ("quarantine", "= QUARANTINE", "red", 960, 470, 70)])],
 # 44 timeline
 [S("timeline", span=6, y300_t="three")],
 # 45 plague doctor
 [S("rome", b0=(2000, 760, 1000, 700), b1=(2080, 760, 760, 540), ppl=[PLG(2100)], chars=[], pops=[("Long", "LONG BLACK COAT", "tag", 500, 300, 50), ("gloves", "LEATHER GLOVES", "tag", 500, 420, 50), ("stick", "A STICK", "tag", 500, 540, 50), ("beak", "BEAK MASK", "red", 500, 660, 56)])],
 # 46 mask diagram
 [S("mask", keys=["herbs", "glass", "famous", "famous+0.5", "famous+1"], pops=[("hundred", "~300 YEARS AFTER THE BLACK DEATH", "red", 1250, 980, 50)])],
 # 47 doctor meets brothers
 [S("rome", b0=(1500, 800, 1500, 900), b1=(1300, 880, 1100, 700), chars=[dict(who="J", x=1000, expr="scared"), dict(who="L", x=1150, expr="scared")], ppl=[PLG(2100, x1=1450)]),
  S("rome", at="Where", b0=(1250, 860, 900, 620), b1=(1250, 860, 800, 560), chars=[dict(who="J", x=1000, expr="scared"), dict(who="L", x=1150, expr="shock")], ppl=[PLG(1450)],
    pops=[("Where", "\"WHERE HAVE YOU BEEN?\"", "tag", 960, 150, 54), ("closed", "\"THE WHOLE STREET IS CLOSED\"", "red", 960, 280, 50)])],
 # 48 red cross house
 [S("room", mode="stand", e1="sad", e2="scared", pops=[("red", "RED CROSS = SICK HOUSE", "tag", 960, 150, 54), ("forty", "40 DAYS INSIDE", "red", 960, 280, 64)])],
 # 49 cliffhanger
 [S("room", mode="lie", cough_t="cough", hammer=True, hammer_t="glow", zoom=(1.0, 1.18, 760, 700))],
 # 50 black
 [S("black", lines=[("IS LEO SICK?", "Is"), ("WHERE WILL THE HAMMER TAKE THEM?", "where")])],
 # 51 today
 [S("map", m="world", cam=[(15, 12, 235), (20, 5, 200)], els=[("world_dots", [("MADAGASCAR", (46.9, -18.9), "Madagascar"), ("DR CONGO", (23.6, -2.9), "Congo"), ("USA", (-106, 35), "United")])],
    pops=[("today", "THE PLAGUE STILL EXISTS", "tag", 960, 150, 56)])],
 # 52 antibiotics
 [S("lab", pops=[("Antibiotics", "ANTIBIOTICS", "redtitle", 960, 180, 110), ("cured", "CURED IN A FEW DAYS", "tag", 960, 330, 60)])],
 # 53 end
 [S("port", end=True, pops=[("Seven", "1347", "redtitle", 960, 200, 140)])],
 # 54 outro
 [S("black", lines=[("WOULD YOU HAVE SURVIVED?", "Would"), ("TELL ME IN THE COMMENTS", "comments"), ("NEXT EPISODE: WHAT HAPPENS TO LEO?", "next")])],
]
