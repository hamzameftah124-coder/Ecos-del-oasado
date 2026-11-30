F_ = 1000
def J(x, **k): d = dict(who="J", x=x, winter=1); d.update(k); return d
def L(x, **k): d = dict(who="L", x=x, winter=1); d.update(k); return d
def M(x, **k): d = dict(who="M", x=x, winter=1); d.update(k); return d
def MT(cam, **p): return dict(sc="metro", cam=cam, p=p)
def SH(cam, **p): return dict(sc="shaft", cam=cam, p=p)
def FL(cam, **p): return dict(sc="flood", cam=cam, p=p)
def IJ(cam, **p): return dict(sc="icejam", cam=cam, p=p)
def F(cam, **p): return dict(sc="fcity", cam=cam, p=p)
def S(name, nosub=False, **p): return dict(sc=name, cam=None, p=p, nosub=nosub)
def box(cx, cy, w, h): return (cx, cy, w, h)
def D(n, temp): return S("dayT", nosub=True, day=n, temp=temp)
BRO = [J(900, expr="worried"), L(1050, face=-1, expr="worried")]

PARAS = [
 [FL("street", level=880, debris=True), S("f_floodforce"), FL("wide", level=800, debris=True)],                                                    # 0
 [F("sign", sign="-60°C"), F("station", mood="white", collapsed=True), MT("wide", dark=0.3), MT("ceiling", dark=0.35, water=0.5), FL("sky", level=860)],   # 1
 [MT("wall", dark=0.4, water=0.8)],                                                                                                               # 2
 [D(35, "-41°C")],
 [MT("radio", dark=0.35, radio_table=True, chars=[J(2350, expr="worried")]), MT("crowd", dark=0.3), MT("wall", dark=0.35), MT(box(2350, 800, 520, 520), dark=0.35, radio_table=True, chars=[J(2350, expr="determined")])],  # 4
 [MT("crowd", dark=0.3, shake=0.15), MT(box(2350, 800, 520, 520), dark=0.35, radio_table=True, chars=[J(2350, expr="sad")])],                    # 5
 [S("f_snowwater"), FL("wide", level=980, melt=True), S("f_snowwater")],                                                                          # 6
 [MT("woman", dark=0.3, woman=1250, gap=1300, chars=[M(1130, expr="happy")]), MT("crowd", dark=0.3)],                                            # 7
 [MT("track", dark=0.45, arturo=1700, arturo_face=-1, chars=[J(1450, pose="walk", x1=1550, expr="neutral")])],                                   # 8
 [MT(box(1650, 800, 700, 600), dark=0.4, arturo=1720, arturo_face=-1, chars=[J(1520, expr="worried")]), MT("ceiling", dark=0.5)],                 # 9
 [D(36, "+2°C")],
 [F("wide", mood="white", snow=0.0, melt=True), FL("street", level=990, melt=True, hospital=False), FL("sky", level=990, melt=True)],           # 11
 [MT("ceiling", dark=0.35, water=0.4, fx=[("drip", 1500, 200), ("drip", 1900, 220)]), MT(box(1500, 600, 500, 500), dark=0.35, water=0.6, fx=[("drip", 1500, 250)])],  # 12
 [MT("track", dark=0.4, water=0.6, flood=40), MT("crowd", dark=0.35, water=0.6)],                                                                 # 13
 [MT(box(1650, 800, 700, 600), dark=0.35, arturo=1720, arturo_face=-1, chars=[J(1520, expr="neutral")]), MT("door", dark=0.4), FL("hill", level=990)],  # 14
 [MT("door", dark=0.55)],                                                                                                                         # 15
 [MT("brothers", dark=0.35, chars=[L(1000, flashlight=True, expr="determined"), M(1150, expr="neutral")]), MT(box(1000, 800, 700, 600), dark=0.35, chars=[J(1000, pose="push", expr="determined")]), MT("woman", dark=0.3, woman=1250, gap=1300)],  # 16
 [D(37, "+8°C")],
 [MT("brothers", dark=0.6, flood=60, chars=[L(1000, pose="sit", expr="shock")])],                                                                 # 18
 [MT("track", dark=0.5, water=1.0, flood=(80, 160)), MT("wide", dark=0.5, water=1.0, flood=180)],                                                 # 19
 [MT("stairs", dark=0.45, falls=True, flood=200, shake=0.4), MT("stairs", dark=0.45, falls=True, flood=240, shake=0.5)],                         # 20
 [MT("crowd", dark=0.45, flood=220, shake=0.5), MT("wide", dark=0.45, flood=240, shake=0.4)],                                                     # 21
 [MT(box(1300, 700, 700, 700), dark=0.4, flood=250, chars=[J(1300, y=900, expr="determined", pose="scared")]), MT("door", dark=0.45, flood=250, arturo=2900, chars=[])],  # 22
 [S("f_floodforce"), MT("track", dark=0.45, flood=260), S("f_floodforce")],                                                                       # 23
 [MT("crowd", dark=0.45, flood=260, chain=True)],                                                                                                 # 24
 [MT("brothers", dark=0.45, flood=(200, 340), chars=[L(1000, pose="walk", expr="determined"), M(1000, y=820, pose="sit", scale=0.8), J(1180, pose="walk", expr="worried")])],  # 25
 [MT("door", dark=0.45, flood=330, arturo=2950, chain=True), MT("door", dark=0.45, flood=340, chars=[J(2800, expr="neutral")])],                  # 26
 [MT(box(2800, 760, 700, 640), dark=0.45, flood=340, chars=[L(2800, expr="worried", face=-1)]), MT("plat", crowd=0, dark=0.5, flood=340, oldman=(1300, 990))],  # 27
 [MT(box(2800, 760, 800, 640), dark=0.45, flood=340, woman=2950, gap=2900, chars=[M(2900, expr="sad"), L(2750, face=-1, expr="determined")])],     # 28
 [MT(box(2700, 740, 800, 700), dark=0.45, flood=350, chars=[J(2850, expr="shock", pose="scared"), L(2500, pose="walk", face=-1, x1=2350)])],      # 29
 [MT("plat", crowd=0, dark=0.5, flood=420, oldman=(1300, 990), chars=[L(1700, x1=1500, pose="sneak", face=-1, expr="determined", shiver=0.8)]), S("f_1101")],  # 30
 [MT("plat", crowd=0, dark=0.5, flood=430, oldman=(1300, 990), oldman_sit=False, chars=[L(1380, x1=1700, pose="sneak", expr="determined", shiver=1.0)])],  # 31
 [MT("plat", crowd=0, dark=0.55, flood=520, shake=0.5, chars=[L(1900, y=1080, expr="shock")])],                                                            # 32
 [S("f_current"), MT("plat", crowd=0, dark=0.6, flood=560, chars=[L(2000, y=1100, rot=-80, expr="determined")])],                                         # 33
 [MT("track", crowd=0, dark=0.6, flood=560, chars=[L(1900, x1=2400, y=1120, rot=-80, expr="determined")])],                                               # 34
 [MT("door", crowd=0, dark=0.5, flood=520, chars=[J(2700, rot=-90, y=700, expr="determined"), L(2950, y=1050, expr="scared")]), MT("door", crowd=0, dark=0.5, flood=520, chars=[L(2850, x1=2700, y=1000, y1=860, expr="sad")])],  # 35
 [SH("door", flood=(100, 300), dark=0.55, chars=[L(500, pose="sit", expr="sad", shiver=1.2), J(650, pose="crouch", expr="worried")])],            # 36
 [SH("ladder", flood=(200, 400), dark=0.55, chars=[J(800, y=600, y1=300, pose="scared", flashlight=True, beam=-80), L(800, y=1000, y1=700, pose="scared")]), SH("top", grate=0.2, dark=0.6, chars=[J(800, y=300, y1=0, pose="scared")])],  # 37
 [SH("top", grate=1.0, dark=0.35, chars=[J(800, y=60, pose="scared", expr="happy")])],                                                            # 38
 [FL("hill", level=900, chars=[J(3050, expr="shock", face=-1), L(3180, expr="shock", face=-1)], char_y=880)],                                    # 39
 [FL("wide", level=820, debris=True), FL("cars", level=820, debris=True), FL("street", level=820, busroof=True, debris=True), FL("sky", level=820)],  # 40
 [FL("group", level=900, char_y=900, chars=[J(2900, expr="determined"), L(3050, expr="neutral"), M(3150)]), FL("group", level=900, char_y=900, pole=(2850, 900), chars=[J(2900, expr="determined")])],  # 41
 [S("f_manhole"), FL("manhole", level=900, pole=(2700, 900)), S("f_manhole")],                                                                   # 42
 [FL("group", level=900, char_y=900, pole=(2850, 900), chars=[J(2900, pose="walk", x1=2950, expr="determined"), L(2760, pose="walk", x1=2810), M(2640, pose="walk", x1=2690)])],  # 43
 [D(38, "+10°C")],
 [FL("hill", level=900, hospital=True), FL("roof", level=900)],                                                                                   # 45
 [FL("hill", level=880, hospital=True, chars=[J(3600, expr="worried")], char_y=800)],                                                             # 46
 [S("f_dirty"), FL("street", level=860, debris=True), S("f_dirty")],                                                                              # 47
 [S("f_dirty"), S("f_snow")],                                                                                                                     # 48
 [FL("hill", level=880, hospital=True, chars=[L(3600, expr="sad"), M(3750, face=-1, expr="happy")], char_y=800)],                                 # 49
 [D(39, "+11°C")],
 [FL("sky", level=840, sunny=False), FL("street", level=840, debris=True)],                                                                       # 51
 [FL("roof", level=840, chars=[J(3400, expr="worried", face=-1), L(3550, face=-1)], char_y=230), IJ("wide")],                                    # 52
 [S("f_icejam"), IJ("jam"), S("f_icejam")],                                                                                                       # 53
 [IJ("close", jam=1.0, shake=0.3)],                                                                                                               # 54
 [IJ("wide", jam=0.6, burst=True, shake=1.2), FL("street", level=780, wave=True, shake=0.8)],                                                     # 55
 [FL("hill", level=820, hospital=True)],                                                                                                          # 56
 [D(40, "+12°C")],
 [FL("roof", level=950, sunny=True, chars=[J(3450, expr="happy"), L(3600, expr="happy", face=-1)], char_y=230)],                                 # 58
 [FL("sky", level=950, sunny=True, heli=2), FL("roof", level=950, sunny=True, heli=1, chars=[J(3450, expr="shock", look=(0, -1)), L(3600, expr="happy", look=(0, -1))], char_y=230)],  # 59
 [FL("roof", level=950, sunny=True, chars=[J(3480, expr="happy"), L(3600, expr="happy", face=-1)], char_y=230)],                                  # 60
 [FL("roof", level=950, sunny=True, chars=[L(3600, expr="shock")], char_y=230)],                                                                  # 61
 [FL("roof", level=950, sunny=True, chars=[J(3450, expr="happy"), L(3600, expr="happy", face=-1), M(3520, expr="happy")], char_y=230)],           # 62
 [F("sign", sign="-60°C"), F("station", mood="white", collapsed=True), dict(sc="river", cam="hole", p=dict(hole=True)), FL("wide", level=820, debris=True), FL("roof", level=950, sunny=True, heli=2, chars=[J(3450, expr="happy"), L(3600, expr="happy", face=-1)], char_y=230)],  # 63
 [FL("hill", level=950, sunny=True, chars=[J(3600, expr="neutral", look=(0, 1))], char_y=800)],                                                  # 64
 [S("forecast"), S("forecast")],                                                                                                                  # 65
 [FL("hill", level=950, sunny=True, chars=[J(3600, expr="shock")], char_y=800)],                                                                 # 66
 [S("tbc", nosub=True)],
 [S("endcard")],
]

HUD = [(3, 35, "-41°C"), (10, 36, "+2°C"), (17, 37, "+8°C"), (44, 38, "+10°C"), (50, 39, "+11°C"), (57, 40, "+12°C"), (67, None, None)]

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
            if hud and not sp["sc"].startswith("day") and sp["sc"] not in ("forecast",): sp["p"]["hud"] = hud
            SB[k] = sp
    return SB
