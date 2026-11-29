# Control de la Proposición 15.1: con las unidades en L0 de masa máxima, el proceso par del D' bicolor,
# corrido primero, termina. Es el D' fino del subperfil par sobre el tablero a medias (dos-capas, Prop. V1 y V1.1).
# También mide la holgura por piso que falta para las marcas: celdas libres del D' a medias contra ladrillos impares.
import sys, json, random, pickle
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, pg_lines, restrict
from perfiles import lineas
from bicolor import Proceso
from haz import dprima_filas
from collections import Counter
st = Counter()
def probar(G, L0):
    X = [p for p in G.pts if p not in L0]; x = len(X); K = G.wl(L0)
    sec = [L for L in G.lines if L != L0]
    par = [len(L) - 1 for L in sec if not any(G.w[p] == 1 for p in L)]
    free = sorted([x] * K + [l for l in range(1, x) for _ in range(2)])
    PE = Proceso(par, False, x); st["instancias"] += 1
    while PE.activo():
        r = PE.ronda(free)
        if r is not None: st["proceso par falla: " + r] += 1; return
    st["proceso par termina"] += 1
    # D' a medias (perfil p_L = cantidad de dobles) sobre floor(K/2) filas completas
    p = [sum(1 for q in L if G.w[q] == 2) for L in sec]
    libres = list(range(1, x)) + [x] * (K // 2)
    ch, why = dprima_filas(x, [v - 1 for v in p], libres)
    st["D' a medias termina"] += ch is not None
cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
for m in range(4, 10):
    for trip in cat[m]:
        Ls = lineas(m, trip)
        if any(len(z) == m for z in Ls): continue
        for bits in range(1 << m):
            w = {q: 1 + ((bits >> q) & 1) for q in range(m)}
            U = set(q for q in range(m) if w[q] == 1)
            if not U: continue
            ms = [sum(w[q] for q in L) for L in Ls]; K = max(ms)
            C = [L for L, mm in zip(Ls, ms) if mm == K and U <= L]
            if not C: continue
            G = Geo(range(m), [set(z) for z in Ls], w)
            probar(G, [L for L in G.lines if L == C[0]][0])
rng = random.Random(77); c0 = 0
while c0 < 1500:
    q = rng.choice([5, 7, 7, 11, 11]); P, lines = pg_lines(q)
    L0 = lines[rng.randrange(len(lines))]
    resto = [i for i in range(len(P)) if i not in L0]
    a = rng.sample(L0, rng.randint(2, len(L0))); X = rng.sample(resto, rng.randint(3, min(len(resto), 30)))
    pts = a + X; nu = rng.randint(1, len(a)); U = a[:nu]
    w = {z: 2 for z in pts}; w.update({u: 1 for u in U})
    try: G = Geo(pts, restrict(pts, lines), w)
    except AssertionError: continue
    K = max(G.wl(L) for L in G.lines)
    C = [L for L in G.lines if G.wl(L) == K and set(U) <= L]
    if not C: continue
    c0 += 1; probar(G, C[0])
print(json.dumps(st)); open("control_par_primero.log", "w").write(json.dumps(st) + "\n")
