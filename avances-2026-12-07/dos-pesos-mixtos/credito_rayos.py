"""Control de la variante de T con créditos. Ningún humano revisó este texto."""
from math import comb, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
                       "avances-2026-11-29" / "algoritmo-t"))
import algT


def umbral(k, huecos, E, r=None):
    """Cota del criterio. Z se calcula directamente con ventanas sobre huecos."""
    h = len(huecos)
    J = len(E)
    if J == 0:
        return 0
    b = J
    if r is not None:
        b = max((i for i in range(1, J+1) if E[i-1] >= k-max(0, i+1-r)), default=0)
        if not b:
            return 0
    phi = max(t*h - 2*(t**3-t)//3 for t in range(1, b+1))
    carga = 0
    for j in range(J):
        izq = 0
        z = 0
        for der, b in enumerate(huecos):
            while b-huecos[izq]-(der-izq) > j:
                izq += 1
            z = max(z, der-izq+1)
        carga += z
    return min(k//2, isqrt(E[0])) + phi + carga + comb(J+1, 2) - (J if r is not None else 0)


def credito(k, g, huecos, E):
    """Usar con g el tamaño del rayo final y datos geométricos. Devuelve cadenas y gasto."""
    Z = set(huecos)
    f = [k]*g + [s for s in range(k-1, 0, -1) if s not in Z]
    J = len(E)
    nu = [0] + E[:]
    d = [0]*(J+1)
    cadenas, gasto, usado = [], 0, 0
    p = J
    while p:
        if len(f) <= p:
            return None, gasto, usado
        assert all(nu[i-1]-nu[i] >= 1+d[i] for i in range(2, p+1))
        q = max((i for i in range(1, p+1) if nu[i] >= f[i]), default=0)
        pagos = nu[1:p+1]
        if q:
            u = f[:q+1]
            for i in range(q, 1, -1):
                u[i-1] = min(f[i-1], u[i]+1+d[i])
                cobro = max(0, u[i-1]-u[i]-1)
                d[i] -= cobro
                usado += cobro
            for i in range(1, q+1):
                assert min(k, f[q]+q-i) <= u[i] <= min(f[i], nu[i])
                nu[i] -= u[i]
                pagos[i-1] = u[i]
            gasto += sum(f[:q+1])-sum(u[1:])-u[1]
            del f[:q+1]
        for i in range(q+1, p+1):
            for _ in range(2 if i == 1 else 1):
                idx = next(j for j in range(len(f)-1, -1, -1) if f[j] >= nu[i])
                gasto += f.pop(idx) - nu[i]
            nu[i] = 0
        assert all(nu[i-1] >= nu[i] for i in range(2, q+1))
        p = q
        while p and not nu[p]:
            p -= 1
        if not cadenas:
            for i in range(2, p+1):
                d[i] = 2*i-2
        cadenas.append(pagos)
    return cadenas, gasto, usado


def control(rayos, ext, espacio=None, final=None):
    """Verifica filas, niveles, identidad de área y opcionalmente ideales."""
    g = max(rayos) if final is None else final
    assert g in rayos
    W = sum(rayos)
    k, js, Z = algT.torre(rayos, g)
    E = algT.demandas(ext)
    H = [W-s-js[s-1] for s in range(1, k+1)]
    cota = umbral(k, Z, E, final)
    C, gasto, usado = credito(k, g, Z, E)
    if C is None:
        assert len(ext) < cota
        raise AssertionError(("faltan filas fuera del criterio", rayos, ext))
    assert sum(H) == len(ext)+sum(E)+sum(E[:1])
    assert algT.control_cadenas(C, k, H, E) is None
    volumen = 0
    if espacio is not None:
        m, L = espacio
        om = algT.pared(C, k, H)
        for a in (1, 2, 5):
            pi = [om[i]+[a+js[i]] for i in range(k)]
            ideal = algT.ideal(pi, W+a)
            assert algT.verificar(ideal, algT.h_dual(m, L, 0, a), W+a) is None
            volumen += len(ideal)
    return cota, gasto, usado, volumen


def restriccion(q, grupos):
    """Subconjunto del plano afín con punto vertical, q primo."""
    puntos = [(i, y) for i, fila in enumerate(grupos) for y in fila]
    L = [[0]+[j for j, (i, y) in enumerate(puntos, 1) if i == r]
         for r in range(len(grupos))]
    for a in range(q):
        for b in range(q):
            L.append([j for j, (i, y) in enumerate(puntos, 1) if (y-a*i-b) % q == 0])
    m = len(puntos)+1
    L = algT.completar(m, L)
    assert sum(comb(len(l), 2) for l in L) == comb(m, 2)
    return m, L


if __name__ == "__main__":
    from random import Random
    assert __debug__, "los controles requieren assert"
    rng = Random(13122026)
    casos = pasan = activos = volumen = 0
    for q in [3, 5, 7, 11]:
        for i in range(18):
            s = rng.randint(3, min(q, 7))
            grupos = [rng.sample(range(q), rng.randint(2, min(7, q))) for _ in range(s)]
            m, L = restriccion(q, grupos)
            r, e = algT.perfil(m, L, 0)
            um, gasto, uso, v = control(r, e, (m, L))
            casos += 1
            pasan += int(um <= len(e))
            activos += int(uso > 0)
            volumen += v
    print("restricciones, con presupuesto, con débitos, ideales, monomios")
    print(casos, pasan, activos, 3*casos, volumen)
    print("PG con incidencia: q, presupuesto, gasto, débitos, monomios de tres ideales")
    for q in [7, 11]:
        # Punto vertical 0. Puntos del afín 1..q² y direcciones restantes q²+1..q²+q.
        m = q*q+q+1
        lineas = [[0]+list(range(q*q+1, m))]
        for x in range(q):
            lineas.append([0]+[1+q*x+y for y in range(q)])
        for a in range(q):
            for b in range(q):
                lineas.append([1+q*q+a]+[1+q*x+(a*x+b) % q for x in range(q)])
        L = algT.completar(m, lineas)
        assert len(L) == m
        r, e = algT.perfil(m, L, 0)
        print(q, *control(r, e, (m, L)))
    print("PG: q, e, presupuesto, desperdicio final, créditos usados")
    for q in [5, 7, 11, 13, 17, 23, 29, 37, 53, 79, 101, 149, 173]:
        c, g, u, _ = control([q]*(q+1), [q+1]*(q*q))
        print(q, q*q, c, g, u)

    print("Dos verticales: q, final, cota mejorada, gasto, débitos, monomios de tres ideales")
    for q in [7, 11, 13, 17]:
        puntos = [(x, y) for x in range(q) for y in (range(q) if x < 2 else [0])]
        m = len(puntos)+2
        lineas = [[0, m-1]]
        for x in range(q):
            lineas.append([0]+[i for i, (xx, y) in enumerate(puntos, 1) if x == xx])
        for a in range(q):
            for c in range(q):
                lineas.append(([m-1] if not a else []) +
                              [i for i, (x, y) in enumerate(puntos, 1) if (a*x+c) % q == y])
        L = algT.completar(m, lineas)
        assert len(L) == q*q+q+1
        r, e = algT.perfil(m, L, 0)
        assert r == [q, q]+[1]*(q-1) and len(e) == q*q
        for final in (q, 1):
            c, g, u, vol = control(r, e, (m, L), final)
            assert c == (3*q*(q-1)//2 if final == q else q*q-1)
            print(q, final, c, g, u, vol)
