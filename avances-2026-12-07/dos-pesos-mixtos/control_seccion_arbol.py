"""Verificaciones de árboles ternarios por geometría estricta y etiquetas de subconjuntos."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from random import Random

from control_secciones_puras import espacios


@lru_cache(None)
def formas(h):
    if not h:
        return (None,)
    return tuple((a,b,c) for x in range(h) for y in range(h-x)
                 for a,b,c in product(formas(x),formas(y),formas(h-x-y-1)))


def subir(v, hoja, lados):
    if v is None:
        return next(hoja)
    m = [subir(h,hoja,lados) for h in v]
    assert sum(m)%2==0
    M = sum(m)//2
    lados.extend(M-x for x in m)
    return M


def estricta(forma):
    rng = Random(402)
    n = 10**15
    sitios, hojas, lados = [], [], []
    def paso(v,b,L):
        M = n-sum(b)
        if v is None:
            hojas.append(b)
            return
        a = rng.randint(max(1,M-L[1]-L[2]+2),min(L[0]-1,M-2))
        c = rng.randint(max(1,M-a-L[2]+1),min(L[1]-1,M-a-1))
        t = (a,c,M-a-c)
        assert all(0<x<y for x,y in zip(t,L))
        p = tuple(x+y for x,y in zip(t,b))
        for i in range(3):
            paso(v[i],tuple(b[j]+(i==j)*t[j] for j in range(3)),
                 tuple(L[j]-t[j] if i==j else t[j] for j in range(3)))
        sitios.append(p)
        lados.extend(t)
    paso(forma,(0,)*3,(n,)*3)
    assert all(len(set(t))==len(sitios) for t in zip(*sitios))
    def dentro(u):
        return any(all(x<y for x,y in zip(u,p)) for p in sitios)
    ausentes = []
    for b in product(*[(0,)+c for c in zip(*sitios)]):
        if not dentro(b) and all(dentro(tuple(x-int(i==j) for j,x in enumerate(b)))
                                 for i in range(3) if b[i]):
            ausentes.append(b)
    assert sorted(ausentes)==sorted(hojas)
    duraciones = []
    for p in sitios:
        for i in range(3):
            candidatos = [q[i] for q in sitios if all(q[j]>p[j] for j in range(3) if j!=i)]
            duraciones.append(p[i]-max([0]+candidatos))
    assert duraciones==lados
    salida = []
    assert subir(forma,iter(n-sum(b) for b in hojas),salida)==n and salida==lados
    return tuple(tuple(sorted(range(len(c)),key=c.__getitem__)) for c in zip(*sitios))


@lru_cache(None)
def binarios(grupos):
    if len(grupos)==1:
        return ((grupos[0],None),)
    arboles = []
    for k in range(1,len(grupos)):
        for resto in combinations(grupos[1:],k-1):
            izquierda = (grupos[0],)+resto
            derecha = tuple(g for g in grupos if g not in izquierda)
            for (B,x),(C,y) in product(binarios(izquierda),binarios(derecha)):
                arboles.append((B|C,((B,x),(C,y))))
    return tuple(arboles)


def grupos(S,lineas):
    return tuple(sorted({S&l for l in lineas if len(S&l)>=2},key=sorted))


def rotulos(S,lineas):
    if len(grupos(S,lineas))==1:
        yield None
        return
    for p in sorted(S):
        P = frozenset({p})
        Q = S-P
        rayos = tuple(L-P for L in grupos(S,lineas) if p in L)
        def adjuntar(x, base):
            if x is None:
                return None
            (B,u),(C,v) = x
            return (P,B,C),(base,adjuntar(v,None),adjuntar(u,None))
        for _,arbol in binarios(rayos):
            for anterior in rotulos(Q,lineas):
                yield adjuntar(arbol,anterior)


def determinante(M):
    if not M:
        return 1
    return sum((-1)**i*x*determinante([fila[:i]+fila[i+1:] for fila in M[1:]])
               for i,x in enumerate(M[0]) if x)


def identidad(S,lineas,etiquetado):
    hojas,lados = [],[]
    libres,asignacion = defaultdict(list),[]
    def anotar(T,v):
        if v is None:
            libres[T].append(len(hojas))
            hojas.append(T)
            return None
        grupos,hijos = v
        assert all(grupos) and frozenset.union(*grupos)==T and sum(map(len,grupos))==len(T)
        forma = tuple(anotar(T-g,h) for g,h in zip(grupos,hijos))
        # El hijo que excluye al centro se visita primero.
        # Si el grupo se bifurcó, su hoja auxiliar fue posterior a las de Q.
        for G in grupos:
            if libres[G]:
                asignacion.append((libres[G].pop(),len(lados)))
            lados.append(G)
        return forma
    forma = anotar(S,etiquetado)
    J = Counter(lineas)
    K = Counter({frozenset({i}):sum(i in L for L in lineas)-1 for i in S})
    pares = Counter(hojas)&Counter(lados)
    assert Counter(hojas)==J+pares and Counter(lados)==K+pares
    assert len(asignacion)==sum(pares.values())
    # Matriz de 1-C multiplicada por 2^h para hacer enteras sus entradas.
    escala = 2**(len(lados)//3)
    columnas = []
    for i,j in asignacion:
        resultan = []
        subir(forma,iter(escala*int(k==i) for k in range(len(hojas))),resultan)
        columnas.append([escala*int(k==i)-resultan[l] for k,l in asignacion])
    assert determinante(columnas)!=0
    # Compruebe cada columna por separado, incluidas las masas emparejadas.
    for i in S:
        resultan = []
        n = subir(forma,iter(int(i in L) for L in hojas),resultan)
        assert n==1 and resultan==[int(i in L) for L in lados]
    return sum(pares.values())


def prefijos(cajas):
    sitios = []
    usadas = set()
    for b,t in cajas:
        p = tuple(map(sum,zip(b,t)))
        assert b not in usadas
        for i,v in enumerate(b):
            if v:
                assert any(q[i]==v and all(q[j]>=p[j] for j in range(3) if i!=j) for q in sitios)
        nuevas = set(product(*(range(x,y) for x,y in zip(b,p))))
        assert not usadas&nuevas
        usadas |= nuevas
        assert all(tuple(x-(i==j) for j,x in enumerate(u)) in usadas
                   for u in nuevas for i in range(3) if u[i])
        sitios.append(p)
    return sitios


def ejemplos():
    sitios = prefijos([((0,0,0),(30,28,40)),((30,0,0),(28,24,16)),((0,28,0),(16,30,24))])
    assert sitios==[(30,28,40),(58,24,16),(16,58,24)]
    peso = (30,28,16,24)
    opciones = [1]+[0]*sum(peso)
    for w in peso:
        for i in range(w,len(opciones)):
            opciones[i] += opciones[i-w]
    assert opciones[-1]==1
    for alturas,d in zip(zip(*sitios),(14,4,8)):
        orden = sorted((0,)+alturas)
        assert d in [y-x for x,y in zip(orden,orden[1:])] and not opciones[d]
    print('Sitios rotados', sitios)
    for s in range(3,13):
        cajas = [((s-p-1,r-1,0),(1,1,p-r)) for p in range(s-1,1,-1) for r in range(1,p)]
        sitios = set(prefijos(cajas))
        assert sitios=={(i,j,s-i-j) for i in range(1,s) for j in range(1,s-i)}
        if s>=7:
            for t in sitios:
                assert any(sum(x>y for x,y in zip(p,t))==2 for p in sitios)
    print('Prefijos uniformes de 3 a 12 puntos y obstrucción desde 7')


def principal():
    for h in range(1,6):
        ordenes = [estricta(f) for f in formas(h)]
        print('Nodos',h,'formas estrictas verificadas',len(ordenes))
    for s in range(3,6):
        S = frozenset(range(s))
        casos = pares = modelos = 0
        for lineas in espacios(S):
            modelos += 1
            for arbol in rotulos(S,lineas):
                pares += identidad(S,lineas,arbol)
                casos += 1
        print('Puntos',s,'espacios',modelos,'árboles etiquetados',casos,'pares',pares)
    ejemplos()


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    principal()
