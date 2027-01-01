# literal.py: definición literal con conjuntos de Python. Control cruzado de los programas en C++.
# Uso: python3 literal.py trans N general|dos
#      python3 literal.py cadena N b1 b2 b3 b4 e1 e2 e3 e4
#      python3 literal.py familias
import sys
import itertools


def gale(X, Y):
    # X <= Y en el orden de Gale: letras ordenadas, una a una.
    return all(x <= y for x, y in zip(sorted(X), sorted(Y)))


def sirve(P, V, g):
    if len(V) == len(P):
        return gale(P, V)
    if len(V) == len(P) + 1:
        return gale(V, set(P) | {g})
    return False


def prefijos(D):
    out, acc = [], set()
    for b in D[:-1]:
        acc |= set(b)
        out.append(frozenset(acc))
    return out


def continua(S, Y, g):
    pv = prefijos(Y)
    return all(any(sirve(P, V, g) for V in pv) for P in prefijos(S))


def todas(letras):
    letras = sorted(letras)
    if not letras:
        yield ()
        return
    for i, x in enumerate(letras):
        resto = letras[:i] + letras[i + 1:]
        for D in todas(resto):
            yield ((x,),) + D
        for y in resto:
            if y > x:
                for D in todas([z for z in resto if z != y]):
                    yield ((x, y),) + D


def con_parejas(letras, parejas):
    bl = [tuple(p) for p in parejas] + [(x,) for x in letras if all(x not in p for p in parejas)]
    return itertools.permutations(bl)


def huella(D):
    return sum((i + 1) * sum(1 << x for x in b) for i, b in enumerate(D))


def modo_trans(N, tipo):
    L, g = list(range(N)), N
    if tipo == 'general':
        Ys = list(todas(L + [g]))
    else:
        Ys = []
        for p1 in itertools.combinations(L, 2):
            for p2 in itertools.combinations(L, 2):
                if p1 < p2 and not set(p1) & set(p2):
                    Ys += list(con_parejas(L + [g], [p1, p2]))
    cnt = suma = 0
    for S in todas(L):
        for Y in Ys:
            if continua(S, Y, g):
                cnt += 1
                suma = (suma + huella(S) * 1000003 + huella(Y)) % 2**64
    print('modo=%s N=%d destinos=%d transiciones=%d huella=%d' % (tipo, N, len(Ys), cnt, suma))


def modo_cadena(N, x):
    L, n, n2 = list(range(N)), N, N + 1
    pB, pE = [(x[0], x[1]), (x[2], x[3])], [(x[4], x[5]), (x[6], x[7])]
    Es = list(con_parejas(L + [n, n2], pE))
    vivas = [B for B in con_parejas(L + [n], pB) if any(continua(B, E, n2) for E in Es)]
    todasB = list(con_parejas(L + [n], pB))
    cuenta = [0, 0, 0]
    for C in todas(L):
        if any(set(b) == set(p) for b in C for p in pB):
            continue
        if any(continua(C, B, n) for B in vivas):
            cuenta[2] += 1
        elif any(continua(C, B, n) for B in todasB):
            cuenta[1] += 1
        else:
            cuenta[0] += 1
    print('cadena N=%d B=%s E=%s | C=%d sin_continuacion=%d fallas=%d con_cadena=%d' % (N, pB, pE, sum(cuenta), cuenta[0], cuenta[1], cuenta[2]))


ORD = {'0': 0, 'a': 1, '1': 2, 'b': 3, '2': 4, 'e': 5, '3': 6, 'f': 7, '4': 8}


def pesar(S, Y, clase):
    # S: lista de bloques de nombres. clase: nombre -> clase. Devuelve S, Y con pesos y g.
    nombres = [x for b in S for x in b]
    orden = sorted(nombres, key=lambda x: (ORD[clase.get(x, x)], nombres.index(x)))
    w = {x: i for i, x in enumerate(orden)}
    w['g'] = len(nombres)
    return (tuple(tuple(w[x] for x in b) for b in S), tuple(tuple(w[x] for x in b) for b in Y) if Y else None, w)


def tiene(S, w):
    L = [x for b in S for x in b]
    ab = [k for k, v in w.items() if k in 'abef']
    pa = [(w['a'], w['b']), (w['e'], w['f'])]
    return any(continua(S, Y, w['g']) for Y in con_parejas(sorted(L) + [w['g']], pa))


def palabra(S, clase):
    out = []
    for b in S:
        t = sorted((clase.get(x, x) for x in b), key=lambda s: ORD[s] if s in '01234' else 10 + 'abef'.index(s))
        out.append(t[0] if len(t) == 1 else '[%s %s]' % (t[0], t[1]))
    return ' '.join(out)


def minima(S, clase):
    # Caso mínimo por la definición literal: tiene continuación y ninguna reducción la tiene.
    Sw, _, w = pesar(S, None, clase)
    if not tiene(Sw, w):
        return False
    for i, b in enumerate(S):
        if len(b) == 1 and b[0] in clase:
            R = S[:i] + S[i + 1:]
        elif len(b) == 2:
            for R in (S[:i] + [(b[0],), (b[1],)] + S[i + 1:], S[:i] + [(b[1],), (b[0],)] + S[i + 1:]):
                Rw, _, w2 = pesar(R, None, clase)
                if tiene(Rw, w2):
                    return False
            continue
        else:
            continue
        Rw, _, w2 = pesar(R, None, clase)
        if tiene(Rw, w2):
            return False
    return True


def modo_familias():
    casos = []  # (familia, S, clase, Y)
    for E in (('e', 'f'), ('f', 'e')):
        for S in ([('z',), ('a',), (E[0],), (E[1],), ('b',)], [('a',), (E[0],), (E[1],), ('b',), ('z',)]):
            casos.append(('k1', S, {'z': '3'}, None))
        base = [('a',), (E[0],), (E[1],), ('b',), ('d',)]
        for pos in (0, 1, 2):
            for cx in ('0', '1'):
                if pos == 0 and cx == '0':
                    continue
                casos.append(('alfa1', base[:pos] + [('x',)] + base[pos:], {'x': cx, 'd': '4'}, [('a', 'b'), ('d',), ('g',), ('x',), ('e', 'f')]))
        base = [('d',), ('a',), (E[0],), (E[1],), ('b',)]
        for pos in (3, 4):
            casos.append(('beta1', base[:pos] + [('x',)] + base[pos:], {'x': '0', 'd': '4'}, [('e', 'f'), ('x',), ('d',), ('a', 'b'), ('g',)]))
        for cx in ('0', '1'):
            casos.append(('alfa2', [('a',), (E[0],), (E[1],), ('x',), ('z',), ('b',), ('d',)], {'x': cx, 'z': '3', 'd': '4'}, [('a', 'b'), ('z',), ('d',), ('g',), ('x',), ('e', 'f')]))
        casos.append(('beta2', [('d',), ('a',), ('z',), ('x',), (E[0],), (E[1],), ('b',)], {'x': '0', 'z': '3', 'd': '4'}, [('e', 'f'), ('x',), ('d',), ('a', 'b'), ('z',), ('g',)]))
        casos.append(('beta3', [('d',), ('a',), (E[0],), (E[1],), ('b',), ('x',), ('w',)], {'x': '0', 'w': '1', 'd': '4'}, [('e', 'f'), ('x',), ('w',), ('d',), ('g',), ('a', 'b')]))
        M = [(E[0],), (E[1],)]
        cl = {'q': '0', 'r': '0', 's': '4', 't': '4', 'm': '4'}
        casos.append(('k4', [('q',), ('r',), ('s', 't'), ('a',)] + M + [('b',)], cl, None))
        casos.append(('k4', [('s',), ('t',), ('q', 'm'), ('a',)] + M + [('b',)], cl, None))
        casos.append(('k4', [('a',)] + M + [('b',), ('q', 'm'), ('s',), ('t',)], cl, None))
        casos.append(('k4', [('a',)] + M + [('b',), ('s', 't'), ('q',), ('r',)], cl, None))
    cuenta, malas = {}, 0
    for fam, S, clase, Y in casos:
        clase = {x: c for x, c in clase.items() if any(x in b for b in S)}
        Sw, Yw, w = pesar(S, Y, clase)
        ok = True
        if Y is not None and not continua(Sw, Yw, w['g']):
            ok = False
        if not minima(S, clase):
            ok = False
        if fam == 'alfa1':
            lug = lambda D, x: sum(len(b) for b in D[:[i for i, b in enumerate(D) if x in b][0] + 1])
            if not (lug(Y, 'x') >= lug(S, 'x') + 2 and lug(Y, 'd') < lug(S, 'd')):
                ok = False
        cuenta[fam] = cuenta.get(fam, 0) + 1
        malas += 0 if ok else 1
        k = len(clase)
        p = sum(1 for b in S if len(b) == 2)
        print('MIN k=%d p=%d : %s%s' % (k, p, palabra(S, clase), '' if ok else '   <-- FALLA'))
    print('# familias: %s ; fallas=%d' % (sorted(cuenta.items()), malas))


if sys.argv[1] == 'trans':
    modo_trans(int(sys.argv[2]), sys.argv[3])
elif sys.argv[1] == 'cadena':
    modo_cadena(int(sys.argv[2]), [int(t) for t in sys.argv[3:11]])
else:
    modo_familias()
