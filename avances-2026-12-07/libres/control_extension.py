"""Muestra de los lemas de extensión. Ningún humano revisó este texto."""
from collections import Counter
import gzip
import json
import random
import signal
from cubrir import vf, M, S, g, BASE


def extender(pila, adicionales, a):
    o, filas = pila
    k = next(i for i, p in enumerate(o) if p in g.L)
    reflejar = k and bool(filas[k][0] & set(g.L))
    if reflejar:
        filas = [f[::-1] for f in filas]
    nuevos = list(adicionales)
    nuevas = [[frozenset([p]) for p in nuevos] + f for f in filas[:k]]
    libres = sorted(nuevos, key=lambda x: -adicionales[x])
    if k:
        assert filas[k][-1] & set(g.L)
        assert sum(adicionales.values()) >= sum(a[r] for r in g.R if r not in o[:k])
    for j in range(len(libres)):
        fila = []
        for c in filas[k]:
            if c & set(g.L):
                fila.append(frozenset(g.L + libres[j+1:]))
            else:
                fila.extend(frozenset([r]) for r in sorted(c))
        nuevas.append(fila)
    nuevas += filas[k:]
    if reflejar:
        nuevas = [f[::-1] for f in nuevas]
    return list(zip(o[:k] + libres + o[k:], nuevas))


def comprobar():
    rng = random.Random(175)
    with gzip.open(BASE / 'largo' / 'c175_01234.json.gz', 'rt') as f:
        cons = json.load(f)['construcciones']
    cuenta = Counter()
    for c in cons:
        if c['familia'] in ('OM', 'P1'):
            continue
        a = c['muestra']
        p = next(p for p in vf.expandir(g, c) if vf.vale(p, a))
        o, filas = p
        k = next(i for i, q in enumerate(o) if q in g.L)
        masa = sum(a[r] for r in g.R if r not in o[:k])
        for n in (1, 2, 4):
            total = max(n, masa) if k else rng.randrange(n, n + 10)
            cortes = [0] + sorted(rng.sample(range(1, total), n-1)) + [total]
            extra = {'f'+str(i): cortes[i+1] - cortes[i] for i in range(n)}
            geo = vf.Geo(5, [list(e) for e in M] + [[q] for q in S], n)
            nueva = extender((o, filas), extra, a)
            ok, msg = vf.check_1axis(geo, a | extra, nueva)
            assert ok, msg
            cuenta['inicio R' if k else 'inicio L'] += 1
    print(cuenta)
    novena = cons[8]
    a = novena['muestra']
    o, filas = next(p for p in vf.expandir(g, novena) if vf.vale(p, a))
    assert o == ['r0', 'r1', 'u5', 'r2', 'r3', 'r4']
    pesos = [[sum(a[x] for x in cl) for cl in f] for f in filas]
    assert pesos[2] == [34, 13, 28] and max(pesos[3]) == 19 and a['r2'] == 25
    print('Novena construcción validada.', pesos)


if __name__ == '__main__':
    signal.alarm(30)
    comprobar()
