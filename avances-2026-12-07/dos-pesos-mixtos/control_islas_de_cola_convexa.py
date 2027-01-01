"""Ensayar ISLAS_DE_COLA_CONVEXA con Python 3.10 o posterior."""

from collections import Counter
from random import Random


def perfil(filas, ancho, exterior):
    lleno = (1 << ancho)-1
    pendiente = filas[:]
    tapado = filas[:]
    q = Counter({0: sum(f.bit_count() for f in filas)})
    for j in range(1, 2*len(filas)+ancho):
        nueva = []
        for i, f in enumerate(pendiente):
            d = (f >> 1)
            if i+1 < len(pendiente):
                d |= pendiente[i+1]
            if exterior and j == 1:
                d |= lleno if i+1 == len(filas) else 1 << (ancho-1)
            nueva.append(d & ~tapado[i])
        cantidad = sum(h.bit_count() for h in nueva)
        if not cantidad:
            break
        q[j] = cantidad
        tapado = [x | y for x, y in zip(tapado, nueva)]
        pendiente = nueva
    assert all(x == lleno for x in tapado)
    return q


def central(a, l):
    n, r = divmod(l-(2*a-2), a)
    w = (n+1)*a
    h = w+r
    filas = [0]*h
    for i in range(n+1):
        x = a-1+i*a
        for j in range(i+1):
            filas[l-x+a*j] |= 1 << x
    return w, h, filas


def validar(q, a, l):
    assert all(q[j] == (j+1)*q[0] for j in range(a))
    assert max(q) == l
    assert all(q[j] == l+1-j for j in range(2*a-1, l+1))


def filas_rect(filas, a, x, y, w, h, r):
    assert w % a == 0
    if r:
        assert w % (a+r) == 0
        while h % a:
            assert h >= 2*a-r
            for k in range(x, x+w, a+r):
                filas[y+a-1] |= 1 << (k+a-1)
                filas[y+2*a-r-1] |= 1 << (k+a+r-1)
            h -= 2*a-r
            y += 2*a-r
    assert h % a == 0
    mask = sum(1 << i for i in range(x+a-1, x+w, a))
    for j in range(y+a-1, y+h, a):
        filas[j] |= mask


def isla(a, l):
    w, h, interior = central(a, l)
    m = a*(a+1)
    while m < l+2*a*a or (w+m) % (2*a-1):
        m += a*(a+1)
    p = 2*m + ((h+a-1)//a)*a
    filas = [0]*p
    for j, f in enumerate(interior):
        filas[j+m] = f << m
    filas_rect(filas, a, m+w, m, p-m-w, p-m, 0)
    filas_rect(filas, a, 0, m+h, m+w, p-m-h, a-1)
    filas_rect(filas, a, 0, 0, m, m+h, 1)
    filas_rect(filas, a, m, 0, p-m, m, 0)
    validar(perfil(filas, p, False), a, l)
    # Colocar todas las marcas posibles justo fuera, arriba y a la derecha.
    q = perfil(filas, p, True)
    assert max(q) == l and all(q[j] == l+1-j for j in range(2*a-1, l+1))
    return p*p


def convexas():
    azar = Random(9551)
    for _ in range(1000):
        m = azar.randrange(2, 80)
        coef = [azar.randrange(10) for _ in range(m)]
        y = [sum((l+1-j)*coef[l] for l in range(j, m)) for j in range(m)]
        y.extend([0, 0])
        assert sum(coef) == y[0]-y[1]
        assert coef == [y[j]-2*y[j+1]+y[j+2] for j in range(m)]
    print("Colas convexas", 1000)


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    n = area = 0
    for a in range(2, 16):
        for l in range(2*a-1, 7*a-1):
            w, h, filas = central(a, l)
            validar(perfil(filas, w, False), a, l)
            n += 1
    print("Rectángulos centrales", n)
    n = 0
    for a in (3, 4, 6):
        for l in range(2*a-1, 5*a-2):
            area += isla(a, l)
            n += 1
    print("Cuadrados completos", n, "área", area)
    convexas()
    print("Sin discrepancias.")


if __name__ == "__main__":
    main()
