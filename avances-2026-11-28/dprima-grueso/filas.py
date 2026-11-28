# Modelo de filas enteras (tablero grueso).
# Espesores tau_1..tau_k. Filas: tau_{s+1} filas de longitud s (s<k) y K filas de longitud k.
# Una columna es un conjunto de filas. Su tamaño en el piso s cuenta sus filas de longitud >= s.
# Orden de columnas fijo. El anidamiento es automático (ver RESULTADO.md, Lema 1).
# Niveles: M_c = filas que ocupan el lugar c en su columna (orden decreciente).
# Condiciones: |M_c| no crece y M_c queda dominada por M_{c-1} (Hall).
# Hilbert (lema 7.1 acumulado): S_c + Theta_{c-1} = Phi_c para c >= 2,
# con S_c = suma de M_c, Theta_c = suma de T(r) en M_c, T(r) = pisos gruesos entre 1 y r.
import numpy as np, itertools
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def filas_de(taus, K):
    k = len(taus)
    mult = {s: taus[s] for s in range(1, k)}   # taus[s] es tau_{s+1} (índice 0-based)
    mult[k] = mult.get(k, 0) + K
    return k, {r: c for r, c in mult.items() if c > 0}

def Tfun(taus):
    acc = [0]
    for t in taus: acc.append(acc[-1] + (1 if t == 2 else 0))
    return lambda r: acc[r]

def Phi(sec, c):
    return sum(max(w - c, 0) for w in sec)

def resolver(n, K, sec, taus, tl=30):
    """Busca la partición por niveles. Devuelve lista de niveles (dict r->cantidad) o None."""
    assert sum(taus) == n - K
    k, mult = filas_de(taus, K)
    T = Tfun(taus)
    rs = sorted(mult)
    C = max(sec, default=2) + 1   # niveles posibles 1..C
    var = {}
    def v(c, r):
        if (c, r) not in var: var[(c, r)] = len(var)
        return var[(c, r)]
    for c in range(1, C+1):
        for r in rs: v(c, r)
    rows = []
    for r in rs:
        rows.append(({v(c, r): 1 for c in range(1, C+1)}, mult[r], mult[r]))
    for c in range(2, C+1):
        for t in rs:
            d = {}
            for r in rs:
                if r >= t:
                    d[v(c, r)] = d.get(v(c, r), 0) + 1
                    d[v(c-1, r)] = d.get(v(c-1, r), 0) - 1
            rows.append((d, -np.inf, 0))
    # al menos dos columnas vivas en el piso k: dos filas de longitud k en el nivel 1
    rows.append(({v(1, k): 1}, 2, np.inf))
    for c in range(2, C+1):
        d = {}
        for r in rs:
            d[v(c, r)] = d.get(v(c, r), 0) + r
            d[v(c-1, r)] = d.get(v(c-1, r), 0) + T(r)
        rows.append((d, Phi(sec, c), Phi(sec, c)))
    nv = len(var)
    A = lil_matrix((len(rows), nv)); lo = np.zeros(len(rows)); hi = np.zeros(len(rows))
    for i, (d, a, b) in enumerate(rows):
        for j, x in d.items(): A[i, j] += x
        lo[i], hi[i] = a, b
    ub = np.array([mult[r] for (c, r) in sorted(var, key=var.get)], dtype=float)
    res = milp(np.zeros(nv), constraints=LinearConstraint(A.tocsr(), lo, hi),
               integrality=np.ones(nv), bounds=Bounds(0, ub), options={"time_limit": tl})
    if res.x is None:
        return None, ("infactible" if res.status == 2 else "tiempo")
    x = np.round(res.x).astype(int)
    niv = [{r: int(x[var[(c, r)]]) for r in rs if x[var[(c, r)]] > 0} for c in range(1, C+1)]
    while niv and not niv[-1]: niv.pop()
    return niv, "ok"

def columnas(niv):
    """Arma columnas desde los niveles: empareja cada fila del nivel c con un padre mayor o igual."""
    lev = [sorted(itertools.chain.from_iterable([r]*m for r, m in L.items()), reverse=True) for L in niv]
    cols = [[r] for r in lev[0]]
    for c in range(1, len(lev)):
        for i, r in enumerate(lev[c]):
            assert cols[i][-1] >= r and len(cols[i]) == c
            cols[i].append(r)
    return cols

def pisos(taus, cols):
    k = len(taus)
    out = []
    for s in range(1, k+1):
        comp = [sum(1 for r in col if r >= s) for col in cols]
        out.append((taus[s-1], [x for x in comp if x > 0]))
    return out

def patron_M(n, K, sg):
    H = n - K
    g = H//2 if (H % 2 == 1 or sg == 0) else H//2 - 1
    return [2]*g + [1]*(H - 2*g)
