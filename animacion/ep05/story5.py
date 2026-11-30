def J(x, **k): d = dict(who="J", x=x); d.update(k); return d
def L(x, **k): d = dict(who="L", x=x); d.update(k); return d
def W(sc, cam, **p): return dict(sc=sc, cam=cam, p=p)
def S(name, nosub=False, **p): return dict(sc=name, cam=None, p=p, nosub=nosub)
def box(cx, cy, w, h): return (cx, cy, w, h)
def D(n): return S("dayT", nosub=True, day=n, temp="ROME · 90 AD")
ST = lambda cam, **p: W("rstreet", cam, **p)
BRO = [J(1400, expr="worried"), L(1260, expr="scared")]

PARAS = [
 [W("slavemkt", "signs"), W("ludus", "gate"), W("arena", "lion", lion=dict(x=2100, face=-1), roar=True), ST("wide", chars=[J(1400, expr="shock"), L(1260, expr="shock")])],   # 0
 [W("tent", "wide", chars=[J(650, pose="sit", expr="neutral"), L(900, pose="sit", face=-1)]), W("tent", "wide", quake=1, shake=0.8, flash=(0, 1), chars=[J(650, pose="sit", expr="shock"), L(900, pose="sit", face=-1, expr="shock")])],  # 1
 [ST(box(1260, 800, 600, 560), chars=[L(1260, pose="sit", expr="shock", look=(1, -1))])],                                                   # 2
 [D(1)],
 [ST("wide", chars=BRO), ST("window", bucket=True), ST("street", goat=True, chars=BRO), ST(box(1250, 760, 900, 700), bucket=True, chars=[J(1400, x1=1300, pose="run", expr="scared"), L(1260, x1=1160, pose="run", expr="shock")])],  # 4
 [ST(box(1300, 800, 700, 600), chars=[L(1260, expr="shock", look=(0, 1))])],                                                                 # 5
 [ST("street", chars=[J(1400, expr="neutral"), L(1260, expr="neutral")]), W("rview", "wide", chars=[J(1300, scale=1.3), L(1150, scale=1.1)])],  # 6
 [W("rview", "colosseum")],                                                                                                                  # 7
 [W("rview", "temples"), W("rview", "wide")],                                                                                                # 8
 [ST("follow", chars=BRO, follower=dict(x=1900, x1=1750)), ST(box(1700, 760, 800, 700), follower=dict(x=1800, x1=1700))],                   # 9
 [ST("street", chars=[J(1200, x1=1600, pose="run", expr="worried"), L(1060, x1=1460, pose="run", expr="scared")]), ST("shops"), ST("garum")],  # 10
 [S("f_garum"), ST("garum"), S("f_garum")],                                                                                                  # 11
 [W("slavemkt", "wide", chars=[J(500, expr="neutral"), L(380, expr="neutral")]), W("slavemkt", "platform")],                                 # 12
 [W("slavemkt", "kids", chars=[J(600, expr="shock"), L(480, expr="shock")])],                                                               # 13
 [S("f_slaves"), W("slavemkt", "signs"), W("slavemkt", "feet")],                                                                             # 14
 [W("slavemkt", "kids", chars=[J(600, x1=300, pose="walk", face=-1, expr="sad"), L(480, x1=180, pose="walk", face=-1, expr="sad")])],         # 15
 [ST("bread", chars=[L(2050, expr="happy")]), S("f_bread"), S("f_bread")],                                                                    # 16
 [W("bridge", "sleep", chars=[J(1200, pose="sit"), L(1350, pose="sit", face=-1)])],                                                          # 17
 [D(2)],
 [ST("kids", chars=[L(1300, expr="worried"), J(1440, face=-1, expr="neutral")])],                                                            # 19
 [W("latrine", "wide"), W("latrine", "bench")],                                                                                              # 20
 [W("latrine", "sponge"), S("f_sponge")],                                                                                                    # 21
 [W("latrine", "leo", chars=[L(500, expr="shock")])],                                                                                        # 22
 [W("aqueduct", "wide"), W("aqueduct", "arches", chars=[J(1300, expr="shock"), L(1150, expr="shock")]), S("f_aqueduct")],                   # 23
 [W("baths", "wide", chars=[J(600, expr="happy"), L(450, expr="happy")]), W("baths", "pool")],                                               # 24
 [S("f_strigil"), W("baths", "strigil", strigil=True)],                                                                                      # 25
 [W("baths", "toga", toga=2250, talk=True, chars=[J(1900, expr="neutral"), L(1760, expr="neutral")]), W("baths", "toga", toga=2250, chars=[L(1760, expr="happy")])],  # 26
 [D(3)],
 [W("ludus", "gate", chars=[J(500, expr="worried"), L(650, expr="neutral")])],                                                               # 28
 [W("ludus", "wide"), W("ludus", "train")],                                                                                                  # 29
 [S("f_auctoratus"), W("ludus", "gate", chars=[L(500, expr="shock"), J(650, expr="shock")])],                                               # 30
 [W("ludus", "gate", shake=0.3, chars=[L(500, expr="scared", face=-1), J(650, expr="scared", face=-1)])],                                    # 31
 [S("f_survive"), W("ludus", "train"), S("f_survive")],                                                                                      # 32
 [W("ludus", "train", chars=[L(1300, expr="scared")])],                                                                                      # 33
 [D(4)],
 [W("ludus", "palus", chars=[L(1150, expr="determined", sword=True)]), W("ludus", "kitchen", kitchen=True, train=False, chars=[J(2600, expr="sad")])],  # 35
 [S("f_diet"), W("ludus", "kitchen", kitchen=True, train=False, chars=[J(2600, expr="neutral")]), S("f_diet")],                             # 36
 [W("ludus", "marcus", night=True, marcus=1900, chars=[L(1700, pose="sit", expr="neutral")]), W("ludus", box(1900, 800, 560, 520), night=True, marcus=1900), W("ludus", "marcus", night=True, marcus=1900, chars=[L(1700, pose="sit", expr="determined")])],  # 37
 [D(5)],
 [W("arena", "stands", roar=True), S("f_colosseum")],                                                                                         # 39
 [W("ludus", "kitchen", kitchen=True, train=False, chars=[J(2600, expr="determined", look=(-1, 0))]), W("ludus", "gate", train=False)],      # 40
 [W("ludus", "night", night=True, train=False, chars=[J(1500, pose="sneak", expr="determined")]), W("ludus", "cell", night=True, train=False, chars=[J(2600, expr="shock")])],  # 41
 [W("ludus", "cell", night=True, train=False, chars=[J(2600, expr="scared")])],                                                              # 42
 [D(6)],
 [W("arena", "wide", roar=True), W("arena", "sails", roar=True), W("hypo", "wide"), S("f_colosseum")],                                       # 44
 [W("arena", "top", roar=True, chars=[J(2600, y=420, expr="worried")]), W("arena", "trap", trap_open=1350, recruits=True)],                 # 45
 [W("arena", "leo", recruits=True, chars=[L(1250, shield=True, expr="scared")])],                                                           # 46
 [W("arena", "wide", roar=True, gate_open=True), W("arena", "lion", gate_open=True, lion=dict(x=3000, x1=2300, face=-1))],                  # 47
 [W("arena", "lion", lion=dict(x=2300, face=-1, scale=1.15), roar=True)],                                                                    # 48
 [W("arena", "leo", chars=[L(1250, shield=True, expr="determined")]), W("arena", "arena", lion=dict(x=2000, x1=1800, face=-1), chars=[L(1250, shield=True, expr="determined")]), W("arena", "leo", lion=dict(x=1700, face=-1), chars=[L(1250, shield=True, expr="scared")])],  # 49
 [W("arena", "top", roar=True, chars=[J(2600, y=420, expr="shock")]), W("arena", "trap", trap_open=1350, glow_trap=True)],                 # 50
 [W("arena", "top", roar=True, chars=[J(2600, y=420, expr="scared", pose="scared")]), W("arena", "leo", trap_open=1350, glow_trap=True, chars=[L(1250, shield=True, expr="shock", look=(0, -1))]), W("arena", "trap", trap_open=1350, glow_trap=True, chars=[L(1300, shield=True, expr="determined")])],  # 51
 [W("arena", "arena", trap_open=1350, lion=dict(x=1900, x1=1450, face=-1, jump=1), shake=0.5, chars=[L(1340, shield=True, expr="scared")])], # 52
 [W("arena", "trap", trap_open=1350, chars=[L(1350, y=990, y1=1300, expr="shock")])],                                                       # 53
 [D(7)],
 [W("hypo", "tunnel", chars=[L(800, x1=1300, pose="run", expr="scared")]), W("hypo", "cart", marcus=2150, cart=dict(x=2400), chars=[L(2250, expr="shock")])],  # 55
 [W("ludus", "gate", train=False, chars=[J(500, expr="worried")]), ST("street", night=True, chars=[J(1200, x1=1700, pose="run", expr="determined"), L(1060, x1=1560, pose="run", expr="happy")]), W("bridge", "wide", chars=[J(1300, pose="stand", expr="happy"), L(1450, pose="stand", face=-1, expr="happy")])],  # 56
 [W("bridge", "wide", shake=0.8, chars=[J(1300, pose="stand", expr="shock"), L(1450, pose="stand", face=-1, expr="shock")]), W("tent", "wide", flash=(1, 0))],  # 57
 [W("tent", "close", chars=[L(900, pose="sit", face=-1, expr="happy")])],                                                                    # 58
 [W("tent", "close", coin=True, chars=[L(900, pose="sit", face=-1, expr="shock", look=(0, 1))])],                                            # 59
 [S("endcard")],
]

HUD = [(3, 1, "ROME · 90 AD"), (18, 2, "ROME · 90 AD"), (27, 3, "ROME · 90 AD"), (34, 4, "ROME · 90 AD"), (38, 5, "ROME · 90 AD"), (43, 6, "ROME · 90 AD"), (54, 7, "ROME · 90 AD"), (57, None, None)]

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
            if hud and not sp["sc"].startswith("day") and sp["sc"] not in ("tent",): sp["p"]["hud"] = hud
            SB[k] = sp
    return SB
