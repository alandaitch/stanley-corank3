"""Revisión independiente de ATRX1 y ATRX2. Python 3.12."""
from collections import Counter
from itertools import combinations, permutations, product

R = range(3)
base = [(0,0), (1,2), (2,1), (3,7), (4,9), (5,3), (6,8), (7,4), (9,5)]
activas = [(0,1,2), (0,3,5), (1,3,7), (2,4,5), (3,4,6), (0,4,7),
           (1,4,8), (5,6,7), (2,6,8)]


def caras(centros):
    """Enumerar funcionales con dos direcciones de empate."""
    candidatos = set(centros)
    for (x,y),(u,v) in permutations(centros,2):
        candidatos.update([(x,v), (x,x-u+v), (y+u-v,y)])
    vistas = Counter()
    piezas = []
    for X,Y in sorted(candidatos):
        fijo = [[],[],[]]
        aristas = [[],[],[]]
        tri = []
        for i,(x,y) in enumerate(centros):
            signos = [X-x, Y-y, 0]
            S = [j for j in R if signos[j]==max(signos)]
            if len(S)==1:
                fijo[S[0]].append(i)
            elif len(S)==2:
                aristas[3-sum(S)].append(i)
            else:
                tri.append(i)
        if not tri and sum(map(bool,aristas))<2:
            continue
        for A,B in combinations(aristas+[tri],2):
            for i,j in product(A,B):
                vistas[tuple(sorted((i,j)))] += 1
        piezas.append((fijo,aristas,tri))
    assert vistas==Counter(combinations(range(len(centros)),2))
    return piezas


def preparar(caras,clases,especial=False):
    """Formar rectas y listas. Rechazar centros no cubiertos por la regla 2."""
    largas = []
    piezas = []
    seleccionadas = set()
    for fijo,ar,tri in caras:
        listas = [sorted((p for i in ar[k] for p in clases[i]),reverse=k==0) for k in R]
        centro = clases[tri[0]] if tri else []
        ternas = []
        if tri and any(listas):
            if max(map(len,listas))>1:
                return
            largas.append(tuple(centro+sum(listas,[])))
        elif tri and not especial and len(centro)>1:
            largas.append(tuple(centro))
        elif all(listas):
            activar = True
            if especial:
                c,a,b = (l[0] for l in reversed(ar))
                activar = (c,a,b) in activas
                if activar:
                    seleccionadas.add((c,a,b))
            if activar:
                h = sum(len(A)-1 for A in listas)//2
                for i,j in product(range(len(listas[0])),range(len(listas[1]))):
                    k = h-i-j
                    if 0<=k<len(listas[2]):
                        ternas.append((i,j,k))
                        largas.append((listas[0][i],listas[1][j],listas[2][k]))
        puntos = [[p for i in grupo for p in clases[i]] for grupo in fijo]
        piezas.append((puntos,listas,centro,ternas))
    if especial:
        assert seleccionadas==set(activas)
    m = sum(map(len,clases))
    if any(len(A)==m for A in largas):
        return
    pares = set(combinations(range(m),2))
    for L in largas:
        for p in combinations(sorted(L),2):
            pares.remove(p)
    return largas, largas+sorted(pares), piezas


def suma(a,b):
    return tuple(a[i]+b[i] for i in R)


def triangular(agregar,b,F,masas):
    """Realizar el uniforme mediante hijos 2 y 3."""
    if len(F)==1:
        agregar(b,masas[F[0]],(0,0,0))
        return
    L,H = F[:len(F)//2],F[len(F)//2:]
    r,s = (sum(masas[p] for p in A) for A in (L,H))
    triangular(agregar,suma(b,(0,s,0)),L,masas)
    triangular(agregar,suma(b,(0,0,r)),H,masas)
    central(agregar,b,[[],L,H],[],masas)


def central(agregar,b,listas,ternas,masas):
    """Proyectar cada cara de la frontera del ideal, salvo las fusionadas."""
    K = set(ternas)
    ideal = set()
    for a in ternas:
        ideal.update(product(*(range(k+1) for k in a)))
    cortes = []
    for A in listas:
        c = [0]
        for p in A:
            c.append(c[-1]+masas[p])
        cortes.append(c)

    def celda(clave,normal=None):
        l = [cortes[i][clave[i]] for i in R]
        u = [cortes[i][clave[i]+int(normal!=i)] for i in R]
        d = [u[i]-l[i] for i in R]
        q = [b[i]+cortes[i-2][-1]-u[i-2]+l[i-1] for i in R]
        agregar(q,0,d)

    for a in K:
        celda(a)
    for i in R:
        j,k = i-2,i-1
        for u,v in product(range(len(listas[j])),range(len(listas[k]))):
            a = [0,0,0]
            a[j],a[k] = u,v
            while tuple(a) in ideal:
                a[i] += 1
            antes = a.copy()
            antes[i] -= 1
            if tuple(antes) not in K:
                celda(a,i)


def verificar(datos,masas,especial=False):
    largas,rectas,piezas = datos
    n = sum(masas)
    area = 0
    vertices = set()
    vetados = set()
    cubiertos = set()
    perfil = Counter()

    def agregar(b,w,d):
        nonlocal area
        M = w+sum(d)
        assert sum(b)+M==n and max(d)<M
        p = [b[i]+M-d[i] for i in R]
        area += M*M-sum(a*a for a in d)
        perfil[M] += 1
        perfil.subtract(d)
        for i in R:
            for extremo in (b[i],p[i]):
                j,k = i-2,i-1
                inicio = max(b[j],n-extremo-p[k])
                fin = min(p[j],n-extremo-b[k])
                assert inicio<=fin
                for v in range(inicio,fin+1):
                    t = [0,0,0]
                    t[i],t[j],t[k] = extremo,v,n-extremo-v
                    if v in (inicio,fin):
                        vertices.add(tuple(t))
                    elif extremo==p[i]:
                        vetados.add(tuple(t))
        for x in range(b[0],p[0]):
            for y in range(b[1],p[1]):
                for z in (n-x-y-1,n-x-y-2):
                    if b[2]<=z<p[2]:
                        assert (x,y,z) not in cubiertos
                        cubiertos.add((x,y,z))

    for fijo,listas,centro,ternas in piezas:
        b = tuple(sum(masas[k] for k in g) for g in fijo)
        if not centro:
            central(agregar,b,listas,ternas,masas)
        elif especial:
            assert not any(listas)
            triangular(agregar,b,centro,masas)
        else:
            agregar(b,sum(masas[p] for p in centro),
                    [sum(masas[p] for p in A) for A in listas])
    assert not vertices & vetados
    assert len(cubiertos)==area==n*n
    del perfil[0]
    esperada = Counter(masas)
    for L in rectas:
        esperada[sum(masas[i] for i in L)] += 1
        esperada.subtract(masas[i] for i in L)
    assert esperada==perfil
    sitios = {v for v in vertices if min(v)>0}
    T = 1-len(masas)+sum(len(L)-1 for L in rectas)
    assert len(sitios)==T
    # Recorrer las columnas de divisores.
    alturas = [[0]*(n+1) for _ in range(n+1)]
    for x,y,z in sitios:
        alturas[x][y] = z
    delta = [0]*(n+1)
    for x in range(n-1,0,-1):
        for y in range(n-1,0,-1):
            z = max(alturas[x+1][y],alturas[x][y+1],alturas[x][y])
            alturas[x][y] = z
            if z:
                delta[x+y-2] += 1
                delta[x+y-2+z] -= 1
    pol = [0]*(n+1)
    pol[0],pol[-1] = 1,-T
    for m,c in esperada.items():
        pol[n-m] -= c
    assert pol==[a-2*b+c for a,b,c in zip(delta,[0]+delta,[0,0]+delta)]
    return T


def rango_f3(filas):
    """Reducir filas dispersas sobre el cuerpo de tres elementos."""
    pivotes = {}
    for L in filas:
        a = {k:1 for k in L}
        while a:
            i = min(a)
            v = a[i]
            if i not in pivotes:
                pivotes[i] = {j:(k*v)%3 for j,k in a.items()}
                break
            for j,k in pivotes[i].items():
                r = (a.get(j,0)-v*k)%3
                if r:
                    a[j] = r
                else:
                    a.pop(j,None)
    return len(pivotes)


def comprobar_menor():
    otro = [L for L in activas if L!=(1,3,7)]
    suma = 0
    for pi in permutations(range(8)):
        if all(k in L for k,L in zip(pi,otro)):
            suma += (-1)**sum(i>j for i,j in combinations(pi,2))
    print('Menor con signo',suma)
    assert suma==2


def banco():
    cantidad = cubiertos = recibidos = triples = superpuestos = 0
    mixtas = varias = total = 0
    for n in range(3,10):
        for C in combinations(product(range(3),repeat=2),n):
            A = caras(C)
            cantidad += 1
            for tam in (1,3):
                clases = [[i] for i in range(n)]
                if tam>1:
                    clases[0].extend([n,n+1])
                B = preparar(A,clases)
                if B is None:
                    continue
                m = sum(map(len,clases))
                masas = [1+(i+cantidad)%4 for i in range(m)]
                cubiertos += 1
                total += verificar(B,masas)
                mixtas += tam>1
                varias += any(all(ar) and max(map(len,ar))>1 and not tri for _,ar,tri in A)
                recibidos += any(tri and any(ar) for _,ar,tri in A)
                triples += any(all(ar) and not tri for _,ar,tri in A)
                superpuestos += any(max(map(len,ar))>1 for _,ar,_ in A)
    print('Subconjuntos de la cuadrícula 3 por 3 con al menos tres centros',cantidad)
    print('Instancias de rango tres dentro de las reglas',cubiertos)
    print('Sitios',total)
    print('Con primera clase de tres puntos',mixtas)
    print('Con centros receptores',recibidos)
    print('Con cruces triples externos',triples)
    print('Con rayos superpuestos en una cara',superpuestos)
    print('Con rayos superpuestos en un cruce triple externo',varias)


def cruces():
    # En el origen concurren dos rayos de cada dirección.
    A = caras([(1,0),(2,0),(0,3),(0,4),(-5,-5),(-6,-6)])
    assert any(list(map(len,ar))==[2,2,2] and not tri for _,ar,tri in A)
    sitios = 0
    for u,v,w in product(range(1,5),repeat=3):
        clases = []
        i = 0
        for k in [u,1,v,1,w,1]:
            clases.append(list(range(i,i+k)))
            i += k
        datos = preparar(A,clases)
        assert datos is not None
        sitios += verificar(datos,[1+(j+j//3)%4 for j in range(i)])
    print('Ensayos con seis rayos en un cruce exterior',64,'sitios',sitios)


def familia():
    A = caras(base)
    total = T = 0
    for m in range(1,41):
        clases = [list(range(i*m,(i+1)*m)) for i in range(9)]
        B = preparar(A,clases,True)
        assert len(B[0])==9*((3*m*m+3)//4)
        assert rango_f3(B[0])==9*m-1
        total += len(B[0])
        if m<=12:
            for pesos in ([1]*(9*m), [1+(3*i+m)%5 for i in range(9*m)]):
                T += verificar(B,pesos,True)
    print('Núcleo de dimensión uno para m de 1 a 40. Ternas',total)
    print('Particiones y numeradores para m de 1 a 12. Ensayos',24,'sitios',T)


if __name__=='__main__':
    comprobar_menor()
    banco()
    cruces()
    familia()
