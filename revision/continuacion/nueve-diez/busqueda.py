"""Búsqueda propia de pilas para una geometría ponderada concreta (pesos numéricos).

Sirve como control de caja negra: si encuentra una pila, construimos el ideal y lo verificamos
con nucleo.verificar_ideal. Que no encuentre pila no prueba nada.
"""
import time
import numpy as np
from nucleo import construir_pila, verificar_ideal, h_por_definicion


def ordenes_validos(gws, intervalos, limite=40):
    """Órdenes de grupos (índices) cuyos cortes tocan cada intervalo [lo,hi]. Devuelve hasta limite."""
    n = len(gws)
    intervalos = sorted(intervalos)
    total = sum(gws)
    res = []
    vistos = set()
    muertos = set()

    def rec(mask, s, i, orden, cortes):
        if len(res) >= limite:
            return
        if mask == (1 << n) - 1:
            if i == len(intervalos):
                k = tuple(cortes)
                if k not in vistos:
                    vistos.add(k)
                    res.append((list(orden), list(cortes)))
            return
        if (mask, i) in muertos:
            return
        antes = len(res)
        usados_w = set()
        for g in range(n):
            if mask >> g & 1 or gws[g] in usados_w:
                continue
            usados_w.add(gws[g])
            s2 = s + gws[g]
            final = mask | (1 << g) == (1 << n) - 1
            j = i
            ok = True
            if not final:
                while j < len(intervalos) and intervalos[j][0] <= s2:
                    if intervalos[j][1] < s2:
                        ok = False
                        break
                    j += 1
            else:
                ok = (i == len(intervalos))
            if not ok:
                continue
            orden.append(g)
            if not final:
                cortes.append(s2)
            rec(mask | (1 << g), s2, j, orden, cortes)
            orden.pop()
            if not final:
                cortes.pop()
        if len(res) == antes:
            muertos.add((mask, i))

    rec(0, 0, 0, [], [])
    return res


def buscar_pila(n, rectas, w, tiempo=5.0, semillas=None):
    """Devuelve (semilla, filas) o None."""
    t0 = time.time()
    rmask = [sum(1 << p for p in l) for l in rectas]
    if semillas is None:
        semillas = []
        for l in sorted(rmask, key=lambda m: -bin(m).count("1")):
            semillas.append(l)
        for l in rmask:
            ps = [p for p in range(n) if l >> p & 1]
            if len(ps) > 2:
                for i in range(len(ps)):
                    for j in range(i):
                        semillas.append((1 << ps[i]) | (1 << ps[j]))
    full = (1 << n) - 1
    fallos = set()

    def grupos(usados, q):
        gs = []
        for l in rmask:
            if l >> q & 1 and l & usados:
                gs.append(l & usados)
        return gs

    def wm(m):
        return sum(w[p] for p in range(n) if m >> p & 1)

    def rec(usados, pw, cortes, camino):
        if time.time() - t0 > tiempo:
            raise TimeoutError
        if usados == full:
            return camino
        key = (usados, pw, tuple(cortes))
        if key in fallos:
            return None
        cands = [q for q in range(n) if not usados >> q & 1]
        cands.sort(key=lambda q: -w[q])
        for q in cands:
            gs = grupos(usados, q)
            if len(gs) < 2:
                continue
            gws = [wm(g) for g in gs]
            inter = [(c, c + pw) for c in cortes] if pw is not None else []
            for orden, nc in ordenes_validos(gws, inter, limite=12):
                r = rec(usados | (1 << q), w[q], nc, camino + [(q, [gs[i] for i in orden])])
                if r is not None:
                    return r
        fallos.add(key)
        return None

    try:
        for s in semillas:
            r = rec(s, None, [], [])
            if r is not None:
                sem = [p for p in range(n) if s >> p & 1]
                filas = [(q, [frozenset(p for p in range(n) if g >> p & 1) for g in gs]) for q, gs in r]
                return sem, filas
    except TimeoutError:
        return "tiempo"
    return None


def ideal_de_monomios(mons, forma):
    a = np.zeros(forma, dtype=bool)
    for x, y, z in mons:
        a[x, y, z] = True
    for ax in range(3):
        a = np.flip(np.logical_or.accumulate(np.flip(a, ax), axis=ax), ax)
    return a


def resolver(n, rectas, w, tiempo=5.0):
    """Busca una pila y verifica su ideal. Devuelve 'ok', 'sin pila', 'tiempo' o 'IDEAL MAL'."""
    r = buscar_pila(n, rectas, w, tiempo)
    if r is None:
        return "sin pila"
    if r == "tiempo":
        return "tiempo"
    sem, filas = r
    a = construir_pila(w, sem, filas)
    h = h_por_definicion(n, rectas, w)
    ok, mot = verificar_ideal(a, h)
    return "ok" if ok else "IDEAL MAL " + mot


# ---------- versión por dominancia (Teorema 2 de RESULTADO.md) ----------

def buscar_pila_dominancia(n, rectas, orden, tiempo=10.0):
    """Pila cuyas ventanas valen por dominancia de prefijos del orden (más pesado primero).

    Si existe, vale para todo peso compatible con el orden (incluye empates).
    Devuelve (semilla, filas), None o 'tiempo'.
    """
    t0 = time.time()
    pos = {e: r for r, e in enumerate(orden)}
    vec = {}

    def v(m):
        if m not in vec:
            c = 0
            out = []
            for e in orden:
                if m >> e & 1:
                    c += 1
                out.append(c)
            vec[m] = tuple(out)
        return vec[m]

    def le(a, b):
        return all(x <= y for x, y in zip(v(a), v(b)))

    rmask = [sum(1 << p for p in l) for l in rectas]
    full = (1 << n) - 1
    fallos = set()

    def ordenes(gs, ventanas, limite=12):
        res = []
        m = len(gs)
        muertos = set()

        def rec(usado, B, pend, orden_g, cortes):
            if len(res) >= limite:
                return
            if usado == (1 << m) - 1:
                if not pend:
                    res.append((list(orden_g), list(cortes)))
                return
            key = (usado, pend)
            if key in muertos:
                return
            antes = len(res)
            for i in range(m):
                if usado >> i & 1:
                    continue
                B2 = B | gs[i]
                final = usado | (1 << i) == (1 << m) - 1
                if final:
                    if pend:
                        continue
                    orden_g.append(i)
                    rec(usado | (1 << i), B2, pend, orden_g, cortes)
                    orden_g.pop()
                    continue
                nuevo = []
                ok = True
                for (lo, hi) in pend:
                    if le(lo, B2) and le(B2, hi):
                        continue
                    if not le(B2, hi):
                        ok = False
                        break
                    nuevo.append((lo, hi))
                if not ok:
                    continue
                orden_g.append(i)
                cortes.append(B2)
                rec(usado | (1 << i), B2, tuple(nuevo), orden_g, cortes)
                orden_g.pop()
                cortes.pop()
            if len(res) == antes:
                muertos.add(key)

        rec(0, 0, tuple(ventanas), [], [])
        return res

    def rec(usados, p, cortes, camino):
        if time.time() - t0 > tiempo:
            raise TimeoutError
        if usados == full:
            return camino
        key = (usados, p, cortes)
        if key in fallos:
            return None
        cands = [q for q in range(n) if not usados >> q & 1]
        cands.sort(key=lambda q: pos[q])
        for q in cands:
            gs = [l & usados for l in rmask if l >> q & 1 and l & usados]
            if len(gs) < 2:
                continue
            vent = [(c, c | (1 << p)) for c in cortes] if p is not None else []
            for og, nc in ordenes(gs, vent):
                r = rec(usados | (1 << q), q, tuple(nc), camino + [(q, [gs[i] for i in og])])
                if r is not None:
                    return r
        fallos.add(key)
        return None

    semillas = sorted(rmask, key=lambda m: -bin(m).count("1"))
    for l in list(rmask):
        ps = [p for p in range(n) if l >> p & 1]
        if len(ps) > 2:
            for i in range(len(ps)):
                for j in range(i):
                    semillas.append((1 << ps[i]) | (1 << ps[j]))
    try:
        for s in semillas:
            r = rec(s, None, (), [])
            if r is not None:
                sem = [p for p in range(n) if s >> p & 1]
                filas = [(q, [frozenset(p for p in range(n) if g >> p & 1) for g in gs]) for q, gs in r]
                return sem, filas
    except TimeoutError:
        return "tiempo"
    return None
