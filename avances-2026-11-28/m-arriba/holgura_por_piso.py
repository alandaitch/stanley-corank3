# ¿Qué falta para pasar del D' a medias (dos-capas, Prop. V1.1) a una pila gruesa?
# Las cadenas del D' a medias pagan R^E_i + R^O_{i+1}. Un ladrillo con j etiquetas vivas es par (2j+2) o impar (2j+3).
# Cada ladrillo impar pide una celda libre en su piso. El piso s tiene c_s = 2 u_s + (K mod 2) celdas libres.
# Condición (F5): existen cantidades w_s(j) <= r_s(j) con suma_s w_s(j) = #{L impar: d_L >= j+2} y suma_j w_s(j) <= c_s.
# Es un flujo máximo. Aquí se mide en el catálogo y al azar, con las unidades en L0 de masa máxima.
import sys, json, random, pickle
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, pg_lines, restrict
from perfiles import lineas
from haz import dprima_filas
from collections import Counter
st = Counter(); testigos = []
def probar(G, L0, tag):
    X = [p for p in G.pts if p not in L0]; x = len(X); K = G.wl(L0)
    sec = [L for L in G.lines if L != L0]
    d = [sum(1 for q in L if G.w[q] == 2) for L in sec]
    impar = [any(G.w[q] == 1 for q in L) for L in sec]
    Kf = K // 2
    ch, why = dprima_filas(x, [v - 1 for v in d], list(range(1, x)) + [x] * Kf)
    st["instancias"] += 1
    if ch is None: st["D' a medias falla"] += 1; return
    Jf = max(d) - 2
    gamma = {j: sum(1 for v, o in zip(d, impar) if o and v >= j + 2) for j in range(1, Jf + 1)}
    total = sum(gamma.values())
    if total == 0: st["sin ladrillos impares"] += 1; st["(F5) vale"] += 1; return
    r = Counter(); c = {}
    for s in range(1, x + 1):
        masa = 0
        for lab in ch:
            j = sum(1 for l in lab if l >= s)
            if j >= 1: r[(s, j)] += 1; masa += 1 + j
        c[s] = 2 * (Kf + x - s - masa) + (K % 2)
    niveles = [j for j in gamma if gamma[j] > 0]; N = 2 + len(niveles) + x
    fuente, pozo = 0, 1; nid = {j: 2 + i for i, j in enumerate(niveles)}; pid = {s: 2 + len(niveles) + s - 1 for s in range(1, x + 1)}
    filas, cols, caps = [], [], []
    for j in niveles:
        filas.append(fuente); cols.append(nid[j]); caps.append(gamma[j])
        for s in range(1, x + 1):
            if r[(s, j)] > 0: filas.append(nid[j]); cols.append(pid[s]); caps.append(r[(s, j)])
    for s in range(1, x + 1):
        if c[s] > 0: filas.append(pid[s]); cols.append(pozo); caps.append(c[s])
    M = csr_matrix((np.array(caps, dtype=np.int32), (filas, cols)), shape=(N, N))
    f = maximum_flow(M, fuente, pozo).flow_value
    if f == total: st["(F5) vale"] += 1
    else:
        st["(F5) falla"] += 1
        if len(testigos) < 5: testigos.append({"caso": tag, "n": G.n, "K": K, "x": x, "pedido": total, "flujo": int(f), "celdas por piso": [c[s] for s in range(1, x + 1)]})
cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
for m in range(4, 10):
    for gi, trip in enumerate(cat[m]):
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
            probar(G, [L for L in G.lines if L == C[0]][0], ["catalogo", m, gi, bits])
cat_st = dict(st)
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
    c0 += 1; probar(G, C[0], ["azar", q, len(X), len(C[0]) - nu, nu])
print("catalogo:", json.dumps(cat_st)); print("total:", json.dumps(st))
out = open("holgura_por_piso.log", "w"); print(json.dumps({"catalogo": cat_st, "total": dict(st)}), file=out)
for t in testigos: print("testigo", json.dumps(t)); print("testigo", json.dumps(t), file=out)
