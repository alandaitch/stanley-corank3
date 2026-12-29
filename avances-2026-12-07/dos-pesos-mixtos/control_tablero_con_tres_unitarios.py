"""Control finito de TABLERO_CON_TRES_UNITARIOS.md. No interviene en la prueba."""

from collections import Counter
from itertools import combinations
from math import comb
import platform


def verificar_marcas():
    total = 0
    for W in range(3, 6):
        triangulo = [(x, y) for x in range(W) for y in range(W - x)]
        sombras = []
        for x, y in triangulo:
            sombras.append(sum(1 << i for i, (a, b) in enumerate(triangulo)
                               if a <= x and b <= y and a + b >= x + y - 1))

        def sombra(S):
            R = 0
            for i, c in enumerate(sombras):
                if S & (1 << i):
                    R |= c
            return R

        for S in range(1 << len(triangulo)):
            P = sombra(S)
            E = sombra(P)
            diag = Counter(x + y for i, (x, y) in enumerate(triangulo) if E & (1 << i))
            f = 3 * S.bit_count() - P.bit_count()
            assert f >= 2*diag[W-2] - diag[W-3] - 4*diag[W-1]
            total += 1
    print("Subconjuntos de marcas verificados", total)


def ejemplo(s, partes):
    """Los dobles se numeran de 0 a s. Los unitarios, de s+1 a s+3."""
    assert s >= 8 and s % 4 == 0
    t = s // 2
    H = list(range(1, t + 1))
    G = list(range(t + 1, s + 1))
    U = list(range(s + 1, s + 4))
    lineas = [{0, *U}]
    for i, p in enumerate(U):
        for j, x in enumerate(H):
            lineas.append({p, x, G[(j+i) % t]})
    assert sum(partes) == s//4
    libres = [H.copy(), G.copy()]
    for b in partes:
        grupo = next(g for g in libres if len(g) >= b+2)
        lineas.append(set(grupo[:b+2]))
        del grupo[:b+2]
    pares = set(combinations(range(s + 4), 2))
    for L in lineas:
        for par in combinations(sorted(L), 2):
            pares.remove(par)  # falla si un par se usa dos veces
    lineas.extend(set(par) for par in sorted(pares))
    return lineas


def objetivo(masas, lineas):
    """Cuenta los complementos que generan el rango y cambia de f a h."""
    n = sum(masas)
    r = n - 3
    rectas = [L.intersection(range(len(masas))) for L in lineas]
    rectas = [L for L in rectas if len(L) >= 2]
    assert max(map(len, rectas)) < len(masas)
    f = Counter(p for L in rectas for p in L)
    pesos = Counter(sum(masas[p] for p in L) for L in rectas)
    puntos = Counter()
    for p, a in enumerate(masas):
        puntos[a] += f[p] - 1

    def generadores(k):
        return (comb(n, k) - sum(c*comb(w, k) for w, c in pesos.items())
                + sum(c*comb(a, k) for a, c in puntos.items()))

    h = [0] * (r+1)
    for i in range(r + 1):
        num = generadores(n - i)
        for j in range(i, r+1):
            h[j] += num * (-1)**(j-i) * comb(r-i, j-i)
    return h, pesos, puntos[1]


def contrastar(maximales, masas, lineas):
    """Reconstruye todos los divisores desde las esquinas, grado por grado."""
    h, pesos, F = objetivo(masas, lineas)
    capa = maximales.copy()
    for i in reversed(range(len(h))):
        assert len(capa) == h[i]
        inferior = set()
        for x, y, z in capa:
            assert x+y+z == i and min(x, y, z) >= 0
            if x:
                inferior.add((x-1, y, z))
            if y:
                inferior.add((x, y-1, z))
            if z:
                inferior.add((x, y, z-1))
        capa = inferior
    assert not capa
    return h, pesos, F


def certificado(s, partes):
    lineas = ejemplo(s, partes)
    prohibidos = []
    p = 0
    for L in lineas:
        longitud = len(L.intersection(range(s+1)))
        if longitud >= 3:
            prohibidos.append((p, s+1-longitud-p))
            p += longitud - 1
    assert p <= s-1
    Q = {(x, y, s-2-x-y) for x in range(s-1) for y in range(s-1-x)
         if not any(x >= a and y >= b for a, b in prohibidos)}
    contrastar(Q, [1]*(s+1), lineas)
    M = {(2*x+1, 2*y+1, 2*z+1) for x,y,z in Q}
    masas = [2]*(s+1)
    contrastar(M, masas, lineas)
    for nu in range(3):
        V = sum(masas)
        M = {(x,y,z+1) for x,y,z in M}
        M.update((a-1, V-a-1, 0) for a in range(2+nu, V, 4))
        masas.append(1)
        h, pesos, F = contrastar(M, masas, lineas)
    l = sum(masas)-4-sum(max(w-4, 0)*c for w, c in pesos.items())
    D, J = h[-3]-h[-2], h[-2]-h[-1]
    assert l == h[-3]-h[-4] == 0
    assert F == 3*h[-1]-h[-2] == 3*s//2 == pesos[5]-1
    assert D == s*s//2 - sum(comb(b, 2) for b in partes)
    assert J == 2*D
    for j in range(1, s//4 + 1):
        i = sum(masas)-4-2*j
        coef = h[i]-3*h[i-1]+3*h[i-2]-h[i-3]
        assert coef == -partes.count(j)
    print(partes, "s", s, "F", F, "c", pesos[5],
          "D", D, "J", J, "h_r", len(M))


def particiones(m, cota):
    if m == 0:
        yield ()
        return
    for a in range(1, min(m, cota) + 1):
        for cola in particiones(m-a, a):
            yield (a,) + cola


if __name__ == "__main__":
    assert __debug__
    print("Python", platform.python_version())
    verificar_marcas()
    total = 0
    for m in range(2, 11):
        for partes in particiones(m, m):
            certificado(4*m, partes)
            total += 1
    print("Perfiles verificados", total)
