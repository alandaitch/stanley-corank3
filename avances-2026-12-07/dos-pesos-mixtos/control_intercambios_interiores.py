"""Comprobá el ejemplo de Intercambios interiores. Python 3.12, biblioteca estándar."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product

EJES = range(3)
H = 40
N = 187
W, S, U = 17, 4, 30
ORIGINALES = [(8,11,24),(8,23,12),(8,31,4),(10,27,6),
              (12,11,20),(14,13,16),(14,23,6),(16,19,8),
              (18,11,14),(18,15,10),(18,21,4),(20,17,6),
              (24,15,4),(10,19,14),(14,17,12),(12,21,10)]
ORIGINALES += [(4+4*i,7,32-4*i) for i in range(1,8)]
ORIGINALES += [(4+4*i,6,33-4*i) for i in range(1,9)]
ORIGINALES += [(4,y,39-y) for y in (4,8,12,16,20,26,30,31,35)]
PENDIENTES = [(0,0),(0,2),(0,0),(1,0),(0,0),(-1,1),(1,0),(0,0),
              (-1,0),(-1,0),(1,-1),(0,-1),(0,0),(-1,2),(-1,1),(0,1)]
T = [(a,b,-a-b) for a,b in PENDIENTES]+[(0,0,0)]*24
CAMARA = [tuple(161*x+(1,1,-2)[i]*r for i,x in enumerate(p)) for r,p in enumerate(ORIGINALES)]


def sitios(doble_t):
    # Se trabaja con el parámetro duplicado y con sitios de coordenadas enteras.
    Q = []
    for p,d in zip(ORIGINALES[:16],T[:16]):
        x,y,z = p
        base = (4*W+(x-4)*W, 4*(S+U)+(y-7)*W, z*W)
        cuatro = tuple(m+2*doble_t*v for m,v in zip(base,d))
        assert all(c%4==0 for c in cuatro)
        Q.append(tuple(c//4 for c in cuatro))
    Q += [(W+i*W,S+U,(8-i)*W) for i in range(1,8)]
    Q += [(W+i*W,U,(8-i)*W+S) for i in range(1,9)]
    valores = [W,2*W,3*W,4*W,5*W,5*W+U,6*W+U,6*W+U+S,7*W+U+S]
    Q += [(W,y,8*W+S+U-y) for y in valores]
    assert len(Q)==H and all(sum(p)==N and min(p)>0 for p in Q)
    return Q


def matroide():
    pesos = [W]*8+[S,U,W]
    largas = [(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6)]
    rectas = largas+[p for p in combinations(range(11),2) if not any(set(p)<=set(L) for L in largas)]
    assert all(sum(set(p)<=set(L) for L in rectas)==1 for p in combinations(range(11),2))
    entradas = Counter(sum(pesos[i] for i in L) for L in rectas)
    salidas = Counter()
    for i,a in enumerate(pesos):
        salidas[a] += sum(i in L for L in rectas)-1
    assert not entradas&salidas and sum(pesos)==N
    assert H==1+sum(salidas.values())-sum(entradas.values())
    return entradas,salidas


def vector(P,b):
    return tuple(P[r][i] if r>=0 else 0 for i,r in enumerate(b))


def etiquetas():
    F = CAMARA
    assert len(set(map(sum,F)))==1 and all(len(set(col))==H for col in zip(*F))
    M = []
    for b in product(range(-1,H),repeat=3):
        B = vector(F,b)
        if not all(p<0 or all(F[p][i]>B[i] for i in EJES if i!=j) for j,p in enumerate(b)):
            continue
        if not any(all(p[i]>B[i] for i in EJES) for p in F):
            M.append(b)
    M.sort(key=lambda b:vector(F,b))
    D = []
    for p in F:
        for i in EJES:
            q = max((r for r,s in enumerate(F) if all(s[j]>p[j] for j in EJES if j!=i)),
                    key=lambda r:F[r][i],default=-1)
            r = len(D)//3
            D.append(tuple(q if j==i else r for j in EJES))
    assert len(M)==2*H+1 and len(D)==3*H
    return M,D


def margen(Q,b,c):
    return sum(vector(Q,c))-sum(vector(Q,b))


def intervalo(Q,M,D):
    inferior, superior = [],[]
    total = 0
    for b,c in product(M,D):
        if all(x<=y for x,y in zip(vector(CAMARA,b),vector(CAMARA,c))):
            total += 1
            assert sum(x!=y for x,y in zip(b,c))==1
            m = margen(Q,b,c)
            pendiente = margen(T,b,c)
            assert m>=0
            if pendiente:
                raiz = Fraction(-1,2)-Fraction(m,pendiente)
                (inferior if pendiente>0 else superior).append(raiz)
    assert total==6*H and max(inferior)==-2 and min(superior)==0
    print('Incidencias', total, 'intervalo', max(inferior), min(superior))


def fila(b):
    f = [0]*(3*H)
    for i,p in enumerate(b):
        if p>=0:
            f[3*p+i] = -1
    return f


def rango_modular(filas, primo):
    base = {}
    for fila_original in filas:
        f = [x%primo for x in fila_original]
        for j in range(3*H):
            if not f[j]:
                continue
            if j not in base:
                a = pow(f[j],-1,primo)
                base[j] = [x*a%primo for x in f]
                break
            f = [(x-f[j]*y)%primo for x,y in zip(f,base[j])]
    return len(base)


def sistema(Q,M,D,entradas,salidas):
    pos, neg = defaultdict(list), defaultdict(list)
    for b in M:
        pos[N-sum(vector(Q,b))].append(b)
    for c in D:
        neg[N-sum(vector(Q,c))].append(c)
    filas = [fila((p,p,p)) for p in range(H)]
    requeridas, fijas = Counter(),Counter()
    pares = 0
    for v in sorted(set(pos)|set(neg)):
        m,d = pos[v],neg[v]
        k = min(len(m),len(d))
        pares += k
        requeridas[v] = len(m)-k
        fijas[v] = len(d)-k
        filas.extend([x-y for x,y in zip(fila(b),fila(c))] for b,c in zip(m,d))
        filas.extend(map(fila,m[k:]+d[k:]))
    assert requeridas==entradas and fijas==salidas
    direccion = [v for p in T for v in p]
    assert any(direccion)
    assert all(sum(x*y for x,y in zip(f,direccion))==0 for f in filas)
    r = rango_modular(filas,1009)
    assert r==3*H-1
    print('Parejas',pares,'filas',len(filas),'rango módulo 1009',r)


def todas_las_camaras(doble_t,entradas,salidas):
    Q = sitios(doble_t)
    assert all(Q[p][i]!=Q[q][i] or T[p][i]==T[q][i]
               for p,q in combinations(range(H),2) for i in EJES)
    clases = defaultdict(set)
    for v in set(entradas)|set(salidas):
        clases[v].add(0)
    for p,x in enumerate(Q):
        for i in EJES:
            B = max((y[i] for y in Q if all(y[j]>x[j] for j in EJES if j!=i)),default=0)
            if B==0:
                clases[x[i]].add(T[p][i])
            for q,y in enumerate(Q):
                if p!=q and y[i]>=B and all(y[j]>=x[j] for j in EJES if j!=i):
                    clases[x[i]-y[i]].add(T[p][i]-T[q][i])
    assert all(len(c)==1 for c in clases.values())
    print('t',Fraction(doble_t,2),'masas y pendientes',sorted((v,next(iter(c))) for v,c in clases.items()))


def afuera(doble_t):
    Q = sitios(doble_t)
    def contar(k):
        return sum(any(i<x and j<y and k-i-j<z for x,y,z in Q)
                   for i in range(k+1) for j in range(k+1-i))
    h = [contar(k) for k in range(137,141)]
    coef = h[0]-3*h[1]+3*h[2]-h[3]
    assert coef==8
    print('t',Fraction(doble_t,2),'grados 137 a 140',h,'coeficiente',coef)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Activá las aserciones')
    A,B = matroide()
    print('Rectas',sorted(A.items()),'duraciones',sorted(B.items()))
    M,D = etiquetas()
    Q = sitios(-1)
    sistema(Q,M,D,A,B)
    intervalo(Q,M,D)
    for u in (-3,-1):
        todas_las_camaras(u,A,B)
    assert A[47]==9 and B[47]==0
    for u in (-5,1):
        afuera(u)
