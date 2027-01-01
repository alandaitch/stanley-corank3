"""Comprobación independiente de anticadenas circulares. Python 3.12."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from random import Random

R = range(3)


def giro(m,A,t):
    return tuple(A[(i+t)%3]+m*((i+t)//3) for i in R)


def menor(A,B):
    return all(a<=b for a,b in zip(A,B))


def incomp(A,B):
    return not menor(A,B) and not menor(B,A)


@lru_cache(None)
def costo(m,A,B):
    u = max(sum(b<p for b in B)-sum(a<p for a in A) for p in range(m+1))
    v = next(i for i in range(4) if menor(A,giro(m,B,i)))
    assert u==v
    return u-1


def caminos(m,T):
    t = {A:0 for A in T}
    if not T:
        return ()
    E = [(a,b,costo(m,a,b)) for a in T for b in T if a!=b]
    for _ in T:
        cambio = False
        for a,b,w in E:
            if t[b]>t[a]+w:
                t[b] = t[a]+w
                cambio = True
        if not cambio:
            G = tuple(giro(m,a,t[a]) for a in T)
            assert all(incomp(u,v) for u,v in combinations(G,2))
            return G
    return None


def directo(m,T,G=()):
    if not T:
        return G
    for d in range(-2,3) if G else [0]:
        b = giro(m,T[0],d)
        if all(incomp(a,b) for a in G):
            g = directo(m,T[1:],G+(b,))
            if g is not None:
                return g
    return None


def sistemas(m):
    def extender(T,V):
        yield T
        for i,a in enumerate(V):
            yield from extender(T+(a,),[b for b in V[i+1:] if len(set(a)&set(b))<=1])
    yield from extender((),list(combinations(range(m),3)))


def finito():
    for m in range(3,8):
        num = fact = largas = 0
        control = []
        for T in sistemas(m):
            num += 1
            G = caminos(m,T)
            H = directo(m,T)
            assert (G is None)==(H is None)
            if G is not None:
                fact += 1
                control.append((T,G,H))
            elif all(costo(m,a,b)+costo(m,b,a)>=0 for a,b in combinations(T,2)):
                largas += 1
        print('Puntos',m,'sistemas',num,'factibles',fact,'obstrucciones sin par malo',largas)
        yield m,control

def cortes(m,G,S):
    """Tomar una recta discreta de candidatos por dirección y par de desfases."""
    assert all(a<b<c<a+m for a,b,c in G)
    assert all(S<sum(v) for v in G)
    for i in R:
        j,k = (i+1)%3,(i+2)%3
        for u in range(m):
            for v in range(u,m):
                # x fijo, y fijo, z fijo. Los dos intervalos libres quedan ordenados.
                dj = u if i!=2 else u-m
                dk = v if i==0 else v-m
                # Últimos índices fijos donde la celda vecina sigue ocupada.
                ultimos = []
                for a in (0,1):
                    indice = (S-dj-dk+a)//3
                    for g in G:
                        indice = max(indice,min(g[i]+a,g[j]-dj,g[k]-dk))
                    ultimos.append(indice)
                if ultimos[0]==ultimos[1]:
                    continue
                t = ultimos[1]
                assert t==ultimos[0]+1
                g = [0]*3
                g[i],g[j],g[k] = t-1,t+dj,t+dk
                assert sum(g)<=S or any(menor(g,r) for r in G)
                siguiente = list(g)
                siguiente[i] += 1
                assert sum(siguiente)>S and not any(menor(siguiente,r) for r in G)
                yield i,tuple(g),u==v


def verificar(T,G,pesos,S):
    m,n = len(pesos),sum(pesos)
    b = [0]
    for a in pesos:
        b.append(b[-1]+a)

    def punto(i):
        q,r = divmod(i,m)
        return q*n+b[r]

    def proyectar(x,y,z):
        return z-y,x+n-z,y-x

    triangulos = Counter()
    pares = Counter()
    fusiones = Counter()
    perfil = Counter()
    ocupados = set()
    vertices = set()
    prohibidos = set()

    def pieza(P):
        minimo = [min(q) for q in zip(*P)]
        tope = [max(q) for q in zip(*P)]
        M = n-sum(minimo)
        d = [M-u+l for l,u in zip(minimo,tope)]
        assert min(minimo)>=0 and min(d)>=0 and max(d)<M and sum(d)<=M
        perfil[M] += 1
        perfil.subtract(d)
        for i in R:
            j,k = (i+1)%3,(i+2)%3
            for v in [tope[i],minimo[i]]:
                u1 = max(minimo[j],n-v-tope[k])
                u2 = min(tope[j],n-v-minimo[k])
                for u in range(u1,u2+1):
                    q = [0]*3
                    q[i],q[j],q[k] = v,u,n-u-v
                    q = tuple(q)
                    if u==u1 or u==u2:
                        assert q in P
                        vertices.add(q)
                    elif v==tope[i]:
                        prohibidos.add(q)
        for x in range(minimo[0],tope[0]):
            for y in range(minimo[1],tope[1]):
                for z in [n-x-y-1,n-x-y-2]:
                    if minimo[2]<=z<tope[2]:
                        assert (x,y,z) not in ocupados
                        ocupados.add((x,y,z))

    for i,g,mitad in cortes(m,G,S):
        j,k = (i+1)%3,(i+2)%3
        p,q = g[j]%m,g[k]%m
        assert (p==q)==mitad
        if mitad:
            triangulos[p] += 1
        else:
            pares[tuple(sorted((p,q)))] += 1
        if g in G:
            assert not mitad
            fusiones[g,i] += 1
            continue
        P = set()
        for u,v in product((0,1),repeat=2):
            h = list(g)
            h[i] += 1
            h[j] += u
            h[k] += v
            x,y,z = map(punto,h)
            if x<=y<=z<=x+n:
                P.add(proyectar(x,y,z))
        assert len(P)==4-int(mitad)
        pieza(P)
    assert triangulos==Counter(range(m))
    assert pares==Counter(combinations(range(m),2))
    assert fusiones==Counter(product(G,R))
    for g in G:
        caja = [[punto(v),punto(v+1)] for v in g]
        P = {proyectar(*q) for q in product(*caja)}
        pieza(P)
    assert not (vertices & prohibidos)
    assert len(ocupados)==n*n
    del perfil[0]
    esperado = Counter(pesos)
    lineas = list(T)
    ordinarias = set(combinations(range(m),2))
    for L in T:
        for par in combinations(L,2):
            ordinarias.remove(par)
    lineas.extend(ordinarias)
    for L in lineas:
        a = [pesos[p] for p in L]
        esperado[sum(a)] += 1
        esperado.subtract(a)
    assert perfil==esperado
    sitios = [v for v in vertices if min(v)>0]
    K = 1-m+sum(len(L)-1 for L in lineas)
    assert len(sitios)==K
    # Sumar los divisores por columnas.
    altura = [[0]*(n+1) for _ in range(n+1)]
    for x,y,z in sitios:
        altura[x][y] = z
    incrementos = [0]*(n+1)
    for x in range(n-1,0,-1):
        for y in range(n-1,0,-1):
            z = altura[x][y] = max(altura[x][y],altura[x+1][y],altura[x][y+1])
            if z:
                incrementos[x+y-2] += 1
                incrementos[x+y+z-2] -= 1
    num = [0]*(n+1)
    num[0],num[-1] = 1,-K
    for i,c in esperado.items():
        num[n-i] -= c
    assert all(num[i]==incrementos[i]-2*incrementos[i-1]+incrementos[i-2] for i in range(n+1))
    return K


def pruebas():
    rng = Random(101)
    ensayos = K = 0
    for m,control in finito():
        for T,G,H in control:
            if m==3 and T:
                continue
            for t,L in enumerate((G,H)):
                P = [1]*m if not t else [rng.randint(1,4) for _ in range(m)]
                J = tuple(giro(m,a,3*t-1) for a in L)
                S = min(map(sum,J),default=0)-(1 if not t else 5*m)
                K += verificar(T,J,P,S)
                ensayos += 1
    print('Particiones pequeñas',ensayos,'sitios',K)



def capas():
    ensayos = K = ternas = 0
    for m in list(range(4,25))+[27,30,36,42,48]:
        for s in [0,1]:
            T = [L for L in combinations(range(m),3) if sum(L)%m==s]
            d = sum(3*i%m==s for i in range(m))
            assert len(T)*6==m*m-3*m+2*d
            assert 3*len(T)+m-d==m*(m-1)//2
            G = [giro(m,L,(s-sum(L))//m) for L in T]
            assert all(sum(a)==s for a in G)
            P = [1+(2*i+m+s)%5 for i in range(m)]
            K += verificar(T,G,P,s-1)
            ensayos += 1
            ternas += len(T)
    print('Capas',ensayos,'ternas',ternas,'sitios',K)



def ejemplos():
    A,B,C = [(0,1,2),(0,3,4),(0,5,6)]
    assert all(directo(7,t) is not None for t in combinations((A,B,C),2))
    assert caminos(7,(A,B,C)) is None
    assert [costo(7,A,B),costo(7,B,C),costo(7,C,A)]==[-1,-1,1]
    G = [(-2,0,1),(-3,-1,5),(-5,2,3),(-4,1,4),(-2,-1,3),(-3,1,2)]
    assert all(incomp(a,b) for a,b in combinations(G,2))
    T = [tuple(sorted(i%9 for i in g)) for g in G]
    u = Counter(i for t in T[:3] for i in t)
    v = Counter(i for t in T[3:] for i in t)
    assert u==Counter(range(9)) and u-v==Counter([0]) and v-u==Counter([1])
    K = verificar(T,G,[2,3,6,7,8,2,3,4,2],-9)
    print('Ciclo negativo en siete puntos y ejemplo sin etiquetas de suma cero. Sitios',K)


if __name__=='__main__':
    pruebas()
    capas()
    ejemplos()
