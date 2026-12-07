"""Controles de las pilas de dos pesos y de las diagonales. Ningún humano revisó este texto."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import random
import signal
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'avances-2026-12-05' / 'un-eje'))
from verificar import Geo, check_1axis, full_check_1axis


def palabra(a, b):
    l = (b-a)//2
    return 'B'*l + 'BA'*a + 'B'*(b-a-l)


def casillas(a, b, m):
    # Índices desde cero. El intervalo de parejas empieza en t.
    l = (b-a)//2
    r = b-a-l
    N = a+b
    if m >= b:
        c = N-m
        iz, de = l+a-c, r+a-c
        t = iz
    elif m >= a:
        h = b-m
        c = a
        iz, de = l-h//2, r-(h+1)//2
        t = l+h%2
    else:
        c = m
        iz = de = 0
        t = l+(b-a)%2 + a-m
    return ([(i,) for i in range(iz)] +
            [(t+2*j, t+2*j+1) for j in range(c)] +
            [(i,) for i in range(N-de, N)])


def control_casillas(tope):
    total = 0
    for N in range(1, tope+1):
        for a in range(N//2+1):
            b = N-a
            w = palabra(a,b)
            for m in range(N, -1, -1):
                f = casillas(a,b,m)
                assert len(f) == m
                assert all(0 <= min(x) <= max(x) < N for x in f)
                assert all(max(x) < min(y) for x,y in zip(f,f[1:]))
                for letra, n in [('A',a),('B',b)]:
                    assert sum(any(w[i] == letra for i in x) for x in f) == min(n,m)
                if m < N:
                    for i, x in enumerate(f):
                        assert max(antes[i]) <= min(x) and max(x) <= min(antes[i+1])
                antes = f
                total += 1
    print('Filas de casillas comprobadas:', total)


def colocar(o, sitios, asignacion, g, peso):
    # Se materializa cada clase en su lugar, incluidos los sitios de base cero.
    etapas = []
    for s, p in enumerate(o):
        libres = set(g.L)
        f = [set() for _ in sitios]
        for t in range(s+1, len(o)):
            i = asignacion[s,t]
            assert not f[i]
            f[i].add(o[t])
            h = anfitrion(g, p, o[t])
            if h:
                libres.remove(h)
                f[i].add(h)
                assert peso[h] == sitios[i]
            else:
                assert sitios[i] == 0
        for i,x in enumerate(sitios):
            if x and not f[i]:
                u = next(u for u in libres if peso[u] == x)
                f[i].add(u)
                libres.remove(u)
        assert not libres
        etapas.append((p,[frozenset(c) for c in f if c]))
    return etapas


def anfitrion(g, x, y):
    return next(iter(g.recta(x,y) & set(g.L)),None)


def binaria(g, peso, o):
    tipos = defaultdict(int)
    for u in g.L:
        if u.startswith('u'):
            tipos[peso[u]] += 1
    k = len(o)
    bases = {(s,t): peso.get(anfitrion(g,o[s],o[t]),0) for s,t in combinations(range(k),2)}
    if 0 in bases.values() or len(tipos) < 2:
        tipos[0] = k-1
    if len(tipos) == 1:
        tipos[1] = 0
    A,B = sorted(tipos,key=tipos.get)
    a,b = tipos[A], tipos[B]
    sitios = [A if x == 'A' else B for x in palabra(a,b)]
    indices = {}
    for s in range(k):
        m = k-s-1
        opciones = casillas(a,b,m)
        moviles = [x for x in opciones if len(x)==2]
        fijos = [x[0] for x in opciones if len(x)==1]
        faltan = sum(bases[s,t] == A for t in range(s+1,k)) - sum(sitios[i] == A for i in fijos)
        assert 0 <= faltan <= len(moviles)
        ocupados = fijos + [next(i for i in x if sitios[i] == (A if j<faltan else B))
                            for j,x in enumerate(moviles)]
        for t in range(s+1,k):
            i = next(i for i in ocupados if sitios[i] == bases[s,t])
            ocupados.remove(i)
            indices[s,t] = i
    sitios += [peso[u] for u in g.L if u.startswith('f')]
    return colocar(o, sitios, indices, g, peso)


def diagonales(g, peso, o):
    bases = {(s,t): peso.get(anfitrion(g,o[s],o[t]),0) for s,t in combinations(range(len(o)),2)}
    claves = sorted({(2*t-s-2, x) for (s,t),x in bases.items()})
    asignacion = {(s,t): claves.index((2*t-s-2,x)) for (s,t),x in bases.items()}
    sitios = [x for d,x in claves]
    reserva = [peso[u] for u in g.L]
    for x in sitios:
        if x:
            reserva.remove(x)
    return colocar(o,sitios+reserva,asignacion,g,peso)


def control_pilas():
    rng = random.Random(831)
    for metodo in (binaria, diagonales):
        ideales = 0
        for j in range(300):
            k = rng.randint(3,10)
            grupos = []
            for e in combinations(range(k),2):
                if j%2 and rng.randrange(3)==0:
                    continue
                aptos = [h for h in grupos if all(set(e).isdisjoint(f) for f in h)]
                if aptos and rng.randrange(5):
                    rng.choice(aptos).append(e)
                else:
                    grupos.append([e])
            if metodo == binaria:
                paleta = [rng.randint(1,8) for _ in range(1 if j%2 else 2)]
                extras = max(2-len(grupos),rng.randrange(4))
            else:
                paleta = [1,2,4]
                extras = max(2-len(grupos),0)
            g = Geo(k,grupos,extras)
            o = rng.sample(g.R,k)
            peso = {x:rng.choice(paleta) for x in g.L}
            if metodo == binaria:
                r = rng.randint(1,6)
                peso.update({x:r for x in o})
                peso[o[0]] = rng.randint(1,9)
            else:
                peso.update(dict(zip(o,sorted([rng.randint(1,12) for _ in o],reverse=True))))
                d = defaultdict(set)
                for s,t in combinations(range(k),2):
                    h = anfitrion(g,o[s],o[t])
                    if h:
                        d[peso[h]].add(2*t-s-2)
                for x,D in d.items():
                    for i in range(len(D)-sum(peso[u]==x for u in g.L)):
                        peso['f'+str(extras)] = x
                        extras += 1
                g = Geo(k,grupos,extras)
            etapas = metodo(g,peso,o)
            ok, msg = check_1axis(g, peso, etapas)
            assert ok, msg
            if sum(peso.values()) <= 50:
                ok,msg = full_check_1axis(g,peso,etapas)
                assert ok, msg
                ideales += 1
        print(metodo.__name__, '300 pilas verificadas e ideales completos:', ideales)


if __name__ == '__main__':
    signal.alarm(50)
    control_casillas(55)
    control_pilas()
