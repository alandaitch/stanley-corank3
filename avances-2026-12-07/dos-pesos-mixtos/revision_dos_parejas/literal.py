# Comprobacion literal con pesos y con el orden de Gale. No usa rangos en las cuentas ni comparte codigo con los .cpp.
import itertools, sys
def gale(P, V): return all(p <= v for p, v in zip(sorted(P), sorted(V)))   # P <= V
def prefijos(bl):
    r, a = [], []
    for b in bl[:-1]:
        a = a + list(b); r.append(tuple(a))
    return r
def sirve(P, V, g): return (len(V) == len(P) and gale(P, V)) or (len(V) == len(P) + 1 and gale(V, list(P) + [g]))
def continua(S, Y, g):
    pv = prefijos(Y); return all(any(sirve(P, V, g) for V in pv) for P in prefijos(S))
def pesos(Sr):
    """Pasa bloques de rangos a pesos distintos: en cada rango, el orden de S."""
    n = {}; out = []
    for b in Sr:
        c = []
        for r in b: n[r] = n.get(r, 0) + 1; c.append(100 * r + n[r])
        out.append(tuple(c))
    return out
def destinos(Sr):
    l = sorted([(r,) for b in Sr for r in b if r % 2 == 0] + [(9,), (1, 3), (5, 7)])
    return set(itertools.permutations(l))
def hay(Sr, D):
    S = pesos(Sr); return any(continua(S, pesos(Y), 901) for Y in D)
def partir(Sr, i, o):
    b = Sr[i]; b = b if o == 0 else b[::-1]; return Sr[:i] + [(b[0],), (b[1],)] + Sr[i + 1:]
def bloques(t):
    out = []; par = None
    for x in t.replace('{', ' { ').replace('}', ' } ').replace(',', ' ').split():
        if x == '{': par = []
        elif x == '}': out.append(tuple(par)); par = None
        elif par is not None: par.append(int(x))
        else: out.append((int(x),))
    return out
if sys.argv[1] == 'todos':
    K = int(sys.argv[2]); tot = con = part = 0
    for m in itertools.combinations_with_replacement([0, 2, 4, 6, 8], K):
        D = list(destinos([(r,) for r in m])); vistos = set()
        for s in set(itertools.permutations((1, 3, 5, 7) + m)):
            N = len(s)
            for j in range(N - 1):
                for k in range(j + 2, N - 1):
                    if s[j] > s[j+1] or s[k] > s[k+1] or {(s[j], s[j+1]), (s[k], s[k+1])} & {(1, 3), (5, 7)}: continue
                    B = []; i = 0
                    while i < N:
                        if i in (j, k): B.append((s[i], s[i+1])); i += 2
                        else: B.append((s[i],)); i += 1
                    if tuple(B) in vistos: continue
                    vistos.add(tuple(B)); tot += 1
                    if not hay(B, D): continue
                    con += 1
                    part += any(hay(partir(B, q, o), D) for q in range(len(B)) if len(B[q]) == 2 for o in (0, 1))
    print('K=%d origenes con dos parejas %d, con continuacion %d, con pareja partible %d' % (K, tot, con, part))
else:
    for r in open(sys.argv[2], encoding='utf8'):
        if not r.startswith('ejemplo P7'): continue
        t = r.split(': ', 1)[1].split(); d = dict(x.split('=', 1) for x in t)
        S, Y, Y2 = (bloques(d[k]) for k in ('S', 'Y', "Y'"))
        i = max(q for q in range(len(S)) if len(S[q]) == 2)
        print(r.strip()); print('  Y continua a S:', continua(pesos(S), pesos(Y), 901), "| Y' continua a S':", continua(pesos(partir(S, i, 0)), pesos(Y2), 901), "| Y continua a S':", continua(pesos(partir(S, i, 0)), pesos(Y), 901))
