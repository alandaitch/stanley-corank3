"""Control auxiliar de ROTACION_EN_DOS_RAYOS. Python 3.10 o posterior."""

from collections import Counter
from itertools import product


def normalizar(dr, ds, tr, ts):
    if tr < dr and ts > ds or not tr and ts:
        return ds, dr, ts, tr
    return dr, ds, tr, ts


def instrucciones(dr, ds, tr, ts, f, g):
    """Pedir filas normales de 2 y 3, o rotaciones de tres doses y dos treses."""
    d, t = dr+ds, tr+ts
    if tr >= dr and ts >= ds:
        e = ts-ds
        return 0, e, 0, False, "3"*e + "32"*ds
    if tr <= dr and ts <= ds:
        e = ds-ts
        return e-e%2, 0, 0, False, "2"*e + "32"*ts
    assert tr > dr and ts < ds
    e = ds-ts
    if f <= ts+1:
        return 0, 0, 0, False, "32"*ts + "2"*e
    z, pares, c, filas = e, ts, 0, ""
    if e % 5 == 3:
        if d-f-2*g:
            c, z, filas = 2, e-1, "2"
        elif g:
            c, z, filas = 4, e-2, "22"
        elif t > f:
            c, z, pares, filas = 3, e+1, ts-1, "3"
        else:
            assert d == t == f
            return 0, 0, 0, True, "32"*dr + "3Q33"*(e//5) + "3Q"
    filas += "32"*pares
    faltan = f-pares
    while z >= 5 and faltan >= 2:
        filas += "2P2"
        z -= 5
        faltan -= 2
    if faltan < 2:
        filas += "2"*z
    else:
        filas += {0:"", 1:"2", 2:"22", 4:"2P"}[z]
    return 0, 0, c, False, filas


def exterior(d, t, f, g, u, v, c):
    r = min(u//2, g)
    prefijo = [3]*v + [4]*r + [2]*(u-2*r)
    resto = [2]*(d-f-2*g) + [3]*(t-f) + [4]*g
    if c:
        prefijo.append(c)
    for j in prefijo:
        resto.remove(j)
    return prefijo + [5]*f + resto


def piezas(x, y, anchos, alturas):
    for alto in alturas:
        i = x
        for ancho in anchos:
            yield i, y, ancho, alto
            i += ancho
        y += alto


def final(dr, ds, tr, ts, filas):
    anchos = [3]*tr + [2]*dr
    y, dobles, triples = 0, 0, 0
    for tipo in filas:
        if tipo == "P":
            assert anchos[:2] == [3, 3]
            yield from piezas(6, y, [2]*3, [3]*2)
            yield from piezas(12, y, anchos[2:], [2]*3)
            y += 6
            dobles += 3
        elif tipo == "Q":
            assert dr >= 3
            yield from piezas(6, y, [3]*2, [2]*3)
            yield from piezas(12, y, anchos[:-3], [3]*2)
            y += 6
            triples += 2
        else:
            yield from piezas(6, y, anchos, [int(tipo)])
            y += int(tipo)
            dobles += tipo == "2"
            triples += tipo == "3"
    assert (dobles, triples) == (ds, ts)


def ensayar(dr, ds, tr, ts, f, g, cuentas):
    dr, ds, tr, ts = normalizar(dr, ds, tr, ts)
    d, t = dr+ds, tr+ts
    u, v, c, girar, filas = instrucciones(dr, ds, tr, ts, f, g)
    cuentas[f"Inicio {c}"] += 1
    cuentas["P"] += filas.count("P")
    cuentas["Q"] += filas.count("Q")
    # Dos columnas exteriores con el mismo máximo de cincos.
    anterior = exterior(d, t, f, (d-f)//2, u, v, 0)
    salida = exterior(d, t, f, g, u, v, c)
    assert sum(anterior) == sum(salida) == 2*d+3*t
    if girar:
        dr, ds, tr, ts = ds, dr, ts, tr
    ultimas = list(final(dr, ds, tr, ts, filas))
    formas = Counter(tuple(sorted((a, b))) for x, y, a, b in ultimas)
    assert formas == Counter({(2, 2): dr*ds, (3, 3): tr*ts, (2, 3): dr*ts+tr*ds})
    regiones = list(piezas(0, 0, [3], anterior)) + list(piezas(3, 0, [3], salida))
    regiones.extend(ultimas)
    alturas = [2*d+3*t]*6 + [2*ds+3*ts]*(2*dr+3*tr)
    distancias = [[-1]*h for h in alturas]
    for x, y, a, b in regiones:
        for i, j in product(range(a), range(b)):
            assert distancias[x+i][y+j] == -1
            distancias[x+i][y+j] = a+b-2-i-j
    # Cada cero es una marca. Verificar las ecuaciones de distancia en el tablero.
    for x, col in enumerate(distancias):
        for y, k in enumerate(col):
            assert k >= 0
            if k:
                derecho = 100
                arriba = 100
                if x+1 < len(distancias) and y < alturas[x+1]:
                    derecho = distancias[x+1][y]
                if y+1 < alturas[x]:
                    arriba = col[y+1]
                assert k == 1 + min(derecho, arriba)
    cuentas["Tableros"] += 1
    cuentas["Celdas"] += sum(alturas)


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    cuentas = Counter()
    for dr, ds, tr, ts in product(range(1, 6), range(1, 6), range(6), range(6)):
        for f in range(1+min(dr, ts)+min(ds, tr)):
            for g in range(1+(dr+ds-f)//2):
                ensayar(dr, ds, tr, ts, f, g, cuentas)
    print("Caja hasta cinco. Tableros", cuentas["Tableros"])
    for e in range(3, 34, 5):
        for caso in [(2, e+2, e+2, 2, e+4, 0),
                     (2, e+2, e+3, 2, e+4, 0),
                     (3, e+2, e+2, 2, e+3, 1),
                     (2, e+2, e+2, 2, e+3, 0)]:
            ensayar(*caso, cuentas)
    for etiqueta, valor in sorted(cuentas.items()):
        print(etiqueta, valor)
    print("Sin discrepancias.")


if __name__ == "__main__":
    main()
