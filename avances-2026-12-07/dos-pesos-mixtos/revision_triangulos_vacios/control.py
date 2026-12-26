"""Control autónomo por contactos discretos y por traslaciones."""
from functools import lru_cache
from itertools import combinations, product


def nivel(n):
    return [(x,y,n-x-y) for x in range(n+1) for y in range(n-x+1)]


def domina(v,b):
    return all(x>=y for x,y in zip(v,b))


def triangulos(n,S):
    V = tuple(v for v in nivel(n) if 0 in v or v in S)
    C = {b:n-s for s in range(1,n) for b in nivel(s)
         if not any(all(x>y for x,y in zip(v,b)) for v in S)}
    contactos = {b:{v for v in V if domina(v,b)} for b in C}
    # Todas las cadenas de conjuntos conexos, identificadas sin orden.
    estado = set()
    salidas = set()
    total = 0

    def agregar(T,disponibles,masa):
        nonlocal total
        if T in estado:
            return
        estado.add(T)
        if masa == n:
            if all(any(b[i]==0 for b in T) for i in range(3)):
                salidas.add(tuple(sorted(C[b] for b in T)))
                total += 1
            return
        for b,g in C.items():
            if b not in T and g+masa<=n and contactos[b]&disponibles:
                agregar(T|{b},disponibles|contactos[b],masa+g)
    for b,g in C.items():
        agregar(frozenset([b]),contactos[b],g)

    @lru_cache(None)
    def caminos(v,i):
        if v[i]==0:
            return {()}
        r = set()
        for u in V:
            g = v[i]-u[i]
            if g <= 0 or any(u[k]<v[k] for k in range(3) if k!=i):
                continue
            b = tuple(x-g*(k==i) for k,x in enumerate(v))
            if b in C:
                r.update((g,)+l for l in caminos(u,i))
        return r

    brazos = set()
    for centro in (*V,*C):
        elecciones = [set().union(*(caminos(v,i) for v in V
                               if v[i]==centro[i] and domina(v,centro))) for i in range(3)]
        base = (C[centro],) if centro in C else ()
        for a,b,c in product(*elecciones):
            if len(base+a+b+c)>1:
                brazos.add(tuple(sorted(base+a+b+c)))
    assert salidas==brazos
    return total,sorted(salidas)


@lru_cache(None)
def caja(v):
    return frozenset(product(*(range(x) for x in v)))


def numerador(S,N):
    D = set().union(*(caja(v) for v in S))
    B = [0]*(N+1)
    for b in D:
        z = sum(b)
        for i,x in enumerate((1,-3,3,-1)):
            B[z+i] += x
    return tuple(B)


def objetivo(n,B,G,f):
    q = [0]*f+list(B)
    q[0] += 1
    q[f] -= 1
    for h in G:
        q[n-h] -= 1
        q[n+f-h] += 1
    q[n] += len(G)-1
    q[n+f] -= len(G)-1
    return tuple(q)


def verificar(n,S,G,base):
    # Éxito si se encuentra una única elección de traslaciones para todos los f.
    B = numerador(S,n)
    fmax = 3*n+1
    pruebas = [*range(2,n),fmax]
    buscado = {f:objetivo(n,B,G,f) for f in pruebas}
    for U in base.get(objetivo(n,B,G,1),()):
        assert len(U)==len(S)+len(G)-1
        posibles = []
        for v in U:
            antes = [tuple(x-(i==j) for i,x in enumerate(v)) for j in range(3)]
            posibles.append([(w,j) for j,w in enumerate(antes) if w in S or 0 in w])
        for asignacion in product(*posibles):
            if not S.issubset(w for w,j in asignacion):
                continue
            for f in pruebas:
                W = {tuple(x+f*(i==j) for i,x in enumerate(w)) for w,j in asignacion}
                if len(W)!=len(U) or numerador(W,n+f)!=buscado[f]:
                    break
            else:
                return int(any(0 in v for v,j in asignacion))
    raise AssertionError((S,G))


def principal():
    for n in range(3,6):
        P = [v for v in nivel(n+1) if min(v)]
        base = {}
        for h in range(1,len(P)+1):
            for U in combinations(P,h):
                base.setdefault(numerador(U,n+1),[]).append(U)
        I = [v for v in nivel(n) if min(v)]
        casos = total = borde = 0
        for h in range(1,len(I)+1):
            for posiciones in combinations(I,h):
                S = set(posiciones)
                z,G = triangulos(n,S)
                casos += len(G)
                total += z
                for g in G:
                    borde += verificar(n,S,g,base)
        print('masa',n,'conjuntos de sitios',2**len(I)-1,'familias',total,
              'perfiles con traslación simultánea',casos,'elecciones con borde',borde)


if __name__=='__main__':
    principal()
