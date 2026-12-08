from story6 import J, L, W, S
def D(n): return S("dayT", nosub=True, day=n, temp="JAPAN · 1600")
def SAM(x, **k): return dict(dict(x=x, kind="samurai", seed=2), **k)
def LORD(x, **k): return dict(dict(x=x, kind="lord", seed=3, face=-1), **k)
def GORO(x, **k): return dict(dict(x=x, kind="goro", seed=5, item="hat"), **k)
def FARM(x, sd=1, **k): return dict(dict(x=x, kind="farmer", seed=sd), **k)
def OAN(x, **k): return dict(dict(x=x, kind="oan", seed=3, face=-1), **k)
def ADAMS(x, **k): return dict(dict(x=x, kind="adams", seed=1, face=-1), **k)
def ASH(x, sd=1, **k): return dict(dict(x=x, kind="ashigaru", seed=sd, item=["gun", "spear"][sd % 2]), **k)
KNEEL = [FARM(500 + k * 170, k, pose="dogeza", face=1) for k in range(5)] + [FARM(2300 + k * 170, k + 5, pose="dogeza") for k in range(4)]
BROS = lambda e1="scared", e2="scared", x=1000, **k: [J(x, expr=e1, **k), L(x + 150, expr=e2, **k)]
R = lambda cam, **p: W("rice", cam, **p)
H = lambda cam, **p: W("house", cam, **p)
V = lambda cam, **p: W("village7", cam, **p)
C = lambda cam, **p: W("castle", cam, **p)
K = lambda cam, **p: W("kitchen", cam, **p)
Y = lambda cam, **p: W("yard", cam, **p)
B = lambda cam, **p: W("battle", cam, **p)
WD = lambda cam, **p: W("woods", cam, **p)
DS = lambda cam, **p: W("desert", cam, **p)
STANDOFF = dict(ppl=KNEEL + [LORD(1720, expr="angry")], chars=[J(1150, pose="crouch", expr="scared"), L(1450, expr="shock")])

PARAS = [
 [R("wide", proc=dict(x=2200, walk=False, n=4), **STANDOFF), R("leader", ppl=[LORD(1720, expr="angry")], chars=[L(1450, expr="shock")]), R("kneel", **STANDOFF), R("bros", chars=[J(1150, pose="crouch", expr="scared"), L(1400, expr="shock", look=(1, -0.5))])],  # 0
 [R("leader", ppl=[LORD(1720, expr="angry")], chars=[L(1450, expr="scared")]), R("leader", ppl=[LORD(1720, expr="angry", hs=(0, 1))], chars=[L(1450, expr="scared")]), R("wide", proc=dict(x=2200, walk=False, n=4), **STANDOFF), R("bros", shake=0.2, chars=[J(1150, pose="crouch", expr="scared"), L(1400, expr="scared")])],  # 1
 [W("tent7", "wide", chars=[J(650, pose="sit", expr="sad"), L(900, pose="sit", face=-1, expr="neutral")])],  # 2
 [W("tent7", "wide", chars=[J(650, pose="sit", expr="worried"), L(900, pose="sit", face=-1, expr="neutral")]), W("tent7", "close", hammer=True, chars=[L(900, pose="sit", face=-1, expr="neutral")]), W("tent7", "close", hammer=True, glow=True, chars=[L(900, pose="sit", face=-1, expr="shock")])],  # 3
 [W("tent7", "wide", quake=1, shake=0.8, chars=[J(650, pose="sit", expr="shock"), L(900, pose="sit", face=-1, expr="shock")]), W("tent7", "wide", shake=0.8, flash=(0, 1), chars=[J(650, pose="sit", expr="shock"), L(900, pose="sit", face=-1, expr="shock")])],  # 4
 [D(1)],
 [R("field", chars=[J(900, pose="lie", y=1000), L(1100, pose="sit", y=1000, expr="shock")]), R("bros", chars=BROS("shock", "worried", 1100)), R("wide", ppl=[FARM(500 + k * 260, k, pose="plant", y=980, face=1) for k in range(6)], chars=BROS("shock", "shock", 1500)), R("field", ppl=[FARM(500 + k * 260, k, pose="plant", y=980, face=1) for k in range(4)])],  # 6
 [R("field", ppl=[FARM(500 + k * 200, k, y=980, expr="scared") for k in range(4)]), R("road", ppl=[FARM(900 + k * 200, k, expr="scared", face=1) for k in range(3)], chars=BROS("worried", "neutral", 1600)), R("wide", ppl=KNEEL, chars=BROS("worried", "neutral", 1500))],  # 7
 [R("wide", proc=dict(x=3600, x1=2400, n=4), ppl=KNEEL, chars=BROS("shock", "shock", 1300)), S("f_armor"), R("road", proc=dict(x=2600, x1=2100, n=3)), R("leader", ppl=[SAM(1720, face=-1)])],  # 8
 [R("road", proc=dict(x=2300, x1=2100, n=3), ppl=KNEEL)],  # 9
 [R("kneel", ppl=KNEEL), R("bros", chars=[J(1150, pose="crouch", expr="scared"), L(1350, expr="neutral")]), R("bros", chars=[J(1150, pose="crouch", expr="scared"), L(1350, expr="happy", look=(1, 0.3))])],  # 10
 [R("wide", proc=dict(x=2400, x1=2200, n=4), **STANDOFF)],  # 11
 [R("leader", ppl=[LORD(1720, expr="angry")], chars=[L(1450, expr="scared")]), S("f_kirisute")],  # 12
 [R("leader", ppl=[LORD(1720, expr="angry", hs=(0.2, 1))], chars=[L(1450, expr="scared")]), R("kneel", ppl=KNEEL + [GORO(1300, x1=1420, expr="scared")], chars=[L(1500, expr="scared")]), R("bros", ppl=[GORO(1250, pose="dogeza", face=1)], chars=[L(1400, pose="crouch", expr="scared")])],  # 13
 [R("leader", ppl=[LORD(1720, expr="angry", hs=(1, 1))]), R("leader", ppl=[LORD(1720, expr="neutral", hs=(1, 0))]), R("wide", proc=dict(x=2200, x1=4200, n=4), ppl=KNEEL)],  # 14
 [R("goro", ppl=[GORO(1350, face=-1, expr="neutral")], chars=BROS("worried", "scared", 1000)), R("goro", ppl=[GORO(1350, face=-1, expr="smile")], chars=BROS("happy", "sad", 1000))],  # 15
 [S("f_daisho"), R("leader", ppl=[SAM(1720, face=-1)]), S("f_daisho")],  # 16
 [V("wide", chars=BROS("neutral", "neutral", 900), ppl=[GORO(700, face=1)]), H("wide"), H("shoes", shoes=True, chars=[L(600, expr="neutral", look=(0, 1))]), S("f_house")],  # 17
 [H("wide", chars=[J(1100, expr="neutral"), L(1900, expr="neutral")]), H("sleep", futon=True, night=True), H("wide")],  # 18
 [H("dinner", dinner=True, ppl=[GORO(1000, pose="sit", face=1, item=None)], chars=[J(1300, pose="sit"), L(1700, pose="sit", face=-1)]), S("f_food"), H("dinner", dinner=True, chars=[L(1700, pose="sit", face=-1, expr="happy")])],  # 19
 [D(2)],
 [V("wide", dawn=True, army=True, ppl=[ASH(1800 + k * 170, k) for k in range(6)]), V("soldiers", army=True, ppl=[ASH(1500 + k * 170, k) for k in range(6)]), V("wide", army=True, ppl=[ASH(1800 + k * 170, k) for k in range(6)], chars=BROS("worried", "scared", 900))],  # 21
 [V("soldiers", army=True, ppl=[ASH(1800 + k * 170, k, face=-1) for k in range(4)] + [GORO(1300, face=1)]), V("bros", chars=BROS("shock", "shock", 1100))],  # 22
 [V("wide", rice=True, ppl=[ASH(1800 + k * 170, k) for k in range(4)], chars=BROS("sad", "sad", 900)), S("f_rice")],  # 23
 [V("bros", chars=BROS("shock", "neutral", 1100)), V("guns", army=True, ppl=[ASH(1900 + k * 150, 0, item="gun", face=1) for k in range(5)])],  # 24
 [S("f_guns"), V("guns", army=True, ppl=[ASH(1900 + k * 150, 0, item="gun", face=1) for k in range(5)])],  # 25
 [C("wide", night=True), C("gate", night=True, chars=BROS("worried", "scared", 1300))],  # 26
 [D(3)],
 [C("wide"), C("gate", ppl=[ASH(1100 + k * 220, k) for k in range(3)] + [SAM(1900)])],  # 28
 [K("wide", chars=[L(1200, expr="neutral")]), K("oan", ppl=[OAN(1700, expr="neutral")], chars=[L(1450, expr="neutral")]), K("oan", ppl=[OAN(1700, expr="smile")], chars=[L(1450, expr="shock")])],  # 29
 [K("oan", ppl=[OAN(1700, expr="smile")], chars=[L(1450, expr="shock", pose="scared")])],  # 30
 [S("f_ohaguro"), K("oan", ppl=[OAN(1700, expr="smile")], chars=[L(1450, expr="worried")])],  # 31
 [K("oan", ppl=[OAN(1700, expr="neutral")]), K("room", heads=True)],  # 32
 [D(4)],
 [Y("wide", chars=[J(1100, expr="neutral")]), Y("helmet", ppl=[dict(x=1550, kind="sam", seed=6, face=-1, swords=False)], chars=[J(1250, expr="shock")])],  # 34
 [S("f_chonmage"), Y("helmet", ppl=[dict(x=1550, kind="sam", seed=6, face=-1, swords=False)])],  # 35
 [Y("armor", ppl=[SAM(1800, face=-1)]), S("f_armor")],  # 36
 [Y("wide"), S("f_bushido")],  # 37
 [B("wide", fog=0.6)],  # 38
 [D(5)],
 [K("wide", night=True, chars=[L(1200, expr="sad")]), C("wall", night=True, chars=[L(1150, expr="neutral")]), C("wall", night=True, ninja=dict(), chars=[L(1150, expr="shock")])],  # 40
 [C("wall", night=True, ninja=0.9, chars=[L(1150, expr="shock", pose="scared")])],  # 41
 [S("f_ninja"), C("wall", night=True, ninja=1.0)],  # 42
 [C("gate", ppl=[SAM(1300, expr="angry"), SAM(1700, seed=5, expr="shout", face=-1)]), C("wide", ppl=[ASH(800 + k * 200, k, x1=2600 + k * 200) for k in range(6)])],  # 43
 [D(6)],
 [B("wide", fog=0.9), B("lines", fog=0.85), B("bros", fog=0.8, carts=True, chars=BROS("worried", "scared", 900))],  # 45
 [S("f_sekigahara"), B("wide", fog=0.5), B("bros", fog=0.5, carts=True, chars=BROS("scared", "scared", 900))],  # 46
 [B("wide", fight=1, fog=0.2), B("clash", fight=1, shake=0.3), B("lines", fight=1, shake=0.3), B("clash", fight=1), B("bros", fight=1, carts=True, chars=BROS("scared", "shock", 900))],  # 47
 [B("hill"), S("f_betrayal"), B("wide", fight=1)],  # 48
 [B("hill", turn=1), B("wide", turn=1, fight=1, shake=0.3)],  # 49
 [S("f_betrayal"), B("wide", fight=1, turn=1), S("f_tokugawa")],  # 50
 [B("bros", fight=1, carts=True, ppl=[GORO(1300, expr="shout")], chars=BROS("shock", "scared", 900)), B("bros", fight=1, chars=[J(900, x1=400, pose="run", expr="scared", face=-1), L(1050, x1=550, pose="run", expr="scared", face=-1)])],  # 51
 [K("oan", ppl=[OAN(1700, expr="sad")]), K("room", heads=True), S("f_heads")],  # 52
 [K("room", heads=True, ppl=[OAN(1500, expr="sad", face=1)]), K("room", heads=True)],  # 53
 [D(7)],
 [WD("wide", night=False, fire=False, chars=BROS("worried", "scared", 1300)), WD("bros", night=False, fire=False, chars=BROS("shock", "shock", 1100))],  # 55
 [WD("wide", ppl=[ADAMS(1750, pose="sit")], chars=BROS("shock", "scared", 1100)), WD("adams", ppl=[ADAMS(1750, pose="sit", expr="shock")])],  # 56
 [WD("adams", ppl=[ADAMS(1750, pose="sit", expr="neutral")]), S("f_adams"), WD("fire", ppl=[ADAMS(1750, pose="sit", expr="smile")], chars=BROS("happy", "shock", 1150))],  # 57
 [WD("fire", ppl=[ADAMS(1750, pose="sit", expr="neutral")], chars=BROS("worried", "neutral", 1150)), WD("bros", chars=[J(1150, expr="worried", hammer=True), L(1300, expr="neutral")])],  # 58
 [W("tent7", "close", hammer=True, glow=True, chars=[])],  # 59
 [WD("bros", shake=0.8, chars=BROS("shock", "shock", 1150)), WD("bros", shake=0.8, flash=(0, 1), chars=BROS("shock", "shock", 1150))],  # 60
 [W("tent7", "wide", flash=(1, 0), chars=[])],  # 61
 [W("tent7", "wide", chars=[])],  # 62
 [DS("wide"), DS("pyramid"), DS("block"), DS("bros", chars=[J(800, expr="shock"), L(950, expr="shock")])],  # 63
 [DS("bros", chars=[J(800, expr="shock"), L(950, expr="scared", look=(1, -0.5))]), DS("wide", chars=[J(500, expr="shock"), L(650, expr="shock")])],  # 64
 [S("endcard")],
]
HUD = [(5, 1, "JAPAN · 1600"), (20, 2, "JAPAN · 1600"), (27, 3, "OGAKI CASTLE · 1600"), (33, 4, "OGAKI CASTLE · 1600"), (39, 5, "OGAKI CASTLE · 1600"),
       (44, 6, "SEKIGAHARA · 1600"), (54, 7, "JAPAN · 1600"), (59, None, None)]

def build(sent_paras):
    import copy
    SB = {}; by_para = {}
    for k, pi in enumerate(sent_paras): by_para.setdefault(pi, []).append(k)
    for pi, ks in by_para.items():
        specs = PARAS[pi]; m = len(ks); n = len(specs)
        hud = None
        for fp, d, tmp in HUD:
            if pi >= fp: hud = (d, tmp) if d else None
        for j, k in enumerate(ks):
            idx = min(n - 1, j * n // m)
            if j > 0 and (j * n // m) == ((j - 1) * n // m):
                SB[k] = "C"; continue
            sp = copy.deepcopy(specs[idx])
            if hud and not sp["sc"].startswith("day") and sp["sc"] not in ("tent7",) and not sp["sc"].startswith("f_") and sp["sc"] != "endcard": sp["p"]["hud"] = hud
            SB[k] = sp
    return SB
