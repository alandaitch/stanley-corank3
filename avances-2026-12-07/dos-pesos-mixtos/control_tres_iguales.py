"""Control finito de TIG1. Solo requiere Python y su biblioteca estándar."""
from collections import Counter


def tramo(c, signo, j, libre):
    """Bases, cimas y marcas interiores en las tres columnas."""
    p = c + 1
    if signo == -1:
        r = j + 1
        return ((libre, r, 0), (libre, c, c+r-1),
                {(2*p+r, c), (3*p, c+r-1)})
    if j == 0:
        return ((libre, 0, 1-c), (libre, 2*c+1, 1+c),
                {(p+c, p), (2*p, 2*c+1), (3*p-1, 1), (3*p, 1+c)})
    marcas = {(c, p), (p, 2*c+1)}
    if j == 1:
        return (0, 1, libre), (2*c+1, 1, libre), marcas
    r = j - 1
    marcas.update({(2*p+r, 1), (3*p, 1+r)})
    return (0, 1-c+r, 1-c), (2*c+1, 1, 1+r), marcas


def comprobar(c, signo, j, libre):
    """Recurrencia desde arriba y la derecha, con márgenes ordinarios."""
    bases, cimas, marcas = tramo(c, signo, j, libre)
    p = c + 1
    assert sum(cimas)-sum(bases) == len(marcas)*c + signo
    for x, y in marcas:
        i = (x-1)//p
        assert bases[i] < y <= cimas[i]
    observado = Counter()
    techo = max(cimas) + 2*c
    piso = min(bases) - 2*c
    arriba = [10*c]*(3*p+2)
    for y in range(techo, piso-1, -1):
        fila = [10*c]*(3*p+2)
        for x in range(3*p, 0, -1):
            i = (x-1)//p
            dentro = bases[i] < y <= cimas[i]
            if dentro:
                marcada = (x, y) in marcas
            else:
                fase = bases[i] if y <= bases[i] else cimas[i]
                normal = (-x) % p + (fase-y) % c
                marcada = normal == 0
            d = 0 if marcada else 1+min(arriba[x], fila[x+1])
            fila[x] = d
            if dentro:
                observado[d] += 1
            elif y <= techo-c:
                assert d == normal, (c, signo, j, libre, x, y, d, normal)
        arriba = fila
    esperado = Counter(u+v for u in range(c) for v in range(p)
                       for _ in marcas)
    for i in range(c):
        esperado[c+i] += signo
    esperado[c+j] += signo
    assert max(observado) <= 2*c-1
    assert observado == +esperado, (c, signo, j, libre, observado, esperado)


def ajustes(c):
    """Alcanzabilidad por las tres operaciones sin error del §2."""
    for suma in range(c):
        vistos = set()
        pila = [(0, 0, suma)]
        while pila:
            a, b, d = pila.pop()
            if (a, b, d) in vistos:
                continue
            vistos.add((a, b, d))
            assert (a+b+d) % c == suma
            pila.extend([(a, d, b), (a, (d+1) % c, (b-1) % c)])
            if (a-b) % c == 1:
                pila.append((b, a, d))
        assert len(vistos) == c*c


def ciclos(c):
    """Realización de todas las diferencias orientadas del §5."""
    for i in range(c):
        for j in range(c):
            k = sum(tramo(c, 1, j, 0)[0]) % c
            fases = 0
            for signo, t in ([(1, 0)]*k + [(1, j), (-1, i)] + [(-1, 0)]*k):
                s = sum(tramo(c, signo, t, 0)[0])
                libre = (fases-s) % c
                bases, cimas, _ = tramo(c, signo, t, libre)
                assert sum(bases) % c == fases
                fases = sum(cimas) % c
            assert fases == 0


if __name__ == "__main__":
    for c in range(2, 16):
        ajustes(c)
        ciclos(c)
        n = 0
        for signo in (-1, 1):
            for j in range(c):
                for libre in range(c if signo == -1 or j <= 1 else 1):
                    comprobar(c, signo, j, libre)
                    n += 1
        print(f"c={c}   tramos={n}   diferencias={c*c}   sin discrepancias")
