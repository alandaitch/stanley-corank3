"""Control independiente de Incidencias activas por intersección de cajas."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product

EJES = range(3)


def opuesto(orden):
    return tuple(orden.index(s) for s in range(len(orden)))


@cache
def datos(ordenes):
    h = len(ordenes[0])
    sitios = range(h)
    rango = tuple(opuesto(o) for o in ordenes)
    # Los exponentes son etiquetas de sitio. El número h representa el cero.
    G = Counter()
    for k in range(1, h+1):
        for S in combinations(sitios, k):
            m = tuple(min(S, key=r.__getitem__) for r in rango)
            for a, b, c in product((0, 1), repeat=3):
                if a+b+c:
                    e = tuple(m[i] if t else h for i,t in enumerate((a,b,c)))
                    G[e] += (-1)**(k+a+b+c)
    for i in sitios:
        assert G.pop((i,i,i)) == 1
    assert all(abs(v)<=1 for v in G.values())
    positivos = frozenset(f for f,v in G.items() if v==1)
    negativos = frozenset(f for f,v in G.items() if v==-1)
    assert len(positivos)==2*h+1 and len(negativos)==3*h
    def contiene(c,b):
        return all(b[i]==h or c[i]!=h and rango[i][b[i]]<=rango[i][c[i]] for i in EJES)
    pares = frozenset((b,c) for b,c in product(positivos,negativos) if contiene(c,b))
    assert Counter(c for b,c in pares) == Counter({c:2 for c in negativos})
    obligadas = Counter()
    for b,c in pares:
        j, = [i for i in EJES if b[i]!=c[i]]
        obligadas[c[j],j] += 1
    assert obligadas==Counter({(s,i):2 for s in sitios for i in EJES})
    return positivos, negativos, pares


def anticadenas(h):
    # Etiquetá por el primer eje ascendente.
    total = con = sin = 0
    for o,p in product(permutations(range(h)), repeat=2):
        O = tuple(range(h)),o,p
        R = tuple(opuesto(e) for e in O)
        if any(R[1][i]<R[1][j] and R[2][i]<R[2][j] for i,j in combinations(range(h),2)):
            continue
        total += 1
        lado = datos(O)
        for i in EJES:
            for u,v in zip(O[i],O[i][1:]):
                j,k = tuple(j for j in EJES if j!=i)
                if (R[j][u]<R[j][v]) == (R[k][u]<R[k][v]):
                    continue
                if R[j][u]<R[j][v]:
                    j,k = k,j
                Q = [list(e) for e in O]
                Q[i][R[i][v]], Q[i][R[i][u]] = u,v
                vecino = datos(tuple(map(tuple,Q)))
                if any(R[i][s]>R[i][v] and R[j][s]>R[j][v] and R[k][s]>R[k][u] for s in range(h)):
                    assert lado == vecino
                    con += 1
                else:
                    for x,y,pres in ((u,v,lado),(v,u,vecino)):
                        assert any(c[i]==y and b[i]==x for b,c in pres[-1])
                    sin += 1
    print(h,'sitios',total,'anticadenas',con,'cruces con bloqueador',sin,'sin él')


def ejemplo():
    # Sitios y pendientes en el orden C,Q0,P0,Q1,P1,Q2,P2.
    P = [(1006,986,960), (1511,706,735), (509,1212,1231),
         (729,1497,726), (1263,505,1184), (752,731,1469), (1226,1215,511), (0,0,0)]
    T = [(0,0,0), (0,1,-1), (0,-1,1), (-1,0,1), (1,0,-1), (1,-1,0), (-1,1,0),(0,0,0)]
    assert all(sum(p)==2952 for p in P[:-1]) and all(sum(t)==0 for t in T)
    O = tuple(tuple(sorted(range(7),key=lambda s:P[s][i])) for i in EJES)
    _,_,pares = datos(O)
    pendientes = Counter()
    limites = {-1:[],1:[]}
    for b,c in pares:
        j, = [i for i in EJES if b[i]!=c[i]]
        u,v = b[j], c[j]
        paso = T[v][j]-T[u][j]
        pendientes[paso] += 1
        altura = P[v][j]-P[u][j]
        assert altura > 0
        if paso:
            limites[paso].append((1712-Fraction(altura,paso),u,v,j))
    inf = max(limites[1])
    sup = min(limites[-1])
    print('pendientes',sorted(pendientes.items()))
    print('inferior',inf,'superior',sup)
    for val in (inf[0],sup[0]):
        Q = [tuple(x+(val-1712)*y for x,y in zip(p,t)) for p,t in zip(P,T)]
        assert all(all(x>0 and x.denominator==1 for x in q) for q in Q[:-1])
        assert all(sum(Q[c[i]][i]-Q[b[i]][i] for i in EJES)>=0 for b,c in pares)
        comprobar_numerador(Q[:-1])


def comprobar_numerador(Q):
    a = [513-2**i for i in range(1,7)]
    rectas = [(0,4,5),(1,3,5),(2,3,4)]
    rectas += [T for T in combinations(range(6),2) if not any(set(T)<=set(L) for L in rectas)]
    f = Counter()
    for k in range(1, len(Q)+1):
        for S in combinations(Q,k):
            m = tuple(map(min,zip(*S)))
            for j in range(1,4):
                for T in combinations(m,j):
                    f[sum(T)] += (-1)**(k+j)
    g = Counter({2952:7})
    for L in rectas:
        g[2952-sum(a[i] for i in L)] += 1
    for i,v in enumerate(a):
        g[2952-v] -= sum(i in L for L in rectas)-1
    assert f==g


if __name__=='__main__':
    for h in range(1,5):
        anticadenas(h)
    ejemplo()
