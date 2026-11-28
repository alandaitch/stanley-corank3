# Revisión: búsqueda exacta de un sistema de pistas por programación entera (scipy.optimize.milp).
# Variables y[k,c,v]: la cadena k tiene la etiqueta v en el nivel c.
# Restricciones: cadenas válidas, sumas por nivel (P1), Hall en filas anidadas (P2).
# (P3) se impone con u0 = 1: la pista y su ancla dejan libre una fila completa
# (Hall de la pista sola con una fila completa menos) y la fila libre puede llevar etiquetas normales
# (Hall global sin cambio). Esa condición conjunta es necesaria y suficiente porque las filas son anidadas
# y la fila reservada es completa: se toma una fila completa no usada por la pista en una asignación de la pista,
# y el resto de las etiquetas normales usa las filas sobrantes con Hall global.
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from pistas_rev import R

def existe_sistema(D, tiempo=120, max_normales=None):
    x, a0, u0, nS = D["x"], D["a0"], D["u0"], D["nS"]
    RU = lambda c: sum(R(ms, c) for ms in D["haces"].values())
    RE = lambda c: R(D["E"], c)
    JU = max([max(ms) - 1 for ms in D["haces"].values()] + [0])
    JE = max([m - 1 for m in D["E"]] + [0])
    B = RE(1)
    B = min(B, (nS - u0) // 2)
    if max_normales is not None:
        B = min(B, max_normales)
    cad = [("P", JU)] * u0 + [("N", JE)] * B
    var = {}
    for k, (t, J) in enumerate(cad):
        for c in range(1, J + 1):
            for v in range(1, x + 1):
                var[(k, c, v)] = len(var)
    nv = len(var)
    if nv == 0:
        return "trivial", None
    filas, lo, hi = [], [], []
    def fila(coefs, l, u):
        a = np.zeros(nv)
        for i, cf in coefs:
            a[i] += cf
        filas.append(a); lo.append(l); hi.append(u)
    for k, (t, J) in enumerate(cad):
        for c in range(1, J + 1):
            fila([(var[(k, c, v)], 1) for v in range(1, x + 1)], 0, 1)
            if c < J:
                # e_{c+1} <= e_c
                fila([(var[(k, c + 1, v)], 1) for v in range(1, x + 1)] +
                     [(var[(k, c, v)], -1) for v in range(1, x + 1)], -np.inf, 0)
                # V_{c+1} + e_{c+1} - y[c+1,x] - V_c <= 0
                co = [(var[(k, c + 1, v)], v + 1) for v in range(1, x + 1)]
                co.append((var[(k, c + 1, x)], -1))
                co += [(var[(k, c, v)], -v) for v in range(1, x + 1)]
                fila(co, -np.inf, 0)
    for c in range(1, JU + 1):
        co = [(var[(k, c, v)], v) for k in range(u0) for v in range(1, x + 1)]
        fila(co, RU(c), RU(c))
    for c in range(1, JE + 1):
        co = [(var[(k, c, v)], v) for k in range(u0, len(cad)) for v in range(1, x + 1)]
        fila(co, RE(c), RE(c))
    for s in range(1, x + 1):
        co = []
        for (k, c, v), i in var.items():
            if v >= s:
                co.append((i, 1))
                if cad[k][0] == "N" and c == 1:
                    co.append((i, 1))
        fila(co, -np.inf, nS - s - u0)
        if u0 == 1:
            cop = [(i, 1) for (k, c, v), i in var.items() if k == 0 and v >= s]
            fila(cop, -np.inf, nS - s - 1 - 1)
    # simetría: normales ordenadas por primera etiqueta
    for k in range(u0, len(cad) - 1):
        if JE >= 1:
            fila([(var[(k, 1, v)], v) for v in range(1, x + 1)] +
                 [(var[(k + 1, 1, v)], -v) for v in range(1, x + 1)], 0, np.inf)
    A = np.array(filas)
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A, lo, hi),
               integrality=np.ones(nv), bounds=Bounds(0, 1),
               options=dict(time_limit=tiempo))
    if res.status == 0:
        y = np.round(res.x).astype(int)
        sis = []
        for k, (t, J) in enumerate(cad):
            ch = []
            for c in range(1, J + 1):
                vs = [v for v in range(1, x + 1) if y[var[(k, c, v)]]]
                if vs:
                    ch.append(vs[0])
            sis.append(ch)
        pistas = sis[:u0]
        normales = [ch for ch in sis[u0:] if ch]
        return "existe", (pistas, normales)
    if res.status == 2:
        return "no existe", None
    return "sin decidir", None
