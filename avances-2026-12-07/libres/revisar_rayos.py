"""Control algebraico de la pila de rayos. Ningún humano revisó este texto.

Sólo importa el dato que se audita. No invoca al solver ni al verificador
de rayos. Reconstruye la geometría y busca un mismo testigo en todo el cono.
"""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "gp5"))
from rayos import pila


def geometria():
    # En el cuadrángulo, las aristas de la misma diagonal tienen igual XOR.
    r = ['r' + str(i) for i in range(5)]
    u = ['u' + str(i) for i in range(7)]
    largas = [set(u)]
    for i, j in combinations(range(5), 2):
        k = 3 + i if j == 4 else (i ^ j) - 1
        largas.append({r[i], r[j], u[k]})
    return set(r + u), largas


def cortes(o, filas):
    vivos, largas = geometria()
    assert len(o) == len(filas)
    for p, fila in zip(o, filas):
        assert len(vivos) >= 3 and all(not vivos <= l for l in largas)
        vivos.remove(p)
        union = set()
        for c in fila:
            assert c and not (union & c)
            union.update(c)
        assert union == vivos
        for x, y in combinations(vivos, 2):
            assert any({x, y} <= c for c in fila) == any({p, x, y} <= l for l in largas)
        yield [set().union(*fila[:j]) for j in range(1, len(fila))]
    assert len(vivos) == 2


def generadores():
    # Parámetros independientes positivos o cero de la clausura del cono.
    for j in range(4):
        z = {'r' + str(i) for i in range(j + 1)}
        if j == 0:
            z.add('u2')
        if j == 1:
            z.add('u1')
        yield z
    yield {'r4', 'u0', 'u4', 'u5', 'u6'}
    for i in range(7):
        yield {'u' + str(i)}


def comprobar():
    o, filas = pila()
    pref = list(cortes(o, filas))
    cuenta = 0
    for s in range(1, len(o)):
        testigos = []
        for y in pref[s]:
            ok = [i for i, x in enumerate(pref[s-1], 1)
                  if all(0 <= len(z & x) - len(z & y) <= int(o[s] in z)
                         for z in generadores())]
            assert ok, (s, y)
            testigos.append(ok[0])
        print(o[s-1], '→', o[s], testigos)
        cuenta += len(testigos)
    print(len(o), 'etapas y', cuenta, 'cortes con testigo uniforme en los 12 generadores.')


if __name__ == '__main__':
    comprobar()
