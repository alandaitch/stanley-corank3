# Sistemas de cadenas con capas ocultas (modelo unificado).
# Tablero de (n, K): K filas de longitud H = n - K y una fila de cada longitud 1..H-1.
# Capas z = 1..H. Un piso fino es una capa visible. Un piso grueso es una capa oculta más una visible.
# Una cadena es una lista de etiquetas decrecientes (empates sólo en H).
# Su ladrillo mide 1 + #{etiquetas >= z} en la capa z.
# v(l): capas visibles <= l. th(l): capas visibles gruesas <= l.
# Conteo (lema 7.1 acumulado): para i >= 2, sum v(l_i) + sum th(l_{i-1}) = Phi_{i+1}.
# Para i = 1: sum v(l_1) - sum_i sum th(l_i) = Phi_2 - A_T.
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def visibles(taus):
    """Lista de capas visibles y de capas visibles gruesas para un patrón de espesores."""
    vis, gru, z = [], [], 0
    for t in taus:
        z += t
        vis.append(z)
        if t == 2:
            gru.append(z)
    return vis, gru

def Phi(sec, c):
    return sum(max(w - c, 0) for w in sec)

def resolver(n, K, sec, taus, tl=20, objetivo=None):
    """Busca la tabla a[i][l] = cantidad de etiquetas de valor l en el nivel i.
    Devuelve (tabla, estado). objetivo: función (i, l) -> costo lineal a minimizar."""
    H = n - K
    assert sum(taus) == H
    vis, gru = visibles(taus)
    v = lambda l: sum(1 for z in vis if z <= l)
    th = lambda l: sum(1 for z in gru if z <= l)
    AT = sum(n - z for z in gru)
    wmax = max(sec, default=2)
    I = max(wmax - 2, 1)
    var = {}
    for i in range(1, I + 1):
        for l in range(1, H + 1):
            var[(i, l)] = len(var)
    rows = []
    # conteo, niveles i >= 2
    for i in range(2, I + 2):
        d = {}
        for l in range(1, H + 1):
            if i <= I and v(l):
                d[var[(i, l)]] = d.get(var[(i, l)], 0) + v(l)
            if th(l):
                d[var[(i - 1, l)]] = d.get(var[(i - 1, l)], 0) + th(l)
        rows.append((d, Phi(sec, i + 1), Phi(sec, i + 1)))
    # nivel 1
    d = {}
    for l in range(1, H + 1):
        d[var[(1, l)]] = d.get(var[(1, l)], 0) + v(l)
        for i in range(1, I + 1):
            if th(l):
                d[var[(i, l)]] = d.get(var[(i, l)], 0) - th(l)
    rows.append((d, Phi(sec, 2) - AT, Phi(sec, 2) - AT))
    # cadenas: cada etiqueta del nivel i+1 tiene un padre mayor (o igual a H) en el nivel i
    for i in range(1, I):
        for t in range(1, H + 1):
            d = {}
            for l in range(t, H + 1):
                d[var[(i + 1, l)]] = 1
            for l in range(min(t + 1, H), H + 1):
                d[var[(i, l)]] = d.get(var[(i, l)], 0) - 1
            rows.append((d, -np.inf, 0))
    # filas: las etiquetas >= t caben en las n - t filas de longitud >= t
    for t in range(1, H + 1):
        d = {}
        for i in range(1, I + 1):
            for l in range(t, H + 1):
                d[var[(i, l)]] = d.get(var[(i, l)], 0) + (2 if i == 1 else 1)
        rows.append((d, -np.inf, n - t))
    for t in vis:
        d = {}
        for i in range(1, I + 1):
            for l in range(t, H + 1):
                d[var[(i, l)]] = 1
        rows.append((d, -np.inf, n - t - 2))
    nv = len(var)
    A = lil_matrix((len(rows), nv)); lo = np.zeros(len(rows)); hi = np.zeros(len(rows))
    for r, (d, a, b) in enumerate(rows):
        for j, x in d.items():
            A[r, j] += x
        lo[r], hi[r] = a, b
    c = np.zeros(nv)
    if objetivo is not None:
        for (i, l), j in var.items():
            c[j] = objetivo(i, l)
    res = milp(c, constraints=LinearConstraint(A.tocsr(), lo, hi), integrality=np.ones(nv),
               bounds=Bounds(0, n), options={"time_limit": tl})
    if res.x is None:
        return None, ("infactible" if res.status == 2 else "tiempo")
    x = np.round(res.x).astype(int)
    tabla = [{l: int(x[var[(i, l)]]) for l in range(1, H + 1) if x[var[(i, l)]] > 0} for i in range(1, I + 1)]
    while tabla and not tabla[-1]:
        tabla.pop()
    return tabla, "ok"

def armar_cadenas(tabla):
    """Empareja niveles consecutivos: mayor con mayor. Devuelve lista de cadenas."""
    niveles = [sorted([l for l, m in t.items() for _ in range(m)], reverse=True) for t in tabla]
    if not niveles:
        return []
    cad = [[l] for l in niveles[0]]
    vivas = list(range(len(cad)))
    for i in range(1, len(niveles)):
        nuevas = []
        for j, l in enumerate(niveles[i]):
            c = cad[vivas[j]]
            assert c[-1] > l or c[-1] == l == max(niveles[0]), (c, l)
            c.append(l)
            nuevas.append(vivas[j])
        vivas = nuevas
    return cad

def capas(n, K, cad):
    """Composición de cada capa z = 1..H, con la regla de la sección 4 del informe."""
    H = n - K
    tam = lambda c, z: 1 + sum(1 for l in c if l >= z)
    partes = [["L", j, tam(c, 1)] for j, c in enumerate(cad)]
    libres = n - 1 - sum(p[2] for p in partes)
    assert libres >= 0, "no cabe la capa 1"
    partes += [["u", None, 1] for _ in range(libres)]
    out = [[p[2] for p in partes]]
    for z in range(1, H):
        afect = [k for k, p in enumerate(partes) if p[0] == "L" and z in cad[p[1]] and tam(cad[p[1]], z + 1) < p[2]]
        if afect:
            nuevo = []
            for k, p in enumerate(partes):
                if k in afect:
                    perd = p[2] - tam(cad[p[1]], z + 1)
                    assert perd == 1
                    nuevo.append(["L", p[1], p[2] - 1])
                    if k != afect[-1]:
                        nuevo.append(["u", None, 1])
                else:
                    nuevo.append(p)
            partes = nuevo
        else:
            ks = [k for k, p in enumerate(partes) if p[2] == 1]
            assert ks, "sin unidad suelta en la capa %d" % z
            partes = partes[:ks[-1]] + partes[ks[-1] + 1:]
        out.append([p[2] for p in partes])
    return out

def pisos(n, K, taus, cad):
    cs = capas(n, K, cad)
    vis, _ = visibles(taus)
    return [(t, cs[z - 1]) for t, z in zip(taus, vis)]
