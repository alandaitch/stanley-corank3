"""Verificación independiente mediante barrido de dos coordenadas y ecuaciones diferenciales."""
from collections import Counter, defaultdict
from itertools import combinations
from sympy import Matrix, Rational, eye


def datos():
    P = [(8,11,24),(8,23,12),(8,31,4),(10,27,6),(12,11,20),(14,13,16),
         (14,23,6),(16,19,8),(18,11,14),(18,15,10),(18,21,4),(20,17,6),
         (24,15,4),(10,19,14),(14,17,12),(12,21,10)]
    P += [(4+4*i,7,32-4*i) for i in range(1,8)]
    P += [(4+4*i,6,33-4*i) for i in range(1,9)]
    P += [(4,y,39-y) for y in (4,8,12,16,20,26,30,31,35)]
    d = [(0,0),(0,2),(0,0),(1,0),(0,0),(-1,1),(1,0),(0,0),(-1,0),(-1,0),
         (1,-1),(0,-1),(0,0),(-1,2),(-1,1),(0,1)]+[(0,0)]*24
    d = [(x,y,-x-y) for x,y in d]
    R = [tuple(161*x+j*t for x,t in zip(p,(1,1,-2))) for j,p in enumerate(P)]
    assert len(P)==len(d)==len(R)==len(set(P))==40
    assert all(sum(p)==43 and min(p)>0 for p in P)
    assert all(len(set(c))==40 for c in zip(*R))
    return P,d,R


def positivos(R):
    def altura(x,y):
        return max([0]+[c for a,b,c in R if a>x and b>y])
    B = []
    for x in sorted([0]+[p[0] for p in R]):
        for y in sorted([0]+[p[1] for p in R]):
            z = altura(x,y)
            if x and altura(x-1,y)<=z:
                continue
            if y and altura(x,y-1)<=z:
                continue
            B.append((x,y,z))
    return B


def negativos(R):
    lista = []
    for p in R:
        for i in range(3):
            v = max([0]+[q[i] for q in R if all(q[j]>p[j] for j in range(3) if i!=j)])
            lista.append(tuple(v if k==i else x for k,x in enumerate(p)))
    return lista


def meta():
    a = (4,4,4,4,4,4,4,4,1,6,4)
    largas = [(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6)]
    lineas = largas+[p for p in combinations(range(11),2) if not any(set(p)<=set(L) for L in largas)]
    assert len(lineas)==45
    J = Counter(sum(a[i] for i in L) for L in lineas)
    K = Counter()
    for i,peso in enumerate(a):
        K[peso] += sum(i in L for L in lineas)-1
    return J,K


def perfil(P):
    ideal = set()
    for a,b,c in P:
        for x in range(a):
            for y in range(b):
                ideal.update((x,y,z) for z in range(c))
    h = Counter(map(sum,ideal))
    print('Monomios distintos',len(ideal))
    assert len(ideal)==9304
    v = Counter()
    for j in range(44):
        v[43-j] = (j==0)-h[j]+3*h[j-1]-3*h[j-2]+h[j-3]
    J,K = meta()
    J[0] = 40
    J.subtract(K)
    assert v==J


def cotas(pares):
    limite_inferior,limite_superior = [],[]
    for a,b in pares:
        assert a>=0
        if b>0:
            limite_inferior.append(Rational(-a,b))
        elif b<0:
            limite_superior.append(Rational(-a,b))
    return max(limite_inferior),min(limite_superior)


def principal():
    P,d,R = datos()
    perfil(P)
    B = positivos(R)
    N = negativos(R)
    assert len(B)==81 and len(N)==120
    I = eye(80)
    def fila(p,i):
        return I.row(2*p+i) if i<2 else -I.row(2*p)-I.row(2*p+1)
    def etiqueta(b):
        f = I.row(0)*0
        m = 43
        for i,y in enumerate(b):
            if y:
                p, = [p for p,r in enumerate(R) if r[i]==y]
                f -= fila(p,i)
                m -= P[p][i]
        return m,f
    direccion = Matrix([x for par in d for x in par[:2]])
    masas = [etiqueta(b) for b in B]
    duraciones = [etiqueta(b) for b in N]
    entradas = defaultdict(list)
    salidas = defaultdict(list)
    for i,(m,f) in enumerate(masas):
        entradas[m,f.dot(direccion)].append(i)
    for i,(m,f) in enumerate(duraciones):
        salidas[m,f.dot(direccion)].append(i)

    J,K = meta()
    lineas,individuales = Counter(),Counter()
    ecuaciones = []
    segundo = []
    nombres = []
    def aporte(b):
        return int(b[2]==0)
    enlaces = 0
    for clave in sorted(entradas.keys()|salidas.keys()):
        xs,ys = entradas[clave],salidas[clave]
        t = min(len(xs),len(ys))
        enlaces += t
        for j,k in zip(xs,ys):
            ecuaciones.append(masas[j][1]-duraciones[k][1])
            segundo.append(aporte(N[k])-aporte(B[j]))
            nombres.append(('par',j,k))
        if len(xs)+len(ys)>2*t:
            assert clave[1]==0
        for i in xs[t:]:
            lineas[clave[0]] += 1
            ecuaciones.append(masas[i][1])
            segundo.append(int(clave[0] in (5,7))-aporte(B[i]))
            nombres.append(('recta',i,clave[0]))
        for i in ys[t:]:
            individuales[clave[0]] += 1
            ecuaciones.append(duraciones[i][1])
            segundo.append(int(clave[0]==1)-aporte(N[i]))
            nombres.append(('peso',i,clave[0]))
    assert lineas==J and individuales==K
    for clave in sorted(entradas.keys()|salidas.keys()):
        print('Clase',clave,'entradas',len(entradas[clave]),'duraciones',len(salidas[clave]))
    assert ('recta',13,5) in nombres
    assert B[13]==(R[32][0],R[16][1],R[33][2])
    indices = [48]+list(range(50,69,3))+[93,94,95,98]
    assert all(('peso',i,4) in nombres for i in indices)
    assert sum((duraciones[i][1] for i in indices),Matrix.zeros(1,80))==masas[13][1]
    assert sum(aporte(N[i]) for i in indices)==1+aporte(B[13])
    A = Matrix.vstack(*ecuaciones)
    print('Entradas',len(B),'duraciones',len(N),'parejas',enlaces)
    print('Sistema en desplazamientos',A.shape,'rango',A.rank())
    nucleo = A.nullspace()
    assert A*direccion==Matrix.zeros(A.rows,1)
    assert len(nucleo)==1
    u = Matrix(segundo)
    ampliada = A.row_join(u)
    print('Rango aumentado al variar a_8',ampliada.rank())
    assert ampliada.rank()==80
    certificados = [v for v in A.T.nullspace() if v.dot(u)]
    v = min(certificados,key=lambda r:sum(bool(x) for x in r))
    print('Testigo de incompatibilidad',[(y,nombres[i]) for i,y in enumerate(v) if y], v.dot(u))
    # Intercambio entre dos parejas coincidentes en t=0.
    i0,i1 = (entradas[6,b][0] for b in (-1,1))
    j0,j1 = (salidas[6,b][0] for b in (-1,1))
    cambiada = A.copy()
    cambiada[nombres.index(('par',i0,j0)),:] = masas[i0][1]-duraciones[j1][1]
    cambiada[nombres.index(('par',i1,j1)),:] = masas[i1][1]-duraciones[j0][1]
    assert cambiada.rank()==80
    print('Parejas de masa seis intercambiadas', (i0,j0), (i1,j1), 'rango',cambiada.rank())
    pares = []
    for i,b in enumerate(B):
        for j,p in enumerate(N):
            if all(x<=y for x,y in zip(b,p)):
                m,f = masas[i]
                t,g = duraciones[j]
                pares.append((m-t,(f-g).dot(direccion)))
    assert len(pares)==240 and cotas(pares)==(Rational(-1,2),Rational(1,2))
    assert B[20]==(R[35][0],R[13][1],R[36][2])
    assert B[21]==(R[36][0],R[13][1],R[1][2])
    assert N[107]==(R[35][0],R[35][1],R[36][2])
    assert N[109]==(R[36][0],R[13][1],R[36][2])
    print('Incidencias',len(pares),'intervalo',cotas(pares))
    for b in sorted(set(v for u,v in pares)):
        valores = [u for u,v in pares if v==b]
        print('Pendiente',b,'filas',len(valores),'mínimo',min(valores))
    ordenes = []
    for k in range(3):
        eje = sorted(range(len(R)),key=lambda i:R[i][k])
        for i,j in zip(eje,eje[1:]):
            ordenes.append((P[j][k]-P[i][k],d[j][k]-d[i][k]))
    print('Comparaciones de coordenadas',len(ordenes),'intervalo',cotas(ordenes))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    principal()
