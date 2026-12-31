"""CDSX. Control de ciclos, cuerdas, brazos y órdenes locales. Python 3.10."""
from collections import Counter
from itertools import combinations


def grafos(n):
    """La raíz tiene grado dos si n es impar. Sus vecinos son los primeros."""
    G = [set() for _ in range(n)]
    for u in range(1,4-n%2):
        G[0].add(u)
        G[u].add(0)

    def paso(i):
        if i==n:
            yield tuple(frozenset(S) for S in G)
            return
        faltan = 3-len(G[i])
        candidatos = [j for j in range(i+1,n) if len(G[j])<3]
        for V in combinations(candidatos,faltan):
            for j in V:
                G[i].add(j)
                G[j].add(i)
            yield from paso(i+1)
            for j in V:
                G[i].remove(j)
                G[j].remove(i)
    yield from paso(1)


def componente(G,T):
    cola = [min(T)]
    vistos = set(cola)
    for i in cola:
        for j in G[i]:
            if j in T and j not in vistos:
                cola.append(j)
                vistos.add(j)
    return vistos


def clasificar(G):
    V = set(range(len(G)))
    if componente(G,V)!=V:
        return 'desconexo'
    lados = []
    # La elección del lado que no contiene la raíz evita duplicar cortes.
    for mascara in range(1,1<<(len(G)-1)):
        S = {i for i in range(1,len(G)) if (mascara>>(i-1))&1}
        frontera = [(i,j) for i in S for j in G[i] if j not in S]
        if len(frontera)==1:
            return 'puente'
        if len(frontera)==2 and V-S!={0}:
            lados.append((S,frontera))
    if lados:
        # Se permiten ambos lados en el caso cúbico.
        if len(G[0])==3:
            lados += [(V-S,[(j,i) for i,j in F]) for S,F in lados]
        for S,F in lados:
            if any(T<S for T,_ in lados):
                continue
            (u,_),(v,_) = F
            assert u!=v and u not in G[v]
            assert componente(G,S)==S and componente(G,V-S)==V-S
        return 'dos'
    if len(G)==4:
        return 'Pasch'
    return 'sin corte'


def ciclos(G):
    longitud = len(G)+1
    ciclos = []
    def paso(p):
        nonlocal longitud,ciclos
        for j in G[p[-1]]:
            if j==p[0] and len(p)%2==0 and len(p)>=4 and p[1]<p[-1]:
                if len(p)<longitud:
                    longitud,ciclos = len(p),[]
                if len(p)==longitud:
                    ciclos.append(p)
            elif j>p[0] and j not in p and len(p)<longitud:
                paso(p+(j,))
    for u in range(len(G)):
        paso((u,))
    assert ciclos
    return ciclos


def arista(i,j):
    return min(i,j),max(i,j)


def tercero(G,u,a,b):
    otros = {arista(u,v) for v in G[u]}
    if len(G[u])==2:
        otros.add((-1,u))
    R = otros-{a,b}
    assert len(R)==1
    return next(iter(R))




def caminos(G,C):
    """Enumeración por búsqueda de todos los caminos exteriores simples."""
    fuera = set(range(len(G)))-set(C)
    puertos = []
    for i,u in enumerate(C):
        for v in G[u]&fuera:
            puertos.append((i,v))
    for (i,u),(j,v) in combinations(puertos,2):
        def ruta(p):
            if p[-1]==v:
                if (len(p)-1+i-j)%2==0:
                    yield i,j,p
                return
            for k in G[p[-1]]&fuera:
                if k not in p:
                    yield from ruta(p+(k,))
        yield from ruta((u,))


def anticadena(T):
    for u,v in combinations(T,2):
        assert any(a<b for a,b in zip(u,v)) and any(a>b for a,b in zip(u,v))




def orden(T,i):
    if not isinstance(T,dict):
        return [T]
    return [p for j in (i-1,i,i+1) if j%3 in T for p in orden(T[j%3],i)]


def libres(L,i,j=None):
    # Construir un árbol binario que exponga la lista en uno o dos lados.
    if len(L)==1:
        return L[0]
    if j is None or j==i:
        j = (i+1)%3
    a,b = (i,j) if (i+1)%3==j else (j,i)
    h = len(L)//2
    T = {a:libres(L[:h],i,j), b:libres(L[h:],i,j)}
    assert orden(T,i)==L==orden(T,j)
    return T


def simple(L,i,terna):
    # Una única terna, dividiendo la lista justo antes del segundo y tercer punto.
    _,v,w = sorted(L.index(a) for a in terna)
    trozos = (L[:v],L[v:w],L[w:])
    return {(i+r-1)%3:libres(p,i) for r,p in enumerate(trozos)}


def verificar_arbol(T,ternas):
    if not isinstance(T,dict):
        assert not ternas
        return
    lugar = {}
    internas = {i:[] for i in T}
    for i,U in T.items():
        for j,p in enumerate(orden(U,i)):
            assert p not in lugar
            lugar[p] = (i,j)
    transversales = []
    for terna in ternas:
        pares = sorted(lugar[p] for p in terna)
        if pares[0][0]==pares[-1][0]:
            internas[pares[0][0]].append(terna)
        else:
            assert [x for x,y in pares]==[0,1,2]
            transversales.append(tuple(y for x,y in pares))
    anticadena(transversales)
    for i,U in T.items():
        verificar_arbol(U,internas[i])


def theta(G,P,cuenta):
    # Las ramas se orientan desde el mismo extremo.
    assert len({len(p)%2 for p in P})==1
    assert len({p[0] for p in P})==len({p[-1] for p in P})==1
    E = [[arista(a,b) for a,b in zip(p,p[1:])] for p in P]
    A = [[tercero(G,u,e[i],e[i+1]) for i,u in enumerate(p[1:-1])]
         for p,e in zip(P,E)]
    terceros = sorted({s for lista in A for s in lista})
    z = {s:12*3**i for i,s in enumerate(terceros)}
    X = []
    for lista in A:
        x = [0]
        for s in lista:
            x.append(-z[s]-x[-1])
        for r in (0,1):
            assert len(set(x[r::2]))==len(x[r::2])
        X.append(x)
    impar = len(E[0])%2
    corto = any(len(e)==1 for e in E)
    dif = [x[-1]-x[0] for x in X]
    mixto = min(dif)<0<max(dif)
    salto = 2*max(abs(t) for x in X for t in x)+1
    pesos = {}
    for j,(e,x) in enumerate(zip(E,X)):
        if impar and not mixto:
            d = -(x[0]+x[-1])//2+j+1 if len(e)>1 else 0
        else:
            d = salto*j
        for k,h in enumerate(e):
            pesos[h] = x[k]+(-1)**k*d
    B,D = [sorted([p for e in E for p in e[r::2]],key=pesos.get) for r in (0,1)]
    for L in (B,D):
        assert len(set(map(pesos.get,L)))==len(L)
    primera = [e[0] for e in E]
    ultima = [e[-1] for e in E]
    ternas = [primera,ultima]
    for e,a in zip(E,A):
        for i,s in enumerate(a):
            assert pesos[e[i]]+pesos[e[i+1]]+z[s]==0
            ternas.append((e[i],e[i+1],s))
    if not impar:
        cuenta['par'] += 1
        b = simple(B,0,primera)
        d = simple(D,1,ultima)
    else:
        d = libres(D,1)
        if mixto:
            cuenta['mixto'] += 1
            b = {(i-1)%3:libres(sorted(e[::2],key=pesos.get),0,(i-1)%3)
                 for i,e in enumerate(E)}
        else:
            if max(dif)<=0:
                primera,ultima = ultima,primera
            if corto:
                cuenta['corto'] += 1
                i = max(B.index(x) for x in primera)+1
                j = max(B.index(x) for x in ultima)
                b = {2:simple(B[:i],0,primera),0:libres(B[i:j],0),1:libres(B[j:],0)}
            else:
                cuenta['separado'] += 1
                i = max(B.index(x) for x in primera)+1
                b = {0:simple(B[:i],0,primera),1:simple(B[i:],0,ultima)}
    assert orden(b,0)==B and orden(d,1)==D
    verificar_arbol({0:b,1:d,2:libres(terceros,2)},ternas)


def verificar(G,cuenta):
    caso = clasificar(G)
    cuenta[caso] += 1
    if caso!='sin corte':
        return
    for C in ciclos(G):
        cuenta['ciclos'] += 1
        assert sum(len(G[i]&set(C))-2 for i in C)<=2
        rutas = list(caminos(G,C))
        assert rutas
        for i,j,p in rutas:
            brazos = C[i:j+1], (C[j:]+C[:i+1])[::-1], (C[i],)+p+(C[j],)
            theta(G,brazos,cuenta)


def petersen():
    G = [set() for _ in range(10)]
    for i in range(5):
        for u,v in ((i,(i+1)%5),(i+5,(i+2)%5+5),(i,i+5)):
            G[u].add(v)
            G[v].add(u)
    return G


def extras():
    # Tres brazos largos de longitud tres con diferencias del mismo signo.
    H = [set() for _ in range(10)]
    P = [(0,i,i+1,1) for i in (2,4,6)]
    for _,i,j,_ in P:
        for u,v in ((0,i),(i,j),(j,1),(i,8),(j,9)):
            H[u].add(v)
            H[v].add(u)
    assert clasificar(H)=='sin corte'
    cuenta = Counter()
    theta(H,P,cuenta)
    assert cuenta['separado']==1
    print('Tres brazos largos',dict(cuenta))
    # Dos K4 con una arista subdividida en cada uno y un puente entre las copias.
    H = [set() for _ in range(10)]
    for k in (0,5):
        for u,v in list(combinations(range(4),2))+[(0,4),(1,4)]:
            if (u,v)!=(0,1):
                H[k+u].add(k+v)
                H[k+v].add(k+u)
    H[4].add(9)
    H[9].add(4)
    assert clasificar(H)=='puente'
    print('Puente entre dos subdivisiones de K4 verificado')


def huecos():
    from itertools import product
    n = pruebas = 0
    # Enumerar los ideales de 3 x 3 x 3 por alturas decrecientes.
    for V in product(range(4),repeat=9):
        if any((i%3<2 and h<V[i+1]) or (i<6 and h<V[i+3]) for i,h in enumerate(V)):
            continue
        T = [(i//3,i%3,h-1) for i,h in enumerate(V)
             if h and (i%3==2 or h>V[i+1]) and (i>=6 or h>V[i+3])]
        anticadena(T)
        n += 1
        for a,b in product(range(3),repeat=2):
            if any((x,y)==(a,b) for x,y,z in T):
                continue
            h = max([z+1 for x,y,z in T if x>=a and y>=b]+[0])
            U = [(x,y,z+int(z>=h)) for x,y,z in T]+[(a,b,h)]
            anticadena(U)
            pruebas += 1
    assert n==980
    print('Anticadenas',n,'inserciones',pruebas)


def certificado(ruta):
    # Verificación independiente del ejemplo numérico de Petersen.
    import json
    from itertools import product
    with open(ruta, encoding='utf8') as entrada:
        datos = json.load(entrada)
    a = datos['pesos']
    assert a==list(range(1,16))
    L = list(map(set,datos['ternas']))
    assert len(L)==10 and all(len(t)==3 for t in L)
    assert all(sum(p in t for t in L)==2 for p in range(15))
    assert all(len(t&s)<=1 for t,s in combinations(L,2))
    G = [{j for j,s in enumerate(L) if i!=j and s&t} for i,t in enumerate(L)]
    assert G==petersen()
    maxima = set(map(tuple, datos['maximales']))
    assert len(maxima)==len(datos['maximales'])==81
    D = set()
    for v in maxima:
        assert len(v)==3 and min(v)>=0 and sum(v)==117
        D.update(product(*(range(i+1) for i in v)))
    conteo = Counter(map(sum,D))
    real = [conteo[i] for i in range(118)]
    # Serie por intervalos de extremos. Se cuentan todas las cajas por separado.
    esperado = [0]*118
    for i,j in combinations(range(15),2):
        linea = next((t for t in L if {i,j}<=t),())
        altura = sum(a[k] for k in range(i+1,j) if k not in linea)
        base = sum(a[:i])+sum(a[j+1:])
        for x,y,z in product(range(a[i]),range(a[j]),range(altura)):
            esperado[base+x+y+z]+=1
    assert esperado==real==datos['h']
    print('Petersen ponderado',len(maxima),'maximales',len(D),'divisores',len(real),'coeficientes')


if __name__=='__main__':
    for n in range(4,9):
        cuenta = Counter()
        for G in grafos(n):
            verificar(G,cuenta)
        print(n,dict(sorted(cuenta.items())),flush=True)
    cuenta = Counter()
    verificar(petersen(),cuenta)
    print('Petersen',dict(sorted(cuenta.items())))
    extras()
    huecos()
    import sys
    if len(sys.argv)>1:
        certificado(sys.argv[1])
