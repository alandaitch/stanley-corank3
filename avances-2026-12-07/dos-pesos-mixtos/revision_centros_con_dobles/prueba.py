"""Control de CENTROS_CON_DOBLES. Python 3.10 o posterior. Ejecutar sin -O."""

from collections import Counter
from fractions import Fraction as Fr
from itertools import product
from random import Random


def verificar(marcas, anchos):
    d = {}
    for y in reversed(range(len(anchos))):
        for x in reversed(range(anchos[y])):
            if (x, y) in marcas:
                d[x, y] = 0
            else:
                d[x, y] = 1 + min(d.get((x+1, y), 200), d.get((x, y+1), 200))
                assert d[x, y] < 200
    assert marcas <= d.keys()
    return d


def defecto(h):
    return 2*h[0]-h[1]


def cambio():
    dibujo = "245/1/3/25/14/-"
    bloque = {(int(x), y) for y, fila in enumerate(reversed(dibujo.split("/")))
              for x in fila if x != "-"}
    assert all(min(x, y) > 0 for x, y in bloque)
    h = Counter(verificar(bloque, [6]*6).values())
    assert h == Counter({0:9, 1:17, 2:10})
    b = set(product(range(1, 33, 2), repeat=2))
    for x, y in product(range(2, 25, 2), repeat=2):
        m = {(i, j) for i, j in b if not (x <= i < x+6 and y <= j < y+6)}
        m.update((x+i, y+j) for i, j in bloque)
        h = Counter(verificar(m, [32]*32).values())
        assert h[0] == 256 and defecto(h) == 1 and max(h) == 2
    print("Déficit uno en el bloque y en 144 posiciones interiores.")


def perfil(a, cortes):
    v = [0]*9
    for b in cortes:
        for i, j in product(range(a), range(b)):
            v[i+j] += 1
    assert defecto(v) == cortes.count(1)
    return tuple(v)


def combina(pesos):
    return tuple(sum(x[j]*c for x, c in pesos.items()) for j in range(9))


def reduce(pesos):
    """Mantener una base escalonada, hasta la primera dependencia."""
    filas = {}
    vectores = list(pesos)
    for i, v in enumerate(vectores):
        z = list(map(Fr, v)) + [Fr(i == j) for j in range(len(vectores))]
        for k in range(9):
            if not z[k]:
                continue
            if k not in filas:
                filas[k] = [x/z[k] for x in z]
                break
            z = [x-z[k]*y for x, y in zip(z, filas[k])]
        else:
            escala = min(pesos[v]/x for v, x in zip(vectores, z[9:]) if x > 0)
            for v, x in zip(vectores, z[9:]):
                pesos[v] -= escala*x
                assert pesos[v] >= 0
                if not pesos[v]:
                    del pesos[v]
            return
    raise AssertionError("Falta una dependencia.")


def partir(k, azar):
    u = azar.randrange(3)
    piezas = [1]*u
    k -= u
    while k:
        p = azar.choice([i for i in range(2, min(k, 5)+1) if k-i != 1])
        piezas.append(p)
        k -= p
    azar.shuffle(piezas)
    return piezas


def bandas(azar):
    casos = fracciones = errores = 0
    for k in range(8, 36):
        for _ in range(3):
            datos, pesos = {}, Counter()
            for _ in range(25):
                a = azar.randrange(2, 6)
                lista = partir(k, azar)
                v = perfil(a, lista)
                datos[v] = a, lista
                pesos[v] += Fr(1)
            objetivo = combina(pesos)
            while len(pesos) > 9:
                reduce(pesos)
            assert combina(pesos) == objetivo
            y, reservadas, marcas = 0, Fr(0), set()
            for v, c in pesos.items():
                a, partes = datos[v]
                if c.denominator != 1:
                    fracciones += 1
                reservadas += (c-int(c))*defecto(v)
                for _ in range(int(c)):
                    x = 0
                    y += a
                    for b in partes:
                        x += b
                        marcas.add((x-1, y-1))
                    assert x == k
            assert 0 <= sum(objetivo)-y*k < 9*5*k
            # Capa separadora, hecha de cuadrados de lado dos o tres.
            ancho = k
            if k % 2:
                for j in [y, y+3]:
                    marcas.update(((k-2, j+1), (k-1, j+2)))
                ancho -= 3
            marcas.update(product(range(1, ancho, 2), range(y+1, y+6, 2)))
            previo = verificar(marcas, [k]*(y+6))
            h = Counter(previo.values())
            assert defecto(objetivo)-defecto(h) == reservadas
            assert reservadas.denominator == 1 and 0 <= reservadas <= 18
            # Ensayar la cobertura superior que más podría acortar los caminos.
            marcas.update(product(range(k), [y+7]))
            despues = verificar(marcas, [k]*(y+8))
            assert all(despues[p] == t for p, t in previo.items())
            error = max(abs(objetivo[i]-h[i]) for i in range(9))
            assert error < k*(9*5 + 9*8 + 6)
            assert max(h) <= 8
            errores += bool(reservadas)
            casos += 1
    print("Compresiones", casos, "coeficientes fraccionarios", fracciones,
          "déficits descartados positivos", errores)


def grupo(azar):
    casos = 0
    for j in range(12, 40):
        for t in range(1, j):
            a, c = azar.randrange(j, 3*j), azar.randrange(j, 3*j)
            # Permitir rayos pequeños de masa uno y de masas mayores.
            cortes = [0] + [u for u in range(1, t) if azar.randrange(2)] + [t]
            alturas = [c+t-u for u in cortes]
            anchos = [a] + [v-u for u, v in zip(cortes, cortes[1:])]
            total = sum(x*y for x, y in zip(anchos, alturas))
            r1, r2 = (a-5)*(c+t), (5+t)*(c-5)
            assert min(a-5, c+t, 5+t, c-5) >= 5
            resto = 0
            for x in range(a+t):
                h = alturas[0] if x < a else c+t-next(u for u in cortes if u > x-a)
                if x < a-5:
                    assert h == c+t
                else:
                    assert 0 <= h-(c-5) <= t+5
                    resto += h-(c-5)
            assert total == resto+r1+r2 and resto <= (5+t)**2
            casos += 1
    print("Descomposiciones del grupo final", casos)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    azar = Random(8661)
    cambio()
    bandas(azar)
    grupo(azar)
    print("Sin discrepancias.")
