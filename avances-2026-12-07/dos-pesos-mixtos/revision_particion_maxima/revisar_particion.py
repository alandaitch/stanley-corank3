"""Control independiente con recubrimientos exactos y árboles de subconjuntos."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod


def mayoria(P):
    if not P:
        return True
    for p in P:
        if all(q==p or sum(x>y for x,y in zip(p,q))==2 for q in P):
            return all(mayoria([q for q in P if q[i]>p[i]]) for i in range(3))
    return False


def pequenas(n,maximo):
    posibles = [(x,y,n-x-y) for x in range(1,n) for y in range(1,n-x)]
    indice = {p:r for r,p in enumerate(product(range(n-2),repeat=3))}
    @lru_cache(None)
    def mascara(b,p):
        return sum(1<<indice[u] for u in product(*(range(a,c) for a,c in zip(b,p))))
    @lru_cache(None)
    def candidatas(p,ejes):
        return tuple((b,mascara(b,p)) for b in product(*ejes))
    datos = Counter()
    for h in range(1,min(maximo,len(posibles))+1):
        for P in combinations(posibles,h):
            datos['ideales'] += 1
            objetivo = 0
            opciones = {}
            for p in P:
                objetivo |= mascara((0,0,0),p)
                # Cada cara inferior positiva toca otra caja bajo su esquina máxima.
                ejes = tuple((0,)+tuple(sorted({q[i] for q in P if q!=p
                                and all(q[j]>=p[j] for j in range(3) if j!=i)})) for i in range(3))
                opciones[p] = candidatas(p,ejes)
            orden = sorted(P,key=lambda p:len(opciones[p]))
            generico = all(len(set(valores))==h for valores in zip(*P))
            if generico:
                datos['genéricos'] += 1
            def ramas(k,quedan,usadas):
                if k==h:
                    if not quedan:
                        yield tuple(usadas)
                    return
                p = orden[k]
                for b,m in opciones[p]:
                    if quedan&m==m:
                        yield from ramas(k+1,quedan^m,usadas+[(b,p)])
            num = 0
            for cajas in ramas(0,objetivo,[]):
                num += 1
                assert sum(sum(b)==0 for b,p in cajas)==1
                alternativas = []
                for b,p in cajas:
                    if generico:
                        extremo = tuple(max([0]+[q[i] for q in P if q!=p
                                and all(q[j]>p[j] for j in range(3) if j!=i)]) for i in range(3))
                        assert b==extremo
                    if sum(b):
                        padres = [(c,q,i) for c,q in cajas for i in range(3)
                                  if q[i]==b[i] and all(b[j]==c[j] for j in range(3) if j!=i)]
                        assert padres
                        alternativas.append(len(padres))
                datos['árboles recuperables'] += prod(alternativas)
            datos['particiones'] += num
            datos['admiten'] += int(num>0)
            if generico:
                assert num<=1 and bool(num)==mayoria(P)
                datos['genéricos que admiten'] += num
    print('Total',n,'máximo',maximo,dict(sorted(datos.items())))


def subconjuntos(S,k):
    for p in combinations(sorted(S),k):
        yield frozenset(p)


def espacios(S):
    lista = [p for k in range(3,len(S)) for p in subconjuntos(S,k)]
    def extender(L,inicio):
        yield tuple(L)+tuple(p for p in subconjuntos(S,2) if not any(p<=l for l in L))
        for i in range(inicio,len(lista)):
            q = lista[i]
            if all(len(q&l)<=1 for l in L):
                yield from extender(L+[q],i+1)
    yield from extender([],0)


@lru_cache(None)
def arboles(S):
    # Toda partición ternaria no ordenada una vez, orientada por mínimos crecientes.
    divisiones = [(S,(),())]
    m = min(S)
    for a in range(1,len(S)-1):
        for A in subconjuntos(S,a):
            if m not in A:
                continue
            for b in range(1,len(S)-a):
                for B in subconjuntos(S-A,b):
                    if min(S-A) not in B:
                        continue
                    T = (A,B,S-A-B)
                    for ramas in product(*(arboles(S-u) for u in T)):
                        divisiones.append((S,T,ramas))
    return tuple(divisiones)


def balance(S,L):
    D = Counter(L)
    for i in S:
        D[frozenset({i})] -= sum(i in l for l in L)-1
    return frozenset(D.items())


def registros(v,hojas,lados,internos):
    S,T,ramas = v
    if not T:
        hojas.append(S)
        return
    internos.append((S,T))
    for hijo in ramas:
        registros(hijo,hojas,lados,internos)
    lados.extend(T)


def construir(v,w,b=(0,0,0)):
    S,T,ramas = v
    if T:
        p = tuple(b[i]+sum(w[k] for k in T[i]) for i in range(3))
        yield b,p
        for i,hijo in enumerate(ramas):
            yield from construir(hijo,w,tuple(p[j] if i==j else b[j] for j in range(3)))


def geometria(cajas):
    # Compruebe el ideal por las tres caras inferiores completas de cada caja.
    for (b,p),(c,q) in combinations(cajas,2):
        if all(b[i]<q[i] and c[i]<p[i] for i in range(3)):
            return False
    # Malla comprimida para las caras inferiores completas, incluso si hay ciclos.
    for b,p in cajas:
        for i in range(3):
            if not b[i]:
                continue
            ejes = [k for k in range(3) if k!=i]
            cortes = [sorted({b[j]}|{u[j] for caja in cajas for u in caja if b[j]<u[j]<p[j]})
                      for j in ejes]
            for valores in product(*cortes):
                if not any(c[i]<=b[i]-1<q[i] and all(c[j]<=y<q[j] for j,y in zip(ejes,valores))
                           for c,q in cajas):
                    return False
    return True


def simbolicos(s):
    S = frozenset(range(s))
    metas = {balance(S,L):L for L in espacios(S)}
    generadores = {frozenset(T for T in subconjuntos(S,3) if not any(T<=l for l in L)):L for L in metas.values()}
    assert len(metas)==len(generadores)
    datos = Counter()
    for arbol in arboles(S)[1:]:
        datos['árboles'] += 1
        hojas,lados,internos = [],[],[]
        registros(arbol,hojas,lados,internos)
        D = Counter(hojas)
        D.subtract(lados)
        test = frozenset((p,t) for p,t in D.items() if t)
        def cuenta(A):
            return sum(A<=V and all(A&t for t in T) for V,T in internos)
        lineas = generadores.get(frozenset(A for A in subconjuntos(S,3) if cuenta(A)))
        reconoce = lineas is not None and all(cuenta(A)==int(not any(A<=l for l in lineas))
                                            for k in range(1,s+1) for A in subconjuntos(S,k))
        assert reconoce==(test in metas)
        if not reconoce:
            continue
        assert metas[test]==lineas
        datos['balances'] += 1
        # Para cada etiqueta distribuya orígenes hacia los hijos disponibles.
        padres = Counter({S:1})
        for V,T in internos:
            padres.update(V-t for t in T)
        requeridos = Counter(V for V,T in internos)
        assert all(padres[V]>=r for V,r in requeridos.items())
        # Cada emparejamiento admite resolución por cardinalidades estrictamente menores.
        pares = Counter(lados)&Counter(hojas)
        for V,T in internos:
            for i in range(3):
                if V-T[i] in pares:
                    assert all(len(t)<len(V-T[i]) for j,t in enumerate(T) if j!=i)
        for a in ((1,)*s,tuple(range(s,0,-1))):
            escala = 8*sum(a)*(1<<s)
            b = tuple(escala*t+(1<<s)-(1<<i) for i,t in enumerate(a))
            cajas = list(construir(arbol,b))
            if geometria(cajas):
                datos['descensos'] += 1
                reducidas = [tuple(tuple(v//escala for v in p) for p in caja) for caja in cajas]
                assert reducidas==list(construir(arbol,a)) and geometria(reducidas)
    print('Puntos',s,'geometrías',len(metas),dict(sorted(datos.items())))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    for s in range(3,6):
        simbolicos(s)
    for n in range(3,8):
        pequenas(n,6)
    pequenas(6,10)
