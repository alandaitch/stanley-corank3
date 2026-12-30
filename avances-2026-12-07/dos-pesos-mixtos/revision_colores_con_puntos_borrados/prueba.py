"""Colores con puntos borrados. Comprobaciones de la revisión independiente."""
from collections import Counter
from math import isqrt
from itertools import combinations
from random import Random

def bits(m):
    while m:
        y = m & -m
        yield y
        m ^= y

def plano(q):
    """Rectas afines y direcciones. Para q=4,8 se reduce módulo x²+x+1 o x³+x+1."""
    def evalua(x,m,b):
        if q not in (4,8):
            return (x*m+b)%q
        while x:
            if x&1:
                b ^= m
            x >>= 1
            m <<= 1
            if m >= q:
                m ^= q+3
        return b
    n = q*q+q+1
    E = (1<<n)-1
    inf = ((1<<(q+1))-1)<<(q*q)
    L = [inf]
    for m in range(q+1):
        for b in range(q):
            k = 1<<(q*q+m)
            for x in range(q):
                k |= 1 << (x*q+evalua(x,m,b) if m<q else b*q+x)
            L.append(k)
    assert len(L)==n and len(set(L))==n
    assert all(r.bit_count()==q+1 and not (r&~E) for r in L)
    assert all((r&t).bit_count()==1 for r,t in combinations(L,2))
    assert all(sum(bool(p&r) for r in L)==q+1 for p in bits(E))
    return E,L

def aritmetica():
    for q in range(3,101):
        n = q*q-q+4
        res = []
        for i in range(q+1):
            for j in range(i,q+1):
                lo = max((n+2)//3,n-2*i*j)
                hi = min((q-1)**2,(q-i)*(q-j)+q-1)
                for a in range(lo,hi+1):
                    res.append((a,i,j))
        assert res==([(8,3,3)] if q==5 else [])
        if q<=6:
            print("pares de haces",q,res)

def pintar(E,L,abc):
    a,b,c = abc
    assert a and b and c and not ((a&b)|(a&c)|(b&c))
    assert all(not (r&a and r&b and r&c) for r in L)
    # Devuelve una extensión si se tiene una de las dos formas.
    for x,y,z in ((a,b,c),(b,c,a),(c,a,b)):
        if x.bit_count()==1:
            h = {x:x,y:y,z:z}
            for r in L:
                if r&x:
                    h[y if r&y else z] |= r^x
            return [h[t] for t in abc]
        for r in L:
            if not ((y|z)&~r):
                h = {x:E^r,y:y,z:r^y}
                return [h[t] for t in abc]
    return None

def exhaustivo(q,E,L):
    """Un representante por permutación de colores, sin permutar los puntos."""
    rmax = 2*q-2
    c = Counter()
    malos = Counter()
    def paso(k,omitidos,partes):
        if k==E.bit_length():
            if len(partes)==3:
                c[omitidos]+=1
                h = pintar(E,L,partes)
                if h is None:
                    malos[omitidos]+=1
                    assert omitidos>2*q-3
                else:
                    assert all(not (a&~b) for a,b in zip(partes,h))
                    assert h[0]|h[1]|h[2]==E
                    assert all(sum(bool(r&a) for a in h)<=2 for r in L)
            return
        p = 1<<k
        if omitidos<rmax:
            paso(k+1,omitidos+1,partes)
        for i in range(min(3,len(partes)+1)):
            h = partes[:]
            if i==len(partes):
                h.append(p)
            else:
                h[i] |= p
            if len(h)<3 or all(not all(a&r for a in h) for r in L if p&r):
                paso(k+1,omitidos,h)
    paso(0,0,[])
    print("exhaustivo",q,[c[i] for i in range(rmax+1)],"sin forma",sorted(malos.items()))
    if q==3:
        assert malos[rmax]>0

def triangulos(q,E,L):
    """Para cada triángulo seleccionado se ensayan los tres colores en cada punto borrado."""
    rng = Random(538+q)
    por = {p:[r for r in L if p&r] for p in bits(E)}
    def union(p,x):
        r, = [r for r in por[p] if r&x]
        return r
    veces = 0
    puntos = list(bits(E))
    for _ in range(60):
        u,v = rng.sample(puntos,2)
        r = union(u,v)
        w = rng.choice(list(bits(E^r)))
        t = union(u,w)
        s = union(v,w)
        clases = [E^(r|t|s),(r^u^v)|w,u|v]
        assert pintar(E,L,clases) is None
        omitidos = E^clases[0]^clases[1]^clases[2]
        assert omitidos.bit_count()==2*q-2
        for p in bits(omitidos):
            for i in range(3):
                h = clases[:]
                h[i] |= p
                assert any(all(a&r for a in h) for r in por[p])
                veces+=1
    return veces

def frontera(q,E,L):
    """Se prueban todas las excepciones con 2q-2 borrados, sin identificar por automorfismos."""
    n = q*q-q+3
    une = {(x,y):r for r in L for x in bits(r) for y in bits(r) if x!=y}
    tri = set()
    for u,v in combinations(bits(E),2):
        r = une[u,v]
        for w in bits(E^r):
            a = E & ~(r|une[u,w]|une[v,w])
            b = (r^u^v)|w
            tri.add((a,b,u|v))
    res = set()
    for c in range(2,n//3+1):
        for cc in combinations(bits(E),c):
            C = sum(cc)
            elimina = {}
            for p in bits(E^C):
                e = 0
                for x in cc:
                    e |= une[x,p]
                elimina[p] = e
            for b in range(c,(n-c)//2+1):
                a = n-c-b
                def probar(B,otros,t,resto):
                    if resto.bit_count()<a:
                        return
                    if t>0:
                        while otros.bit_count()>=t:
                            x = otros&-otros
                            otros ^= x
                            probar(B|x,otros,t-1,resto&~elimina[x])
                        return
                    if any(not ((B|C)&~r) for r in L):
                        return
                    for aa in combinations(bits(resto),a):
                        A = sum(aa)
                        if pintar(E,L,(A,B,C)) is None:
                            res.add((A,B,C))
                probar(0,E^C,b,E^C)
    assert res==tri
    print("frontera",q,"triángulos con lado elegido",len(tri))

def aritmetica_frontera():
    for q in range(3,10):
        n = q*q-q+3
        datos = []
        for a in range((n+2)//3,(q-1)**2+1):
            # n > a+3(q-√a)², sin flotantes
            assert (3*q*q+4*a-n)**2 < 36*a*q*q
            for b in range((n-a+1)//2,a+1):
                c = n-a-b
                if c<2:
                    continue
                for i in range(1,q):
                    for j in range(i,q):
                        if b<=i*j and a-(q-i)*(q-j)<=q-1:
                            datos.append((a,b,c,i,j))
        for a,b,c,i,j in datos:
            assert (q-i)*(q-j)==a-q+1
        print("alternativa sin B",q,datos)
        if q<=8:
            valores = sorted((20*((n-a+1)//2)-30*(q*q+a)+isqrt(3600*q*q*a),a)
                             for a in range((n+2)//3,(q-1)**2+1))
            assert valores[0][0]<valores[1][0]
            assert valores[0]==([11,6,18,3,6,26][q-3],(n+2)//3)
            print("piso de diez veces el mínimo, argumento",q,valores[0])

def prueba_arbol(q,E,L,semilla):
    """Árbol abstracto por eliminación de un punto y partición de sus haces."""
    rng = Random(semilla)
    nodos = []
    cuenta = Counter()
    def paso(S):
        if not S:
            return None
        p = rng.choice(list(bits(S)))
        rayos = [r & (S^p) for r in L if r&p and r&(S^p)]
        rng.shuffle(rayos)
        def haz(sectores,primero):
            if len(sectores)<2:
                return None
            corte = rng.randrange(1,len(sectores)) if semilla else 1
            iz,de = sectores[:corte],sectores[corte:]
            a,b = sum(iz),sum(de)
            hijos = (paso(S^p) if primero else None,haz(de,False),haz(iz,False))
            indice = len(nodos)
            nodos.append((p|a|b,(p,a,b),hijos))
            return indice
        return haz(rayos,True)
    raiz = paso(E)
    assert len(nodos)==q**3 and raiz==len(nodos)-1
    for S,col,hijos in nodos:
        assert S==sum(col)
        assert all(not all(r&x for x in col) for r in L)
        d = (E^S).bit_count()
        if d<=2*q-3:
            assert pintar(E,L,col) is not None
        if d<q:
            assert min((x|y).bit_count() for x,y in combinations(col,2))>=q+1-d
        for h,x in zip(hijos,col):
            cuenta[x]-=1
            if h is None:
                assert (E^(S^x)).bit_count()>q
                cuenta[S^x]+=1
            else:
                assert nodos[h][0]==S^x
    # Balance por subconjuntos, OS (5).
    for r in L:
        cuenta[r]-=1
    for p in bits(E):
        cuenta[p]+=q
    assert not any(cuenta.values())
    total = [0,0,0]
    for r in L:
        U = E^r
        z = []
        t = 0
        for S,col,hijos in nodos:
            if U&~S:
                continue
            X = S&r
            n = sum(bool(U&x) for x in col)
            total[n-1]+=1
            quedan = [nodos[h][0]&r for h in hijos if h is not None and not (U&~nodos[h][0])]
            if n==3:
                z.append(X)
                assert not quedan
            elif n==2:
                p, = [x for x in col if not U&x]
                assert p.bit_count()==1
                assert quedan==[X^p] or (X==p and not quedan)
                assert all(sum(bool(x&l&U) for x in col)==1 for l in L if p&l and l!=r)
                t+=1
            else:
                assert U in col
                assert sorted(quedan)==sorted(x for x in col if x!=U)
        assert len(z)==1 and t+z[0].bit_count()==q+1
    return total

if __name__=="__main__":
    aritmetica()
    aritmetica_frontera()
    for q in (2,3,4,5,7,8,11):
        E,L=plano(q)
        if q<=3:
            exhaustivo(q,E,L)
        if q in (3,4):
            frontera(q,E,L)
        if q>=3:
            n = triangulos(q,E,L)
            tipos = [prueba_arbol(q,E,L,s) for s in (0,7,21)]
            print("orden",q,"intentos de inserción fallidos",n,"nodos por árbol",q**3,
                  "tipos sobre exteriores",tipos)
