"""Certificados de ocho exteriores. Codex. Ningún humano revisó este texto.

Uso sin argumentos para generar el registro. Con --verificar ARCHIVO,
lee los testigos y verifica su cobertura sin usar la búsqueda por caminos.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import accumulate, product
from pathlib import Path
from signal import alarm
import sys

N = 8
FINAL = (1 << (N-1))-1
FIJAS = ('1111', '2111', '2211')
TIPOS = sorted({'2'*t+'1'*(t+b)
                for t in range(N//3+1) for b in range(N//2+1)
                if 0 < 3*t+2*b <= N} | {'321'})
MALA = tuple(sorted(FIJAS+('21',)*4+('1',)))


def familias(saldo=13, inicio=0, base=FIJAS):
    if saldo == 0:
        yield tuple(sorted(base))
    for i in range(inicio, len(TIPOS)):
        p = TIPOS[i]
        costo = sum(map(int, p))
        if costo <= saldo:
            yield from familias(saldo-costo, i, base+(p,))


def firma(col):
    return ''.join(map(str, sorted(filter(None, col), reverse=True)))


def estados():
    """Se representa un prefijo por los incrementos entre filas."""
    aristas = [defaultdict(list) for _ in range(FINAL+1)]
    perfil = [tuple(accumulate((s >> i) & 1 for i in range(N-1)))
              for s in range(FINAL+1)]
    for s, u in product(range(FINAL+1), repeat=2):
        col = tuple(b-a for a, b in zip(perfil[s], perfil[u]))
        if min(col) >= 0 and max(col) > 0:
            aristas[s][firma(col)].append((u, ''.join(map(str, col))))
    return aristas


def generar():
    aristas = estados()

    @lru_cache(None)
    def camino(s, faltan):
        if not faltan:
            return () if s == FINAL else None
        for i, p in enumerate(faltan):
            if i and p == faltan[i-1]:
                continue
            for u, col in aristas[s].get(p, ()):
                cola = camino(u, faltan[:i]+faltan[i+1:])
                if cola is not None:
                    return (col,)+cola
        return None

    for f in familias():
        cols = camino(0, f)
        assert (cols is None) == (f == MALA)
        if cols:
            print(' '.join(cols))


def verificar(lineas):
    esperadas = Counter(familias())
    assert len(esperadas) == sum(esperadas.values()) == 220
    assert esperadas.pop(MALA) == 1
    for linea in lineas:
        cols = linea.split()
        assert cols and all(len(c) == N-1 and set(c) <= set('0123') for c in cols)
        familia = tuple(sorted(firma(map(int, c)) for c in cols))
        assert esperadas.pop(familia) == 1
        previo = [0]*len(cols)
        for r, fila in enumerate(zip(*cols), 1):
            actual = list(accumulate(map(int, fila)))
            assert actual[-1] == r
            assert all(a-b in (0, 1) for a, b in zip(actual, previo))
            previo = actual
    assert not esperadas
    print('219 tablas válidas. Falta solamente el caso descartado a mano.')


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Se requiere Python sin optimización.')
    alarm(30)
    if sys.argv[1:2] == ['--verificar'] and len(sys.argv) == 3:
        verificar(Path(sys.argv[2]).read_text().splitlines())
    elif len(sys.argv) == 1:
        generar()
    else:
        sys.exit(__doc__)
