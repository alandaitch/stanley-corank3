"""Control de (2) y del contacto derecho. Python 3.12, sin dependencias."""
from collections import Counter
from math import gcd


def producto(a, b):
    return Counter(i+j for i in range(a) for j in range(b))


def verificar(c, X, Y, Z, r, etiqueta):
    # Una columna ordinaria a cada lado. Coordenadas desde uno.
    V = Y + (r-Y) % c
    m = V//c
    l = 2 if etiqueta else 1
    base = (Y+r-c if etiqueta else V-c)
    cima = base+l*c-r
    h = max(1, V-Z)
    if h > c:
        return None
    salida = max(V, cima)+3*c
    inicio = -3*c
    marcas = {(Y, V)}
    if etiqueta:
        marcas.add((0, cima))
    for j in range(m):
        x = r+j*c
        marcas.add((x, Y if etiqueta else V-x))
    columnas = [(-X-c-2, -X, 0), (-X, 0, base), (0, Y, 0), (Y, Y+Z, h)]
    for a, b, f in columnas:
        for y in range(inicio, salida+c+1):
            if b in (-X, Y+Z):
                if (y-f) % c == 0:
                    marcas.add((b, y))
            else:
                fin = (cima if b == 0 else V)
                if (y <= f and (y-f) % c == 0) or (y > fin and (y-fin) % c == 0):
                    marcas.add((b, y))
    # Barrido hacia abajo y a la izquierda.
    real = Counter()
    d = {}
    for y in range(salida+c, inicio, -1):
        for a, b, f in reversed(columnas):
            for x in range(b, a, -1):
                edad = 0 if (x, y) in marcas else 1+min(
                    d.get((x+1, y), 10**6), d.get((x, y+1), 10**6))
                d[x, y] = edad
                if y > salida:
                    continue
                fin = {0: cima, Y: V}.get(b, f)
                if f < y <= fin:
                    real[edad] += 1
                else:
                    assert edad == b-x+((f if y <= f else fin)-y) % c
    v = Counter()
    for a, b, coef in [(X, c, l), (X, r, -1), (Y, c, m), (Y, r, 1)]:
        for j, k in producto(a, b).items():
            v[j] += coef*k
    assert real == v
    assert real.total() == X*(l*c-r)+Y*V
    return real.total(), h == V-Z


def main():
    n = celdas = justos = 0
    for c in range(2, 13):
        for X, Y in [(c+1, 2*c-1), (3*c+1, c+1), (c+4, 3*c+2)]:
            for Z in {Y, Y+c, Y-1}:
                if Z <= c:
                    continue
                for r in range(1, c):
                    for etiqueta in (True, False):
                        resultado = verificar(c, X, Y, Z, r, etiqueta)
                        if resultado:
                            m, justo = resultado
                            n += 1
                            celdas += m
                            justos += justo
    print("Piezas, celdas interiores e igualdades de contacto", n, celdas, justos)
    cantidad = 0
    for c in range(2, 81):
        for p in range(c+1, 2*c+1):
            D = gcd(c, p)
            q = c//D
            veces = Counter()
            for j in range(q):
                veces[-(2*j+1)*p % c] += 1
                veces[(2*j+2)*p % c] += 1
            assert veces == Counter({j: 2 for j in range(0, c, D)})
            if q > 1:
                for r in range(D, c, D):
                    j = (r//D)*pow(p//D, -1, q) % q
                    assert 0 < j < q and (q-j)*p % c == c-r
                    cantidad += 1
    print("Ajustes de ida y regreso", cantidad)


if __name__ == "__main__":
    main()
