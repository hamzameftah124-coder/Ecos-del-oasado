def J(x, **k): d = dict(who="J", x=x); d.update(k); return d
def L(x, **k): d = dict(who="L", x=x); d.update(k); return d
def W(sc, cam, **p): return dict(sc=sc, cam=cam, p=p)
def S(name, nosub=False, **p): return dict(sc=name, cam=None, p=p, nosub=nosub)
def D(n): return S("dayT", nosub=True, day=n, temp="VIKINGS · 793 AD")
RAG = lambda x, **k: dict(dict(x=x, kind="chief", seed=1, s=1.1), **k)
AST = lambda x, **k: dict(dict(x=x, kind="woman", seed=5, colr="#3a6a8a"), **k)
BJ = lambda x, **k: dict(dict(x=x, kind="warrior", seed=7, axe=True), **k)
WAR = lambda x, sd=2, **k: dict(dict(x=x, kind="warrior", seed=sd, axe=True, shield=["#a8322a", "#e0c04a", "#2a5a8a"][sd % 3]), **k)
BROS = lambda e1="scared", e2="scared", x=1000: [J(x, expr=e1), L(x + 150, expr=e2)]
B = lambda cam, **p: W("beach", cam, **p)
I = lambda cam, **p: W("inside", cam, **p)
SEA = lambda cam, **p: W("sea", cam, **p)

PARAS = [
 [W("lindis", "wide", ships=True), W("lindis", "church", burn=1, vik=[WAR(900, 1)]), SEA("bros", fog=0.2), SEA("oars")],   # 0
 [W("tent6", "close", coin=True, chars=[L(900, pose="sit", face=-1, expr="neutral", look=(0, 1))]), W("tent6", "wide", coin=True, chars=[J(650, pose="sit"), L(900, pose="sit", face=-1)]),
  W("tent6", "wide", quake=1, shake=0.8, flash=(0, 1), chars=[J(650, pose="sit", expr="shock"), L(900, pose="sit", face=-1, expr="shock")])],  # 1
 [B("bros", fog=0.6, chars=[J(1000, pose="sit", expr="shock"), L(1150, pose="sit", expr="scared")])],  # 2
 [D(1)],
 [B("wide", fog=0.5, chars=BROS("worried", "scared")), B("bros", fog=0.4, chars=BROS("worried", "sad"))],   # 4
 [B("wide", fog=0.6, ship=dict(x=3800, x1=2600), chars=BROS("shock", "shock")), B("ship", fog=0.4, ship=dict(x=2900, x1=2500)), B("bros", fog=0.3, chars=BROS("shock", "scared"))],  # 5
 [B("ship", ship=2300, vik=[WAR(1800, 2, x1=1600), WAR(2050, 4, x1=1850)]), B("helmet", vik=[WAR(1900, 3, helmet=False)]), B("bros", chars=[J(1000, expr="worried"), L(1150, expr="neutral", look=(1, -1))], fx=[("question", 1150, 560)])],  # 6
 [S("f_horns"), B("helmet", vik=[WAR(1900, 6, helmet=True)])],   # 7
 [B("helmet", vik=[WAR(1900, 3, helmet=True)]), S("f_horns")],   # 8
 [B("wide", ship=2300, vik=[WAR(1600, 2), RAG(1850, expr="laugh"), WAR(2100, 4)], chars=BROS("scared", "scared")), B("ragnar", vik=[RAG(1850, expr="laugh")])],  # 9
 [S("f_thrall"), B("bros", chars=[J(1000, expr="scared", rope=True), L(1150, expr="scared", rope=True)])],   # 10
 [SEA("bros", bros=[{"who": "J", "x": -120, "expr": "scared"}, {"who": "L", "x": 40, "expr": "sad"}])],   # 11
 [B("ragnar", vik=[RAG(1850, expr="neutral")]), W("village", "wide", night=True), W("village", "house", night=True, chars=BROS("worried", "scared", 900))],  # 12
 [W("village", "house"), I("wide"), I("fire")],   # 13
 [I("cows"), S("f_longhouse")],   # 14
 [I("bros", dark=0.6, chars=[J(2150, pose="sit", expr="sad"), L(2300, pose="sit", face=-1, expr="happy")])],  # 15
 [D(2)],
 [I("bowl", bowl=True), I("bowl", bowl=True, chars=[J(1300, expr="shock")])],  # 17
 [S("f_bowl"), I("bowl", bowl=True)],   # 18
 [S("f_saturday"), I("wide", vik=[dict(x=900, kind="warrior", seed=12), dict(x=1200, kind="woman", seed=8)])],  # 19
 [W("forest", "wide", chars=[L(1300, expr="sad")]), I("fire", vik=[AST(1800, face=-1)], chars=[J(1300, expr="worried")])],  # 20
 [W("forest", "kids", chars=[L(1200, expr="shock")]), W("forest", "wide", chars=[L(1300, expr="neutral")])],  # 21
 [S("f_firestarter"), I("fire", vik=[AST(1800, face=-1)], chars=[J(1300, expr="neutral")])],  # 22
 [I("fire", vik=[AST(1800, face=-1, expr="laugh")], chars=[J(1300, expr="shock")])],  # 23
 [S("f_meals"), I("wide", vik=[dict(x=900, kind="warrior", seed=14, sit=True), dict(x=1150, kind="warrior", seed=15, sit=True)])],  # 24
 [I("fire", dark=0.55, vik=[BJ(1050, expr="teeth")], chars=[L(1350, face=-1, expr="shock")]), I("teeth", vik=[BJ(1050, expr="teeth", s=1.2)])],  # 25
 [S("f_teeth"), I("teeth", vik=[BJ(1050, expr="teeth", s=1.2)])],   # 26
 [D(3)],
 [I("chest", chest="open", vik=[RAG(700, expr="shout")]), I("wide", vik=[BJ(1100, expr="angry"), RAG(800, expr="shout")], chars=[L(1400, face=-1, expr="scared")])],  # 28
 [I("bros", chars=[L(2200, expr="scared"), J(2350, face=-1, expr="worried")])],  # 29
 [I("fire", vik=[AST(1600, expr="angry"), RAG(1300, expr="shout")])],   # 30
 [S("f_thing"), W("thing", "speaker")],   # 31
 [S("f_women"), I("fire", vik=[AST(1500)])],   # 32
 [D(4)],
 [W("thing", "wide"), W("thing", "holm", holm=True)],   # 34
 [S("f_holmgang"), W("thing", "holm", holm=True)],  # 35
 [W("thing", "leo", vik=[RAG(1000, expr="shout"), BJ(1750, face=-1, expr="angry")], chars=[L(1400, expr="scared")]), W("thing", "leo", chars=[L(1400, expr="scared")], fx=[("sweat", 1450, 760)])],  # 36
 [W("village", "boathouse", bjorn_walk=True), W("thing", "speaker", chars=[J(1200, face=-1, expr="determined")])],  # 37
 [W("village", "boathouse", vik=[BJ(2500, expr="sad"), RAG(2800, face=-1, expr="shout")]), W("thing", "leo", ring=True, chars=[L(1400, expr="happy")])],  # 38
 [S("f_outlaw"), W("thing", "crowd", vik=[BJ(1500, expr="sad")])],   # 39
 [W("village", "wide", night=True, vik=[BJ(1600, x1=2400, expr="sad")])],   # 40
 [W("thing", "leo", vik=[RAG(1000, expr="laugh")], chars=[J(1550, face=-1, expr="worried"), L(1400, expr="happy")])],  # 41
 [D(5)],
 [W("village", "dock", ships=True, vik=[WAR(2200, 1), WAR(2450, 2), RAG(2700, face=-1, expr="shout")]), SEA("oars", others=[(400, 820, 0.45), (2700, 800, 0.4)])],  # 43
 [S("f_berserker"), SEA("wide", others=[(400, 820, 0.45)])],   # 44
 [S("f_longship"), SEA("wide")],   # 45
 [SEA("bros", night=True, bros=[{"who": "J", "x": -120, "expr": "sad"}, {"who": "L", "x": 40, "expr": "sad"}]), SEA("oars", night=True)],  # 46
 [SEA("oars", bros=[{"who": "J", "x": -120, "expr": "sad"}, {"who": "L", "x": 40, "expr": "scared"}]), SEA("wide", fog=0.8), SEA("bros", fog=0.7)],  # 47
 [SEA("astrid", fog=0.6, astrid=True, sunstone=True)],   # 48
 [S("f_sunstone"), SEA("astrid", fog=0.6, astrid=True, sunstone=True)],   # 49
 [SEA("sky", fog=0.5, astrid=True, sunspot=True), SEA("wide", land=True, fog=0.2)],   # 50
 [W("lindis", "wide", ships=False), W("lindis", "monks", ships=False)],   # 51
 [W("lindis", "monks", ships=False)],   # 52
 [SEA("bros", fog=0.1, bros=[{"who": "J", "x": -120, "expr": "shock"}, {"who": "L", "x": 40, "expr": "scared"}]), S("f_lindisfarne")],  # 53
 [D(6)],
 [W("lindis", "ships", ships=True), W("lindis", "monks", flee=True, vik=[WAR(1300, 1)]), W("lindis", "church", burn=1, monks=0, vik=[WAR(900, 2), WAR(1500, 4, face=-1)])],  # 55
 [W("lindis", "church", burn=1, monks=0), S("f_lindisfarne")],   # 56
 [W("library", "wide", chars=[L(1500, face=-1, expr="shock")]), W("library", "book")],   # 57
 [W("library", "wide", taken=True, chars=[L(1300, x1=1900, pose="run", expr="determined", book=True)]), B("stones", stonepile="glow", fog=0.05, chars=[L(950, expr="worried")])],  # 58
 [S("f_gospels"), B("stones", stonepile="glow", fog=0.05)],   # 59
 [B("stones", stonepile=True, fog=0.05)],   # 60
 [B("shore", vik=[RAG(1700, face=-1, expr="angry")], chars=[L(1000, expr="shock")])],   # 61
 [D(7)],
 [B("shore", vik=[RAG(1700, face=-1, expr="shout")], chars=[J(1000, expr="scared", rope=True), L(1150, expr="scared", rope=True)]), B("shore", vik=[RAG(1700, face=-1, expr="shout"), AST(1450, face=-1)], chars=[J(1000, expr="scared"), L(1150, expr="scared")])],  # 63
 [B("ragnar", vik=[RAG(1850, expr="neutral")]), B("shore", vik=[RAG(1700, face=-1, expr="laugh"), AST(1450, face=-1, expr="laugh")], chars=[J(1000, expr="happy"), L(1150, expr="happy")])],  # 64
 [S("f_freed"), B("wide", warm=0.5, chars=BROS("happy", "happy"))],   # 65
 [B("wide", warm=0.5, chars=[J(900, x1=1300, expr="happy"), L(1050, x1=1450, expr="happy")]), B("bros", shake=0.8, flash=(0, 1), chars=BROS("shock", "shock"))],  # 66
 [W("tent6", "wide", chars=[J(650, pose="sit", expr="happy"), L(900, pose="sit", face=-1, expr="shock")])],   # 67
 [W("tent6", "close", hammer=True, chars=[L(900, pose="sit", face=-1, expr="shock", look=(0, 1))])],   # 68
 [S("endcard")],
]

HUD = [(4, 1, "NORWAY · 793 AD"), (17, 2, "NORWAY · 793 AD"), (28, 3, "NORWAY · 793 AD"), (34, 4, "NORWAY · 793 AD"), (43, 5, "NORTH SEA · 793 AD"),
       (51, 5, "LINDISFARNE · 793 AD"), (55, 6, "LINDISFARNE · 793 AD"), (63, 7, "LINDISFARNE · 793 AD"), (67, None, None)]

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
            if hud and not sp["sc"].startswith("day") and sp["sc"] not in ("tent6",) and not sp["sc"].startswith("f_") and sp["sc"] != "endcard": sp["p"]["hud"] = hud
            SB[k] = sp
    return SB
