"""Tablero de rayos (continuacion-ponderada/raiz/TABLERO_DE_RAYOS.md), reimplementado.

Filas: r filas de longitud k=W-r y una de cada longitud 1..k-1, menos los huecos
z_u = sum_{j>=2} (g_j-u)^+, 1<=u<g_2. Demandas E_i = sum_ext (|L|-i-1)^+, 1<=i<=H-2.
D' con poda de niveles nulos finales. Devuelve (exito, cadenas, motivo).
"""


def datos_tablero(rayos_tam, ext_tam):
    g = sorted(rayos_tam, reverse=True)
    W = sum(g)
    r = g[0]
    k = W - r
    g2 = g[1] if len(g) > 1 else 0
    huecos = [sum(max(x - u, 0) for x in g[1:]) for u in range(1, g2)]
    H = max(ext_tam) if ext_tam else 2
    J = H - 2
    E = [0] + [sum(max(l - i - 1, 0) for l in ext_tam) for i in range(1, J + 1)]
    filas = [k] * r + list(range(1, k))
    for z in huecos:
        filas.remove(z)
    return dict(W=W, r=r, k=k, J=J, E=E, filas=sorted(filas, reverse=True),
                huecos=huecos, e=len(ext_tam), H=H, g=g)


def correr(d):
    k, J = d["k"], d["J"]
    filas = list(d["filas"])
    nu = {i: d["E"][i] for i in range(1, J + 1)}
    p = J
    while p > 0 and nu[p] == 0:
        p -= 1
    cadenas = []
    while p > 0:
        if len(filas) <= p:
            return False, cadenas, "faltan filas con p=%d" % p
        fp = filas[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        cad = {}
        if q > 0:
            for i in range(1, q + 1):
                nu[i] -= u[i]
                cad[i] = u[i]
            filas = filas[q + 1:]
        for i in range(q + 1, p + 1):
            v = nu[i]
            if v > 0:
                cad[i] = v
                for _ in range(2 if i == 1 else 1):
                    cand = [j for j, f in enumerate(filas) if f >= v]
                    if not cand:
                        return False, cadenas, "salida sin fila"
                    filas.pop(cand[-1])
                nu[i] = 0
        labs = [cad[i] for i in sorted(cad)]
        for x, y in zip(labs, labs[1:]):
            if not (x > y or x == y == k):
                return False, cadenas, "cadena no decreciente"
        if labs:
            cadenas.append(labs)
        p = q
        while p > 0 and nu[p] == 0:
            p -= 1
    return True, cadenas, ""


def presupuesto(d):
    """Presupuesto suficiente del documento previo: e >= k//2 + C(J,2) + J*(g2-1)."""
    J, k = d["J"], d["k"]
    g2 = d["g"][1] if len(d["g"]) > 1 else 0
    return d["e"] >= k // 2 + J * (J - 1) // 2 + J * (g2 - 1)
