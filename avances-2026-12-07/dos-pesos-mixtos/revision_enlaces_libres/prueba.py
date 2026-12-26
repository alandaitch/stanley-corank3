"""Control de Enlaces libres. Enteros en la red representan medias unidades."""
from itertools import product, permutations
from collections import Counter

ports = ((0, 1), (1, 2), (2, 0))
def norm(x):
    return sum(t*t for t in x)

def comp(s, k):
    if k == 1:
        yield (s,)
        return
    for a in range(s+1):
        for rest in comp(s-a, k-1):
            yield (a,) + rest

def masses(M):
    # Para cuatro entradas de suma fija las tres desigualdades son suficientes.
    bounds = sorted(M)
    for mu in comp(sum(M), 4):
        x = sorted(mu)
        if x[0] >= bounds[0] and sum(x[:2]) >= sum(bounds[:2]) and x[3] <= bounds[3]:
            yield mu

def masks(pairs, count):
    edge = tuple((1<<u)|(1<<v) for u,v in pairs)
    ext = tuple((1<<u)|(1<<v) for u,v in ports)
    return [(tuple(i for i in range(count) if (1<<i)&mask),
             tuple(j for j,e in enumerate(edge) if e&mask==e),
             tuple(t for t,p in enumerate(ext) if p&mask==p))
            for mask in range(1,1<<count)]

def testcuts(M,x,n,subsets):
    assert sum(M)-sum(x)==n
    tight = []
    for V,E,C in subsets:
        slack = sum(M[i] for i in V)-sum(x[j] for j in E)-(n if C else 0)
        if slack<0:
            return None
        if slack==0:
            tight.append((V,E,C))
    return tight

def assignment(M,pairs,x,n,port):
    # Búsqueda por profundidad de los envíos enteros, sin usar los cortes.
    # Se puede repartir ahorrando al último la oferta exterior.
    edges = sorted(zip(pairs,x), key=lambda z: -sum(i not in port for i in z[0]))
    rem = list(M)
    available = [0]*len(M)
    for (i,j),a in edges:
        available[i] += a
        available[j] += a
    for i in port:
        available[i] += n
    def visit(k):
        if any(a>b for a,b in zip(rem,available)):
            return False
        if k == len(edges):
            assert sum(rem)==n and sum(rem[i] for i in port)==n
            return True
        (i,j),a = edges[k]
        available[i]-=a
        available[j]-=a
        for z in range(max(0,a-rem[j]), min(a,rem[i])+1):
            rem[i]-=z
            rem[j]-=a-z
            if visit(k+1):
                return True
            rem[i]+=z
            rem[j]+=a-z
        available[i]+=a
        available[j]+=a
        return False
    return visit(0)

def triangle():
    # Triángulo, una paralela, una hoja interior de cancelación.
    pairs = ports+((0,1),(0,3))
    cuts = masks(pairs,4)
    count = Counter()
    for a,b,c,t in ((2,2,2,0),(2,2,2,2),(2,2,4,2),(2,4,4,4),(2,4,2,0)):
        n = a+b+c
        M = (a+b,b+c,c+a,t)
        d = (b,c,a,0)
        assert norm(M)-norm(d)-t*t==n*n
        hit = set()
        for mu in masses(M):
            if min(mu[0],mu[3]) < t:
                continue
            for x in comp(n,4):
                if any(z > min(mu[i],mu[j]) for z,(i,j) in zip(x,pairs)):
                    continue
                count['ensayos']+=1
                ok = testcuts(mu,x+(t,),n,cuts) is not None
                if ok or count['ensayos']%131==0:
                    assert ok==all(assignment(mu,pairs,x+(t,),n,P) for P in ports)
                    count['envios']+=1
                if not ok:
                    continue
                count['factibles']+=1
                count['fraccionarios']+=int(any(z%2 for z in x+mu))
                deficit = 2*(norm(d)-sum(i*j for i,j in zip(x,d)))
                y = norm(tuple(i-j for i,j in zip(x,d)))
                z = norm(tuple(i-j for i,j in zip(sorted(mu),sorted(M))))
                assert deficit>=y+norm(M)-norm(mu)>=y+z
                if deficit <= 0:
                    assert x==d and sorted(mu)==sorted(M)
                    hit.add(mu)
                    count['igualdades']+=1
        assert hit=={M}
    print('Triángulos', sorted(count.items()))

def insertion():
    # La marca 3+i subdivide la arista i del triángulo.
    old = tuple(pair for i,(u,v) in enumerate(ports)
                for pair in ((u,3+i),(3+i,v)))
    pairs = old+((3,4),(4,5),(5,3))
    cuts = masks(pairs,6)
    count = Counter()
    for a,b,c,f in product((2,4,6),(2,4,6),(2,4,6),(2,4,6,8)):
        M = (a+b,b+c,c+a,b+f,c+f,a+f)
        n = a+b+c+f
        D = (b,b,c,c,a,a)
        for x in comp(2*f,3):
            if any(z>min(M[u],M[v]) for z,(u,v) in zip(x,pairs[6:])):
                continue
            count['ensayos']+=1
            tight = testcuts(M,D+x,n,cuts)
            if count['ensayos']%11==0:
                assert (tight is not None)==all(assignment(M,pairs,D+x,n,P) for P in ports)
                count['envios']+=1
            if tight is None:
                continue
            assert norm(x)<=2*f*f
            supp = tuple(i+6 for i,a0 in enumerate(x) if a0)
            assert len(supp)>=2
            count['soporte'+str(len(supp))]+=1
            if len(supp)==2:
                assert sorted(x)==[0,f,f]
                for i,j in permutations(supp):
                    assert any(i in E and j not in E and C for _,E,C in tight)
                    count['separaciones']+=1
    print('Inserciones',sorted(count.items()))

def fan():
    # Control abstracto del lema de soporte sin imponer una geometría antigua.
    count = Counter()
    for s in range(3,8):
        center = {0}
        leaves = set(range(1,s+1))
        arcs = (center|{1}, leaves, center|{s})
        # El grafo es una rueda abierta sobre el camino de las marcas.
        # Las salidas de los extremos se repiten en dos arcos vecinos.
        spokes = tuple((0,i) for i in range(1,s+1))
        links = tuple((i,i+1) for i in range(1,s))
        for f in (1,2,3):
            w = tuple(1+(i+f)%3 for i in range(1,s+1))
            n = sum(w)
            full = set(range(s+1))
            M = (n,) + tuple(z+f for z in w)
            tight = [[] for _ in arcs]
            for mask in range(1<<(s+1)):
                U = {i for i in full if (1<<i)&mask}
                W = sum(M[i] for i in U)
                W -= sum(z for (i,j),z in zip(spokes,w) if {i,j}<=U)
                W -= f*sum({i,j}<=U for i,j in links)
                for color,A in enumerate(arcs):
                    h = W-(n+f)*(A<=U)
                    assert h>=0
                    if h==0:
                        tight[color].append(U)
            count['ejemplos']+=1
            for e in links:
                common = full.copy()
                for family in tight:
                    U = set.intersection(*(V for V in family if set(e)<=V))
                    assert U in family
                    common &= U
                assert [l for l in links if set(l)<=common]==[e]
                count['aislados']+=1
    print('Abanicos',sorted(count.items()))

if __name__=='__main__':
    triangle()
    insertion()
    fan()
