# Biblioteca propia de la revision. No importa uneje_lib.py ni verificar.py ni nada del autor.
# Geometria de gp5 con anfitriones, clases, filas, Lema 4 (numerico y z3), region exacta por programa dinamico,
# polinomio h por formula de Tutte propia y multicomplejo completo.
import itertools, os, ast, json, gzip, random
from fractions import Fraction

AQUI = os.path.dirname(os.path.abspath(__file__))

def _cargar_configuraciones():
    # Solo para el indice ci -> configuracion: se extraen las funciones puras de barrer_liviano.py.
    src = open(os.path.join(AQUI, "..", "recta-liviana", "barrer_liviano.py")).read()
    ns = {"itertools": itertools}
    for nd in ast.parse(src).body:
        if isinstance(nd, ast.FunctionDef) and nd.name in ("rectas", "emparejamientos", "imagen", "configuraciones", "camaras"):
            exec(compile(ast.Module([nd], []), "x", "exec"), ns)
    return ns["configuraciones"](5), ns["camaras"]
_CONFS = None
def configuraciones():
    global _CONFS
    if _CONFS is None: _CONFS = _cargar_configuraciones()[0]
    return _CONFS

class Geo:
    """N = L u R, R = r0..r4 en posicion general. conf = (M, S): M pares de rectas de R con anfitrion comun, S rectas de R con anfitrion propio."""
    def __init__(self, conf, nfree_extra=0):
        M, S = conf
        self.pos = [[tuple(x) for x in e] for e in M] + [[tuple(l)] for l in S]
        nfree = max(0, 2 - len(self.pos)) + nfree_extra
        self.R = ["r%d" % i for i in range(5)]
        self.hosts = ["u%d" % i for i in range(len(self.pos))]
        self.free = ["f%d" % i for i in range(nfree)]
        self.L = self.hosts + self.free
        self.points = self.R + self.L
        hostline = {}
        for ui, ls in enumerate(self.pos):
            for (i, j) in ls: hostline[(min(i, j), max(i, j))] = "u%d" % ui
        lines = [frozenset(self.L)]
        for i, j in itertools.combinations(range(5), 2):
            s = {"r%d" % i, "r%d" % j}
            if (i, j) in hostline: s.add(hostline[(i, j)])
            lines.append(frozenset(s))
        for u in self.L:
            for r in self.R:
                if not any(u in l and r in l for l in lines): lines.append(frozenset({u, r}))
        self.lines = lines
        self.lineof = {}
        for idx, l in enumerate(lines):
            for x, y in itertools.combinations(sorted(l), 2): self.lineof[(x, y)] = idx; self.lineof[(y, x)] = idx
        self.Rset = set(self.R); self.Lset = set(self.L)
    def collinear(self, Q):
        Q = set(Q)
        return len(Q) <= 2 or any(Q <= l for l in self.lines)
    def classes(self, Q, j):
        g = {}
        for x in Q:
            if x == j: continue
            g.setdefault(self.lineof[(j, x)], set()).add(x)
        return [frozenset(v) for v in g.values()]

def lugar(geo, j, cl):
    """Lugar de la clase `cl` en una etapa de R: el punto de L de la clase si lo hay; si no, el lugar virtual de la recta."""
    lp = [x for x in cl if x in geo.Lset]
    if lp:
        assert len(lp) == 1
        return lp[0]
    assert len(cl) == 1
    a, b = sorted((j, next(iter(cl))))
    return str(("v", a, b))

def etapas(geo, orden, omega=None, filas=None, sigma=None):
    """Devuelve (lista de etapas, sobrantes). Cada etapa: dict(j, opts) con opts = lista de filas (cada fila = lista de frozensets).
    - etapas de R: filas por omega (orden de lugares) o `filas` explicitas (P1: una por etapa).
    - etapas de L: rayos ordenados por sigma (primero el rayo con el punto que sigma borra antes) y la clase de L primera o ultima."""
    Q = set(geo.points); out = []
    sg = list(sigma) if sigma is not None else [x for x in orden if x in geo.Rset]
    sg += [r for r in geo.R if r not in sg]
    sigma_pos = {r: i for i, r in enumerate(sg)}
    if omega is not None:
        om = {p: i for i, p in enumerate(omega)}
        assert len(om) == len(omega), "omega con repetidos"
    for idx, j in enumerate(orden):
        assert not geo.collinear(Q), "la pila sigue con un resto colineal"
        cls = geo.classes(Q, j)
        if filas is not None:
            fila = [frozenset(c) for c in filas[idx]]
            assert sorted(map(sorted, fila)) == sorted(map(sorted, cls)), "clases distintas de la geometria en etapa %d" % idx
            opts = [fila]
        elif j in geo.Lset:
            ray = [c for c in cls if not (c & geo.Lset)]
            lcl = [c for c in cls if c & geo.Lset]
            assert len(lcl) <= 1
            assert all(c <= geo.Rset for c in ray)
            ray.sort(key=lambda c: min(sigma_pos[x] for x in c))
            opts = [lcl + ray, ray + lcl] if lcl else [ray]
        else:
            keyed = []
            for c in cls:
                p = lugar(geo, j, c); assert p in om, "lugar %s fuera de omega" % p
                keyed.append((om[p], c))
            assert len({k for k, _ in keyed}) == len(keyed), "dos clases en el mismo lugar"
            keyed.sort(key=lambda t: t[0]); opts = [[c for _, c in keyed]]
        out.append({"j": j, "opts": opts})
        Q.discard(j)
        if geo.collinear(Q): return out, list(orden[idx + 1:])
    raise AssertionError("la pila termina con resto no colineal")

def construir(geo, c):
    """Etapas de una construccion del certificado (familias OM, LF, IR, P1)."""
    f = c["familia"]
    if f == "OM":
        et, sob = etapas(geo, list(c["sigma"]), omega=c["omega"])
    elif f == "LF":
        full = list(c["P"]) + list(c["sigma"])
        if "orden" in c: assert c["orden"] == full[:len(c["orden"])]
        et, sob = etapas(geo, list(c.get("orden", full)), omega=c["omega"], sigma=c["sigma"])
    elif f == "IR":
        oc = list(c["orden_completo"]); assert c["orden"] == oc[:len(c["orden"])]
        et, sob = etapas(geo, list(c["orden"]), omega=c["omega"], sigma=[x for x in oc if x in geo.Rset])
    elif f == "P1":
        et, sob = etapas(geo, list(c["orden"]), filas=c["filas_en_muestra"])
    else:
        raise ValueError(f)
    return et, sob

# ---------- Lema 4 numerico ----------
def sumas_prefijas(fila, a):
    out = []; acc = 0
    for cl in fila[:-1]:
        acc += sum(a[p] for p in cl); out.append(acc)
    return out

def l4_num(a, filaA, filaB, jB):
    """Lema 4: cada suma prefija propia l' de B tiene una suma prefija propia l de A con l' <= l <= l' + a(jB)."""
    A = sumas_prefijas(filaA, a)
    return all(any(lp <= l <= lp + a[jB] for l in A) for lp in sumas_prefijas(filaB, a))

def region_num(a, et):
    """Programa dinamico: alcanzable[opcion] = existe cadena de elecciones con Lema 4 en cada transicion."""
    prev = [True] * len(et[0]["opts"])
    for s in range(1, len(et)):
        cur = []
        for fb in et[s]["opts"]:
            cur.append(any(prev[i] and l4_num(a, fa, fb, et[s]["j"]) for i, fa in enumerate(et[s - 1]["opts"])))
        prev = cur
    return any(prev)

def pilas_explicitas(et):
    return itertools.product(*[range(len(e["opts"])) for e in et])

def region_num_explicita(a, et):
    """Misma region, sin programa dinamico: prueba cada pila explicita."""
    for ch in pilas_explicitas(et):
        rows = [et[s]["opts"][ch[s]] for s in range(len(et))]
        if all(l4_num(a, rows[s], rows[s + 1], et[s + 1]["j"]) for s in range(len(et) - 1)): return ch
    return None

# ---------- Lema 4 en z3 ----------
def region_z3(z3, V, et):
    def pre(fila): return [z3.Sum([V[p] for cl in fila[:i + 1] for p in sorted(cl)]) for i in range(len(fila) - 1)]
    prev = [z3.BoolVal(True)] * len(et[0]["opts"])
    for s in range(1, len(et)):
        cur = []; d = V[et[s]["j"]]
        for fb in et[s]["opts"]:
            PB = pre(fb); ramas = []
            for i, fa in enumerate(et[s - 1]["opts"]):
                PA = pre(fa)
                l4 = z3.And([z3.Or([z3.And(lp <= l, l <= lp + d) for l in PA]) for lp in PB])
                ramas.append(z3.And(prev[i], l4))
            cur.append(z3.Or(ramas))
        prev = cur
    return z3.Or(prev)

# ---------- h-vector (formula de Tutte propia), multicomplejo ----------
def hvec(geo, a):
    """h(y) = sum_{T generador} y^(n-a(T)) prod_{p in T}(1-y^a_p) / (1-y)^3, con T subconjunto de puntos que no cabe en una recta."""
    pts = [p for p in geo.points if a[p] > 0]; n = sum(a[p] for p in pts)
    num = [0] * (n + 1)
    for mask in range(1, 1 << len(pts)):
        T = [pts[i] for i in range(len(pts)) if mask >> i & 1]
        if len(T) < 3 or geo.collinear(T): continue
        poly = [0] * (n + 1); poly[0] = 1
        for p in T:
            ap = a[p]; new = poly[:]
            for k in range(n + 1 - ap): new[k + ap] -= poly[k]
            poly = new
        sh = n - sum(a[p] for p in T)
        for k in range(n + 1 - sh): num[k + sh] += poly[k]
    for _ in range(3):
        acc = 0
        for k in range(n + 1): acc += num[k]; num[k] = acc
    assert all(x == 0 for x in num[n - 2:]), "resto no nulo: h no es polinomio de grado n-3"
    return num[:n - 2]

def multicomplejo(a, et, rows):
    """Gamma = union_s E_s x [c_{s-1}, c_s), con la pila `rows` (una fila por etapa)."""
    n = sum(a[p] for p in a); c = 0; G = set()
    for s, e in enumerate(et):
        W = n - c - a[e["j"]]; ls = sumas_prefijas(rows[s], a)
        assert sum(sum(a[p] for p in cl) for cl in rows[s]) == W
        for l in ls:
            for u in range(W - l):
                for v in range(l):
                    for z in range(c, c + a[e["j"]]): G.add((u, v, z))
        c += a[e["j"]]
    return G

def controlar_ideal(a, et, rows, h):
    """Devuelve lista de errores: ideal de orden, pureza y conteo por grado igual a h."""
    G = multicomplejo(a, et, rows); n = sum(a.values()); err = []
    for (u, v, z) in G:
        for d in ((u - 1, v, z), (u, v - 1, z), (u, v, z - 1)):
            if min(d) >= 0 and d not in G: err.append("no es ideal de orden"); return err
    cnt = [0] * (n - 2)
    for (u, v, z) in G:
        g = u + v + z
        if g > n - 3: err.append("grado mayor que n-3"); return err
        cnt[g] += 1
        if (u + 1, v, z) not in G and (u, v + 1, z) not in G and (u, v, z + 1) not in G and g != n - 3:
            err.append("maximal de grado %d != n-3" % g); return err
    if cnt != h: err.append("conteo distinto de h")
    return err

def camara_ok(a, orden):
    o = ["r" + ch for ch in orden]
    return all(a[o[i]] >= a[o[i + 1]] for i in range(4))
def restr_ge(geo, a, orden):
    o = ["r" + ch for ch in orden]; return any(a[u] >= a[o[2]] for u in geo.hosts)
def restr_gt(geo, a, orden):
    o = ["r" + ch for ch in orden]; return any(a[u] > a[o[2]] for u in geo.hosts)
def complemento_RL5g(geo, a, orden):
    """Negacion de 'todo anfitrion pesa a lo sumo el tercer punto mas pesado de R'."""
    return not all(a[u] <= sorted((a[r] for r in geo.R), reverse=True)[2] for u in geo.hosts)

def cargar_certs():
    out = []
    for pasada, fn in ((1, "certs_3ejes.jsonl.gz"), (2, "certs_3ejes_segunda.jsonl.gz")):
        for l in gzip.open(os.path.join(AQUI, fn), "rt"):
            d = json.loads(l); d["pasada"] = pasada; out.append(d)
    return out

def hvec_np(geo, a):
    """Misma formula que hvec, con numpy: producto de (1-y^a_p) por mascara, acumulado."""
    import numpy as np
    pts = [p for p in geo.points if a[p] > 0]; m = len(pts); n = sum(a[p] for p in pts)
    prod = np.zeros((1 << m, n + 1), dtype=np.int64); prod[0, 0] = 1
    num = np.zeros(n + 1, dtype=np.int64)
    amask = [0] * (1 << m)
    for mask in range(1, 1 << m):
        low = (mask & -mask).bit_length() - 1; rest = mask & (mask - 1); ap = a[pts[low]]
        amask[mask] = amask[rest] + ap
        pr = prod[rest].copy(); pr[ap:] -= prod[rest][:n + 1 - ap]; prod[mask] = pr
        T = [pts[i] for i in range(m) if mask >> i & 1]
        if len(T) < 3 or geo.collinear(T): continue
        sh = n - amask[mask]; num[sh:] += pr[:n + 1 - sh]
    for _ in range(3): num = np.cumsum(num)
    assert not num[n - 2:].any(), "resto no nulo"
    return [int(x) for x in num[:n - 2]]

def h_fuerza_bruta(geo, a):
    """T_N(1,x) por definicion: suma sobre subconjuntos A de elementos (con paralelos) con rango 3 de (x-1)^(|A|-3). Solo masa chica."""
    import numpy as np
    elems = [p for p in geo.points for _ in range(a[p])]; n = len(elems)
    # polinomio en z = x-1
    coef = [0] * (n + 1)
    for mask in range(1 << n):
        A = {elems[i] for i in range(n) if mask >> i & 1}; k = bin(mask).count("1")
        if len(A) >= 3 and not geo.collinear(A): coef[k - 3] += 1
    # T(1,x) = sum coef[i] (x-1)^i ; h(y) = y^(n-3) T(1,1/y); (1/y - 1) = (1-y)/y => y^(n-3) * (1-y)^i / y^i
    h = [0] * (n - 2)
    from math import comb
    for i, c in enumerate(coef):
        if not c: continue
        # y^(n-3-i) * (1-y)^i
        for j in range(i + 1):
            e = n - 3 - i + j
            if e < 0 or e > n - 3: raise AssertionError("exponente fuera de rango")
            h[e] += c * comb(i, j) * (-1) ** j
    return h
