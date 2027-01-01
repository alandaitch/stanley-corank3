"""Verificación independiente. Solo biblioteca estándar."""

from collections import Counter, defaultdict
from itertools import combinations, product
from functools import lru_cache


@lru_cache(None)
def unidades(z, limite):
    if not z:
        return [()]
    return [(i,) + resto for i in range(1, min(limite,z)+1)
            for resto in unidades(z-i, i)]


def dobles(total, partes):
    if partes == 1:
        yield (total,)
    else:
        for i in range(total+1):
            for otros in dobles(total-i, partes-1):
                yield (i,) + otros


def gruesa(z,m,d,y):
    v1 = z*d
    v2 = max(z,m)*y
    sobrante = max(0,v1-z*(z-1)) + max(0,v2-2*m*z-z*(z-1))
    return z*m + v1 + v2 + 5*sobrante - 3*(m+z+2*d+2*y+2)


def ordenar(g):
    impares = sorted(x for x in g if x % 2)
    pares = sorted(x for x in g if x % 2 == 0 and x)
    k = len(impares)
    if k % 2:
        ultimos = [impares[k//2]]
        for i in range(k//2):
            ultimos.extend([impares[i],impares[k//2+i+1]])
        L = sum(pares) + 2*sum(impares[:k//2]) + k//2
        return tuple(pares+ultimos), L, k//2
    return tuple(pares+impares), sum(impares)-k//2, k//2


def tablero(g):
    return {(x,y) for j in range(1,len(g)) for x in range(sum(g[:j]))
            for y in range(sum(g[j+1:]), sum(g[j:]))}


def agrupar(E):
    grupos = defaultdict(list)
    for x,y in sorted(E):
        grupos[x//2,y//2].append((x,y))
    cuadros, fichas, sueltos = [], [], []
    for grupo in grupos.values():
        if len(grupo) == 4:
            cuadros.append(grupo)
            continue
        if len(grupo) >= 2:
            fichas.append(grupo[:2])
            grupo = grupo[2:]
        sueltos.extend(grupo)
    return cuadros, fichas, sueltos


def distancias(E, marcas):
    edad = {}
    for x,y in sorted(E, reverse=True):
        if (x,y) in marcas:
            edad[x,y] = 0
        else:
            proximo = [(x+1,y),(x,y+1)]
            edad[x,y] = 1+min(edad[q] for q in proximo if q in E)
    return edad


def armar(datos, cuadrados, fichas, sueltos):
    orden, L, libres = datos
    E = tablero(orden)
    C,D,S = agrupar(E)
    assert 2*len(D)+len(S) == L and len(S) == libres
    assert cuadrados <= len(C)
    assert sueltos >= len(S)
    for grupo in C[cuadrados:]:
        D.extend([grupo[:2],grupo[2:]])
    assert fichas <= len(D)
    marcas = set(S)
    for grupo in C[:cuadrados]:
        marcas.add(max(grupo))
    for grupo in D[:fichas]:
        marcas.add(max(grupo))
    for grupo in D[fichas:]:
        marcas.update(grupo)
    asignado = distancias(E,marcas)
    assert all(v <= 2 for v in asignado.values())
    assert [sum(v==j for v in asignado.values()) for j in range(3)] == [
        cuadrados+fichas+sueltos, 2*cuadrados+fichas, cuadrados]
    return asignado


def verificar_cotas():
    perfiles = 0
    excepciones = set()
    filtros = Counter()
    for z,m,d,y in product(range(2,8),range(1,20),range(21),range(41)):
        if d == 20 or y == 40:
            assert gruesa(z,m,d,y) >= 0
        if gruesa(z,m,d,y) >= 0:
            continue
        filtros[z] += 1
        for otros in unidades(z,m):
            u = (m,)+otros+(0,)
            t = sum(u)
            pares = list(combinations(range(len(u)),2))
            U = sum(u[i]*u[j] for i,j in pares)
            for reparto in dobles(y,len(u)-1):
                perfiles += 1
                a = (d,)+reparto
                V = sum(u[i]*a[j]+u[j]*a[i] for i,j in pares)
                g = [i+2*j for i,j in zip(u,a)]
                orden,L,libres = ordenar(g)
                assert L <= sum(g)+2
                assert U >= 3*libres-2
                limite = []
                for k in range(len(u)):
                    fuera = sum(u[i]*u[j] for i,j in pares if i!=k and j!=k)
                    limite.append(min(a[k]*((t-u[k])//2),fuera))
                R = min(U,sum(limite))
                while R >= 0:
                    Q = (U-R)//6
                    if U+2*V-4*(R+Q) >= L:
                        break
                    excepciones.add((tuple(sorted((i,j) for i,j in zip(u,a) if i+j)),R,Q))
                    R -= 1
    print('Tuplas que requieren desglose por z',dict(filtros))
    print('Desgloses con repeticiones', perfiles)
    print('Excepciones', sorted(excepciones))
    assert excepciones == {(((1,1),)*3,3,0), (((1,1),)*5,10,0)}


def excepciones():
    tablas = {}
    soluciones = {3:'101012 102101 212100 102 121 010',
        5:'101212121210 210101010121 210112121010 121001011 010022100 121211100 010100 122210 011210 100 210 210'}
    for s, lista in soluciones.items():
        E = tablero((3,)*s)
        propuesta = {(x,y):int(a) for y,fila in enumerate(lista.split()) for x,a in enumerate(fila)}
        assert set(propuesta) == E
        marcas = {p for p,e in propuesta.items() if not e}
        observada = distancias(E,marcas)
        assert observada == propuesta
        for (x,y),e in propuesta.items():
            assert e == min(u+v-x-y for u,v in marcas if u>=x and v>=y)
        c = s*(s-1)//2
        assert Counter(observada.values()) == {0:3*c,1:4*c,2:2*c}
        print('Distancias',s,sorted(Counter(observada.values()).items()))
        tablas[s] = observada
    return tablas


def fijar(g):
    primero = g[0]
    if not primero or primero%2 == 0:
        orden,L,h = ordenar(g[1:])
        return (((primero,) if primero else ()) + orden, L + (primero if h*2 < sum(x%2 for x in g) else 0),h)
    o = sorted(x for x in g[1:] if x%2)
    e = sorted(x for x in g[1:] if x%2==0 and x)
    s = [primero]
    h = (1+len(o))//2
    if len(o)%2:
        s.extend(o)
        L = sum(o) + primero - h
    else:
        for a,b in zip(o[:h],o[h:]):
            s.extend((a,b))
        L = 2*sum(o[:h]) + sum(e) + h
    return tuple(s+e),L,h


def verificar_unidades():
    c,ordenes = 0,0
    for z,m in product(range(2,8), range(1,20)):
        for o in unidades(z,m):
            g=(m,)+o
            U=sum(a*b for a,b in combinations(g,2))
            q=min(U//6,(U-z*m)//3)
            imp=sorted(a for a in g if a%2)
            k=len(imp)
            L=sum(g)-sum(imp)+2*sum(imp[1:k//2+1])+k//2 if k%2 else sum(imp)-k//2
            assert U-4*q >= L
            c += 1
            for i in range(len(g)):
                caso = (g[i],) + g[:i] + g[i+1:]
                datos = fijar(caso)
                assert datos[0][0] == g[i] and datos[1]<=L
                armar(datos,q,0,U-4*q)
                armar(datos,0,U//3,U-2*(U//3))
                ordenes += 1
    print('Perfiles de unidades y elecciones de rayo inicial',c,ordenes)


def comprobar_ideal(edad, W, centro, distancia):
    assert distancias(set(edad),{p for p,e in edad.items() if e==0}) == edad
    n = W + centro
    J = {(x,y,z) for (x,y),e in edad.items()
         for z in range(n-2-x-y-e)}
    obs = [0]*(n+1)
    for x,y,z in J:
        obs[x+y+z] += 1
        assert not x or (x-1,y,z) in J
        assert not y or (x,y-1,z) in J
        assert not z or (x,y,z-1) in J
        assert x+y+z == n-3 or any(q in J for q in ((x+1,y,z),(x,y+1,z),(x,y,z+1)))
    assert Counter(edad.values()) == distancia
    return obs


def ejemplo(rayos, lineas, centro, tablas):
    # Un punto (i,j) es la entrada j del rayo i.
    from math import comb
    pesos = {(i,j):p for i,r in enumerate(rayos) for j,p in enumerate(r)}
    W = sum(pesos.values())
    p = (-1,0)
    pesos[p] = centro
    n = W + centro
    rectas = [[p]+[(i,j) for j in range(len(r))] for i,r in enumerate(rayos)] + lineas
    usadas = Counter(tuple(sorted(e)) for L in rectas for e in combinations(L,2))
    assert max(usadas.values()) == 1
    rectas.extend(e for e in combinations(sorted(pesos),2) if e not in usadas)
    incidencias = Counter(x for L in rectas for x in L)
    masas = [sum(pesos[q] for q in L) for L in rectas]
    tipos = Counter(tuple(sorted(pesos[q] for q in L)) for L in rectas if p not in L)
    assert max(map(sum,tipos))<=4
    # Se calcula h mediante conteos de conjuntos generadores por tamaño.
    h = [0]*(n+1)
    for j in range(3,n+1):
        generadores = comb(n,j) - sum(comb(a,j) for a in masas)
        generadores += sum((incidencias[q]-1)*comb(a,j) for q,a in pesos.items())
        for k in range(j-2):
            h[n-j+k] += generadores * (-1)**k * comb(j-3,k)
    meta = Counter()
    for tipo,cuenta in tipos.items():
        r = sum(tipo)
        for q in range(r-1):
            v = q+1-sum(max(0,q-r+a+1) for a in tipo)
            meta[r-2-q] += cuenta*v
    u = [r.count(1) for r in rayos]
    b = [r.count(2) for r in rayos]
    triples = sum(r.count(3) for r in rayos)
    R,Q,T = tipos[(1,1,2)],tipos[(1,1,1,1)],tipos[(1,1,1)]
    U,V,D = tipos[(1,1)]+R+6*Q+3*T, tipos[(1,2)]+2*R, tipos[(2,2)]
    if triples:
        assert D==0 and sum(b)==b[0]
        z = sum(u[1:])
        a = 3*triples
        edad = {(x,y):2-x%3 for x in range(a) for y in range(z)}
        for j in range(b[0]):
            filas = min(z//2,R)
            R -= filas
            for y in range(z):
                edad[a,y] = 1 + int(y<2*filas and not y%2)
                edad[a+1,y] = int(y<2*filas and not y%2)
            a += 2
        assert not R
        edad.update({(x+a,y):e for (x,y),e in armar(fijar(u),Q,T,U-4*Q-2*T).items()})
    elif all(r==[1,2] for r in rayos) and R==U:
        edad = tablas[len(rayos)]
    else:
        edad = armar(ordenar([sum(r) for r in rayos]),D+Q+R,V-2*R+T,U-4*Q-2*T)
    assert comprobar_ideal(edad,W,centro,meta) == h
    return sum(h)


def geometria(tablas):
    pruebas = []
    for s in (3,5):
        L = [[(i,0),(j,0),(((i+j)*((s+1)//2))%s,1)] for i,j in combinations(range(s),2)]
        pruebas.append(([[1,2] for _ in range(s)],L))
    for s in range(1,7):
        for t in range(7):
            rayos = [[3,2,2]+[1]*t] + [[1] for _ in range(s)]
            L = []
            if s >= 2:
                L.append([(0,1),(1,0),(2,0)])
            if s >= 4:
                L.append([(0,2),(3,0),(4,0)])
            if s >= 6:
                L.append([(1,0),(3,0),(5,0),(6,0)])
                L.append([(2,0),(4,0),(5,0)])
            pruebas.append((rayos,L))
    pruebas.append(([[1,1,2],[1,1],[2,1],[1],[1],[1,2]],
       [[(0,0),(1,0),(2,1),(4,0)],[(3,0),(4,0),(5,0)],[(0,2),(1,1),(3,0)]]))
    total = sum(ejemplo(r,l,a,tablas) for r,l in pruebas for a in (1,2,8))
    print('Ideales y monomios contrastados con los conjuntos generadores',3*len(pruebas),total)


if __name__ == '__main__':
    tablas = excepciones()
    verificar_unidades()
    geometria(tablas)
    verificar_cotas()
