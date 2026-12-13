"""Tablas de nueve exteriores. Codex. Ningún humano revisó este texto.

Sin argumentos imprime las tablas. Con --verificar ARCHIVO solo verifica.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import accumulate, product
from pathlib import Path
from signal import alarm
import sys

N = 9
FIN = (1 << (N-1))-1
FIJAS = ('1111', '2111', '2211')
TIPOS = tuple(sorted('2'*t+'1'*(t+b)
                     for t in range(N//3+1) for b in range(N//2+1)
                     if 3*t+2*b <= N and t+b >= 2))


def centros(saldo=21, inicio=0, base=FIJAS):
    yield tuple(sorted(base, reverse=True)), saldo
    for i in range(inicio, len(TIPOS)):
        p = TIPOS[i]
        costo = sum(map(int, p))
        if costo <= saldo:
            yield from centros(saldo-costo, i, base+(p,))


def familias():
    for positivas, r in centros():
        for c5 in range(r//10+1):
            for c4 in range((r-10*c5)//6+1):
                for c3 in range((r-10*c5-6*c4)//3+1):
                    c2 = r-10*c5-6*c4-3*c3
                    puras = '4321'*c5+'321'*c4+'21'*c3+'1'*c2
                    yield positivas, ''.join(sorted(puras, reverse=True))


def firma(col):
    return ''.join(sorted(col.replace('0', ''), reverse=True))


def estados():
    aristas = [defaultdict(list) for _ in range(FIN+1)]
    pref = [tuple(accumulate((s >> i) & 1 for i in range(N-1)))
            for s in range(FIN+1)]
    for s, u in product(range(FIN+1), repeat=2):
        dif = tuple(b-a for a, b in zip(pref[s], pref[u]))
        if min(dif) >= 0 and 0 < max(dif) <= 4:
            col = ''.join(map(str, dif))
            aristas[s][firma(col)].append((u, col))
    return aristas


def quitar(datos, p):
    for c in p:
        if c not in datos:
            return None
        datos = datos.replace(c, '', 1)
    return datos


def generar(original=False):
    aristas = estados()

    @lru_cache(None)
    def camino(s, faltan, libres):
        if not faltan and not libres:
            return () if s == FIN else None
        for i, p in enumerate(faltan):
            if i and p == faltan[i-1]:
                continue
            for u, col in aristas[s].get(p, ()):
                cola = camino(u, faltan[:i]+faltan[i+1:], libres)
                if cola is not None:
                    return ('+'+col,)+cola
        for p, opciones in aristas[s].items():
            if len(p) > len(libres):
                continue
            f = quitar(libres, p)
            if f is not None:
                for u, col in opciones:
                    cola = camino(u, faltan, f)
                    if cola is not None:
                        return (col,)+cola
        return None

    if original:
        # El intento anterior dejaba una columna por cada rayo aislado
        # o recta pura. Para (P) las bases no cambian el resultado.
        casos = sin = 0
        for datos, libres in familias():
            puras = tuple(str(i)+''.join(map(str, range(i-1, 0, -1)))
                           for i in range(1, 5)
                           for _ in range(libres.count(str(i))-libres.count(str(i+1))))
            conjunto = tuple(sorted(datos+puras, reverse=True))
            casos += 1
            if camino(0, conjunto, '') is None:
                sin += 1
        print('Familias', casos, 'sin tabla de columnas separadas', sin)
        return

    for datos, libres in familias():
        for p in ('2211', '2111', '21111', '211', '321', '4321'):
            if p in datos:
                resto = list(datos)
                resto.remove(p)
                f, signo = libres, '+'
            elif p in ('321', '4321'):
                f, signo, resto = quitar(libres, p), '', datos
                if f is None:
                    continue
            else:
                continue
            assert len(aristas[0][p]) == 1
            u, col = aristas[0][p][0]
            cola = camino(u, tuple(resto), f)
            if cola is not None:
                print(' '.join((signo+col,)+cola))
                break
        else:
            raise ValueError((datos, libres))


def verificar(lineas):
    esperado = Counter(familias())
    assert len(esperado) == sum(esperado.values()) == 2676
    for linea in lineas:
        palabras = linea.split()
        cols = [s.removeprefix('+') for s in palabras]
        assert cols and all(len(c) == N-1 and set(c) <= set('01234') for c in cols)
        assert int(cols[0][-1]) >= 2
        datos = tuple(sorted((firma(c[1:]) for c in palabras if c[0] == '+'), reverse=True))
        libres = firma(''.join(c for c in palabras if c[0] != '+'))
        assert esperado.pop((datos, libres)) == 1
        previo = [0]*len(cols)
        for r, fila in enumerate(zip(*cols), 1):
            actual = list(accumulate(map(int, fila)))
            assert actual[-1] == r
            assert all(a-b in (0, 1) for a, b in zip(actual, previo))
            previo = actual
    assert not esperado
    print('2676 tablas válidas, todas con primera columna de altura al menos dos.')


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Se requiere Python sin optimización.')
    alarm(50)
    if sys.argv[1:2] == ['--verificar'] and len(sys.argv) == 3:
        verificar(Path(sys.argv[2]).read_text().splitlines())
    elif sys.argv[1:] == ['--original']:
        generar(original=True)
    elif len(sys.argv) == 1:
        generar()
    else:
        sys.exit(__doc__)
