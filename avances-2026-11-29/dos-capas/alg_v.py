# Algoritmo V: D′ sobre el perfil a medias, con marcas y bolsillos.
# Entrada: perfil (n, K, masas secundarias) con K la masa de la recta terminal, y f pisos finos abajo.
# Capa de abajo: f pisos finos con partes de tamaño uno y dos (y tres en el último).
# Capa de arriba: g = (H - f)/2 pisos gruesos.
#   1. Perfil virtual: cada recta de masa w da una recta fina de tamaño p = floor(w/2).
#   2. D′ (informe, sección 2) sobre el tablero de floor(K/2) filas completas y g pisos.
#   3. Dilatación: un ladrillo fino de tamaño c >= 2 es un ladrillo grueso 2c, o 2c+1 si lleva marca.
#      Las marcas pagan las partes impares de las rectas de masa impar.
#   4. Bolsillos: las celdas libres entre ladrillos se parten en partes de tamaño 1, 2 y 3.
# El anidamiento sale del Lema M de RESULTADO.md. Cada pila se verifica aparte contra h.
import sys, os, itertools
import numpy as np
from math import comb
from scipy.optimize import milp, LinearConstraint, Bounds
from base import RAIZ
sys.path.insert(0, os.path.join(RAIZ, "avances-2026-11-28", "pesos-uno-y-dos"))
from dprima import dprime_chains

tau_ = lambda w: (w//2)*(w//2 - 1) if w % 2 == 0 else (w//2)**2


class Falla(Exception):
    pass


def cadenas_finas(Kf, g, p):
    masas = [m for m in p if m >= 3]
    if not masas:
        return []
    ch, why = dprime_chains(Kf + g, Kf, masas)
    if ch is None:
        raise Falla("D′: " + why)
    return ch


def marcar(ch, g, O, libres):
    """Marca prefijos de mesetas. O(c): marcas pedidas en el tamaño fino c >= 2.
    libres[j]: celdas libres del piso j antes de marcar. Devuelve marca[(b, j)] en {0, 1}."""
    cB = lambda b, j: 1 + sum(1 for l in ch[b] if l >= j)
    mes = {}                                     # (b, c) -> lista de pisos de la meseta
    for b in range(len(ch)):
        for j in range(1, g + 1):
            c = cB(b, j)
            if c >= 2:
                mes.setdefault((b, c), []).append(j)
    cmax = max([c for (_, c) in mes], default=1)
    m = {}                                       # (b, c) -> cantidad de pisos marcados (prefijo)
    libres = dict(libres)
    for c in range(cmax, 1, -1):
        pide = O(c)
        cand = [b for (b, c2) in mes if c2 == c]
        for b in cand:
            m[(b, c)] = 0
        # forzadas: la meseta anterior (tamaño c+1) quedó entera marcada
        for b in cand:
            if (b, c + 1) in mes and m[(b, c + 1)] == len(mes[(b, c + 1)]):
                m[(b, c)] = 1
                libres[mes[(b, c)][0]] -= 1
                pide -= 1
        if pide < 0:
            raise Falla("marcas forzadas de más en el tamaño %d" % c)
        while pide > 0:
            mejor = None
            for b in cand:
                if m[(b, c)] < len(mes[(b, c)]):
                    j = mes[(b, c)][m[(b, c)]]
                    clave = (libres[j] % 2, libres[j], -m[(b, c)])      # primero los pisos con resto impar
                    if mejor is None or clave > mejor[0]:
                        mejor = (clave, b, j)
            if mejor is None:
                raise Falla("faltan mesetas para marcar en el tamaño %d" % c)
            _, b, j = mejor
            m[(b, c)] += 1
            libres[j] -= 1
            pide -= 1
    marca = {}
    for (b, c), pisos in mes.items():
        for t, j in enumerate(pisos):
            marca[(b, j)] = 1 if t < m[(b, c)] else 0
    return marca


def simular(n, K, sec, f, rodar=True):
    """Capa gruesa: cadenas finas, marcas y estados por piso. Devuelve (ch, T, pisos, datos)."""
    H = n - K
    g = (H - f)//2
    W = lambda j: n - f - 2*j
    p = [w//2 for w in sec if w >= 4]
    Kf = K//2
    O = lambda c: sum(1 for w in sec if w % 2 == 1 and w >= 2*c + 3)
    ch = cadenas_finas(Kf, g, p)
    cB = lambda b, j: 1 + sum(1 for l in ch[b] if l >= j)
    libres0 = {j: W(j) - sum(2*cB(b, j) for b in range(len(ch)) if cB(b, j) >= 2) for j in range(1, g + 1)}
    if min(libres0.values()) < 0:
        raise Falla("los ladrillos no caben")
    marca = marcar(ch, g, O, libres0)
    T = lambda b, j: 2*cB(b, j) + marca[(b, j)]
    estado = [["B", b] for b in range(len(ch)) if cB(b, 1) >= 2]
    cola = W(1) - sum(T(b, 1) for _, b in estado)
    if cola < 0:
        raise Falla("el piso grueso 1 no cabe")
    if cola:
        estado.append(["C", cola])
    pisos = [[list(e) for e in estado]]
    def agrega(lista, e):
        if e[0] == "C":
            if e[1] == 0:
                return
            if lista and lista[-1][0] == "C":
                lista[-1][1] += e[1]
                return
        lista.append(list(e))

    for j in range(1, g):
        nuevo = []
        for tipo, v in estado:
            if tipo in ("C", "F"):
                agrega(nuevo, ["C", v])
            else:
                b = v
                if cB(b, j + 1) >= 2:
                    perd = T(b, j) - T(b, j + 1)
                    if not 0 <= perd <= 2:
                        raise Falla("pérdida %d de un ladrillo" % perd)
                    # rodar: el ladrillo pasa a su derecha hasta 2 - perd celdas del bolsillo de su izquierda
                    paso = 0
                    if rodar and nuevo and nuevo[-1][0] == "C":
                        paso = min(2 - perd, nuevo[-1][1])
                        nuevo[-1][1] -= paso
                        if nuevo[-1][1] == 0:
                            nuevo.pop()
                    nuevo.append(["B", b])
                    agrega(nuevo, ["C", perd + paso])
                else:
                    nuevo.append(["F", T(b, j) - 2])
                    agrega(nuevo, ["C", 2])
        # borrado: las dos celdas de más a la derecha; con rodadura deben estar en la cola
        if rodar and not (nuevo and nuevo[-1][0] == "C" and nuevo[-1][1] >= 2):
            raise Falla("cola corta en el piso grueso %d" % (j + 1))
        falta = 2
        for e in reversed(nuevo):
            if e[0] == "C" and falta:
                q = min(falta, e[1]); e[1] -= q; falta -= q
        if falta:
            raise Falla("faltan celdas libres en el piso grueso %d" % (j + 1))
        estado = []
        for e in nuevo:
            agrega(estado, e)
        pisos.append([list(e) for e in estado])
    return ch, T, pisos


def bajar(arriba, tau, partes):
    """Piso inferior con el multiconjunto `partes` (total = total de arriba + tau) bajo el piso `arriba`.
    Cada corte p de arriba recibe un corte inferior en [p, p + tau]. Búsqueda con memoria.
    Devuelve la composición o None."""
    cortes = list(itertools.accumulate(arriba))[:-1]
    tam = sorted(set(partes), reverse=True)
    cuenta0 = tuple(partes.count(m) for m in tam)
    visto = set()
    sys.setrecursionlimit(10000)

    def ir(i, q, cuenta):
        while i < len(cortes) and q >= cortes[i]:
            if q > cortes[i] + tau:
                return None
            i += 1
        if i == len(cortes):
            return []
        clave = (i, q, cuenta)
        if clave in visto:
            return None
        visto.add(clave)
        p = cortes[i]
        for k, m in enumerate(tam):
            if cuenta[k] and q + m <= p + tau:
                r = ir(i, q + m, cuenta[:k] + (cuenta[k] - 1,) + cuenta[k + 1:])
                if r is not None:
                    return [m] + r
        return None

    r = ir(0, 0, cuenta0)
    if r is None:
        return None
    resto = list(partes)
    for m in r:
        resto.remove(m)
    return r + sorted(resto, reverse=True)


def algoritmo_v(n, K, sec, f, detalle=False, recorte=()):
    """recorte: masas de rectas que pagan su nivel más alto con una parte fina de tamaño w - 1 en el piso f.
    La capa gruesa ve esas rectas con masa w - 1."""
    sec = list(sec)
    extra = []
    for w in recorte:
        sec.remove(w)
        if w - 1 >= 3:
            sec.append(w - 1)
        extra.append(w - 1)
    sec.sort(reverse=True)
    if recorte and f < 1:
        raise Falla("recorte sin piso fino")
    H = n - K
    if (H - f) % 2 or f < 0 or f > H:
        raise Falla("f incompatible")
    g = (H - f)//2
    if g < 1:
        raise Falla("sin pisos gruesos")
    W = lambda j: n - f - 2*j
    E = lambda c: sum(1 for w in sec if w % 2 == 0 and w >= 2*c + 2)
    O = lambda c: sum(1 for w in sec if w % 2 == 1 and w >= 2*c + 3)
    AT = sum(W(j) for j in range(1, g + 1))
    Bfino = sum(tau_(w) for w in sec) - AT
    if Bfino < 0:
        raise Falla("presupuesto fino negativo")
    if f == 0 and Bfino > 0:
        raise Falla("sin pisos finos y presupuesto positivo")
    O0, E1, O1 = O(0), E(1), O(1)
    try:
        ch, T, pisos = simular(n, K, sec, f, rodar=True)
    except Falla:
        ch, T, pisos = simular(n, K, sec, f, rodar=False)
    bols = [(j, i, e[1]) for j, st in enumerate(pisos) for i, e in enumerate(st) if e[0] == "C"]
    idx = {(j, i): q for q, (j, i, c) in enumerate(bols)}
    forz = [(j, i, e[1]) for j, st in enumerate(pisos) for i, e in enumerate(st) if e[0] == "F"]
    F3 = sum(1 for _, _, v in forz if v == 3)
    F2 = [(j, i) for j, i, v in forz if v == 2]
    # un dos forzado puede tomar una celda del bolsillo de su derecha y pasar a tres
    subir = [(j, i) for (j, i) in F2 if (j, i + 1) in idx]
    nb, nz = len(bols), len(subir)
    # variables: m[s][c] partes finas de tamaño c en {2,3,4} del piso s; t_q, s_q por bolsillo; z por dos forzado
    im = lambda s, c: 3*(s - 1) + (c - 2)
    it = lambda q: 3*f + q
    is_ = lambda q: 3*f + nb + q
    iz = lambda r: 3*f + 2*nb + r
    nv = 3*f + 2*nb + nz
    filas = []
    d = {}
    for s in range(1, f + 1):
        d[im(s, 2)] = 1; d[im(s, 3)] = 1; d[im(s, 4)] = 2
    filas.append((d, Bfino, Bfino))                                        # presupuesto (lema B de dprima-grueso)
    for s in range(1, f + 1):
        filas.append(({im(s, 2): 2, im(s, 3): 3, im(s, 4): 4}, 0, n - s - (sum(extra) if s == f else 0)))  # área de cada piso fino
    for s in range(1, f):
        # torres: cada parte de tamaño >= 3 necesita arriba una parte de tamaño >= (tamaño - 1), y una unidad de relleno
        filas.append(({im(s, 4): 1, im(s + 1, 3): -1, im(s + 1, 4): -1}, -np.inf, 0))
        filas.append(({im(s, 3): 1, im(s, 4): 1, im(s + 1, 2): -1, im(s + 1, 3): -1, im(s + 1, 4): -1}, -np.inf, 0))
        filas.append(({im(s + 1, 2): 2, im(s + 1, 3): 3, im(s + 1, 4): 4, im(s, 3): 1, im(s, 4): 1}, 0, n - s - 1 - (sum(extra) if s + 1 == f else 0)))
    d = {it(q): 1 for q in range(nb)}; d.update({iz(r): 1 for r in range(nz)})
    for s in range(1, f + 1):
        d[im(s, 4)] = 1
    filas.append((d, O1 - F3, O1 - F3))                                    # treses gruesos: y3 = O1 - x4
    d = {is_(q): 1 for q in range(nb)}; d.update({iz(r): -1 for r in range(nz)})
    for s in range(1, f + 1):
        d[im(s, 3)] = 1; d[im(s, 4)] = -1
    filas.append((d, E1 - len(F2), E1 - len(F2)))                          # doses gruesos: y2 = E1 + x4 - x3
    for q, (j, i, c) in enumerate(bols):
        d = {it(q): 3, is_(q): 2}
        for r, (jj, ii) in enumerate(subir):
            if idx[(jj, ii + 1)] == q:
                d[iz(r)] = 1
        filas.append((d, 0, c))
    # apoyo de las partes finas recortadas: una parte de tamaño m >= 5 necesita encima una parte gruesa >= m - 2
    if extra:
        lad1 = sorted((T(v, 1) for tipo, v in pisos[0] if tipo == "B"), reverse=True)
        sin_apoyo = 0
        for m in sorted(extra, reverse=True):
            if m <= 4:
                continue
            if lad1 and lad1[0] >= m - 2:
                lad1.pop(0)
            elif m == 5:
                sin_apoyo += 1
            else:
                raise Falla("recorte sin ladrillo de apoyo")
        if sin_apoyo:
            d = {it(idx[(0, i)]): 1 for i, e in enumerate(pisos[0]) if e[0] == "C"}
            if not d:
                raise Falla("recorte sin apoyo")
            filas.append((d, sin_apoyo, np.inf))
    if not filas or nv == 0:
        raise Falla("sin variables")
    A = np.zeros((len(filas), nv)); lo = np.zeros(len(filas)); hi = np.zeros(len(filas))
    for r, (d, a, b) in enumerate(filas):
        for k_, v in d.items():
            A[r, k_] += v
        lo[r], hi[r] = a, b
    ub = np.full(nv, np.inf)
    for r in range(nz):
        ub[iz(r)] = 1
    costo = np.zeros(nv)
    for s in range(1, f + 1):
        costo[im(s, 4)] = 1.0; costo[im(s, 3)] = 0.3                      # preferir doses
    res = milp(costo, constraints=LinearConstraint(A, lo, hi), integrality=np.ones(nv),
               bounds=Bounds(0, ub), options={"time_limit": 30})
    if res.x is None:
        raise Falla("las partes chicas no entran")
    xs = np.round(res.x).astype(int)
    sube = {subir[r] for r in range(nz) if xs[iz(r)]}
    gruesos = []
    for j, st in enumerate(pisos):
        comp = []
        quita = 0
        for i, (tipo, v) in enumerate(st):
            if tipo == "B":
                comp.append(T(v, j + 1))
            elif tipo == "F":
                if (j, i) in sube:
                    comp.append(3); quita = 1
                else:
                    comp.append(v)
            else:
                q = idx[(j, i)]
                t, s2 = int(xs[it(q)]), int(xs[is_(q)])
                unos = v - quita - 3*t - 2*s2
                quita = 0
                comp += [3]*t + [2]*s2 + [1]*unos
        gruesos.append((2, comp))
    finos = []
    arriba, tau = gruesos[0][1], 2
    for s in range(f, 0, -1):
        partes = [4]*int(xs[im(s, 4)]) + [3]*int(xs[im(s, 3)]) + [2]*int(xs[im(s, 2)])
        if s == f:
            partes += extra
        partes += [1]*(n - s - sum(partes))
        comp = bajar(arriba, tau, partes)
        if comp is None:
            raise Falla("el piso fino %d no se acomoda" % s)
        finos = [(1, comp)] + finos
        arriba, tau = comp, 1
    out = finos + gruesos
    if any(len(c) < 2 for _, c in out):
        raise Falla("piso de una parte")
    if detalle:
        return out, dict(cadenas=ch, f=f, g=g, Bfino=Bfino)
    return out


def candidatos_recorte(sec):
    """Recortes a probar: ninguno, una recta de cada masa >= 5, y pares de las masas mayores."""
    vals = sorted({w for w in sec if w >= 5}, reverse=True)
    out = [()]
    out += [(w,) for w in vals]
    top = sorted([w for w in sec if w >= 5], reverse=True)[:4]
    vistos = set()
    for a, b in itertools.combinations(range(len(top)), 2):
        par = (top[a], top[b])
        if par not in vistos:
            vistos.add(par)
            out.append(par)
    return out


def resolver_v(n, K, sec, fmax=None, con_recorte=True):
    """Prueba f = H mod 2, H mod 2 + 2, ... y, para cada f, los recortes candidatos.
    Devuelve (pisos, (f, recorte)) o (None, motivos)."""
    H = n - K
    motivos = []
    f = H % 2
    while f <= (H - 2 if fmax is None else min(fmax, H - 2)):
        for rec in (candidatos_recorte(sec) if (con_recorte and f >= 1) else [()]):
            try:
                return algoritmo_v(n, K, sec, f, recorte=rec), (f, rec)
            except Falla as e:
                if not rec:
                    motivos.append("f=%d: %s" % (f, e))
        f += 2
    return None, motivos
