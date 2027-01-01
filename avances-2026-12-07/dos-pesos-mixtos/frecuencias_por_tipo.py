"""Frecuencias por tipo. Construcción y ensayos de FPTX1 a FPTX4. Python 3.12."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from random import Random


def pareja(i,j):
    return (i,j) if i<=j else (j,i)


def grados(b,i):
    return sum(t*((i==j)+(i==k)) for (j,k),t in b.items())


def admisible(n,B):
    if not all(isinstance(t,int) and t>=1 for t in n):
        return False
    acumulado = Counter()
    for b in B:
        for (i,j),t in b.items():
            if not (0<=i<=j<len(n) and isinstance(t,int) and t>=0):
                return False
            acumulado[i,j] += t
        if any(grados(b,i)>n[i] for i in range(len(n))):
            return False
    for (i,j),t in acumulado.items():
        if t>(n[i]*n[j] if i!=j else n[i]*(n[i]-1)//2):
            return False
    return True


def redondear(x,d,r):
    """x almacena numeradores con denominador d. Columnas desde r."""
    y = x.copy()
    grafo = defaultdict(set)
    for (h,c),v in x.items():
        assert h<r<=c and 0<v<=d
        if v<d:
            grafo[h].add(c)
            grafo[c].add(h)

    def ruta():
        u = next(iter(grafo))
        camino = [u,next(iter(grafo[u]))]
        for _ in range(2):
            while len(grafo[camino[-1]])>=2:
                w = next(j for j in grafo[camino[-1]] if j!=camino[-2])
                if w in camino:
                    return camino[camino.index(w):]+[w]
                camino.append(w)
            camino.reverse()
        return camino

    while grafo:
        camino = ruta()
        pasos = [(pareja(i,j),(-1)**k)
                 for k,(i,j) in enumerate(zip(camino,camino[1:]))]
        delta = min(d-y[e] if s==1 else y[e] for e,s in pasos)
        for e,s in pasos:
            y[e] += s*delta
            if y[e] in (0,d):
                for i,j in (e,e[::-1]):
                    grafo[i].remove(j)
                    if not grafo[i]:
                        del grafo[i]
    antes,despues = Counter(),Counter()
    for e,v in x.items():
        for z in e:
            antes[z] += v
            despues[z] += y[e]
    for z,v in antes.items():
        assert v//d*d<=despues[z]<=((v+d-1)//d)*d
    return [(h,c-r) for (h,c),v in y.items() if v==d]


def separar(n,B):
    """Devuelve el tipo original de cada punto y una lista de emparejamientos."""
    if not admisible(n,B):
        raise ValueError('No se satisfacen las desigualdades de FPTX1')
    r = len(B)
    tamanos = list(n)
    tipo = list(range(len(n)))
    F = [Counter(b) for b in B]
    for i in range(len(n)):
        while tamanos[i]>1:
            x = {}
            for h,b in enumerate(F):
                for (j,k),t in b.items():
                    if t and i in (j,k):
                        x[h,r+j+k-i] = t*(1+(j==k))
            p = len(tipo)
            for h,j in redondear(x,tamanos[i],r):
                F[h][pareja(i,j)] -= 1
                F[h][j,p] += 1
            tipo.append(i)
            tamanos.append(1)
            tamanos[i] -= 1
    usados = set()
    salida = []
    assert [tipo.count(i) for i in range(len(n))]==list(n)
    for f,b in zip(F,B):
        M = sorted(e for e,t in f.items() if t)
        assert len({v for e in M for v in e})==2*len(M)
        assert usados.isdisjoint(M)
        usados.update(M)
        assert Counter(pareja(tipo[u],tipo[v]) for u,v in M)==Counter(b)
        salida.append(M)
    return tipo,salida


def completa(n):
    r = sum(n)-1
    if r<3 or r%2==0 or min(n)<1:
        raise ValueError('Tamaños no válidos')
    b = {}
    for i,j in combinations_with_replacement(range(len(n)),2):
        total = n[i]*n[j] if i!=j else n[i]*(n[i]-1)//2
        b[i,j],resto = divmod(total,r)
        if resto:
            return None
    return b


def clases(a,u):
    assert a>=1 and u>=max(2,a)
    r = 2**(u*2**a)-1
    n = [r//(2**(u*2**i)+1)*2**(u*2**i-(a-i)) for i in range(a)]
    return n+[r+1-sum(n)]


def control():
    rng = Random(7941)
    casos = 0
    aristas = 0
    for m in range(3,19):
        for _ in range(40):
            tipo = list(range(rng.randint(1,m)))
            tipo += rng.choices(tipo,k=m-len(tipo))
            n = [tipo.count(i) for i in range(max(tipo)+1)]
            usados = set()
            B = []
            for h in range(rng.randrange(1,2*m)):
                fila = Counter()
                orden = rng.sample(range(m),m)
                for x,y in zip(orden[::2],orden[1::2]):
                    if pareja(x,y) not in usados and rng.randrange(5):
                        usados.add(pareja(x,y))
                        fila[pareja(tipo[x],tipo[y])] += 1
                B.append(fila)
            _,F = separar(n,B)
            assert sum(map(len,F))==len(usados)
            casos += 1
            aristas += len(usados)
    print('Ensayos parciales',casos,'parejas',aristas)
    for n in [[1,3],[6,10],[15,21],[28,36]]:
        r = sum(n)-1
        b = completa(n)
        assert b is not None
        _,F = separar(n,[b]*r)
        assert all(len(f)==(r+1)//2 for f in F)
        print('Completa',n,'centros',r,'frecuencias',sorted(b.items()))
    assert completa([2,4]) is None
    assert not admisible([3],[{(0,0):2}])
    assert not admisible([3],[{(0,0):1}]*4)
    assert not admisible([2,2],[{(0,1):1}]*5)
    casos = 0
    for a in range(1,9):
        for u in range(max(2,a),max(2,a)+10):
            n = clases(a,u)
            assert min(n)>=2 and sum(n)==1<<(u*2**a)
            assert completa(n) is not None
            casos += 1
    print('Etapas de Steiner',casos,'clases de 2 a 9')
    print('Ejemplo de tres clases',clases(2,2))


if __name__=='__main__':
    control()
