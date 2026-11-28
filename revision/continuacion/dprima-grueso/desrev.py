# Desigualdades D1 a D5 (sección 9.3) en espacios propios al azar de 10 a 14 puntos, pesos {1,2}.
# También el testigo de los análogos falsos: índice 379 del catálogo de 9 puntos, punto 8 doble.
import sys, json, random, pickle
from math import comb
from geo import Esp, pg2, restringir, espacio_azar

def medir(E):
    L0 = max(E.lines, key=E.wl); K = E.wl(L0); n = E.n; k = n - K; h = k // 2
    sec = [L for L in E.lines if L != L0]
    ws = [E.wl(L) for L in sec]
    out = {}
    if not any(w >= 3 for w in ws): return out
    J = max(ws) - 2; b = len(sec)
    out["D1"] = k - J >= 0
    out["D2"] = all(sum(max(w - 1 - i, 0) for w in ws) - k <= 2 * comb(sum(1 for w in ws if w >= i + 2), 2)
                    - (i - 1) * sum(1 for w in ws if w >= i + 2) for i in range(1, J + 1))
    d3 = True
    for i in range(1, max(ws)):
        B = sum(1 for w in ws if w >= i + 3)
        RT = sum(max(-(-(w - 2 - i) // 2), 0) for w in ws)
        if RT - h > comb(B, 2) - (-(-((i - 1) * B - k % 2) // 2)): d3 = False
    out["D3"] = d3
    out["D4"] = b + 1 >= E.m
    out["D5"] = all(b >= (len(L0) - 1) * (len(L1) - 1) + 1 for L1 in sec)
    Lam3 = sum(1 for w in ws if w >= 3)
    JT = -(-max(ws) // 2) - 2
    out["2T"] = Lam3 >= h // 2 + comb(JT, 2) + JT
    out["Lam3>=h"] = Lam3 >= h
    return out

if sys.argv[1] == "testigo":
    cat = pickle.load(open("../../../catalog3_9.pkl", "rb"))
    w = [1] * 9; w[8] = 2
    E = Esp(9, [list(b) for b in cat[9][379]], w)
    print(json.dumps({"testigo": 379, "n": E.n, "K": max(map(E.wl, E.lines)), "res": medir(E)}))
    sys.exit()
seed, N = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
pgs = {q: pg2(q) for q in (3, 4, 5, 7)}
st = {}; c = 0
while c < N:
    m = rng.randint(10, 14)
    if rng.random() < 0.5:
        q = rng.choice(list(pgs)); F, pts, idx, lines = pgs[q]
        if len(pts) < m: continue
        B = restringir(rng.sample(range(len(pts)), m), lines)
    else:
        B = espacio_azar(m, rng, p3=rng.random(), p4=rng.choice([0, 0.2, 0.5]))
    w = [rng.choice([1, 2]) for _ in range(m)]
    try: E = Esp(m, B, w)
    except AssertionError: continue
    r = medir(E)
    if not r: continue
    c += 1
    for kk, v in r.items():
        st.setdefault(kk, [0, 0]); st[kk][0] += 1; st[kk][1] += (not v)
    if not all(r[x] for x in ("D1", "D2", "D3", "D4", "D5")):
        print(json.dumps({"falla": r, "bloques": sorted(sorted(L) for L in E.lines if len(L) >= 3), "w": w}))
print(json.dumps({"casos": c, "casos_y_fallas": st}))
