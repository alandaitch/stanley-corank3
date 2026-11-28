# Revisión de m-arriba. Datos de haz, Algoritmo H, sistema de pistas y pila del Teorema P. Código propio.
from math import comb
from geo import vector_h, verificar_pve

def datos(pts, lines, w, L0):
    """Exige todas las unidades en L0. Devuelve un diccionario con los datos de la sección 1."""
    L0 = frozenset(L0)
    U = [p for p in L0 if w[p] == 1]
    assert all(p in L0 for p in pts if w[p] == 1)
    X = [p for p in pts if p not in L0]
    sec = [L for L in lines if L != L0]
    haces = {u: [len(L) - 1 for L in sec if u in L] for u in U}
    E = [len(L) - 1 for L in sec if not any(w[p] == 1 for p in L)]
    x = len(X)
    a0 = len(L0) - len(U)
    D = dict(x=x, a0=a0, u0=len(U), nS=len(pts), n=sum(w[p] for p in pts),
             K=sum(w[p] for p in L0), haces=haces, E=E, b=len(sec))
    for u, ms in haces.items():
        assert sum(ms) == x
    return D

def R(ms, c):
    return sum(max(0, m - c) for m in ms)

def cadena_haz(ms):
    J = max(ms) - 1
    return [R(ms, c) for c in range(1, J + 1)]

def hipotesis(D):
    x = D["x"]
    JE = max([m - 1 for m in D["E"]] + [0])
    etq = []
    for u, ms in D["haces"].items():
        etq += cadena_haz(ms)
    ZU = len(etq)
    Z = JE + ZU
    delta = max([0] + [sum(1 for l in etq if l >= r) - (x - r) for r in range(1, x)])
    return dict(JE=JE, ZU=ZU, Z=Z, delta=delta, nE=len(D["E"]),
                H1=D["a0"] >= JE + 1 + delta,
                H2=len(D["E"]) >= x // 2 + comb(Z, 2) + Z,
                H3=x >= Z + 1,
                C1=D["a0"] >= Z + 1 and x >= Z * (JE + 1))

class Falla(Exception):
    pass

def algoritmo_H(D, orden_empates=None, traza=None):
    """Fases 0, 1 y 2. Devuelve (pistas, normales). Lanza Falla si falta una fila."""
    x, a0, u0 = D["x"], D["a0"], D["u0"]
    filas = {}
    k = 0
    for _ in range(a0 + u0):
        filas[k] = x; k += 1
    for l in range(1, x):
        filas[k] = l; k += 1
    libres = set(filas)
    completas = [i for i in filas if filas[i] == x]
    # fase 0
    for i in completas[:u0]:
        libres.discard(i)
    # fase 1
    U = sorted(D["haces"])
    pistas = {u: cadena_haz(D["haces"][u]) for u in U}
    etq = [(v, u, c) for u in U for c, v in enumerate(pistas[u])]
    etq.sort(key=lambda t: -t[0])
    usadas_completas = 0
    def menor_suficiente(v):
        c = [i for i in libres if filas[i] >= v]
        if not c:
            raise Falla("sin fila suficiente")
        return min(c, key=lambda i: (filas[i], i))
    for v, u, c in etq:
        i = menor_suficiente(v)
        if filas[i] == x:
            usadas_completas += 1
        libres.discard(i)
    if traza is not None:
        traza["completas_fase1"] = usadas_completas
        traza["completas_libres_tras_fase1"] = sum(1 for i in libres if filas[i] == x)
    # fase 2: D' sobre E
    JE = max([m - 1 for m in D["E"]] + [0])
    nu = [None] + [R(D["E"], i) for i in range(1, JE + 1)]
    p = JE
    normales = []
    ronda = 0
    while p > 0 and any(nu[i] > 0 for i in range(1, p + 1)):
        f = sorted(libres, key=lambda i: (-filas[i], i))
        if len(f) <= p:
            raise Falla("sin f_p")
        fp = filas[f[p]]
        o = [min(x, fp + p - i) for i in range(p + 1)]
        if traza is not None and ronda == 0:
            traza["primera_ronda_todo_x"] = all(o[i] == x for i in range(p + 1))
        q = 0
        while q < p and nu[q + 1] >= o[q + 1]:
            q += 1
        cad = []
        if q > 0:
            for i in range(1, q + 1):
                nu[i] -= o[i]; cad.append(o[i])
            for i in f[:q + 1]:
                libres.discard(i)
        # descenso (Lema H3) en los niveles que salen
        pos = [nu[i] for i in range(q + 1, p + 1)]
        for a, b in zip(pos, pos[1:]):
            if b > 0 and not a > b:
                if traza is not None:
                    traza["descenso_roto"] = True
        for i in range(q + 1, p + 1):
            if nu[i] > 0:
                v = nu[i]
                for _ in range(2 if i == 1 else 1):
                    j = menor_suficiente(v)
                    libres.discard(j)
                cad.append(v); nu[i] = 0
        if cad:
            normales.append(cad)
        p = q
        ronda += 1
    return [pistas[u] for u in U], normales

def es_cadena(c, x):
    if any(v < 1 or v > x for v in c):
        return False
    for a, b in zip(c, c[1:]):
        if not (a > b or (a == b == x)):
            return False
    return True

def control_sistema(D, pistas, normales):
    """(P1), (P2) por Hall en filas anidadas, (P3) por Hall con una fila completa extra."""
    x, a0, u0 = D["x"], D["a0"], D["u0"]
    if len(pistas) != u0:
        return False, "cantidad de pistas"
    if not all(es_cadena(c, x) for c in pistas + normales):
        return False, "cadena"
    JU = max([len(c) for c in pistas] + [0])
    JE = max([len(c) for c in normales] + [0])
    for c in range(1, max(JU, JE) + 1):
        su = sum(t[c - 1] for t in pistas if len(t) >= c)
        sn = sum(t[c - 1] for t in normales if len(t) >= c)
        if su != sum(R(ms, c) for ms in D["haces"].values()):
            return False, "P1 pistas"
        if sn != R(D["E"], c):
            return False, "P1 normales"
    for c in range(max(JU, JE) + 1, x + 2):
        if sum(R(ms, c) for ms in D["haces"].values()) or R(D["E"], c):
            return False, "P1 niveles altos"
    dem = [x] * u0
    for t in pistas:
        dem += t
    for t in normales:
        dem += [t[0]] + t
    def hall(dem, extra_completas=0):
        for s in range(1, x + 1):
            filas = (a0 + u0 + x - s) - extra_completas
            if sum(1 for v in dem if v >= s) > filas:
                return False
        return True
    if not hall(dem):
        return False, "P2"
    if u0 == 1:
        # (P3): una fila completa queda fuera de la pista. Las normales pueden usarla.
        # Condición suficiente y necesaria: Hall para la pista con una fila completa menos,
        # y Hall global sin cambios (la fila libre puede llevar una etiqueta normal).
        demp = [x] + pistas[0]
        if not hall(demp, 1):
            return False, "P3"
    return True, "ok"

def pila_P(D, pistas, normales, orden=None):
    """Construcción del Teorema P. Devuelve los pisos gruesos (2, composición)."""
    x, nS, u0 = D["x"], D["nS"], D["u0"]
    def tam(t, s):
        return 1 + sum(1 for v in t if v >= s)
    # partes: ('P', k) pista, ('B', k) ladrillo normal, ('U', None) unidad suelta
    partes = [('P', k) for k in range(u0)] + [('B', k) for k in range(len(normales)) if normales[k][0] >= 1]
    def tam_parte(pt, s):
        if pt[0] == 'P':
            return tam(pistas[pt[1]], s)
        if pt[0] == 'B':
            return tam(normales[pt[1]], s)
        return 1
    suelt = nS - 1 - sum(tam_parte(pt, 1) for pt in partes)
    if suelt < 0:
        raise Falla("paso 1")
    partes += [('U', None)] * suelt
    if orden is not None:
        orden.shuffle(partes)
    finos = []
    for s in range(1, x + 1):
        comp = [(pt, tam_parte(pt, s)) for pt in partes]
        # control del paso 1
        esperado = nS - s
        if sum(w for _, w in comp) != esperado:
            raise Falla("total fino")
        finos.append(comp)
        if s == x:
            break
        def afectada(pt):
            if pt[0] == 'P':
                return s in pistas[pt[1]]
            if pt[0] == 'B':
                return s in normales[pt[1]]
            return False
        idx = [i for i, (pt, w) in enumerate(comp) if afectada(pt)]
        nuevas = []
        if idx:
            ult = idx[-1]
            for i, (pt, w) in enumerate(comp):
                if i in idx:
                    if pt[0] == 'B' and w - 1 == 1:
                        nuevas.append(('U', None))
                    else:
                        nuevas.append(pt)
                    if i != ult:
                        nuevas.append(('U', None))
                else:
                    nuevas.append(pt)
        else:
            js = [i for i, (pt, w) in enumerate(comp) if pt[0] == 'U']
            if not js:
                raise Falla("sin unidad suelta")
            j = js[-1] if orden is None else orden.choice(js)
            nuevas = [pt for i, (pt, w) in enumerate(comp) if i != j]
        partes = nuevas
    pisos = []
    for comp in finos:
        pisos.append((2, [2 * w - (1 if pt[0] == 'P' else 0) for pt, w in comp]))
    return pisos

def correr(pts, lines, w, L0, rng=None, h=None):
    D = datos(pts, lines, w, L0)
    try:
        pistas, normales = algoritmo_H(D)
    except Falla as e:
        return D, False, "algoritmo: " + str(e)
    ok, msg = control_sistema(D, pistas, normales)
    if not ok:
        return D, False, "sistema: " + msg
    pisos = pila_P(D, pistas, normales, rng)
    if h is None:
        h = vector_h(pts, lines, w)
    ok, msg = verificar_pve(pisos, h, D["n"])
    return D, ok, msg
