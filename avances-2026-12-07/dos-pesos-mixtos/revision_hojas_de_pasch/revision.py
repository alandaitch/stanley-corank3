"""HDPX1 y HDPX2. Comparación independiente por intervalos y proyecciones."""
from collections import Counter, namedtuple
from itertools import combinations, permutations, product

Pieza = namedtuple('Pieza','pesos largas listas sitios')


def cortes(pesos, lista):
    C = [0]
    for p in lista:
        C.append(C[-1]+pesos[p])
    return C


def traslada(p, i, t):
    return tuple(v+t*(k==i) for k,v in enumerate(p))


def divisores(sitios):
    d = set()
    for v in sitios:
        d.update(product(*(range(t) for t in v)))
    return d


def comprobar(Q):
    a = Q.pesos
    n = sum(a.values())
    assert all(sum(v)==n and min(v)>0 for v in Q.sitios)
    for i,lista in enumerate(Q.listas):
        assert sorted(lista)==sorted(a)
        j,k = (i+1)%3,(i+2)%3
        C = cortes(a,lista)
        for v in Q.sitios:
            assert any(v[j] <= t and v[k] <= n-t for t in C)
    # Fórmula de Alturas por intervalos, §2. Se usa el orden de las etiquetas.
    L = sorted(a)
    S = cortes(a,L)
    rectas = {}
    for linea in Q.largas:
        for p,q in combinations(sorted(linea),2):
            assert (p,q) not in rectas
            rectas[p,q] = linea
    esperado = Counter()
    for i,j in combinations(range(len(L)),2):
        p,q = L[i],L[j]
        recta = rectas.get((p,q),())
        h = sum(a[r] for r in L[i+1:j] if r not in recta)
        for x,y,z in product(range(2),repeat=3):
            grado = S[i]+n-S[j+1]+a[p]*x+a[q]*y+h*z
            esperado[grado] += (-1)**(x+y+z)
    D = divisores(Q.sitios)
    for g,m in Counter(map(sum,D)).items():
        for j,t in enumerate((1,-3,3,-1)):
            esperado[g+j] -= m*t
    assert not any(esperado.values())
    return D


PASCH = {frozenset(t) for t in [(0,1,2),(0,3,4),(1,3,5),(2,4,5)]}
AUT = [p for p in permutations(range(6))
       if all(frozenset(p[i] for i in l) in PASCH for l in PASCH)]
assert len(AUT)==24


def pasch(b, valores):
    a = {b+i:t for i,t in enumerate(valores)}
    perm = next(p for p in AUT if valores[p[4]]==min(valores) and valores[p[3]]<=valores[p[2]])
    orden = [b+perm[i] for i in (0,1,2,4,3,5)]
    S = cortes(a,orden)
    lineas = [{b+i for i in l} for l in PASCH]
    sitios = set()
    for i,j in combinations(range(6),2):
        p,q = orden[i],orden[j]
        recta = next((l for l in lineas if {p,q}<=l),())
        h = sum(a[r] for r in orden[i+1:j] if r not in recta)
        if h and h==S[j]-S[i+1]:
            sitios.add((S[i+1],h,S[-1]-S[j]))
    return Pieza(a,lineas,[orden,orden[::-1],orden],sitios)


def recta(b,m):
    L = list(range(b,b+m))
    return Pieza({x:1+x%2 for x in L},[set(L)] if m>=3 else [],[L,L[::-1],L],set())


def unir(hijos,T):
    a = {p:t for h in hijos for p,t in h.pesos.items()}
    L = [l for h in hijos for l in h.largas]
    F = [h.listas[i] for i,h in enumerate(hijos)]
    C = [cortes(a,f) for f in F]
    W = [c[-1] for c in C]
    n = sum(W)
    I = range(3)
    O = [hijos[i-1].listas[i]+hijos[i].listas[i]+hijos[(i+1)%3].listas[i] for i in I]
    for t in T:
        L.append({F[i][t[i]] for i in I})

    def proyectar(z):
        u = [C[i][z[i]] for i in I]
        return tuple(W[(i+1)%3]-u[(i+1)%3]+u[i-1] for i in I)

    G0 = set()
    for i in I:
        j,k = (i+1)%3,(i+2)%3
        for b,c in product(range(len(F[j])),range(len(F[k]))):
            # En la columna del par (b,c), ubicar la última celda ocupada.
            alto = max([t[i]+1 for t in T if t[j]>=b and t[k]>=c]+[0])
            for s,r in product((0,1),repeat=2):
                z = [0]*3
                z[i],z[j],z[k] = alto,b+s,c+r
                v = proyectar(z)
                if min(v)>0:
                    G0.add(v)
    for t in T:
        G0.remove(proyectar([j+1 for j in t]))
    for i in I:
        j,k = (i+1)%3,(i+2)%3
        assert all(v[i]<=n-W[i] for v in G0)
        for s in C[i][1:-1]:
            v = [0]*3
            v[i],v[j],v[k] = n-W[i],s,W[i]-s
            assert tuple(v) in G0
    sitios = set(G0)
    union = divisores(G0)
    for i,h in enumerate(hijos):
        sitios.update(traslada(v,i,n-W[i]) for v in h.sitios)
        nuevo = {traslada(v,i,n-W[i]) for v in divisores(h.sitios)}
        assert not union.intersection(nuevo)
        union.update(nuevo)
    pieza = Pieza(a,L,O,sitios)
    assert comprobar(pieza) == union
    return pieza


def anticadenas():
    puntos = list(product(range(6), range(2), range(2)))
    for cantidad in range(5):
        for T in combinations(puntos,cantidad):
            if all(any(a>b for a,b in zip(u,v)) for u,v in combinations(T,2)):
                yield T


if __name__=='__main__':
    sitios = casos = 0
    for pesos in product(range(1,5),repeat=6):
        pieza = pasch(0,pesos)
        comprobar(pieza)
        sitios += len(pieza.sitios)
        casos += 1
    print('Pasch',casos,'sitios',sitios)

    hojas = [pasch(0,(1,2,3,2,1,3)),recta(10,2),recta(20,2)]
    cadenas = list(anticadenas())
    assert len(cadenas)==336
    casos = sitios = cruces = 0
    for t in range(3):
        rotadas = hojas[t:]+hojas[:t]
        for T in cadenas:
            rotacion = [p[t:]+p[:t] for p in T]
            pieza = unir(rotadas,rotacion)
            casos += 1
            sitios += len(pieza.sitios)
            cruces += len(T)
    print('Anticadenas',len(cadenas),'uniones',casos,'ternas',cruces,'sitios',sitios)

    vacia = recta(90,0)
    hijos = [pasch(10*i,(1,2,1,2,i+1,1)) for i in range(3)]
    casos = sitios = 0
    for i in range(3):
        for h in range(16):
            T = [p for p in product(range(6),repeat=3) if sum(p)==h]
            uno = unir(hijos,T)
            dos = unir([uno,recta(30,3),vacia][i:]+[uno,recta(30,3),vacia][:i],[])
            tres = unir([dos,recta(40,1),recta(50,1)],[(h,0,0)])
            casos += 1
            sitios += len(uno.sitios)+len(dos.sitios)+len(tres.sitios)
    print('Árboles',casos,'uniones',3*casos,'sitios',sitios)
