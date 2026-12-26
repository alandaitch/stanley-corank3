"""Verificá el pegado por las columnas de las cajas. Python 3.12."""
from collections import Counter
from itertools import combinations, product


def uniforme(m):
    # Índices locales 0,...,m-2 finitos, m-1 infinito.
    # Para los centros se suma m al índice y se reserva 2m-1 al último.
    modulo = m-1
    triples = []
    for i in range(modulo):
        triples.append((m+i, m-1, i))
        for j in range(1, m//2):
            triples.append((m+i, (i-j)%modulo, (i+j)%modulo))
    triples.append((2*m-1,m-1,m))
    triples += [(2*m-1,m+j,m+j+1) for j in range(1,m-2,2)]
    return triples


def rango2(filas):
    base = {}
    for t in filas:
        x = sum(1<<i for i in t)
        while x:
            i = x.bit_length()
            if i not in base:
                base[i] = x
                break
            x ^= base[i]
    return len(base)


def prefijos(w):
    r = [0]
    for x in w:
        r.append(r[-1]+x)
    return r


def palabras(A,B,p):
    # Para centros no terminales invertí los grupos ordinarios.
    basicas = []
    for i in range(len(A)//2, len(A)):
        parejas = [(u,v) for t,u,v in p if t==i]
        usadas = {x for par in parejas for x in par}
        grupos = parejas+[(j,) for j in range(len(B)) if j not in usadas]
        assert len(usadas)==2*len(parejas)
        if i+1==len(A):
            grupos.sort(key=min)
            assert all(max(g)-min(g)==len(g)-1 for g in grupos)
        else:
            grupos.sort(key=lambda g: -min(g) if min(g)<len(B)//2 else min(g))
        basicas.append(grupos)
    orden = [(i,) for g in basicas[0] for i in g]
    return [[sum(B[i] for i in g) for g in G] for G in [orden]*(len(A)//2)+basicas]


def cajas(pesos,ternas):
    globales = tuple(map(sum,pesos))
    yield (0,0,0), globales
    for j in range(3):
        A,B,C = pesos[j:]+pesos[:j]
        a,b,c = map(sum,(A,B,C))
        def rodar(v):
            x,y,z = v
            v = x,y,z+c
            return v[-j:]+v[:-j]
        s = prefijos(A)
        M = palabras(A,B,ternas[j])
        for i in range(len(A)):
            h = a-s[i+1]
            if h:
                yield rodar((s[i],0,0)),rodar((s[i+1],b,h))
            u = prefijos(M[i])
            for k in range(len(u)-2):
                yield rodar((s[i],u[k],h)),rodar((s[i+1],u[k+1],h+b-u[k+1]))
            for l in range(i+2,len(A)):
                yield rodar((s[i],b+a-s[l+1],0)),rodar((s[i+1],b+a-s[l],s[l]-s[i+1]))


def verificar(pesos,ternas,paridad=False):
    todos = sum(pesos,[])
    n = sum(todos)
    cortes = prefijos(list(map(len,pesos)))
    largas = [(cortes[j]+p,cortes[(j+1)%3]+u,cortes[(j+1)%3]+v)
              for j in range(3) for p,u,v in ternas[j]]
    assert all(len(set(L))==3 for L in largas)
    pares = {tuple(sorted(P)) for L in largas for P in combinations(L,2)}
    assert len(pares)==3*len(largas)
    if paridad:
        assert rango2(largas)==len(todos)
    rectas = largas+[P for P in combinations(range(len(todos)),2) if P not in pares]
    grados = Counter(x for L in rectas for x in L)
    esperado = Counter({0:1})
    for L in rectas:
        esperado[n-sum(todos[j] for j in L)] -= 1
    for i,a in enumerate(todos):
        esperado[n-a] += grados[i]-1
    h = 1+sum(grados.values())-len(todos)-len(rectas)
    esperado[n] = -h
    bloques = list(cajas(pesos,ternas))
    assert len(bloques)==h and len({p for b,p in bloques})==h
    # Acumulá intervalos verticales desde abajo.
    alturas = [[0]*n for _ in range(n)]
    num = Counter()
    for b,p in sorted(bloques,key=lambda bp:bp[0][2]):
        assert sum(p)==n and all(0<=x<y for x,y in zip(b,p))
        for i in range(b[0],p[0]):
            fila = alturas[i]
            for j in range(b[1],p[1]):
                assert fila[j]==b[2]
                fila[j] = p[2]
        for x in product(*zip(b,p)):
            num[sum(x)] += (-1)**sum(a!=b0 for a,b0 in zip(x,b))
    for i in range(n):
        for j in range(n):
            if i>0:
                assert alturas[i][j]<=alturas[i-1][j]
            if j>0:
                assert alturas[i][j]<=alturas[i][j-1]
    assert num==esperado
    return n,h


def pequeno():
    total = 0
    for bits in product((0,1),repeat=3):
        T = [[(1,0,1)]*x for x in bits]
        for w in product((1,2),repeat=6):
            verificar([list(w[i:i+2]) for i in (0,2,4)],T)
            total += 1
    print('Tres bloques de dos puntos', total,'casos')


def grande(m):
    T = [uniforme(m)]*3
    pesos = [[1+(i+k)%3 for i in range(m)]+[6+(i+2*k)%4 for i in range(m)] for k in range(3)]
    n,h = verificar(pesos,T,True)
    print('m',m,'puntos',6*m,'ternas',3*len(T[0]),'masa',n,'cajas',h,'rango binario',6*m)


if __name__=='__main__':
    pequeno()
    for m in range(6,17,2):
        grande(m)
