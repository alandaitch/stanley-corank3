# Biblioteca: pilas de 1 eje con estructura para N = L ∪ R, |R| = 5 en posicion general.
# Familia LF ("primero L, despues recta fija"): borra una lista P de puntos de L y despues todo R con una pila de recta fija.
# En la etapa de un punto u de L las clases son los rayos de u en R y una clase con los demas puntos de L.
# La validez de toda pila de 1 eje es el Lema 4 entre etapas seguidas (RESULTADO.md, seccion 4).
# Este archivo no cambia programas existentes: los importa.
import os, sys, itertools, random
AQUI = os.path.dirname(os.path.abspath(__file__))
for sub in (("..", "cubrimiento"), ("..", "recta-liviana"), ("..", "..", "avances-2026-12-04", "w2-fichas"), ("..", "..", "avances-2026-12-02", "insercion")):
    sys.path.insert(0, os.path.join(AQUI, *sub))
import z3
import recta_fija as _RF0
from sondeo_general import GeoGen
from gp5_4_ag_lib import check_1axis, full_check_1axis
from cubrir_exacto import formula_pila
import cubrir_rl as CRL
from cubrir_rl import GeoRL, SubL, filas_om
import barrer_liviano as BL

class _RF:
    """Pilas de recta fija con la geometria general de cubrir_rl (R con o sin ternas colineales).
    El lugar de una clase es el punto de L presente de su recta, o el lugar virtual de la recta."""
    lugares = staticmethod(_RF0.lugares)
    fallas = staticmethod(_RF0.fallas)
    tablas = staticmethod(CRL.tablas)
    @staticmethod
    def buscar_omega(g, a, iteraciones=6000, rng=None, sigmas=None):
        rng = rng or random.Random(0)
        if sigmas is None:
            sigmas = [[r1] + sorted([r for r in g.R if r != r1], key=lambda r: (-a[r], r)) for r1 in g.R]
        h = CRL.buscar_omega(g, a, iteraciones, rng, sigmas)
        if h is None: return None
        sigma, om = h
        return sigma, om, list(zip(sigma, filas_om(g, sigma, om)))
RF = _RF

RES_IDX = {"segundo": 1, "tercero": 2, "cuarto": 3}

def geo(ci, tipo="gp5"):
    """Geometria (GeoRL) de la configuracion ci. gp5: indice de barrer_liviano.configuraciones(5); otros tipos: cubrir_rl.configuraciones."""
    if tipo == "gp5":
        M, S = BL.configuraciones(5)[ci]; k, largas = 5, []
    else:
        k, largas, reps, _ = CRL.configuraciones(tipo); M, S = reps[ci]
    pos = [[tuple(e[0]), tuple(e[1])] for e in M] + [[tuple(l)] for l in S]; nfree = max(0, 2 - len(pos))
    return GeoRL(k, largas, pos, nfree), pos, nfree

def cortes(ws):
    out = []; s = 0
    for w in ws[:-1]:
        s += w; out.append(s)
    return out

def cubre(C, Cn, d):
    """Lema 4: cada corte de Cn tiene un corte de C en [l', l' + d]. C y Cn ordenados."""
    i = 0
    for lp in Cn:
        while i < len(C) and C[i] < lp: i += 1
        if i >= len(C) or C[i] > lp + d: return False
    return True

def faltan(C, Cn, d):
    f = 0; i = 0
    for lp in Cn:
        while i < len(C) and C[i] < lp: i += 1
        if i >= len(C) or C[i] > lp + d: f += 1
    return f

def valida_num(a, orden, filas):
    W = [cortes([sum(a[x] for x in cl) for cl in f]) for f in filas]
    return all(cubre(W[s], W[s + 1], a[orden[s + 1]]) for s in range(len(orden) - 1))

def clases_L(g, Q, u):
    """Clases de Q en u (u en L): rayos (subconjuntos de R) y la clase de L."""
    setR = set(g.R); cl = g.classes(Q, u)
    rayos = [c for c in cl if c <= setR]; resto = [c for c in cl if not c <= setR]
    assert len(resto) <= 1
    return rayos, (resto[0] if resto else None)

def ordenes_L(g, a, Q, u):
    """Todos los ordenes de clases de la etapa de u, sin repetir conjuntos de cortes. Devuelve lista de (cortes, fila)."""
    rayos, cL = clases_L(g, Q, u); cl = rayos + ([cL] if cL else []); vistos = {}
    for pi in itertools.permutations(cl):
        c = tuple(cortes([sum(a[x] for x in c_) for c_ in pi]))
        if c not in vistos: vistos[c] = list(pi)
    return [(list(c), f) for c, f in vistos.items()]

def cadena_L(g, a, P):
    """Ordenes alcanzables de la ultima etapa de L. Devuelve dict cortes -> lista de filas (una por etapa de P)."""
    Q = set(g.points); alc = None
    for t, u in enumerate(P):
        ops = ordenes_L(g, a, Q, u); nuevo = {}
        for c, f in ops:
            if alc is None: nuevo[tuple(c)] = [f]; continue
            for cp, filas in alc.items():
                if cubre(list(cp), c, a[u]): nuevo[tuple(c)] = filas + [f]; break
        alc = nuevo; Q.discard(u)
        if not alc: return {}
    return alc

def buscar_LF(g, a, P, sigmas, rng, iteraciones=800):
    """Pila LF valida en a con lista P de L. Devuelve (orden, filas) o None. Busqueda local sobre omega, exacta sobre las etapas de L."""
    alc = cadena_L(g, a, P)
    if not alc: return None
    g2 = SubL(g, set(P)); fin = [list(c) for c in alc]
    for sigma in sigmas:
        tb = RF.tablas(g2, a, sigma); items = RF.lugares(tb); d1 = a[sigma[0]]
        def costo(om):
            rango = {x: i for i, x in enumerate(om)}
            f = RF.fallas(tb, a, sigma, rango)
            c1 = cortes([w for _, w, _ in sorted(tb[0], key=lambda x: rango[x[0]])])
            return f + min(faltan(C, c1, d1) for C in fin)
        for intento in range(2):
            om = items[:]; rng.shuffle(om); f = costo(om)
            for it in range(iteraciones):
                if f == 0: break
                i = rng.randrange(len(om)); j = rng.randrange(len(om))
                if i == j: continue
                x = om.pop(i); om.insert(j, x); f2 = costo(om)
                if f2 <= f or rng.random() < 0.02: f = f2
                else: om.pop(j); om.insert(i, x)
            if f == 0:
                filasR = filas_om(g2, sigma, om)
                c1 = cortes([sum(a[x] for x in cl) for cl in filasR[0]])
                for C in fin:
                    if cubre(C, c1, d1):
                        orden = list(P) + list(sigma); filas = alc[tuple(C)] + filasR
                        return orden, filas, om
    return None

def truncar(g, orden, filas):
    """Corta la pila cuando lo que queda es colineal. Las etapas cortadas tienen a lo sumo una clase: no agregan condiciones."""
    Q = set(g.points); n = 0
    for p in orden:
        if not g.rank3(Q): break
        Q.discard(p); n += 1
    assert all(len(f) <= 1 for f in filas[n:]), "etapa cortada con dos clases"
    return orden[:n], filas[:n]

def chequear(g, a, orden, filas):
    ok, msg = check_1axis(g, a, list(zip(orden, filas)))
    return ok, msg

# ---------- ordenes de clases de L dados por una regla ----------
# Una regla es una lista de pares (clave de rayos, posicion de la clase de L).
# Claves: "sigma" (rayo con el punto que sigma borra antes, primero), "sigmainv" (al reves),
#         "peso" (rayo mas pesado primero), "liviano" (rayo mas liviano primero). Posicion: "primero" o "ultimo".
def _orden_rayos(rayos, clave, sigma, a):
    pos = {r: i for i, r in enumerate(sigma)}
    if clave == "sigma": return sorted(rayos, key=lambda c: min(pos[x] for x in c))
    if clave == "sigmainv": return sorted(rayos, key=lambda c: -min(pos[x] for x in c))
    if clave == "peso": return sorted(rayos, key=lambda c: (-sum(a[x] for x in c), min(pos[x] for x in c)))
    if clave == "liviano": return sorted(rayos, key=lambda c: (sum(a[x] for x in c), min(pos[x] for x in c)))
    raise ValueError(clave)

def filas_regla(g, Q, u, sigma, a, regla):
    """Filas distintas (como tuplas de clases) que da la regla en la etapa de u."""
    rayos, cL = clases_L(g, Q, u); out = []
    for clave, lpos in regla:
        ro = _orden_rayos(rayos, clave, sigma, a)
        f = tuple(([cL] + ro) if lpos == "primero" else (ro + [cL])) if cL else tuple(ro)
        if f not in out: out.append(f)
    return out

def todas_filas(g, Q, u):
    rayos, cL = clases_L(g, Q, u); cl = rayos + ([cL] if cL else [])
    return [tuple(p) for p in itertools.permutations(cl)]

def etapas_L(g, a, P, sigma, regla):
    """Lista, por etapa de P, de filas candidatas."""
    Q = set(g.points); out = []
    for u in P:
        out.append(todas_filas(g, Q, u) if regla == "todo" else filas_regla(g, Q, u, sigma, a, regla)); Q.discard(u)
    return out

def alcanzables(a, P, cand):
    """Programa dinamico numerico: indices de filas de la ultima etapa con cadena valida. Devuelve dict indice -> lista de indices."""
    W = [[cortes([sum(a[x] for x in c) for c in f]) for f in fs] for fs in cand]
    alc = {i: [i] for i in range(len(cand[0]))}
    for t in range(1, len(P)):
        nuevo = {}
        for j in range(len(cand[t])):
            for i, cad in alc.items():
                if cubre(W[t - 1][i], W[t][j], a[P[t]]): nuevo[j] = cad + [j]; break
        alc = nuevo
        if not alc: return {}, W
    return alc, W

def buscar_LFr(g, a, P, sigmas, rng, regla, iteraciones=600):
    """Pila LF con ordenes de L dados por la regla. Devuelve dict o None."""
    g2 = SubL(g, set(P))
    for sigma in sigmas:
        cand = etapas_L(g, a, P, sigma, regla)
        alc, W = alcanzables(a, P, cand)
        if not alc: continue
        fin = [W[-1][i] for i in alc]
        tb = RF.tablas(g2, a, sigma); items = RF.lugares(tb); d1 = a[sigma[0]]
        def costo(om):
            rango = {x: i for i, x in enumerate(om)}
            c1 = cortes([w for _, w, _ in sorted(tb[0], key=lambda x: rango[x[0]])])
            return RF.fallas(tb, a, sigma, rango) + min(faltan(C, c1, d1) for C in fin)
        for intento in range(2):
            om = items[:]; rng.shuffle(om); f = costo(om)
            for it in range(iteraciones):
                if f == 0: break
                i = rng.randrange(len(om)); j = rng.randrange(len(om))
                if i == j: continue
                x = om.pop(i); om.insert(j, x); f2 = costo(om)
                if f2 <= f or rng.random() < 0.02: f = f2
                else: om.pop(j); om.insert(i, x)
            if f == 0:
                filasR = filas_om(g2, sigma, om); c1 = cortes([sum(a[x] for x in cl) for cl in filasR[0]])
                for i, cad in alc.items():
                    if cubre(W[-1][i], c1, d1):
                        filas = [list(cand[t][cad[t]]) for t in range(len(P))] + filasR
                        orden, filas = truncar(g, list(P) + list(sigma), filas)
                        return {"P": list(P), "sigma": list(sigma), "omega": om, "orden": orden, "filas": filas}
    return None

def _l4(fila, filan, d, V):
    from cubrir_exacto import suma, prefijos
    Ps = [suma(V, S) for S in prefijos(list(fila))]; Pn = [suma(V, S) for S in prefijos(list(filan))]
    return z3.And([z3.Or([z3.And(lp <= l, l <= lp + d) for l in Ps]) if Ps else z3.BoolVal(False) for lp in Pn])

def formula_LFr(g, c, regla, V, a_ref=None):
    """Region exacta de la UNION de las pilas LF (P, sigma, omega) con ordenes de L en la regla.
    Con claves que dependen de pesos ("peso", "liviano") los ordenes se fijan en el punto a_ref: la union es sobre esos ordenes."""
    P, sigma, om = c["P"], c["sigma"], c["omega"]
    g2 = SubL(g, set(P)); filasR = filas_om(g2, sigma, om)
    FR = formula_pila(filasR, sigma, V)
    cand = etapas_L(g, a_ref, P, sigma, regla)
    reach = [z3.BoolVal(True) for _ in cand[0]]
    for t in range(1, len(P)):
        reach = [z3.Or([z3.And(reach[i], _l4(cand[t - 1][i], cand[t][j], V[P[t]], V)) for i in range(len(cand[t - 1]))]) for j in range(len(cand[t]))]
    fin = z3.Or([z3.And(reach[i], _l4(cand[-1][i], filasR[0], V[sigma[0]], V)) for i in range(len(cand[-1]))])
    return z3.And(FR, fin)

# ---------- validez numerica de una construccion en otro punto (para medir regiones) ----------
def pre_OM(g, c):
    """Datos simbolicos fijos de una construccion OM o G1: (orden, filas)."""
    if c["familia"] == "OM": return c["sigma"], filas_om(g, c["sigma"], c["omega"])
    return c["orden"], c["filas"]

def pre_LF(g, c, regla, a_ref):
    g2 = SubL(g, set(c["P"])); filasR = filas_om(g2, c["sigma"], c["omega"])
    cand = etapas_L(g, a_ref, c["P"], c["sigma"], regla)
    return filasR, cand

def vale(g, c, pre, a):
    if c["familia"] in ("OM", "G1", "P1"):
        orden, filas = pre; return valida_num(a, orden, filas)
    filasR, cand = pre; P, sigma = c["P"], c["sigma"]
    if not valida_num(a, sigma, filasR): return False
    alc, W = alcanzables(a, P, cand)
    if not alc: return False
    c1 = cortes([sum(a[x] for x in cl) for cl in filasR[0]])
    return any(cubre(W[-1][i], c1, a[sigma[0]]) for i in alc)

# ---------- familia IR: recta fija intercalada ----------
# Datos: un orden de borrado 'orden' que mezcla puntos de L y todos los de R, un orden omega de lugares y una regla para las etapas de L.
# Lugares: los puntos de L y un lugar virtual por cada recta de R ("v", ri, rj). En una etapa de R, la clase de la recta por r
# va en el punto de L de esa recta si sigue presente; si no, en el lugar virtual de la recta. Las clases se ordenan por omega.
# En una etapa de L las clases se ordenan por la regla (rayos segun el orden de R dentro de 'orden', clase de L primera o ultima).
# La region es la union exacta sobre las elecciones de la regla (programa dinamico).
def lugares_IR(g):
    setR = set(g.R); out = list(g.L)
    for l in g.lines:
        rr = sorted(l & setR)
        if len(rr) >= 2: out.append(("v",) + tuple(rr))
    return out

def lugar_IR(g, Q, r, cl):
    setR = set(g.R); x = next(iter(cl)); l = next(l_ for l_ in g.lines if r in l_ and x in l_)
    lp = (l & Q) - setR
    if lp: return next(iter(lp))
    rr = sorted(l & setR)
    return ("v",) + tuple(rr)

def etapas_IR(g, a, orden, regla):
    """Por etapa: lista de filas candidatas. Las etapas de R tienen una sola fila, que depende de omega: se devuelve
    la lista (lugar, clase) sin ordenar. Las de L, las filas de la regla."""
    setR = set(g.R); Q = set(g.points); out = []
    sigmaR = [p for p in orden if p in setR]
    for p in orden:
        if p in setR: out.append(("R", [(lugar_IR(g, Q, p, cl), cl) for cl in g.classes(Q, p)]))
        else: out.append(("L", filas_regla(g, Q, p, sigmaR, a, regla)))
        Q.discard(p)
    return out

def _filas_IR(et, rango):
    res = []
    for tipo, x in et:
        if tipo == "R": res.append([tuple(cl for _, cl in sorted(x, key=lambda y: rango[y[0]]))])
        else: res.append(x)
    return res

def costo_IR(a, orden, filas_c):
    """Programa dinamico: minimo de cortes sin pareja sobre las elecciones; devuelve (costo, eleccion)."""
    W = [[cortes([sum(a[x] for x in c) for c in f]) for f in fs] for fs in filas_c]
    best = [(0, [i]) for i in range(len(W[0]))]
    for t in range(1, len(W)):
        d = a[orden[t]]; nb = []
        for j in range(len(W[t])):
            nb.append(min(((c + faltan(W[t - 1][i], W[t][j], d), cad + [j]) for i, (c, cad) in enumerate(best)), key=lambda z: z[0]))
        best = nb
    return min(best, key=lambda z: z[0])

def buscar_IR(g, a, orden, rng, regla, iteraciones=600, om0=None):
    et = etapas_IR(g, a, orden, regla); items = lugares_IR(g)
    for intento in range(2):
        om = list(om0) if (om0 and intento == 0) else items[:]
        if not (om0 and intento == 0): rng.shuffle(om)
        f, _ = costo_IR(a, orden, _filas_IR(et, {x: i for i, x in enumerate(om)}))
        for it in range(iteraciones):
            if f == 0: break
            i = rng.randrange(len(om)); j = rng.randrange(len(om))
            if i == j: continue
            x = om.pop(i); om.insert(j, x)
            f2, _ = costo_IR(a, orden, _filas_IR(et, {y: n for n, y in enumerate(om)}))
            if f2 <= f or rng.random() < 0.02: f = f2
            else: om.pop(j); om.insert(i, x)
        if f == 0:
            fc = _filas_IR(et, {y: n for n, y in enumerate(om)}); _, cad = costo_IR(a, orden, fc)
            filas = [list(fc[t][cad[t]]) for t in range(len(orden))]
            o2, f2 = truncar(g, list(orden), filas)
            return {"orden": o2, "orden_completo": list(orden), "omega": om, "filas": f2}
    return None

def formula_IR(g, c, regla, V, a_ref):
    orden = c["orden_completo"]; om = c["omega"]; rango = {x: i for i, x in enumerate(om)}
    fc = _filas_IR(etapas_IR(g, a_ref, orden, regla), rango)
    n = len(c["orden"]); fc = fc[:n]; orden = orden[:n]
    reach = [z3.BoolVal(True) for _ in fc[0]]
    for t in range(1, n):
        reach = [z3.Or([z3.And(reach[i], _l4(fc[t - 1][i], fc[t][j], V[orden[t]], V)) for i in range(len(fc[t - 1]))]) for j in range(len(fc[t]))]
    return z3.Or(reach)

def pre_IR(g, c, regla, a_ref):
    orden = c["orden_completo"]; rango = {x: i for i, x in enumerate(c["omega"])}
    n = len(c["orden"]); return orden[:n], _filas_IR(etapas_IR(g, a_ref, orden, regla), rango)[:n]

def vale_IR(pre, a):
    orden, fc = pre; return costo_IR(a, orden, fc)[0] == 0

def intercalar(Pseq, sigma, posiciones):
    """posiciones[i] = cantidad de puntos de R borrados antes de Pseq[i] (no decreciente)."""
    out = []; j = 0
    for i, u in enumerate(Pseq):
        while j < posiciones[i]: out.append(sigma[j]); j += 1
        out.append(u)
    return out + list(sigma[j:])

# ---------- forma IR de toda construccion LF, y automorfismos ----------
def concretar_IR(g, a, orden_completo, omega, regla):
    """Filas de una pila IR valida en a (eleccion de la regla por programa dinamico). None si no vale."""
    et = etapas_IR(g, a, orden_completo, regla); fc = _filas_IR(et, {x: i for i, x in enumerate(omega)})
    cost, cad = costo_IR(a, orden_completo, fc)
    if cost: return None
    filas = [list(fc[t][cad[t]]) for t in range(len(orden_completo))]
    return truncar(g, list(orden_completo), filas)

def lf_a_ir(g, a, h, regla):
    """Una pila LF (P, sigma, omega de N - P) es la pila IR con orden P + sigma y omega extendido."""
    oc = list(h["P"]) + list(h["sigma"]); om = list(h["omega"]) + [x for x in lugares_IR(g) if x not in h["omega"]]
    r = concretar_IR(g, a, oc, om, regla); assert r is not None, "LF no coincide con su forma IR"
    return {"familia": "LF", "orden_completo": oc, "omega": om, "orden": r[0], "filas": r[1]}

def automorfismos(g):
    """Permutaciones de los puntos que conservan las rectas (R se permuta, L se permuta, los libres quedan fijos)."""
    setR = set(g.R)
    rl = set(frozenset(l & setR) for l in g.lines if len(l & setR) >= 2)
    host = {}
    for u in g.L:
        host[u] = frozenset(frozenset(l & setR) for l in g.lines if u in l and len(l & setR) >= 2)
    out = []
    for pm in itertools.permutations(g.R):
        f = dict(zip(g.R, pm))
        img = lambda S: frozenset(f[x] for x in S)
        if set(img(l) for l in rl) != rl: continue
        phi = dict(f); ok = True; usados = set()
        for u in g.L:
            if not host[u]: phi[u] = u; continue
            im = frozenset(img(l) for l in host[u])
            cand = [v for v in g.L if host[v] == im and v not in usados]
            if not cand: ok = False; break
            phi[u] = cand[0]; usados.add(cand[0])
        if ok: out.append(phi)
    return out

def imagen(c, phi):
    psi = lambda x: phi[x] if isinstance(x, str) else ("v",) + tuple(sorted(phi[r] for r in x[1:]))
    d = {"familia": c["familia"]}
    if "orden_completo" in c:
        d["orden_completo"] = [phi[x] for x in c["orden_completo"]]; d["omega"] = [psi(x) for x in c["omega"]]
    elif c["familia"] == "OM":
        d["sigma"] = [phi[x] for x in c["sigma"]]; d["omega"] = [psi(x) for x in c["omega"]]
    else:
        d["orden"] = [phi[x] for x in c["orden"]]; d["filas"] = [[frozenset(phi[x] for x in cl) for cl in f] for f in c["filas"]]
    return d
