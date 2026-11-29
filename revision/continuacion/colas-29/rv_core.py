# Núcleo propio del revisor. Escrito desde continuacion-2026-11-27/informe.md, secciones 2 y 4.
# No importa código del autor.
#   dprima(K, x, ms, variante) -> corrida de D' con casilleros y filas libres finales.
#   pisos(...) -> pisos finos con (O1) y (O2) y un orden de ladrillos.
#   medidas(...) -> U, r, mid, n, phi, omega, W, F, Lambda, A, pérdida.
from math import comb


def dprima(K, x, ms, variante="literal"):
    """K filas de largo x y una de cada largo 1..x-1. ms: lista de m_L = |L|-1 (rectas secundarias).
    Devuelve dict con cadenas (listas de etiquetas por nivel), casilleros [(etiqueta, largo, cadena)],
    libres (largos de filas libres finales), reservas, rondas."""
    J = max(ms) - 1 if ms else 0
    if J <= 0:
        return dict(J=0, cadenas=[], casilleros=[], libres=[x] * K + list(range(1, x)), reservas=[], nres=0)
    R = [0] * (J + 2)
    for i in range(1, J + 1):
        R[i] = sum(max(m - i, 0) for m in ms)
    nu = R[:]
    filas = [(x, ("k", a)) for a in range(K)] + [(l, ("c", l)) for l in range(1, x)]
    libres = sorted(filas, key=lambda t: -t[0])  # orden decreciente
    p = J
    cadenas = []
    casilleros = []
    reservas = []
    while True:
        if all(nu[i] == 0 for i in range(1, p + 1)):
            break
        if variante == "recorte":
            while p > 0 and nu[p] == 0:
                p -= 1
        assert len(libres) > p, "falta f_p"
        fp = libres[p][0]
        u = [min(x, fp + p - i) for i in range(p + 1)]
        q = 0
        while q + 1 <= p and nu[q + 1] >= u[q + 1]:
            q += 1
        cad = []
        cid = len(cadenas)
        if q > 0:
            tomadas = libres[: q + 1]
            for i in range(1, q + 1):
                nu[i] -= u[i]
                cad.append(u[i])
            # nivel 1: filas f0, f1; nivel i: fila f_i
            casilleros.append((u[1], tomadas[0][0], cid))
            casilleros.append((u[1], tomadas[1][0], cid))
            for i in range(2, q + 1):
                assert tomadas[i][0] >= u[i]
                casilleros.append((u[i], tomadas[i][0], cid))
            assert tomadas[0][0] >= u[1] and tomadas[1][0] >= u[1]
            libres = libres[q + 1:]
        for i in range(q + 1, p + 1):
            v = nu[i]
            if v > 0:
                veces = 2 if i == 1 else 1
                for _ in range(veces):
                    cand = [t for t in libres if t[0] >= v]
                    assert cand, "salida sin fila"
                    w = min(cand, key=lambda t: t[0])
                    libres.remove(w)
                    casilleros.append((v, w[0], cid))
                    reservas.append(w[0])
                cad.append(v)
                nu[i] = 0
        if cad:
            cadenas.append(cad)
        p = q
        if p == 0:
            break
    assert all(nu[i] == 0 for i in range(1, J + 1)), "necesidad pendiente"
    return dict(J=J, cadenas=cadenas, casilleros=casilleros, libres=[t[0] for t in libres],
                reservas=reservas, nres=len(reservas), R=R)


def pisos(K, x, cadenas, orden=None, o2="ultima_medio"):
    """Pisos finos 1..x. n = K + x. Ladrillo de cadena = 1 + #etiquetas >= s (nivel uno cuenta: el
    ladrillo existe si la primera etiqueta >= s). orden: permutación de índices de cadenas.
    o2: qué unidad del medio quitar ('ultima_medio' o 'primera_medio'); 'cola' quita siempre la última."""
    n = K + x
    if orden is None:
        orden = list(range(len(cadenas)))
    # piso 1: ladrillos (O1) y unidades
    comp = []
    for c in orden:
        ch = cadenas[c]
        if ch and ch[0] >= 1:
            comp.append(("L", c, 1 + sum(1 for e in ch if e >= 1)))
    tot = sum(t[2] for t in comp)
    comp += [("u", None, 1)] * (n - 1 - tot)
    res = [comp]
    for s in range(1, x):
        cur = res[-1]
        perd = [k for k, t in enumerate(cur) if t[0] == "L" and s in cadenas[t[1]]]
        new = []
        if perd:
            last = perd[-1]
            for k, t in enumerate(cur):
                if k in perd:
                    w = t[2] - 1
                    part = ("L", t[1], w) if w >= 2 else ("u", None, 1)
                    new.append(part)
                    if k != last:
                        new.append(("u", None, 1))
                else:
                    new.append(t)
        else:
            # cola final
            rr = 0
            while rr < len(cur) and cur[len(cur) - 1 - rr][0] == "u":
                rr += 1
            medio = [k for k in range(len(cur) - rr) if cur[k][0] == "u"]
            if o2 == "cola":  # sin (O2): la unidad más a la derecha
                quitar = max(k for k in range(len(cur)) if cur[k][0] == "u")
            elif not medio:
                assert rr > 0
                quitar = len(cur) - 1
            elif o2 == "ultima_medio":
                quitar = medio[-1]
            else:
                quitar = medio[0]
            new = cur[:quitar] + cur[quitar + 1:]
        # normalizar ladrillos de tamaño 1 (no debería pasar)
        new = [t if not (t[0] == "L" and t[2] == 1) else ("u", None, 1) for t in new]
        assert sum(t[2] for t in new) == n - 1 - s
        # control: tamaño de ladrillo = 1 + #etiquetas >= s+1
        for t in new:
            if t[0] == "L":
                ch = cadenas[t[1]]
                assert t[2] == 1 + sum(1 for e in ch if e >= s + 1), (t, ch, s)
        res.append(new)
    return res


def cola(comp):
    rr = 0
    while rr < len(comp) and comp[len(comp) - 1 - rr][0] == "u":
        rr += 1
    return rr


def medidas(K, x, run, fl):
    n = K + x
    U = [None] + [sum(1 for t in c if t[0] == "u") for c in fl]
    r = [None] + [cola(c) for c in fl]
    mid = [None] + [U[j] - r[j] for j in range(1, x + 1)]
    nj = [0] * (x + 2)
    for (e, w, c) in run["casilleros"]:
        nj[e] += 1
    libres = run["libres"]
    phi = [None] + [sum(1 for l in libres if l >= j) for j in range(1, x + 1)]
    omega = [None] + [sum(1 for (e, w, c) in run["casilleros"] if e < j <= w) for j in range(1, x + 1)]
    W = sum(w - e for (e, w, c) in run["casilleros"])
    F = sum(libres)
    v = [None] + [r[1]] + [min(r[j], r[j - 1]) for j in range(2, x + 1)]
    perdida = sum(U[j] - v[j] for j in range(1, x + 1))
    return dict(n=n, U=U, r=r, mid=mid, nj=nj, phi=phi, omega=omega, W=W, F=F, v=v, perdida=perdida)


def A(med, u0):
    return sum(min(med["v"][j], u0) for j in range(1, len(med["v"])))


def Lam(med, u0):
    return sum(min(med["phi"][j], u0) for j in range(1, len(med["phi"])))


def chequear(K, x, ms, run, fl, med, Jv):
    """Controla Lema 0, Teorema A, Proposición 1, Proposición 3, Corolario 4. Devuelve lista de fallas."""
    f = []
    n = K + x
    b = len(ms)
    U, r, mid, nj, phi, omega = med["U"], med["r"], med["mid"], med["nj"], med["phi"], med["omega"]
    for j in range(1, x + 1):
        if U[j] != n - j - sum(nj[i] for i in range(j, x + 1)):
            f.append(("L0.1", j))
        if U[j] != phi[j] + omega[j]:
            f.append(("L0.2", j))
        if r[j] < phi[j]:
            f.append(("A1", j))
        if mid[j] > omega[j]:
            f.append(("A1mid", j))
    if sum(U[1:]) != b or b != med["F"] + med["W"]:
        f.append(("L0.3",))
    # Prop 1
    p1 = sum(max(mid[j] + nj[j] - 1, 0) for j in range(1, x))
    if p1 != med["perdida"]:
        f.append(("P1", p1, med["perdida"]))
    if med["perdida"] > med["W"]:
        f.append(("A4",))
    if med["W"] > x // 2 + comb(Jv + 1, 2):
        f.append(("P3", med["W"]))
    if run["nres"] <= Jv and med["W"] > x // 2 + comb(Jv, 2):
        f.append(("P3chica", med["W"]))
    for u0 in range(1, x + 3):
        a, l = A(med, u0), Lam(med, u0)
        if not (l <= a <= l + med["W"]):
            f.append(("C4.1", u0, a, l))
    # Cor 4.2 con el mayor g
    F = med["F"]
    g = 0
    while g + 1 <= x and comb(g + 2, 2) <= F:
        g += 1
    for u0 in range(1, x + 3):
        if A(med, u0) < sum(max(g - i, 0) for i in range(u0)):
            f.append(("C4.2", u0))
    return f
