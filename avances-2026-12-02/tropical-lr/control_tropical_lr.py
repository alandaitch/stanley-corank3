#!/usr/bin/env python3
"""Control independiente de la afirmación tropical.

Compara la función de Hilbert del ideal Gamma_A (arreglo tropical con pesos)
con el vector h de la matroide afirmada N(P, F).
Solo usa la biblioteca estándar. No importa otros programas del repositorio.
"""
import itertools
import json
import os
import random
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
SEMILLA = 20261202
LOG = []


def salida(msg=""):
    # Imprime y guarda la línea en el log.
    print(msg, flush=True)
    LOG.append(msg)


# ---------------------------------------------------------------
# Matroide N: construcción, espacio lineal, vector h
# ---------------------------------------------------------------

def T(j):
    # T(j) = C(j+2, 2) si j >= 0, y 0 si no.
    return (j + 2) * (j + 1) // 2 if j >= 0 else 0


def construir_N(k, rlines, rh, Lm, unir):
    """Devuelve (lineas, npts).

    Puntos 0..k-1: los de R. Puntos k..: los horizontales, en el orden de Lm.
    unir: conjunto de alturas cuyo horizontal se une a las rectas de R.
    """
    npts = k + len(Lm)
    lineas = []
    if len(Lm) >= 2:
        lineas.append(tuple(range(k, npts)))
    cubierto = set()
    for l, h in zip(rlines, rh):
        base = list(l)
        if h in unir:
            pu = k + Lm.index(h)
            base.append(pu)
            for r in l:
                cubierto.add((pu, r))
        lineas.append(tuple(base))
    for q in range(k, npts):
        for r in range(k):
            if (q, r) not in cubierto:
                lineas.append((r, q))
    return lineas, npts


def es_espacio_lineal(lineas, npts):
    # Cada par de puntos debe estar en exactamente una recta.
    cuenta = {}
    for l in lineas:
        if len(l) < 2:
            return False
        for a, b in itertools.combinations(sorted(l), 2):
            cuenta[(a, b)] = cuenta.get((a, b), 0) + 1
    for a in range(npts):
        for b in range(a + 1, npts):
            if cuenta.get((a, b), 0) != 1:
                return False
    return True


def h_formula(w, lineas):
    # h_t = T(t) - sum_l T(t-n+a(l)) + sum_p (d_p-1) T(t-n+a_p).
    n = sum(w)
    d = [0] * len(w)
    al = []
    for l in lineas:
        al.append(sum(w[p] for p in l))
        for p in l:
            d[p] += 1
    h = []
    for t in range(n - 2):
        v = T(t)
        for a in al:
            v -= T(t - n + a)
        for p in range(len(w)):
            v += (d[p] - 1) * T(t - n + w[p])
        h.append(v)
    return h


def h_definicion(w, lineas, rng):
    """h por definición: bases y actividad externa con orden total al azar."""
    npts = len(w)
    n = sum(w)
    E = [p for p in range(npts) for _ in range(w[p])]
    rank = list(range(n))
    rng.shuffle(rank)
    pl = [[-1] * npts for _ in range(npts)]
    for li, l in enumerate(lineas):
        for a in l:
            for b in l:
                if a != b:
                    pl[a][b] = li
    h = [0] * (n - 2)
    for a, b, c in itertools.combinations(range(n), 3):
        pa, pb, pc = E[a], E[b], E[c]
        if pa == pb or pa == pc or pb == pc:
            continue
        if pl[pa][pb] == pl[pa][pc]:
            continue  # tres puntos colineales: no es base
        B = (a, b, c)
        e = 0
        for x in range(n):
            if x in B:
                continue
            px = E[x]
            circ = None
            for y in B:
                if E[y] == px:
                    circ = (x, y)
                    break
            if circ is None:
                for (y, z) in ((a, b), (a, c), (b, c)):
                    if pl[px][E[y]] == pl[px][E[z]] == pl[E[y]][E[z]]:
                        circ = (x, y, z)
                        break
            if circ is None:
                circ = (x, a, b, c)
            if rank[x] == min(rank[c2] for c2 in circ):
                e += 1
        h[n - 3 - e] += 1
    return h


# ---------------------------------------------------------------
# Arreglo tropical: regiones acotadas, tipos, ideal, Hilbert
# ---------------------------------------------------------------

def regiones_acotadas(apices):
    """Devuelve la lista de regiones acotadas como tres máscaras de sectores.

    Se muestrean los puntos (i+1/3, j+2/3) y (i+2/3, j+1/3).
    Se multiplica todo por 3 para trabajar con enteros.
    La máscara del sector s tiene el bit p si la región cae en el sector s del ápice p.
    """
    m = len(apices)
    full = (1 << m) - 1
    xs = [a[0] for a in apices]
    ys = [a[1] for a in apices]
    i0, i1 = min(xs) - 2, max(xs) + 1
    j0, j1 = min(ys) - 2, max(ys) + 1
    Xm, Ym, Dm = {}, {}, {}

    def masc_x(x):
        v = 0
        for p, a in enumerate(apices):
            if x > 3 * a[0]:
                v |= 1 << p
        return v

    def masc_y(y):
        v = 0
        for p, a in enumerate(apices):
            if y > 3 * a[1]:
                v |= 1 << p
        return v

    def masc_d(d):
        v = 0
        for p, a in enumerate(apices):
            if d > 3 * (a[0] - a[1]):
                v |= 1 << p
        return v

    vistos = set()
    for i in range(i0, i1 + 1):
        for j in range(j0, j1 + 1):
            for (x, y) in ((3 * i + 1, 3 * j + 2), (3 * i + 2, 3 * j + 1)):
                mx = Xm.get(x)
                if mx is None:
                    mx = Xm[x] = masc_x(x)
                my = Ym.get(y)
                if my is None:
                    my = Ym[y] = masc_y(y)
                d = x - y
                md = Dm.get(d)
                if md is None:
                    md = Dm[d] = masc_d(d)
                m1 = mx & md          # sector 1: x-cx gana y x-cx > 0
                m2 = my & ~md & full  # sector 2: y-cy gana y y-cy > 0
                vistos.add((m1, m2))
    res = []
    for (m1, m2) in vistos:
        m3 = full ^ m1 ^ m2
        if m1 and m2 and m3:
            res.append((m1, m2, m3))
    return res


def suma_mascara(mask, w):
    s = 0
    p = 0
    while mask:
        if mask & 1:
            s += w[p]
        mask >>= 1
        p += 1
    return s


def tipos_estrictos(regs, w):
    return sorted({(suma_mascara(a, w), suma_mascara(b, w), suma_mascara(c, w))
                   for (a, b, c) in regs})


def hilbert_gamma(tipos, n):
    """Función de Hilbert de la unión de cajas, grados 0..n+2."""
    nt = n + 3
    if not tipos:
        return [0] * nt
    A = max(t[0] for t in tipos)
    B = max(t[1] for t in tipos)
    m = [[0] * B for _ in range(A)]
    for s1, s2, s3 in tipos:
        for x in range(s1):
            fila = m[x]
            for y in range(s2):
                if fila[y] < s3:
                    fila[y] = s3
    hf = [0] * nt
    for x in range(A):
        for y in range(B):
            top = m[x][y]
            for z in range(top):
                g = x + y + z
                if g < nt:
                    hf[g] += 1
    return hf


def maximales(tipos):
    # Esquinas de las cajas que ningún otro elemento domina.
    esq = {(a - 1, b - 1, c - 1) for (a, b, c) in tipos}
    res = []
    for e in esq:
        dom = False
        for f in esq:
            if f != e and f[0] >= e[0] and f[1] >= e[1] and f[2] >= e[2]:
                dom = True
                break
        if not dom:
            res.append(e)
    return res


CACHE_REG = {}


def regiones_cache(apices):
    clave = tuple(apices)
    r = CACHE_REG.get(clave)
    if r is None:
        if len(CACHE_REG) > 3000:
            CACHE_REG.clear()
        r = CACHE_REG[clave] = regiones_acotadas(apices)
    return r


def calcular_X(apR, alturas_L):
    maxa = max(a[0] for a in apR)
    minb = min(a[1] for a in apR)
    maxh = max(alturas_L)
    return max(maxa + (maxh - minb) + 4, maxa + 4)


# ---------------------------------------------------------------
# Evaluación de una instancia
# ---------------------------------------------------------------

def evaluar(inst, rng, comparar=True):
    """Devuelve un dict con ok, h esperado y obtenido, motivos."""
    k = inst["k"]
    w = inst["w"]
    Lm = inst["Lm"]
    Larr = inst["Larr"]
    n = sum(w)
    r = {"n": n, "ok": True, "motivos": [], "m2": False}
    if "lineas" in inst:
        lineas, npts = inst["lineas"], inst["npts"]
    else:
        lineas, npts = construir_N(k, inst["rlines"], inst["rh"], Lm, inst["unir"])
    if not es_espacio_lineal(lineas, npts):
        r["ok"] = False
        r["motivos"].append("N no es espacio lineal")
        r["hexp"], r["hobt"] = [], []
        return r
    hexp = h_formula(w, lineas)
    r["hexp"] = hexp
    if comparar and n <= 14:
        h2 = h_definicion(w, lineas, rng)
        r["m2"] = True
        if h2 != hexp:
            r["ok"] = False
            r["motivos"].append("metodo 2 (bases) difiere de la formula: %s" % (h2,))
    apR = inst.get("apR")
    if "apices" in inst:
        apices = inst["apices"]
    elif Larr:
        X = calcular_X(apR, Larr)
        apices = list(apR) + [(X, h) for h in Larr]
    else:
        apices = list(apR)
    regs = regiones_cache(apices)
    tipos = tipos_estrictos(regs, w)
    hf = hilbert_gamma(tipos, n)
    r["tipos"] = len(tipos)
    hobt = hf[: n - 2]
    r["hobt"] = hobt
    if hobt != hexp:
        r["ok"] = False
        r["motivos"].append("Hilbert de Gamma_A != h de N")
    if any(hf[n - 2:]):
        r["ok"] = False
        r["motivos"].append("hay elementos de grado > n-3")
    mx = maximales(tipos)
    if any(sum(e) != n - 3 for e in mx):
        r["ok"] = False
        r["motivos"].append("maximal de grado distinto de n-3")
    if hf[n - 3] != len(tipos) or (hexp and hexp[n - 3] != len(tipos)):
        r["ok"] = False
        r["motivos"].append("grado n-3: #elementos=%d, #tipos=%d, h=%s"
                            % (hf[n - 3], len(tipos), hexp[n - 3] if hexp else None))
    return r


# ---------------------------------------------------------------
# Generadores de instancias
# ---------------------------------------------------------------

def pesos_al_azar(rng, m, tope_n=22, chica=False):
    cap = rng.choice([1, 2, 3])
    if chica:
        cap = rng.choice([1, 1, 2])
    w = [rng.randint(1, cap) for _ in range(m)]
    limite = 14 if chica else tope_n
    while sum(w) > limite:
        cand = [i for i, x in enumerate(w) if x > 1]
        if not cand:
            break
        w[rng.choice(cand)] -= 1
    return w


def cargar_tabla():
    with open(os.path.join(AQUI, "tabla_realizaciones.json")) as f:
        tabla = json.load(f)
    ents = []
    for e in tabla:
        ents.append({
            "nombre": "%s/clase%s" % (e["tipo"], e["clase"]),
            "k": e["k"],
            "rlines": [tuple(l) for l in e["rectas_R"]],
            "apR": [(2 * a[0], 2 * a[1]) for a in e["apices"]],   # se duplica
            "rh": [2 * h for h in e["alturas"]],                  # se duplica
        })
    return ents


def elegir_P(rng, hosts, i):
    if i % 5 == 0:
        return list(hosts)  # todos los anfitriones presentes
    r = rng.choice([0, 1, 2, 3, len(hosts) // 2, rng.randint(0, len(hosts)),
                    len(hosts) - 1])
    r = max(0, min(len(hosts), r))
    return sorted(rng.sample(hosts, r))


def elegir_F(rng, ent, nF):
    lo = 2 * min(ent["rh"]) // 2 - 5
    # Las alturas ya están duplicadas: rango entre 2*min-5 y 2*max+5 en alturas originales.
    mn = min(ent["rh"]) // 2
    mx = max(ent["rh"]) // 2
    lo, hi = 2 * mn - 5, 2 * mx + 5
    impares = [v for v in range(lo, hi + 1) if v % 2]
    return sorted(rng.sample(impares, nF))


def instancia_f1(rng, ent, i, chica=False):
    hosts = sorted(set(ent["rh"]))
    while True:
        if chica:
            r = rng.randint(0, min(3, len(hosts)))
            P = sorted(rng.sample(hosts, r))
        else:
            P = elegir_P(rng, hosts, i)
        nF = rng.choice([0, 1, 2])
        if len(P) + nF >= 2:
            break
    F = elegir_F(rng, ent, nF)
    Lm = P + F
    w = pesos_al_azar(rng, ent["k"] + len(Lm), chica=chica)
    return {"k": ent["k"], "rlines": ent["rlines"], "rh": ent["rh"],
            "apR": ent["apR"], "Lm": Lm, "Larr": list(Lm), "unir": set(P),
            "w": w, "P": P, "F": F, "nombre": ent["nombre"]}


def instancia_par(rng, chica=False):
    nT = rng.randint(2, 6)
    Tset = sorted(rng.sample(range(1, 10), nT))
    pares = [(a, b) for a, b in itertools.combinations(Tset, 2)]
    sumas = sorted({a + b for a, b in pares})
    dobles = [2 * t for t in Tset]
    while True:
        nS = rng.randint(2, 6)
        S = set()
        for _ in range(nS):
            c = rng.random()
            if c < 0.45 and sumas:
                S.add(rng.choice(sumas))
            elif c < 0.6:
                S.add(rng.choice(dobles))
            else:
                S.add(rng.randint(-1, 20))
        if len(S) >= 2:
            break
    S = sorted(S)
    rlines = [(i, j) for i, j in itertools.combinations(range(nT), 2)]
    rh = [Tset[i] + Tset[j] for i, j in rlines]
    apR = [(t, 2 * t) for t in Tset]
    w = pesos_al_azar(rng, nT + len(S), chica=chica)
    return {"k": nT, "rlines": rlines, "rh": rh, "apR": apR, "Lm": S,
            "Larr": list(S), "unir": set(S), "w": w, "P": S, "F": [],
            "T": Tset, "nombre": "parabola"}


def instancia_par_extra(rng):
    # Fuera de la afirmación: |S| = 0 o 1.
    nT = rng.randint(2, 6)
    Tset = sorted(rng.sample(range(1, 10), nT))
    S = rng.sample(range(-1, 20), rng.choice([0, 1]))
    rlines = [(i, j) for i, j in itertools.combinations(range(nT), 2)]
    rh = [Tset[i] + Tset[j] for i, j in rlines]
    apR = [(t, 2 * t) for t in Tset]
    w = pesos_al_azar(rng, nT + len(S))
    while sum(w) < 3:
        w[0] += 1
    return {"k": nT, "rlines": rlines, "rh": rh, "apR": apR, "Lm": S,
            "Larr": list(S), "unir": set(S), "w": w, "P": S, "F": [],
            "T": Tset, "nombre": "parabola-extra"}


def instancia_negativa(rng, ent):
    """Cambia la altura de un anfitrión en el arreglo. La matroide queda igual."""
    hosts = sorted(set(ent["rh"]))
    while True:
        P = sorted(rng.sample(hosts, rng.randint(1, len(hosts))))
        nF = rng.choice([0, 1, 2])
        if len(P) + nF >= 2:
            break
    F = elegir_F(rng, ent, nF)
    Lm = P + F
    h = rng.choice(P)
    prohibidas = set(hosts) | set(F) | {h}
    mn, mx = min(hosts), max(hosts)
    while True:
        nuevo = rng.randint(mn - 6, mx + 6)
        if nuevo not in prohibidas:
            break
    Larr = [nuevo if x == h else x for x in Lm]
    w = pesos_al_azar(rng, ent["k"] + len(Lm))
    return {"k": ent["k"], "rlines": ent["rlines"], "rh": ent["rh"],
            "apR": ent["apR"], "Lm": Lm, "Larr": Larr, "unir": set(P),
            "w": w, "P": P, "F": F, "nombre": ent["nombre"],
            "cambio": (h, nuevo)}



# ---------------------------------------------------------------
# Familia 3: z en (0,0), horizontales, verticales, esquina opcional
# ---------------------------------------------------------------

def construir_N3(HS, VS, esq):
    """Puntos: z, u_h (HS), w_xi (VS), o si esta. Devuelve (lineas, npts)."""
    u0 = 1
    w0 = 1 + len(HS)
    npts = w0 + len(VS) + (1 if esq else 0)
    o = npts - 1 if esq else None
    lineas = []
    L1 = list(range(u0, w0)) + ([o] if esq else [])
    L2 = list(range(w0, w0 + len(VS))) + ([o] if esq else [])
    if len(L1) >= 2:
        lineas.append(tuple(L1))
    if len(L2) >= 2:
        lineas.append(tuple(L2))
    for i, h in enumerate(HS):
        if h > 0 and h in VS:
            lineas.append((0, u0 + i, w0 + VS.index(h)))
    cub = set()
    for l in lineas:
        for a, b in itertools.combinations(sorted(l), 2):
            cub.add((a, b))
    for a in range(npts):
        for b in range(a + 1, npts):
            if (a, b) not in cub:
                lineas.append((a, b))
    return lineas, npts


def apices3(HS, VS, esq, X, Y):
    ap = [(0, 0)] + [(X, h) for h in HS] + [(xi, Y) for xi in VS]
    if esq:
        ap.append((X, Y))
    return ap


VALORES3 = [v for v in range(-4, 7) if v != 0]


def instancia_f3(rng, forzar_pareado=False):
    while True:
        HS = sorted(rng.sample(VALORES3, rng.randint(1, 5)))
        VS = sorted(rng.sample(VALORES3, rng.randint(1, 5)))
        esq = rng.random() < 0.6
        lineas, npts = construir_N3(HS, VS, esq)
        if npts < 4:
            continue
        if any(len(l) == npts for l in lineas):
            continue
        if forzar_pareado and not any(h > 0 and h in VS for h in HS):
            continue
        break
    X = 20 + rng.randint(0, 3)
    Y = X + rng.randint(4, 9)
    if rng.random() < 0.5:
        X, Y = Y, X
    w = pesos_al_azar(rng, npts)
    return {"k": 1, "w": w, "Lm": [], "Larr": [], "lineas": lineas, "npts": npts,
            "apices": apices3(HS, VS, esq, X, Y), "HS": HS, "VS": VS,
            "esq": esq, "X": X, "Y": Y, "nombre": "dos-rectas-un-punto"}


def instancia_neg3(rng, tipo):
    """Mueve una recta emparejada a un valor no emparejado. La matroide no cambia."""
    while True:
        inst = instancia_f3(rng, forzar_pareado=True)
        HS, VS = inst["HS"], inst["VS"]
        pares = [h for h in HS if h > 0 and h in VS]
        libres = [v for v in VALORES3 if v not in HS and v not in VS]
        if pares and libres:
            break
    h = rng.choice(pares)
    nuevo = rng.choice(libres)
    HS2, VS2 = list(HS), list(VS)
    if tipo == "vertical":
        VS2[VS2.index(h)] = nuevo
    else:
        HS2[HS2.index(h)] = nuevo
    # Los puntos conservan su posicion en la lista: la matroide es la original.
    inst["apices"] = apices3(HS2, VS2, inst["esq"], inst["X"], inst["Y"])
    inst["cambio"] = (tipo, h, nuevo)
    return inst


def descr3(inst, res):
    s = "familia 3: HS=%s VS=%s esquina=%s X=%d Y=%d pesos=%s" % (
        inst["HS"], inst["VS"], inst["esq"], inst["X"], inst["Y"], inst["w"])
    s += "\n   (orden de pesos: z, u_h en orden de HS, w_xi en orden de VS, o)"
    s += "\n   n=%d h esperado (N)=%s\n   h obtenido (Hilbert Gamma_A)=%s\n   motivos=%s" % (
        res["n"], res["hexp"], res["hobt"], res["motivos"])
    return s


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------

def descr(inst, res):
    s = "entrada=%s P=%s F=%s pesos=%s" % (inst["nombre"], inst["P"], inst["F"], inst["w"])
    if "T" in inst:
        s += " T=%s S=%s" % (inst["T"], inst["Lm"])
    s += "\n   (orden de pesos: puntos de R, luego P ordenado, luego F; alturas duplicadas en familia 1)"
    s += "\n   n=%d h esperado (N)=%s\n   h obtenido (Hilbert Gamma_A)=%s\n   motivos=%s" % (
        res["n"], res["hexp"], res["hobt"], res["motivos"])
    return s


def main():
    t0 = time.time()
    rng = random.Random(SEMILLA)
    ents = cargar_tabla()
    fallas_tot = 0
    inst_tot = 0
    fallos = []          # (n, texto)
    comparados = 0
    dif_metodos = 0
    n_todos = []

    salida("Control tropical LR. Semilla %d." % SEMILLA)
    salida("Familia 1: 13 entradas de tabla_realizaciones.json, alturas duplicadas.")
    salida("")

    # Familia 1.
    NPOR = 260
    for ent in ents:
        fall = 0
        suma_n = 0
        suma_tipos = 0
        c2 = 0
        sin_tipos = 0
        for i in range(NPOR):
            inst = instancia_f1(rng, ent, i)
            res = evaluar(inst, rng)
            suma_n += res["n"]
            suma_tipos += res.get("tipos", 0)
            sin_tipos += 1 if res.get("tipos", 0) == 0 else 0
            c2 += 1 if res["m2"] else 0
            if res["m2"] and any("metodo 2" in m for m in res["motivos"]):
                dif_metodos += 1
            if not res["ok"]:
                fall += 1
                fallos.append((res["n"], descr(inst, res)))
        comparados += c2
        inst_tot += NPOR
        fallas_tot += fall
        salida("F1 %-12s instancias %d fallas %d  (n medio %.1f, tipos medios %.1f, "
               "metodo2 comparados %d)" % (ent["nombre"], NPOR, fall, suma_n / NPOR,
                                           suma_tipos / NPOR, c2))
    salida("")

    # Familia 2: parábola.
    NPAR = 420
    fall = 0
    suma_n = 0
    c2 = 0
    s_en_sumas = 0
    for i in range(NPAR):
        inst = instancia_par(rng)
        res = evaluar(inst, rng)
        suma_n += res["n"]
        c2 += 1 if res["m2"] else 0
        if res["m2"] and any("metodo 2" in m for m in res["motivos"]):
            dif_metodos += 1
        if not res["ok"]:
            fall += 1
            fallos.append((res["n"], descr(inst, res)))
    comparados += c2
    inst_tot += NPAR
    fallas_tot += fall
    salida("F2 parabola     instancias %d fallas %d  (n medio %.1f, metodo2 comparados %d)"
           % (NPAR, fall, suma_n / NPAR, c2))
    salida("")

    # Casos chicos dedicados: método 2 contra fórmula.
    salida("Casos chicos dedicados (n <= 14), formula contra bases/actividad externa:")
    chicos = 0
    chicos_dif = 0
    chicos_fall = 0
    for ent in ents:
        for i in range(4):
            inst = instancia_f1(rng, ent, i + 1, chica=True)
            res = evaluar(inst, rng)
            chicos += 1
            if any("metodo 2" in m for m in res["motivos"]):
                chicos_dif += 1
            if not res["ok"]:
                chicos_fall += 1
                fallos.append((res["n"], descr(inst, res)))
    for i in range(30):
        inst = instancia_par(rng, chica=True)
        res = evaluar(inst, rng)
        chicos += 1
        if any("metodo 2" in m for m in res["motivos"]):
            chicos_dif += 1
        if not res["ok"]:
            chicos_fall += 1
            fallos.append((res["n"], descr(inst, res)))
    salida("  casos %d, desacuerdos entre metodos %d, fallas de la afirmacion %d"
           % (chicos, chicos_dif, chicos_fall))
    inst_tot += chicos
    fallas_tot += chicos_fall
    salida("  total comparaciones metodo 2 en F1, F2 y chicos: %d, desacuerdos: %d"
           % (comparados + chicos, dif_metodos + chicos_dif))
    salida("")

    # Controles negativos.
    salida("Controles negativos (se cambia la altura de un anfitrion en el arreglo):")
    neg = 0
    det = 0
    no_det = []
    for ent in ents:
        d_e = 0
        for i in range(6):
            inst = instancia_negativa(rng, ent)
            res = evaluar(inst, rng, comparar=False)
            neg += 1
            if not res["ok"]:
                d_e += 1
            else:
                no_det.append((ent["nombre"], inst["P"], inst["F"], inst["cambio"], inst["w"]))
        det += d_e
        salida("  NEG %-12s instancias 6 detectadas %d" % (ent["nombre"], d_e))
    salida("  NEG total instancias %d detectadas %d no detectadas %d" % (neg, det, neg - det))
    for x in no_det:
        salida("   no detectada: entrada=%s P=%s F=%s cambio(h->h')=%s pesos=%s" % x)
    salida("")

    # Extra fuera de la afirmación.
    ex = 0
    ex_f = 0
    for i in range(60):
        inst = instancia_par_extra(rng)
        res = evaluar(inst, rng)
        ex += 1
        if not res["ok"]:
            ex_f += 1
    salida("Extra informativo (fuera de la afirmacion, |S| < 2, no entra en TOTAL): "
           "instancias %d fallas %d" % (ex, ex_f))
    salida("")

    # Familia 3: dos rectas mas un punto. Usa su propio generador.
    rng3 = random.Random(SEMILLA + 3)
    N3 = 450
    f3 = 0
    c2_3 = 0
    con_par = 0
    con_esq = 0
    suma_n = 0
    for i in range(N3):
        inst = instancia_f3(rng3)
        res = evaluar(inst, rng3)
        suma_n += res["n"]
        c2_3 += 1 if res["m2"] else 0
        con_esq += 1 if inst["esq"] else 0
        con_par += 1 if any(h > 0 and h in inst["VS"] for h in inst["HS"]) else 0
        if res["m2"] and any("metodo 2" in m for m in res["motivos"]):
            dif_metodos += 1
        if not res["ok"]:
            f3 += 1
            fallos.append((res["n"], descr3(inst, res)))
    comparados += c2_3
    inst_tot += N3
    fallas_tot += f3
    salida("F3 dos-rectas+punto instancias %d fallas %d  (n medio %.1f, con esquina %d, "
           "con triples z-u-w %d, metodo2 comparados %d)"
           % (N3, f3, suma_n / N3, con_esq, con_par, c2_3))
    neg3 = 0
    det3 = 0
    nd3 = []
    for i in range(40):
        inst = instancia_neg3(rng3, "vertical" if i % 2 == 0 else "horizontal")
        res = evaluar(inst, rng3, comparar=False)
        neg3 += 1
        if not res["ok"]:
            det3 += 1
        else:
            nd3.append(inst)
    salida("F3 NEG total instancias %d detectadas %d no detectadas %d" % (neg3, det3, neg3 - det3))
    for inst in nd3:
        salida("   no detectada: HS=%s VS=%s esq=%s X=%d Y=%d cambio=%s pesos=%s" % (
            inst["HS"], inst["VS"], inst["esq"], inst["X"], inst["Y"], inst["cambio"], inst["w"]))
    salida("")

    if fallos:
        fallos.sort(key=lambda x: x[0])
        salida("CASO MINIMO DE FALLA (menor n entre %d fallas):" % len(fallos))
        salida(fallos[0][1])
        salida("")
    salida("Tiempo: %.1f s" % (time.time() - t0))
    salida("TOTAL instancias %d fallas %d" % (inst_tot, fallas_tot))
    with open(os.path.join(AQUI, "control_tropical_lr.log"), "w") as f:
        f.write("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
