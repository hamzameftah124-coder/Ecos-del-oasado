from story6 import J, L, W, S
def D(n): return S("dayT", nosub=True, day=n, temp="GIZA · 2560 BC")
def WK(x, sd=1, **k): return dict(dict(x=x, kind="worker", seed=sd), **k)
def OVR(x, **k): return dict(dict(x=x, kind="overseer", seed=3, item="stick", face=-1), **k)
def PRI(x, **k): return dict(dict(x=x, kind="priest", seed=1, face=-1), **k)
def WOM(x, sd=2, **k): return dict(dict(x=x, kind="woman", seed=sd), **k)
def DOC(x, **k): return dict(dict(x=x, kind="doctor", seed=4, face=-1), **k)
def MER(x, **k): return dict(dict(x=x, kind="scribe", seed=0, item="papyrus", face=-1), **k)
def EMB(x, **k): return dict(dict(x=x, kind="embalmer", seed=1, face=-1), **k)
def PLG(x, **k): return dict(dict(x=x, kind="plague", seed=0, face=-1), **k)
BROS = lambda e1="scared", e2="scared", x=900, **k: [J(x, expr=e1, **k), L(x + 150, expr=e2, **k)]
G = lambda cam, **p: W("giza", cam, **p)
V = lambda cam, **p: W("village8", cam, **p)
T = lambda cam, **p: W("tent8", cam, **p)
N = lambda cam, **p: W("nile", cam, **p)
U = lambda cam, **p: W("tunnel", cam, **p)
PL = lambda cam, **p: W("plague", cam, **p)
WD = lambda cam, **p: W("woods", cam, **p)
LEO_T = lambda e="scared", x=1500, **k: L(x, expr=e, y=1180, **k)
WATER = WK(1250, 6, item="jar", y=1120, face=1)
CROWD = [WK(300 + k * 140, k, y=1150, face=1, expr="neutral") for k in range(5)]
VILL = [WOM(600, 2, face=1), WK(800, 3), WOM(2000, 4, expr="smile"), WK(2250, 5, face=-1, expr="smile")]

PARAS = [
 [G("wide", built=0.8), G("pyramid", built=0.8), G("sledge", pullers=10, move=0.4, chars=BROS("shock", "shock", 700)), U("leo", block=0.35, chars=[LEO_T("scared")])],  # 0 hook
 [U("leo", block=0.4, lamp=(1640, 1060), chars=[LEO_T("scared", 1500, pose="scared")]), U("block", block=(0.4, 0.75), shake=0.3, lamp=(1640, 1060), chars=[LEO_T("shock", 1500, face=-1)]), U("wide", block=(0.75, 0.9), dark=0.7, lamp=(1640, 1060), chars=[LEO_T("scared", 1500, pose="scared")])],  # 1
 [G("wide", built=0.8, warm=0.6)],  # 2
 [D(1)],  # 3
 [G("bros", sledge=False, chars=[J(800, pose="lie", y=1160), L(980, pose="sit", y=1160, expr="shock")]), G("bros", sledge=False, chars=BROS("shock", "worried", 820)), G("bros", sledge=False, chars=[J(820, expr="worried", hammer=True), L(970, expr="shock")])],  # 4
 [G("wide", pullers=12, chars=BROS("shock", "shock", 500)), G("ramp", pullers=10), G("pyramid")],  # 5
 [G("pyramid"), G("wide", pullers=12)],  # 6
 [S("f_old"), G("pyramid"), S("f_tallest")],  # 7
 [G("overseer", sledge=False, ppl=[OVR(1450, expr="shout")], chars=BROS("scared", "scared", 950)), G("overseer", sledge=False, ppl=[OVR(1450, expr="angry")], chars=BROS("worried", "scared", 950))],  # 8
 [D(2)],  # 9
 [S("f_slaves"), G("wide", pullers=12), V("wide", ppl=VILL)],  # 10
 [V("street", ppl=VILL + [WK(1450, 7, item="jar", face=1)]), S("f_bread"), V("street", ppl=VILL, chars=BROS("happy", "shock", 1150)), S("f_slaves"), S("f_gangs")],  # 11
 [G("sledge", pullers=10, ppl=[OVR(700, face=1, expr="shout", y=1130)], chars=[J(1950, pose="push", y=1150), L(2100, pose="push", y=1150, expr="worried")]), G("sledge", pullers=10, chars=[J(1950, pose="push", y=1150, expr="sad"), L(2100, pose="push", y=1150, expr="worried")])],  # 12
 [G("sledge", pullers=10, shake=0.15, chars=[J(1950, pose="push", y=1150, expr="sad"), L(2100, pose="push", y=1150, expr="worried")]), G("water", sledge=True, wet=True, ppl=[WK(1600, 6, item="jar", face=1, y=1120)], chars=[L(1900, expr="shock", y=1150, face=-1)])],  # 13
 [G("water", wet=True, ppl=[WK(1600, 6, item="jar", face=1, y=1120)]), S("f_water"), G("sledge", pullers=10, move=1.0, wet=True, ppl=[WATER], chars=BROS("happy", "happy", 1950, y=1150))],  # 14
 [S("f_blocks"), G("ramp"), G("wide", pullers=12)],  # 15
 [D(3)],  # 16
 [G("ramp", shake=0.5), G("block", shake=0.6, bx=-200, move=-2), G("bros", sledge=False, chars=[J(850, pose="lie", y=1160, expr="sad"), L(1050, expr="shock", y=1160)])],  # 17
 [G("bros", sledge=False, chars=[J(850, pose="lie", y=1160, expr="sad"), L(1050, expr="scared", y=1160)]), T("wide", ppl=[DOC(1700)], chars=[J(1300, pose="lie", y=1100, expr="sad")])],  # 18
 [T("wide", ppl=[DOC(1650, expr="neutral")], chars=[J(1300, pose="sit", y=1100, expr="sad")]), S("f_doctor"), T("bros", ppl=[DOC(1400)], chars=[J(1100, pose="sit", y=1100, expr="worried")])],  # 19
 [T("bros", ppl=[DOC(1400, expr="smile")], chars=[J(1100, pose="sit", y=1100, expr="happy")]), N("wide")],  # 20
 [D(4)],  # 21
 [N("boat", ppl=[MER(1650, y=840)], chars=[J(1350, y=840, expr="neutral")]), N("wide", boats=[dict(x=600, x1=1600)])],  # 22
 [N("boat", ppl=[MER(1650, y=840, expr="smile")], chars=[J(1350, y=840, expr="neutral")]), S("f_merer"), N("boat", ppl=[MER(1650, y=840)], chars=[J(1350, y=840, expr="shock")])],  # 23
 [N("hippo", hippo=True), N("bros", hippo=True, chars=[J(1350, y=840, expr="scared")]), S("f_hippo")],  # 24
 [D(5)],  # 25
 [V("wide", ppl=VILL, chars=BROS("neutral", "neutral", 1300)), V("street", ppl=VILL), V("kohl", ppl=[WOM(1600, 3, face=-1, expr="smile")], chars=[L(1400, expr="shock")])],  # 26
 [S("f_kohl"), V("kohl", ppl=[WOM(1600, 3, face=-1)]), S("f_wigs")],  # 27
 [V("bros", chars=[J(1150, expr="neutral"), L(1300, expr="happy", face=-1)]), V("bros", chars=[J(1150, expr="angry"), L(1300, expr="happy", face=-1)])],  # 28
 [D(6)],  # 29
 [G("wide", sledge=False, warm=0.5, ppl=[PRI(1500, face=1), PRI(1650, face=1)], chars=[L(1150, expr="neutral")]), T("wide", mummy=True, ppl=[EMB(2300)], chars=[L(900, expr="scared")])],  # 30
 [T("table", mummy=True, ppl=[EMB(1800)]), T("bros", mummy=True, chars=[L(1000, expr="shock")])],  # 31
 [T("jars", mummy=True), S("f_mummy"), T("table", mummy=True, ppl=[EMB(1850, item="hook")]), T("bros", mummy=True, chars=[L(1000, expr="shock")])],  # 32
 [T("table", mummy=True, ppl=[PRI(1700, expr="angry")], chars=[L(1300, expr="scared")]), G("pyramid", sledge=False)],  # 33
 [D(7)],  # 34
 [S("f_granite"), G("pyramid", sledge=False)],  # 35
 [G("bros", sledge=False, ppl=[PRI(1150)], chars=[L(900, expr="worried")]), U("leo", block=0.0, chars=[LEO_T("worried", 1500)]), U("wide", block=0.0, chars=[LEO_T("scared", 1500)])],  # 36
 [U("leo", block=0.05, chars=[LEO_T("shock", 1500, face=-1)]), U("block", block=(0.05, 0.3), shake=0.3, chars=[LEO_T("scared", 1500, face=-1)])],  # 37
 [U("block", block=(0.3, 0.6), shake=0.5, chars=[L(1400, x1=1700, pose="run", y=1180, expr="scared")]), U("wide", block=0.6, lamp=None, chars=[])],  # 38
 [G("bros", sledge=False, shake=0.3, chars=[J(900, expr="shock")]), U("wide", block=0.7, lamp=(1800, 1000), dark=0.5, chars=[J(2100, x1=1650, pose="run", y=1180, expr="shout", face=-1)]), U("leo", block=0.75, lamp=(1800, 1000), dark=0.6, chars=[J(1650, y=1180, expr="worried", face=-1), LEO_T("scared", 1480)])],  # 39
 [U("block", block=(0.8, 1.0), shake=0.6, lamp=(1700, 1000), chars=[J(1380, x1=1600, pose="run", y=1180, expr="scared"), L(1450, x1=1700, pose="run", y=1180, expr="scared")]), G("bros", sledge=False, chars=[J(900, expr="happy"), L(1000, expr="sad", face=-1)])],  # 40
 [G("bros", sledge=False, chars=[J(820, expr="shock", hammer=True), L(970, expr="shock")]), G("bros", sledge=False, shake=0.8, chars=BROS("shock", "shock", 850)), G("bros", sledge=False, shake=0.8, flash=(0, 1), chars=BROS("shock", "shock", 850))],  # 41
 [PL("wide", flash=(1, 0)), PL("bros", chars=BROS("scared", "scared", 1100)), PL("wide")],  # 42
 [PL("wide", ppl=[PLG(2600, x1=2100, y=1100)], chars=BROS("scared", "scared", 1100)), PL("doctor", ppl=[PLG(1900, y=1100)])],  # 43
 [PL("doctor", ppl=[PLG(1900, y=1100)]), S("endcard")],  # 44
]
HUD = [(3, 1, "GIZA · 2560 BC"), (9, 2, "GIZA · 2560 BC"), (16, 3, "GIZA · 2560 BC"), (21, 4, "THE NILE · 2560 BC"), (25, 5, "WORKERS' VILLAGE · 2560 BC"),
       (29, 6, "GIZA · 2560 BC"), (34, 7, "INSIDE THE PYRAMID"), (41, None, None)]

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
