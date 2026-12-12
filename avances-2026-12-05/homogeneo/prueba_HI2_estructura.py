# Busqueda de contraejemplos a HI en familias con estructura que el primer intento no probo.
# Cada patron se decide con la busqueda completa con poda de buscar_sigma.py (tope de nodos). "NO EXISTE" = contraejemplo.
# Familias:
#   duro m      : generaliza el patron duro de 7 puntos (RESULTADO.md §5): punto 0, lados A y B de m puntos,
#                 1-factorizaciones de {0}∪A y {0}∪B, y un cuadrado latino al azar entre A y B (m impar).
#   steiner     : S(2,4,13) = PG(2,3); cada recta de 4 puntos da 3 lugares de 2 pares; luego fusiones al azar.
#   arco q      : arco al azar (sin 3 colineales) en AG(2,q), q primo; lugar = pendiente de la recta.
#   hall        : arco al azar en el plano de Hall de orden 9 (plano de traslacion no desarguesiano); lugar = direccion.
#   tres k      : patrones con casi todos los lugares de 3 pares.
# Uso: python3 prueba_HI2_estructura.py FAMILIA PARAM CANT SEMILLA TOPE
import sys, random, time, itertools
from buscar_sigma import buscar
from particulas import orden_de_lugares, control_F

def valida_patron(k, bl):
    vistos = set()
    for b in bl:
        pts = [x for e in b for x in e]; assert len(pts) == len(set(pts)), "no es emparejamiento"
        for e in b:
            e = tuple(sorted(e)); assert e not in vistos; vistos.add(e)
    assert len(vistos) == k * (k - 1) // 2, "faltan pares"

def unofact(vs, rng):
    """1-factorizacion al azar de K sobre vs (|vs| par), por vuelta atras."""
    n = len(vs); E = {frozenset(e) for e in itertools.combinations(vs, 2)}
    def emp(libres, usadas):
        if not libres: yield []; return
        a = libres[0]
        cs = [b for b in libres[1:] if frozenset((a, b)) not in usadas]; rng.shuffle(cs)
        for b in cs:
            resto = [x for x in libres if x not in (a, b)]
            for m in emp(resto, usadas): yield [(a, b)] + m
    def rec(usadas, facs):
        if len(facs) == n - 1: return facs
        for m in emp(list(vs), usadas):
            r = rec(usadas | {frozenset(e) for e in m}, facs + [m])
            if r: return r
            break
        return None
    while True:
        r = rec(frozenset(), [])
        if r: return r

def latino(m, rng):
    """Cuadrado latino al azar por vuelta atras con orden aleatorio (no necesariamente de grupo)."""
    L = [[None] * m for _ in range(m)]
    def rec(c):
        if c == m * m: return True
        i, j = divmod(c, m); opts = [x for x in range(m) if all(L[i][jj] != x for jj in range(j)) and all(L[ii][j] != x for ii in range(i))]
        rng.shuffle(opts)
        for x in opts:
            L[i][j] = x
            if rec(c + 1): return True
        L[i][j] = None; return False
    rec(0); return L

def es_de_grupo_ciclico(L):
    m = len(L)
    # isotopia a Z_m: prueba barata (filas como permutaciones de la primera): se informa solo como dato
    return None

def duro(m, rng):
    A = list(range(1, m + 1)); B = list(range(m + 1, 2 * m + 1)); k = 2 * m + 1
    bl = [list(f) for f in unofact([0] + A, rng)] + [list(f) for f in unofact([0] + B, rng)]
    L = latino(m, rng)
    for c in range(m): bl.append([(A[i], B[j]) for i in range(m) for j in range(m) if L[i][j] == c])
    return k, bl

def steiner(rng, pfus):
    # PG(2,3): puntos = vectores no nulos de GF(3)^3 modulo escalares
    pts = []
    for v in itertools.product(range(3), repeat=3):
        if v == (0, 0, 0): continue
        f = next(x for x in v if x)
        w = tuple((x * (1 if f == 1 else 2)) % 3 for x in v)
        if w not in pts: pts.append(w)
    rectas = []
    for l in pts:
        r = [i for i, p in enumerate(pts) if sum(a * b for a, b in zip(l, p)) % 3 == 0]
        rectas.append(r)
    bl = []
    for r in rectas:
        a, b, c, d = r
        bl += [[(a, b), (c, d)], [(a, c), (b, d)], [(a, d), (b, c)]]
    # fusiones al azar de lugares disjuntos
    rng.shuffle(bl); out = []
    for b in bl:
        cand = [o for o in out if not ({x for e in o for x in e} & {x for e in b for x in e})]
        if cand and rng.random() < pfus: rng.choice(cand).extend(b)
        else: out.append(list(b))
    return 13, out

def arco_afin(q, rng, tam):
    """Arco al azar en AG(2,q), q primo, por codicia; lugar = pendiente."""
    P = [(x, y) for x in range(q) for y in range(q)]
    def pend(p, r):
        if p[0] == r[0]: return "inf"
        return ((r[1] - p[1]) * pow(r[0] - p[0], q - 2, q)) % q
    while True:
        rng.shuffle(P); A = []
        for p in P:
            ok = True
            for a, b in itertools.combinations(A, 2):
                # p colineal con a, b?
                if pend(a, b) == pend(a, p): ok = False; break
            if ok: A.append(p)
            if len(A) == tam: break
        if len(A) == tam: break
    lug = {}
    for i, j in itertools.combinations(range(tam), 2):
        lug.setdefault(pend(A[i], A[j]), []).append((i, j))
    return tam, list(lug.values())

# --- plano de Hall de orden 9 ---
def hall_quasicuerpo():
    # elementos (a, b) = a + b*lam, a, b en GF(3); f(c) = c^2 + 1 irreducible (r = 0, s = -1)
    E = [(a, b) for a in range(3) for b in range(3)]
    inv = {1: 1, 2: 2}
    def suma(x, y): return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3)
    def prod(x, z):
        a, b = x; c, d = z
        if d == 0: return ((a * c) % 3, (b * c) % 3)
        fc = (c * c + 1) % 3
        return ((a * c - b * inv[d] * fc) % 3, (a * d - b * c + b * 0) % 3)
    return E, suma, prod

def hall_plano():
    E, suma, prod = hall_quasicuerpo()
    pts = [(x, y) for x in E for y in E]
    for orden in ("xm", "mx"):
        rectas = []
        for m in E:
            for b in E:
                L = frozenset((x, suma(prod(x, m) if orden == "xm" else prod(m, x), b)) for x in E)
                rectas.append((("m", m), L))
        for c in E: rectas.append((("v",), frozenset((c, y) for y in E)))
        # control: todo par de puntos en exactamente una recta
        ok = True; idx = {}
        for d, L in rectas:
            for p, r in itertools.combinations(sorted(L), 2):
                if (p, r) in idx: ok = False; break
                idx[(p, r)] = d
            if not ok: break
        if ok and len(idx) == 81 * 80 // 2: return pts, rectas, orden
    raise RuntimeError("no es plano afin")

HALL = None
def arco_hall(rng, tam):
    global HALL
    if HALL is None: HALL = hall_plano()
    pts, rectas, _ = HALL
    linea_de = {}
    for d, L in rectas:
        for p, r in itertools.combinations(sorted(L), 2): linea_de[(p, r)] = (d, L)
    def ln(p, r): return linea_de[tuple(sorted((p, r)))]
    while True:
        P = list(pts); rng.shuffle(P); A = []
        for p in P:
            if all(p not in ln(a, b)[1] for a, b in itertools.combinations(A, 2)): A.append(p)
            if len(A) == tam: break
        if len(A) == tam: break
    lug = {}
    for i, j in itertools.combinations(range(tam), 2):
        d = ln(A[i], A[j])[0]
        lug.setdefault(d, []).append((i, j))
    return tam, list(lug.values())

def tres(k, rng):
    pares = list(itertools.combinations(range(k), 2)); rng.shuffle(pares); bl = []
    for e in pares:
        c = [b for b in bl if len(b) < 3 and all(not (set(e) & set(f)) for f in b)]
        if c: max(c, key=len).append(e) if rng.random() < 0.7 else rng.choice(c).append(e)
        else: bl.append([e])
    return k, bl

if __name__ == "__main__":
    fam, par, cant, sem, tope = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    rng = random.Random(sem); t0 = time.time(); con = cortadas = noex = 0; peor = 0
    for _ in range(cant):
        if fam == "duro": k, bl = duro(int(par), rng)
        elif fam == "steiner": k, bl = steiner(rng, float(par))
        elif fam == "arco": q, tam = map(int, par.split(",")); k, bl = arco_afin(q, rng, tam)
        elif fam == "hall": k, bl = arco_hall(rng, int(par))
        elif fam == "tres": k, bl = tres(int(par), rng)
        valida_patron(k, bl)
        sigma, nodos = buscar(k, bl, rng, tope)
        if sigma is not None:
            om = orden_de_lugares(k, bl, sigma); assert om is not None and control_F(k, bl, sigma, om)
            con += 1; peor = max(peor, nodos)
        elif nodos > tope: cortadas += 1; print("CORTADA:", bl, flush=True)
        else: noex += 1; print("NO EXISTE ORDEN (busqueda completa):", bl, flush=True)
    tam = {}
    print("%s %s: %d patrones (ultimo: k = %d, %d lugares, tamanos %s); con orden %d; cortadas %d; sin orden %d; nodos max %d (%.0f s)"
          % (fam, par, cant, k, len(bl), sorted({len(b) for b in bl}), con, cortadas, noex, peor, time.time() - t0), flush=True)
