"""Ensayo de transferencias y de la condición de separación para una fila nueva."""
from collections import Counter
from itertools import product


def pieza(c, r, d, e):
    h = 2 * c - 1 + d
    # La última marca sella la esquina superior derecha de ambas columnas.
    a = c + 1
    marks = [(c, c - 1 - r), (a, h - 1 - r), (a, -r - 1),
             (a + c, -c - 1), (a + c, e), (a + c, c), (a + c, 2 * c)]
    # Solo se cuentan las filas potencialmente cambiantes.
    # En la izquierda usamos la última columna, además de las primeras c.
    q = Counter()
    for y in range(-c, c + 1):
        for x in range(1, a + c + 1):
            if x <= a and (y < -r - 1 or y > 0):
                continue
            v = min(i - x + j - y for i, j in marks if i >= x and j >= y)
            assert v <= 2 * c - 1
            q[v] += 1
    return q


def revisar():
    n = 0
    for c in range(2, 24):
        for r in range(c - 1):
            changes = []
            for d in range(2):
                q = pieza(c, r, d, -1)
                q.subtract(pieza(c, r, d, 0))
                u = Counter([2*c-2-r+d])
                u.subtract([c+r])
                assert q == u
                changes.append(q)
            changes[1].subtract(changes[0])
            assert changes[1] == Counter({2*c-1-r: 1, 2*c-2-r: -1})
            n += 1
    print("Transferencias consecutivas", n)
    n = 0
    for c in range(2, 17):
        T = {(i, j) for i in range(c) for j in range(c-i)}
        for dx, dy in product(range(-2*c, 2*c+1), range(1, 2*c+1)):
            # Un solo destino en la semirrecta superior basta para el mínimo.
            seen = min([dy-1+dx-x for x in range(1-c, 1) if x <= dx] + [10*c])
            overlap = any((i+dx, j+dy) in T for i, j in T)
            assert overlap == (seen < c-1)
            n += 1
    print("Contactos entre filas", n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Activar aserciones.")
    revisar()
