# Sistemas de ladrillos en tiempo de pisos, con nacimientos.
# Patrón de espesores taus (1 o 2). Totales W_s = n - c_s. Tablero: tau_{s+1} filas de longitud s
# (s < k) y K filas de longitud k.
# Un ladrillo nace en el piso b y lleva etiquetas l_1 >= l_2 >= ... >= b. En el piso s >= b mide
# 1 + #{etiquetas >= s}. Antes de nacer sus celdas son unidades sueltas reservadas.
# Un valor s < k se repite a lo sumo tau_{s+1} veces en una cadena.
# Conteo (lema 7.1 acumulado), con T(l) = pisos gruesos <= l:
#   i >= 2: sum (pisos donde el ladrillo mide >= i+1) + sum (pisos gruesos donde mide >= i) = Phi_{i+1}
#   i = 1: sum (pisos donde mide >= 2) + (partes de todos los pisos gruesos) = Phi_2.
import numpy as np, itertools
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def Phi(sec, c):
    return sum(max(w - c, 0) for w in sec)

def datos(n, K, taus):
    k = len(taus)
    cs = list(itertools.accumulate(taus))
    W = [n - c for c in cs]                     # W[s-1] = total del piso s
    T = [0]
    for t in taus:
        T.append(T[-1] + (1 if t == 2 else 0))  # T[s] = pisos gruesos entre 1 y s
    return k, W, T

def resolver(n, K, sec, taus, nacimientos=(1,), tl=20, objetivo=None, finos=None, niveles_nac=None):
    """Tabla a[(b, i, l)] = cadenas nacidas en b con etiqueta l en el nivel i."""
    assert sum(taus) == n - K
    k, W, T = datos(n, K, taus)
    AT = sum(W[s - 1] for s in range(1, k + 1) if taus[s - 1] == 2)
    wmax = max(sec, default=2)
    I = max(wmax - 2, 1)
    var = {}
    for b in nacimientos:
        for i in range(1, I + 1):
            for l in range(b, k + 1):
                var[(b, i, l)] = len(var)
    prohibidas = [x for (b, i, l), x in var.items() if niveles_nac is not None and b > 1 and i > niveles_nac]
    todos = lambda b, l: l - b + 1
    gruesos = lambda b, l: T[l] - T[b - 1]
    rows = []
    for i in range(2, I + 2):
        d = {}
        for (b, j, l), x in var.items():
            if j == i:
                d[x] = d.get(x, 0) + todos(b, l)
            if j == i - 1 and gruesos(b, l):
                d[x] = d.get(x, 0) + gruesos(b, l)
        rows.append((d, Phi(sec, i + 1), Phi(sec, i + 1)))
    d = {}
    for (b, j, l), x in var.items():
        c = (todos(b, l) if j == 1 else 0) - gruesos(b, l)
        if c:
            d[x] = c
    rows.append((d, Phi(sec, 2) - AT, Phi(sec, 2) - AT))
    # cadenas dentro de cada clase de nacimiento
    for b in nacimientos:
        for i in range(1, I):
            for t in range(b, k + 1):
                d = {}
                for l in range(t, k + 1):
                    d[var[(b, i + 1, l)]] = 1
                estricto = (t < k and taus[t] == 1)   # taus[t] es tau_{t+1}
                for l in range(t + 1 if estricto else t, k + 1):
                    d[var[(b, i, l)]] = d.get(var[(b, i, l)], 0) - 1
                rows.append((d, -np.inf, 0))
                if i + 2 <= I and t < k:
                    d = {}
                    for l in range(t, k + 1):
                        d[var[(b, i + 2, l)]] = 1
                    for l in range(t + 1, k + 1):
                        d[var[(b, i, l)]] = d.get(var[(b, i, l)], 0) - 1
                    rows.append((d, -np.inf, 0))
    # filas
    for t in range(1, k + 1):
        d = {}
        for (b, j, l), x in var.items():
            if l >= t:
                d[x] = d.get(x, 0) + (2 if j == 1 else 1)
        rows.append((d, -np.inf, W[t - 1]))
    # perfil fino prescrito: finos[i] = cantidad de (piso fino, parte) con tamaño >= i+1
    if finos is not None:
        for i in range(1, I + 1):
            d = {}
            for (b, j, l), x in var.items():
                if j == i:
                    c = todos(b, l) - gruesos(b, l)
                    if c:
                        d[x] = c
            rows.append((d, finos.get(i, 0), finos.get(i, 0)))
    # al menos dos partes por piso: los ladrillos vivos dejan dos partes
    for s in range(1, k + 1):
        d = {}
        for (b, j, l), x in var.items():
            if b <= s <= l:
                d[x] = d.get(x, 0) + 1
        rows.append((d, -np.inf, W[s - 1] - 2))
    nv = len(var)
    A = lil_matrix((len(rows), nv)); lo = np.zeros(len(rows)); hi = np.zeros(len(rows))
    for r, (d, a, b_) in enumerate(rows):
        for j, x in d.items():
            A[r, j] += x
        lo[r], hi[r] = a, b_
    c = np.zeros(nv)
    if objetivo is not None:
        for key, j in var.items():
            c[j] = objetivo(*key)
    ub = np.full(nv, float(n))
    for x in prohibidas:
        ub[x] = 0
    res = milp(c, constraints=LinearConstraint(A.tocsr(), lo, hi), integrality=np.ones(nv),
               bounds=Bounds(0, ub), options={"time_limit": tl})
    if res.x is None:
        return None, ("infactible" if res.status == 2 else "tiempo")
    x = np.round(res.x).astype(int)
    return {key: int(x[j]) for key, j in var.items() if x[j] > 0}, "ok"

def armar(tabla):
    """Cadenas por clase de nacimiento: empareja niveles ordenados. Devuelve lista (b, etiquetas)."""
    out = []
    for b in sorted({key[0] for key in tabla}):
        I = max(key[1] for key in tabla if key[0] == b)
        niv = []
        for i in range(1, I + 1):
            L = []
            for (b2, j, l), m in tabla.items():
                if b2 == b and j == i:
                    L += [l]*m
            niv.append(sorted(L, reverse=True))
        cad = [[l] for l in niv[0]]
        for i in range(1, I):
            for j, l in enumerate(niv[i]):
                cad[j].append(l)
        out += [(b, c) for c in cad]
    return out

def tam(cad, s):
    b, et = cad
    if s < b:
        return None
    return 1 + sum(1 for l in et if l >= s)

def disponer(n, K, taus, cadenas):
    """Lema de ladrillos: composición de cada piso. Parte = [tipo, id, tamaño].
    Tipos: 'L' ladrillo vivo, 'r' unidad reservada de un ladrillo sin nacer, 'u' unidad suelta."""
    k, W, T = datos(n, K, taus)
    partes = []
    for j, c in enumerate(cadenas):
        if c[0] == 1:
            partes.append(["L", j, tam(c, 1)])
        else:
            partes += [["r", j, 1] for _ in range(tam(c, c[0]))]
    libres = W[0] - sum(p[2] for p in partes)
    assert libres >= 0, "no cabe el piso 1"
    partes += [["u", None, 1] for _ in range(libres)]
    pisos = [[p[2] for p in partes]]
    for s in range(1, k):
        tau = taus[s]
        nuevo = []
        vistos_r = set()
        for p in partes:
            if p[0] == "r":
                c = cadenas[p[1]]
                if c[0] == s + 1:
                    if p[1] not in vistos_r:
                        vistos_r.add(p[1])
                        nuevo.append(["L", p[1], tam(c, s + 1)])
                else:
                    nuevo.append(p)
            elif p[0] == "L":
                t2 = tam(cadenas[p[1]], s + 1)
                perd = p[2] - t2
                assert 0 <= perd <= tau, "pérdida %d con espesor %d" % (perd, tau)
                nuevo.append(["L" if t2 >= 2 else "u", p[1] if t2 >= 2 else None, t2])
                nuevo += [["u", None, 1] for _ in range(perd)]
            else:
                nuevo.append(p)
        # borrar las tau unidades sueltas no reservadas de más a la derecha
        borrar = [i for i, p in enumerate(nuevo) if p[0] == "u"][-tau:]
        assert len(borrar) == tau, "faltan unidades sueltas en el piso %d" % (s + 1)
        partes = [p for i, p in enumerate(nuevo) if i not in borrar]
        assert sum(p[2] for p in partes) == W[s], "total"
        pisos.append([p[2] for p in partes])
    return [(taus[s], pisos[s]) for s in range(k)]
