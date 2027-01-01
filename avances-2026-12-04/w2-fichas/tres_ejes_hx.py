# Teorema HX: R en posicion general. Todo punto de L pesa 1 o al menos a(R), salvo a lo sumo dos (peso cualquiera).
# Certificado en 3 ejes: Gamma'' = pila H2 de N'' por el eje y; los demas puntos no unitarios de L se pelan con W1:
# por el eje x (p_2 afuera) y por el eje z (p_1 afuera, despues los pesados sobrantes).
# Control: se arma Gamma con la construccion del Teorema 1' (gamma de gp5_4_ag_lib.py, de otra IA) y se chequea
# ideal de orden, pureza y conteo contra la formula de h.
# Uso: python3 tres_ejes_hx.py SEMILLA CANTIDAD [negativo]
import random, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from gp5_4_ag_lib import Geo, full_check_3axis

NEGATIVO = False; FORZAR = set()

def certificado(geo, a, rng):
    """Devuelve la lista de etapas (punto, eje, (e, f), clases ordenadas), de afuera hacia adentro, o None si no aplica."""
    R = list(geo.R); L = list(geo.L); setR = set(R)
    aR = sum(a[r] for r in R)
    nou = [u for u in L if a[u] != 1]
    V = [u for u in nou if a[u] >= aR or u in FORZAR]
    P = [u for u in nou if a[u] < aR and u not in FORZAR]
    if len(P) > 2:
        V2 = sorted(V, key=lambda u: a[u]); return None
    # elegir extremos h1, h2 y puntos a pelar
    if len(nou) <= 2:
        h = nou + [None, None]; h1, h2 = h[0], h[1]; pelar_z = []; pelar_x = []
    elif len(V) == 1:            # tres no unitarios: un pesado y dos cualesquiera
        h1 = V[0]; h2 = P[0]; pelar_x = [P[1]]; pelar_z = []
    else:
        h1, h2 = V[0], V[1]; resto = V[2:]
        pelar_z = P[:1] + resto; pelar_x = P[1:2]
    etapas = []; Q = set(geo.points)
    def clases_L(u):       # clases de Q/u: rayos en R (el que queda de L va ultimo)
        cl = geo.classes(Q, u)
        return [c for c in cl if c <= setR], [c for c in cl if not (c <= setR)]
    for u in pelar_z:      # eje z: escalera en (x, y); cortes = sumas prefijas de rayos, la clase de L ultima
        Rc, Lc = clases_L(u); rng.shuffle(Rc)
        etapas.append((u, 2, (0, 1), Rc + Lc)); Q.discard(u)
    for u in pelar_x:      # eje x: escalera en (z, y)
        Rc, Lc = clases_L(u); rng.shuffle(Rc)
        etapas.append((u, 0, (2, 1), Rc + Lc)); Q.discard(u)
    r1 = rng.choice(R)
    sigma = [r1] + sorted([r for r in R if r != r1], key=lambda r: -a[r])
    for q in sigma:        # eje y: pila H2 de N''; escalera en (z, x): primera clase la de h1, ultima la de h2
        cl = geo.classes(Q, q)
        c1 = [c for c in cl if h1 in c]; c2 = [c for c in cl if h2 in c]
        medio = [c for c in cl if h1 not in c and h2 not in c]; rng.shuffle(medio)
        etapas.append((q, 1, (2, 0), c1 + medio + c2)); Q.discard(q)
    return etapas

if __name__ == "__main__":
    seed, cnt = int(sys.argv[1]), int(sys.argv[2])
    NEGATIVO = len(sys.argv) > 3 and sys.argv[3] == "negativo"
    rng = random.Random(seed)
    ok = mal = salto = 0; por_caso = {}
    while ok + mal < cnt:
        pres = set(x for x in ["A", "B", "C", "h1", "h2", "h3", "h4"] if rng.random() < 0.8)
        g = Geo(pres, rng.randint(0, 2))
        if len(g.L) < 4: continue
        a = {r: rng.randint(1, 3) for r in g.R}
        aR = sum(a[r] for r in g.R)
        for u in g.L: a[u] = 1
        Ls = list(g.L); rng.shuffle(Ls)
        nV = rng.randint(0, 3); nP = rng.randint(0, 2)
        for u in Ls[:nV]: a[u] = aR + rng.randint(0, 2)
        for u in Ls[nV:nV + nP]: a[u] = rng.randint(2, aR - 1)
        if NEGATIVO and nV >= 1:          # control negativo: un "pesado" pasa a pesar poco, pero se lo trata como pesado
            b = Ls[rng.randrange(nV)]; a[b] = rng.randint(2, max(2, aR // 3)); FORZAR.clear(); FORZAR.add(b)
        if sum(a.values()) > 62: salto += 1; continue
        et = certificado(g, a, rng)
        if et is None: continue
        if len(g.L) - sum(1 for e in et if e[1] != 1) < 2: continue      # deben quedar al menos dos puntos de L en N''
        r, msg = full_check_3axis(g, a, et)
        caso = (nV, nP)
        por_caso.setdefault(caso, [0, 0])
        if r: ok += 1; por_caso[caso][0] += 1
        else:
            mal += 1; por_caso[caso][1] += 1
            if mal <= 6 and not NEGATIVO: print("FALLA", caso, sorted(pres), a, [(e[0], e[1]) for e in et], msg)
    print("Teorema HX%s: certificados correctos %d, fallas %d (saltadas por masa %d)" % (" (CONTROL NEGATIVO)" if NEGATIVO else "", ok, mal, salto))
    for c in sorted(por_caso): print("   pesados %d, cualesquiera %d: correctos %d, fallas %d" % (c[0], c[1], por_caso[c][0], por_caso[c][1]))
