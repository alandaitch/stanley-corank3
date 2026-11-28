# Revisión de los ejemplos declarados en la sección 7.
# 1) Contraejemplo a0 = 0, n = 21 (contraejemplo_pistas.json): datos, búsqueda exacta y pila del MILP.
# 2) PG(2,5) con una recta de unidades: pistas declaradas, pila del Teorema P y h.
# 3) Falla voraz x = 12, u0 = 12: pistas declaradas, pila del Teorema P y h.
#    La geometría se regenera con el generador del autor (sólo para leer los datos).
import sys, json, os, random
from geo import pg, restringir, vector_h, verificar_pve
from pistas_rev import datos, algoritmo_H, control_sistema, pila_P, Falla, R
from exacto import existe_sistema

AQUI = os.path.dirname(os.path.abspath(__file__))
MA = os.path.join(AQUI, "..", "..", "..", "avances-2026-11-28", "m-arriba")
out = {}

def norm(p, q):
    p = [c % q for c in p]
    for c in p:
        if c:
            inv = pow(c, q - 2, q)
            return tuple((d * inv) % q for d in p)

# 1)
J = json.load(open(os.path.join(MA, "contraejemplo_pistas.json")))
q = J["q"]; P, lines = pg(q); idx = {p: i for i, p in enumerate(P)}
X = [idx[norm(p, q)] for p in J["X"]]; L0p = [idx[norm(p, q)] for p in J["L0"]]
pts = L0p + X
Ls = restringir(pts, lines)
w = {p: 2 for p in X}; w.update({p: 1 for p in L0p})
L0 = [L for L in Ls if set(L0p) <= L][0]
D = datos(pts, Ls, w, L0)
RU = [sum(R(ms, c) for ms in D["haces"].values()) for c in range(1, 4)]
RE = [R(D["E"], c) for c in range(1, 3)]
K = D["K"]; maxsec = max(sum(w[p] for p in L) for L in Ls if L != L0)
try:
    algoritmo_H(D); alg = "termina"
except Falla as e:
    alg = "falla: " + str(e)
est, sis = existe_sistema(D, tiempo=300)
h = vector_h(pts, Ls, w)
pis = json.loads(open(os.path.join(MA, "fallas_milp_3.log")).readline())["pisos"]
okm = verificar_pve([(2, c) for c in pis], h, D["n"])
out["contraejemplo"] = dict(n=D["n"], K=K, x=D["x"], a0=D["a0"], u0=D["u0"], RU=RU, RE=RE, nE=len(D["E"]),
                            masa_sec_max=maxsec, algoritmo_H=alg, sistema_exacto=est, pila_milp=okm,
                            impares_por_piso=[sum(1 for v in c if v % 2) for c in pis])

# 2)
q = 5; P, lines = pg(q); L0 = lines[0]
pts = list(range(len(P))); w = {p: 2 for p in pts}; w.update({p: 1 for p in L0})
D = datos(pts, lines, w, L0)
pistas = [[24, 19, 15, 12], [23, 18, 14, 6], [22, 17, 13, 5], [21, 16, 8, 4], [20, 11, 7, 2], [10, 9, 3, 1]]
ok, msg = control_sistema(D, pistas, [])
pisos = pila_P(D, pistas, [], random.Random(2))
out["PG(2,5)"] = dict(n=D["n"], K=D["K"], sistema=msg, pila=verificar_pve(pisos, vector_h(pts, lines, w), D["n"]))
try:
    algoritmo_H(D); out["PG(2,5)"]["algoritmo_H"] = "termina"
except Falla as e:
    out["PG(2,5)"]["algoritmo_H"] = "falla: " + str(e)

# 3) generador del autor, sólo lectura
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "avances-2026-11-28", "pesos-uno-y-dos"))
from nucleo import Geo, pg_lines, restrict
rng = random.Random(3); c0 = 0
while c0 < 1500:
    qq = rng.choice([3, 5, 7, 7, 11]); PP, lin = pg_lines(qq)
    L0 = lin[rng.randrange(len(lin))]
    resto = [i for i in range(len(PP)) if i not in L0]
    a = rng.sample(L0, rng.randint(2, len(L0))); Xs = rng.sample(resto, rng.randint(2, min(len(resto), 24)))
    pts = a + Xs; nu = rng.randint(1, len(a)); U = a[:nu]
    w = {p: 2 for p in pts}; w.update({p: 1 for p in U})
    try:
        G = Geo(pts, restrict(pts, lin), w)
    except AssertionError:
        continue
    K = max(G.wl(L) for L in G.lines)
    C = [L for L in G.lines if G.wl(L) == K and set(U) <= L]
    if not C:
        continue
    c0 += 1
    if qq == 11 and len(Xs) == 12 and nu == 12 and len(C[0]) == 12:
        Ls = [frozenset(L) for L in G.lines]
        D = datos(pts, Ls, w, frozenset(C[0]))
        pistas = [[8, 6, 1], [9, 7], [2], [3], [4], [5], [10], [11], [], [], [], []]
        ok, msg = control_sistema(D, pistas, [])
        hh = vector_h(pts, Ls, w)
        pisos = pila_P(D, pistas, [], random.Random(4))
        try:
            algoritmo_H(D); alg = "termina"
        except Falla as e:
            alg = "falla: " + str(e)
        out["x=12"] = dict(n=D["n"], K=D["K"], x=D["x"], a0=D["a0"],
                           RU=[sum(R(ms, c) for ms in D["haces"].values()) for c in range(1, 4)],
                           nE=len(D["E"]), sistema=msg, pila=verificar_pve(pisos, hh, D["n"]), algoritmo_H=alg,
                           exacto=existe_sistema(D, tiempo=300)[0])
        break
print(json.dumps(out, indent=1))
