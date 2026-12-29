"""Control independiente de cuatro impares mixtos. Python 3, aserciones activas."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product

cuenta = Counter()


@lru_cache(None)
def particiones(n, mayor):
    if n == 0:
        return ((),)
    return tuple((i,)+r for i in range(1, min(n, mayor)+1)
                 for r in particiones(n-i, i))


@lru_cache(None)
def largas(coste, mayor):
    return ((),)+tuple((i,)+r for i in range(3, min(mayor, (coste+3)//2)+1)
                       for r in largas(coste-2*i+3, i))


def coste(k, extra):
    return max(0, 2*k+extra-4)


def compartidas(terna, t):
    a, b, d, e, f, c = t
    r = [((0, 1), a), ((1, 2), d), ((1, 3), f)]
    if terna:
        assert not e and not c
        return r + [((0, 2, 3), b)]
    return r + [((0, 2), b), ((0, 3), e), ((2, 3), c)]


def capacidades(n, terna, t):
    r = [n]*4
    for ind, k in compartidas(terna, t):
        for i in ind:
            r[i] -= k
    return r


@lru_cache(None)
def factible(huecos, lar, pares):
    if not lar:
        return sum(x//2 for x in huecos) >= pares
    for i, x in enumerate(huecos):
        if x >= lar[0]:
            q = list(huecos)
            q[i] -= lar[0]
            if factible(tuple(sorted(q)), lar[1:], pares):
                return True
    return False


def verificar(n, terna, t, w, V, libres, especial=False):
    a, b, d, e, f, c = t
    assert list(map(sum, V)) == capacidades(n, terna, t)
    # El coste de las tres caras se cuenta tras quitar el cuarto centro.
    haz = compartidas(terna, t)
    B = libres+sum(coste(k, len(ind)-(3 in ind)) for ind, k in haz)
    B += sum(coste(k, i != 3) for i, r in enumerate(V) for k in r)
    activa = max(V[2]+(c,)) >= 3
    assert B <= 2*n-3 or B <= 2*n-1 and (max(a, b, d) >= 3 or not activa),(n,terna,t,w,V,libres,B)
    if especial:
        return
    assert d >= f and (terna or b >= e)
    bruto = [k for k in V[2]+(d-f, 0 if terna else b-e) if k]
    aux = Counter(V[3])
    # Las únicas partes reservadas en la cuarta fila de tamaño >2 son treses.
    for _ in range(aux[3]):
        bruto.remove(3)
    assert all(1 <= r <= 3 for r in aux) and sum(x//2 for x in bruto) >= aux[2]
    # Superposición mediante cortes testigo, sin fijar el orden de la cara 3.
    S = [2*b+w[0]]+[2*x for x in V[2]]+([2*c] if c else [])+[2*d+w[1]]
    E = ([2*b+w[0]+w[2]] if terna else [2*e+w[0], 2*(b-e)])
    E += [2*x for x in V[2]]
    if not terna:
        E.append(2*c+w[2])
    E += [2*(d-f), 2*f+w[1]]
    assert sum(E) == sum(S)+w[2]
    cortes = {sum(E[:i]) for i in range(1, len(E))}
    for i in range(1, len(S)):
        assert any(0 <= z-sum(S[:i]) <= w[2] for z in cortes)


def tipos(n, caso):
    par, tri = range(n-3), range(n-4)
    if caso == 0:
        for e, b, a in combinations_with_replacement(par, 3):
            if a+b+e > n:
                continue
            for f, d, c in combinations_with_replacement(par, 3):
                yield (a,b,d,e,f,c)
    elif caso == 1:
        for b in tri:
            for f, d, a in combinations_with_replacement(par, 3):
                yield (a,b,d,0,f,0)
    else:
        for b in tri:
            for d, f in product(par, repeat=2):
                if d >= f:
                    for a in par:
                        yield (a,b,d,0,f,0)


def cambiar(t):
    a,b,d,e,f,c = t
    for A,B,E in sorted(set(permutations((a,b,e)))):
        for C,F,D in sorted(set(permutations((c,d,f)))):
            if B >= E and D >= F:
                yield A,B,D,E,F,C


def repartir(n, caso, t, lar, P, T):
    i = 0 if caso == 1 else 1
    a,b,d,e,f,c = t
    cap = capacidades(n, caso, t)
    if min(cap)<0:
        return
    # Reparto completo de largas, en lugar de las estimaciones de paridad.
    for mask in reversed(range(1<<len(lar))):
        L = [[],[],[],[]]
        for j, k in enumerate(lar):
            L[i if mask>>j&1 else 2].append(k)
        if n == 7 and not caso and not P and lar and set(lar) == {3}:
            if cap[3] == 5 and (3 in L[2] and L[2].count(3)>1 or b-e == 3 and 3 in L[2]):
                L[2].remove(3)
                L[3].append(3)
        if sum(L[i]) > cap[i] or sum(L[2]) > cap[2]:
            continue
        base = L[2]+[d-f]+([] if caso else [b-e])
        if L[3]:
            if 3 not in base:
                continue
            base.remove(3)
        # Poner tantos doses como sea posible en la fila i y luego en 3.
        # Cada dos de la tercera da un lugar adicional en la cuarta.
        x = min(P, (cap[i]-sum(L[i]))//2)
        y = min(P-x, (cap[2]-sum(L[2]))//2)
        z = P-x-y
        if z > y+sum(k//2 for k in base):
            continue
        for j, total in ((i,x),(2,y),(3,z)):
            L[j] += [2]*total
            L[j] += [1]*(cap[j]-sum(L[j]))
        assert sum(v.count(1) for v in L) == T
        return L


def un_triple(n, caso):
    i = int(caso == 1)
    w = [1]*4
    w[i] = 3
    for t in tipos(n, caso):
        a,b,d,e,f,c = t
        r = capacidades(n, caso, t)
        if r[i]<0:
            continue
        if not caso:
            # En los datos originales cualquier apareamiento de los dos tríos.
            X = c+d+f
            antes = {tuple(sorted(n-X-l+m for l,m in zip((a,b,e),orden)))
                     for orden in permutations((c,d,f))}
            antes = [p for p in antes if min(p)>=0]
        else:
            antes = [tuple(sorted(r[:i]+r[i+1:]))] if min(r)>=0 else []
        if not antes:
            continue
        R = 2*n+2-sum(coste(k,sum(w[x] for x in ind))
                      for ind,k in compartidas(caso,t))
        if R < r[i]:
            continue
        assert min(r)>=0
        for V in particiones(r[i],n-3):
            C = R-sum(coste(k,3) for k in V)
            if C<0:
                continue
            for lar in largas(C, n-3):
                if sum(sorted(t+V+lar, reverse=True)[:2]) > n+1:
                    continue
                ct = C-sum(coste(k,1) for k in lar)
                resto = sum(antes[0])-sum(lar)
                for P in range(min(ct, resto//2)+1):
                    if not any(factible(x,lar,P) for x in antes):
                        continue
                    T = resto-2*P
                    especial = False
                    t1 = t
                    L = repartir(n, caso, t, lar, P, T)
                    if L is None and not caso:
                        for op in cambiar(t):
                            L = repartir(n, caso, op, lar, P, T)
                            if L is not None:
                                t1 = op
                                cuenta['permutados'] += 1
                                break
                    if L is None:
                        assert (n,caso,t,lar,P,T) == (7,0,(1,1,1,0,1,2),(),5,1)
                        t1 = (0,1,1,1,2,1)
                        L = [[],[2,2],[2,2],[1,2]]
                        especial = True
                        cuenta['especial'] += 1
                    L[i] = list(V)
                    verificar(n,caso,t1,w,list(map(tuple,L)),2*((ct-P)//2),especial)
                    cuenta['uno '+str(caso)] += 1

@lru_cache(None)
def cortas(n, triple):
    if n<0:
        return ()
    filas = []
    for z in range(1+int(triple)):
        for p in range(3-2*z):
            if 2*p+3*z <= n:
                filas.append((3,)*z+(2,)*p+(1,)*(n-3*z-2*p))
    return tuple(filas)


def dos_triples(n, caso):
    w = [1,1,3,3] if caso == 1 else [3,3,1,1]
    presupuesto = 2*n+4
    if caso == 0:
        lista = ((a,b,d,e,f,c) for a in range(n-3)
                 for b,d,e,f,c in product(range(3), repeat=5))
    elif caso == 1:
        lista = ((a,b,d,0,f,0) for b in range(n-4)
                 for a,d,f in product(range(2), repeat=3))
    else:
        lista = ((a,b,d,0,f,0) for a in range(n-3)
                 for b,d,f in product(range(2), repeat=3))
    for t in lista:
        costo = sum(coste(k,sum(w[x] for x in ind)) for ind,k in compartidas(caso,t))
        ini = capacidades(n,caso,t)
        if costo+sum(ini[i] for i in range(4) if w[i] == 3) > presupuesto:
            continue
        a,b,d,e,f,c = t
        if not caso:
            b,e = max(b,e),min(b,e)
        t1 = (a,b,max(d,f),e,min(d,f),c)
        fin = capacidades(n,caso,t1)
        for filas in product(*(cortas(ini[i],w[i] == 3) for i in range(4))):
            libre = presupuesto-costo-sum(ini[i] if w[i] == 3 else 0 for i in range(4))
            libre -= sum(f.count(2)+2*f.count(3) for f in filas)
            if libre < 0:
                continue
            p = (filas[2]+filas[3]).count(2)
            assert fin[2] >= 2*p and fin[3] >= 0 and fin[:2] == ini[:2]
            V = filas[:2]+((2,)*p+(1,)*(fin[2]-2*p),(1,)*fin[3])
            assert sorted(filas[2]+filas[3]) == sorted(V[2]+V[3])
            verificar(n,caso,t1,w,V,2*(libre//2))
            cuenta['dos '+str(caso)] += 1


def pertenece(proy, orden):
    x, y = proy
    z = 0
    for k in orden[:-1]:
        z += k
        if x < z and y < sum(orden)-z:
            return True
    return False


def especial():
    umbral = (3,1,1)
    caras = ((2,)*7, (4,4,4,2), (2,2,4,4,2))
    inserto = (5,2,4,5,3)
    corte = (5,2,4,4,3)

    def adentro(x,y,z):
        if z == 0:
            return pertenece((x,y),inserto)
        q = x-umbral[0], y-umbral[1], z-1-umbral[2]
        pos = [a for a in q if a >= 0]
        if len(pos) == 3:
            return sum(a//2 for a in pos) <= 4
        if len(pos) == 2:
            i = next(i for i in range(3) if q[i] < 0)
            return pertenece(pos,caras[i])
        if len(pos) == 1:
            return pos[0] < (14 if q[2] >= 0 else 12)
        return True

    h = [0]*18
    for i in range(19):
        for j in range(19):
            assert adentro(i,j,1) == pertenece((i,j),corte)
            for k in range(19):
                if adentro(i,j,k):
                    h[i+j+k] += 1
                    assert not i or adentro(i-1,j,k)
                    assert not j or adentro(i,j-1,k)
                    assert not k or adentro(i,j,k-1)
                    superior = adentro(i+1,j,k) or adentro(i,j+1,k) or adentro(i,j,k+1)
                    assert superior == (i+j+k < 17)
    # Numerador geométrico para la distribución previa al reajuste.
    # No importa la elección de puntos concretos, solo los tipos de pesos por recta.
    w = (3,1,1,1)+(2,)*7
    m = sum(w)
    usados = [(1,1,2,2),(1,1,2),(1,1,2),(3,1,2),(3,1,2)]+[(1,2,2)]*5
    pares = Counter(tuple(sorted(x)) for x in combinations(w,2))
    for L in usados:
        for x in combinations(L,2):
            pares[tuple(sorted(x))] -= 1
    assert min(pares.values())>=0
    lineas = usados+list(pares.elements())
    N = [0]*(m+1)
    N[0] = 1
    for k in w:
        N[m-k] -= 1
    N[m] += len(w)-1
    for L in lineas:
        N[m-sum(L)] -= 1
        for k in L:
            N[m-k] += 1
        N[m] -= len(L)-1
    for _ in range(3):
        for i in range(1,len(N)):
            N[i] += N[i-1]
    assert N == h+[0]*3
    print("Especial",h, "monomios",sum(h), "maximales",h[-1])


if __name__ == "__main__":
    especial()
    for n in range(7,12):
        for caso in range(3):
            un_triple(n,caso)
    for n in range(7,31):
        for caso in range(3):
            dos_triples(n,caso)
    for k in sorted(cuenta):
        print(k, cuenta[k])
