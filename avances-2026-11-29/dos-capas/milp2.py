# Copia local de pilas_milp.py (carpeta pesos-uno-y-dos) con topes para las partes finas.
# max_fino: tamaño máximo de parte en las primeras capas_finas capas. extra: restricciones adicionales.
# Búsqueda exacta de pilas de escaleras con pisos de espesor 1 o 2.
# Modelo por capas: la capa h es la sección z=h. Cada capa es una escalera.
# Un piso grueso ocupa dos capas iguales. La capa inferior de un piso grueso
# tiene total n-h-2; las demás capas tienen total n-h-1.
# Condición de Hilbert (pesos 1 y 2): cada nivel de masa l>=3 queda cubierto
# exactamente Lambda_l veces. Una parte fina de tamaño c cubre c+1.
# Una parte gruesa de tamaño c cubre c+1 y c+2.
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def solve_stack(n, K, sec, thick=True, time_limit=60, terminal=True, fixed_tau=None, max_fino=None, capas_finas=0, extra=None):
    """sec: masas secundarias (>=3) distintas de la recta terminal de masa K.
    Si terminal=False, se usan n-2 capas y todas las rectas se cubren."""
    masses = list(sec) if terminal else list(sec) + ([K] if K >= 3 else [])
    H = (n - K) if terminal else (n - 2)
    if H <= 0:
        return None, "altura"
    M = max(masses, default=2)
    cmax = max(M - 1, 1)
    Lam = lambda l: sum(1 for m in masses if m >= l)
    var = {}
    def v(*key):
        if key not in var:
            var[key] = len(var)
        return var[key]
    rows = []  # (dict coef, lo, hi)
    def add(coefs, lo, hi):
        rows.append((coefs, lo, hi))
    Wtop = lambda h: n - h - 1  # total de capas no inferiores gruesas
    for h in range(H):
        tau = v('t', h)
        if not thick or h == H - 1:
            add({tau: 1}, 0, 0)
        if fixed_tau is not None and h in fixed_tau:
            add({tau: 1}, fixed_tau[h], fixed_tau[h])
        if h + 1 < H:
            add({tau: 1, v('t', h+1): 1}, 0, 1)
        rho = v('t', h-1) if h > 0 else None
        Lmax = Wtop(h) - 1  # posiciones de corte posibles 1..Lmax
        for l in range(1, Lmax + 1):
            v('z', h, l)
        add({tau: 1, v('z', h, Lmax): 1}, 0, 1) if Lmax >= 1 else None
        # al menos dos partes
        add({v('z', h, l): 1 for l in range(1, Lmax + 1)}, 1, np.inf)
        # capa superior gruesa: igual a la anterior
        if h > 0:
            for l in range(1, Lmax + 1):
                zl = v('z', h, l)
                zp = v('z', h-1, l) if l <= Wtop(h-1) - 1 else None
                if zp is not None:
                    add({zl: 1, zp: -1, rho: 1}, -np.inf, 1)
                    add({zp: 1, zl: -1, rho: 1}, -np.inf, 1)
                # anidamiento: corte l de la capa h necesita corte de h-1 en [l, l+1+tau_h]
                c = {zl: 1}
                for d in (0, 1):
                    if l + d <= Wtop(h-1) - 1:
                        c[v('z', h-1, l+d)] = c.get(v('z', h-1, l+d), 0) - 1
                if l + 2 <= Wtop(h-1) - 1:
                    w = v('w', h, l)
                    c[w] = -1
                    add({w: 1, v('z', h-1, l+2): -1}, -np.inf, 0)
                    add({w: 1, tau: -1}, -np.inf, 0)
                add(c, -np.inf, 0)
        # huecos: g(h,l,c) = parte que empieza en l con tamaño c
        W1 = Wtop(h)
        for l in range(0, W1):
            gs = []
            for c in range(1, min(cmax, W1 - l) + 1):
                g = v('g', h, l, c)
                gs.append(g)
                if max_fino is not None and h < capas_finas and c > max_fino:
                    add({g: 1}, 0, 0)
                e = l + c
                # final: corte o borde (W1 si fina, W1-1 si inferior gruesa)
                cc = {g: 1}
                if e <= W1 - 1:
                    cc[v('z', h, e)] = -1
                if e == W1:
                    cc[tau] = 1  # borde W1 sólo si tau=0: g <= 1 - tau
                    add(cc, -np.inf, 1)
                elif e == W1 - 1:
                    cc[tau] = -1  # corte o borde grueso
                    add(cc, -np.inf, 0)
                else:
                    add(cc, -np.inf, 0)
                for d in range(1, c):
                    add({g: 1, v('z', h, l+d): 1}, -np.inf, 1)
                # producto con espesor
                gt = v('gt', h, l, c)
                add({gt: 1, g: -1}, -np.inf, 0)
                add({gt: 1, tau: -1}, -np.inf, 0)
                add({gt: 1, g: -1, tau: -1}, -1, np.inf)
                # contar sólo en el comienzo del piso (no en la capa superior gruesa)
                if h > 0:
                    gr = v('gr', h, l, c)  # g * rho
                    add({gr: 1, g: -1}, -np.inf, 0)
                    add({gr: 1, rho: -1}, -np.inf, 0)
                    add({gr: 1, g: -1, rho: -1}, -1, np.inf)
            # suma de partes que empiezan en l = indicador de corte en l
            cc = {g: 1 for g in gs}
            if l == 0:
                add(cc, 1, 1)
            else:
                cc[v('z', h, l)] = -1
                add(cc, 0, 0)
    # cobertura de niveles
    for c in range(2, cmax + 2):
        coef = {}
        for key, idx in list(var.items()):
            if key[0] == 'g' and key[3] == c:
                coef[idx] = coef.get(idx, 0) + 1   # x_c + y_c (todas las capas)
                hh, ll = key[1], key[2]
                if hh > 0:
                    coef[var[('gr', hh, ll, c)]] = coef.get(var[('gr', hh, ll, c)], 0) - 1
            if key[0] == 'gt' and key[3] == c - 1:
                coef[idx] = coef.get(idx, 0) + 1   # y_{c-1}
        add(coef, Lam(c + 1), Lam(c + 1))
    if extra is not None:
        extra(var, add, v)
    nv = len(var)
    A = lil_matrix((len(rows), nv))
    lo = np.zeros(len(rows)); hi = np.zeros(len(rows))
    for i, (cf, a, b) in enumerate(rows):
        for j, x in cf.items():
            A[i, j] += x
        lo[i] = a; hi[i] = b
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A.tocsr(), lo, hi),
               integrality=np.ones(nv), bounds=Bounds(0, 1),
               options={'time_limit': time_limit, 'disp': False})
    if res.status == 2:
        return None, "infactible"
    if res.x is None:
        return None, "tiempo"
    x = np.round(res.x).astype(int)
    floors = []
    h = 0
    while h < H:
        t = x[var[('t', h)]]
        W = Wtop(h) - t
        cuts = [l for l in range(1, Wtop(h)) if x[var[('z', h, l)]]]
        pts = [0] + cuts + [W]
        comp = [pts[i+1] - pts[i] for i in range(len(pts) - 1)]
        floors.append((1 + t, comp))
        h += 1 + t
    return floors, "ok"
