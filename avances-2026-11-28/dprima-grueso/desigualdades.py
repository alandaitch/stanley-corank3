# Mide análogos ponderados de (1) y (2) del Lema 1 del informe, con pesos 1 y 2.
# L0 = recta de masa máxima. k = n - K, h = floor(k/2). Sólo masas de rectas.
import sys, json, pickle, random, itertools
from math import comb
from collections import Counter, defaultdict
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import pg_lines, restrict
from perfiles import lineas, bprima
holg = defaultdict(lambda: 10**9); falla = Counter(); tot = Counter()
def medir(pts, lines, w):
    ws = [(sum(w[p] for p in L), L) for L in lines]
    ws.sort(key=lambda t: -t[0]); K, L0 = ws[0]
    n = sum(w[p] for p in pts); k = n - K; h = k // 2
    sec = [m for m, L in ws[1:]]
    big = [m for m in sec if m >= 3]
    if not big: return
    wmax = max(sec); J = wmax - 2
    b = len(sec); Lam3 = len(big); bp = bprima(n, K, big)
    nclases = len(pts)
    def ver(nombre, val):           # val >= 0 debe valer
        tot[nombre] += 1; holg[nombre] = min(holg[nombre], val)
        if val < 0: falla[nombre] += 1
    ver("J <= k", k - J); ver("J <= k-1", k - 1 - J)
    for i in range(1, J + 1):
        B = sum(1 for m in sec if m >= i + 2); R = sum(max(m - 1 - i, 0) for m in sec)
        ver("(1a) R_i-k <= C(B,2)-iB", comb(B, 2) - i*B - (R - k))
        ver("(1b) R_i-k <= 2C(B,2)-(i-1)B", 2*comb(B, 2) - (i - 1)*B - (R - k))
    for i in range(1, wmax - 2):
        B = sum(1 for m in sec if m >= i + 3)
        RT = sum(max(-(-(m - 2 - i)//2), 0) for m in sec)
        ver("(T1) RT_i-h <= C(B,2)-ceil(((i-1)B-(k%2))/2)", comb(B, 2) - (-(-((i - 1)*B - k % 2)//2)) - (RT - h))
        ver("(T1') RT_i-h <= C(B,2)-iB", comb(B, 2) - i*B - (RT - h))
    JT = -(-wmax // 2) - 2
    ver("(2b) b >= floor(k/2)+C(J,2)+J", b - (k//2 + comb(J, 2) + J))
    ver("(2T) Lam3 >= floor(h/2)+C(JT,2)+JT", Lam3 - (h//2 + comb(JT, 2) + JT))
    ver("(2c) b+1 >= clases", b + 1 - nclases)
    ver("(2d) Lam3 >= h", Lam3 - h)
    ver("(2e) b >= (|L0|-1)(|L1|-1)+1", b - ((len(L0) - 1)*(len(ws[1][1]) - 1) + 1))
if sys.argv[1] == "catalogo":
    cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
    for m in range(4, 10):
        for trip in cat[m]:
            L = lineas(m, trip)
            if any(len(x) == m for x in L): continue
            for bits in range(1 << m):
                medir(range(m), L, [1 + ((bits >> p) & 1) for p in range(m)])
else:
    rng = random.Random(int(sys.argv[2]))
    for it in range(int(sys.argv[3])):
        q = rng.choice([3, 5, 7]); P, lines = pg_lines(q)
        sub = rng.sample(range(len(P)), rng.randint(6, min(len(P), 30)))
        Ls = [frozenset(x) for x in restrict(sub, lines)]
        if any(len(x) == len(sub) for x in Ls): continue
        w = {p: rng.choice([1, 2]) for p in sub}
        medir(sub, Ls, w)
for kname in sorted(tot):
    print(json.dumps({"desigualdad": kname, "casos": tot[kname], "fallas": falla[kname], "holgura minima": holg[kname]}))
