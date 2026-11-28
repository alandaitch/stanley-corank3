"""Teorema A (informe 2026-11-27, secciones 2-4): D' y la pila de escaleras.

Entrada: espacio lineal simple Q de rango 3 (W, rectas con todas las de 2 puntos).
Salida: cadenas de D', pisos (composiciones) y el ideal Gamma_Q.
"""


def datos(W, rectas):
    L0 = max(rectas, key=len)
    K = len(L0)
    k = W - K
    sec = [len(R) - 1 for R in rectas if R is not L0]
    J = max(sec) - 1 if sec else 0
    R = [0] * (J + 2)
    for i in range(1, J + 1):
        R[i] = sum(max(m - i, 0) for m in sec)
    return dict(K=K, k=k, J=J, R=R, L0=L0)


def dprima(W, rectas):
    d = datos(W, rectas)
    K, k, J, R = d["K"], d["k"], d["J"], d["R"]
    filas = sorted([k] * K + list(range(1, k)), reverse=True)
    nu = {i: R[i] for i in range(1, J + 1)}
    p = J
    cadenas = []
    while p > 0 and any(nu[i] > 0 for i in range(1, p + 1)):
        assert len(filas) > p, "faltan filas (lema 2)"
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
                nreq = 2 if i == 1 else 1
                for _ in range(nreq):
                    cand = [j for j, f in enumerate(filas) if f >= v]
                    assert cand, "salida sin fila"
                    filas.pop(cand[-1])
                nu[i] = 0
        if cad:
            cadenas.append([cad[i] for i in sorted(cad)])
        p = q
    for i in nu:
        assert nu[i] == 0
    return d, cadenas


def pisos(W, d, cadenas, ultima=0, primera=None):
    """Composiciones de cada piso s=1..k (seccion 4).

    ultima: indice de la cadena colocada al final del piso 1.
    primera: indice opcional de la cadena colocada al principio.
    """
    k = d["k"]

    def tam(c, s):
        return 1 + sum(1 for v in cadenas[c] if v >= s)

    otros = [c for c in range(len(cadenas)) if c != ultima and c != primera]
    orden = []
    if primera is not None:
        orden.append(("B", primera))
    orden += [("B", c) for c in otros]
    if cadenas:
        orden.append(("B", ultima))
    # convertir ladrillos de tamanio 1 en unidades
    orden = [e if tam(e[1], 1) >= 2 else ("U",) for e in orden]
    Ws = W - 1
    nb = sum(tam(e[1], 1) for e in orden if e[0] == "B") + sum(1 for e in orden if e[0] == "U")
    assert nb <= Ws
    # unidades sueltas: delante del ultimo ladrillo
    ins = len(orden) - 1 if (cadenas and orden and orden[-1][0] == "B") else len(orden)
    orden = orden[:ins] + [("U",)] * (Ws - nb) + orden[ins:]
    res = []
    for s in range(1, k + 1):
        comp = [tam(e[1], s) if e[0] == "B" else 1 for e in orden]
        assert sum(comp) == W - s, (s, sum(comp), W - s)
        assert len(comp) >= 2
        res.append(comp)
        if s == k:
            break
        afect = [i for i, e in enumerate(orden) if e[0] == "B" and s in cadenas[e[1]]]
        nuevo = []
        if afect:
            ult = afect[-1]
            for i, e in enumerate(orden):
                if i in afect:
                    c = e[1]
                    nb2 = tam(c, s + 1)
                    e2 = e if nb2 >= 2 else ("U",)
                    nuevo.append(e2)
                    if i != ult:
                        nuevo.append(("U",))
                else:
                    nuevo.append(e)
        else:
            j = next(i for i, e in enumerate(orden) if e[0] == "U")
            nuevo = orden[:j] + orden[j + 1:]
        orden = nuevo
    return res


def cortes(comp):
    out, acc = [], 0
    for w in comp[:-1]:
        acc += w
        out.append(acc)
    return out


def escalera(comp):
    """Celdas (x,y) de la escalera de la composicion."""
    Wt = sum(comp)
    cs = cortes(comp)
    E = set()
    for l in cs:
        for x in range(Wt - l):
            for y in range(l):
                E.add((x, y))
    return E


def gamma(W, rectas, ultima=0, primera=None):
    d, cad = dprima(W, rectas)
    P = pisos(W, d, cad, ultima, primera)
    G = set()
    for s, comp in enumerate(P, start=1):
        for (x, y) in escalera(comp):
            G.add((x, y, s - 1))
    return G, d, cad, P
