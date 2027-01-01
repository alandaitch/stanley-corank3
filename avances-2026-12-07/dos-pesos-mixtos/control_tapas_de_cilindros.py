"""Pruebas de TPCIL1. Ensayos sobre cinco períodos con ambos cierres."""
from collections import Counter


def cilindros(c, u):
    W = 3*c
    yield W, 2*c, {(W, 0), (W, c+u), (W-u, 2*c+u), (2*c+u, c),
                   (2*c, 2*c), (2*c, u)}
    yield W-u, c, {(W, 0), (W-u, c), (2*c, c-u), (2*c-u, 2*c-u), (c, c)}
    yield W, W-u, {(W, 0), (W, c), (W-u, 2*c), (2*c, 2*c-u),
                   (2*c-u, W-u), (c, c-u)}


def probar(c, u, H, inicio, patron):
    marcas = {(x, y+j*H) for x, y in patron for j in range(-5, 1)
              if inicio-5*H <= y+j*H <= 0}
    marcas.update((x, c) for x in (c, 2*c, 3*c))
    base = inicio-5*H-c+1
    fila = [10**8]*(3*c+2)
    q = Counter()
    for y in range(c, base-1, -1):
        for x in range(3*c, 0, -1):
            fila[x] = 0 if (x, y) in marcas else 1+min(fila[x], fila[x+1])
            q[fila[x]] += 1
            assert fila[x] <= (c-1 if y == c else 3*c-2)
    assert q[0] == len(marcas)
    assert all(q[i] == (i+1)*q[0] for i in range(c))
    return sum(q.values())


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Activar aserciones.')
    L = [probar(c, u, *p) for c in range(2, 31) for u in range(1, c//2+1)
         for p in cilindros(c, u)]
    print('2 a 30. Cilindros', len(L), 'celdas', sum(L))
    print('Sin diferencias.')
