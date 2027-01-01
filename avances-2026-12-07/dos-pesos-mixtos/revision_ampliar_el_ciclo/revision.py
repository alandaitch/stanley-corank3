"""Control independiente de CTRX1. Solo necesita la tabla del texto."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
from random import Random
import sys


def leer():
    ruta = Path(__file__).resolve().parents[1]/"AMPLIAR_EL_CICLO.md"
    if len(sys.argv)>1:
        ruta = Path(sys.argv[1])
    lineas = ruta.read_text(encoding="utf8").split("~~~text\n")[1].split("~~~")[0].splitlines()
    assert len(lineas)==50
    bloques = {}
    for k in range(10):
        L = lineas[5*k:5*k+5]
        r,palabra = L[0].split()
        assert int(r)==10+k==len(palabra)
        datos = []
        for nombre,f in zip("XYUV",L[1:]):
            assert f.split()[0]==nombre
            fila = list(map(int,f.split()[1:]))
            assert len(fila)==int(r)
            datos.append(fila)
        bloques[int(r)] = palabra, list(zip(*datos))
    return bloques


def roles(i,letra,n=None):
    # Los índices 0,1,2 de papel representan z,x,y, respectivamente.
    E = (i,i+1,i+3)
    giro = list(permutations(E))[int(letra)]
    return tuple((v%n if n else v,k) for k,v in enumerate(giro))


def comparar(X,Y,c,a,b):
    return X[c]<X[a]<X[b] and Y[c]<Y[b]<Y[a] and X[a]-Y[b]==X[c]-Y[c]


def filas(f):
    x,y,u,v = f
    return ((x,u,1),(y,v,-1),(x-y,u-v,2))


def controles(B):
    mismo = 0
    pos = 0
    for r,(w,lista) in B.items():
        assert lista[:3]==[(0,0,0,0),(13,9,0,0),(21,15,0,0)]
        for col in zip(*map(filas,lista)):
            assert len(set(F for F,D,g in col))==r
            assert all(abs(D)<=6 and abs(g-D)<=8 for F,D,g in col)
        # Los dos extremos dan la igualdad afín. El segundo prueba la pendiente.
        X,Y,U,V = zip(*(lista+[(x,y,1,-1) for x,y,_,_ in lista[:3]]))
        for i in range(r):
            ordenes = [(c,a,b) for c,a,b in permutations([i,i+1,i+3])
                       if comparar(X,Y,c,a,b)]
            orden = tuple(p for p,j in roles(i,w[i]))
            assert ordenes==[orden]
            c,a,b = orden
            assert X[a]+U[a]-Y[b]-V[b]==X[c]+U[c]-Y[c]-V[c]
            pos += 1
        for f,h in product(B[10][1],lista):
            for (F,D,g),(M,E,j) in zip(filas(f),filas(h)):
                if F==M:
                    assert g==j and D+E!=g
                    mismo += 1
    print('Posiciones',pos,'comparaciones',30*pos,'constantes coincidentes',mismo)


def ciclo(B,r,q,base):
    bloques = [r]+[10]*q
    palabra = ''.join(B[k][0] for k in bloques)
    X,Y = [],[]
    H = base**len(bloques)
    t = [base**j for j in range(len(bloques))]
    for i,k in enumerate(bloques):
        j = (i+1)%len(bloques)
        for x,y,u,v in B[k][1]:
            X.append(x*H+(1-u)*t[j-1]+u*t[j])
            Y.append(y*H-(1+v)*t[j-1]+v*t[j])
    n = len(palabra)
    assert len(set(X))==len(set(Y))==len(set(x-y for x,y in zip(X,Y)))==n
    T = [roles(i,a,n) for i,a in enumerate(palabra)]
    for e in T:
        assert comparar(X,Y,*(p for p,k in e))
    return T


def plan(T):
    por_punto = defaultdict(set)
    for E in T:
        for p,k in E:
            por_punto[p].add(k)
    assert max(map(len,por_punto.values()))<=2
    vivos = set(range(len(T)))
    pasos = []
    rondas = 0
    while vivos:
        frecuencias = Counter(r for i in vivos for r in T[i])
        bajas = [(i,min(r for r in T[i] if frecuencias[r]==1))
                 for i in sorted(vivos) if min(frecuencias[r] for r in T[i])==1]
        assert bajas
        vivos.difference_update(i for i,r in bajas)
        pasos.extend(bajas)
        rondas += 1
    assert rondas<=5
    return rondas,list(reversed(pasos))


def ventanas(B):
    # Las ventanas son lineales. Cada ronda descarta tres letras en cada extremo.
    bloque = B[10][0]
    puras = {(bloque*4)[i:i+31] for i in range(10)}
    todas = set(puras)
    for w,_ in B.values():
        extendida = bloque*3+w+bloque*3
        toca = {extendida[i:i+31] for i in range(30+len(w))}
        todas.update(toca)
        corto = w+bloque*5
        assert toca|puras=={(corto*2)[i:i+31] for i in range(len(corto))}
    for v in sorted(todas):
        T = [roles(i,a) for i,a in enumerate(v)]
        assert len({k for e in T for p,k in e if p==15})<=2
        vivos = [True]*31
        for d in range(1,6):
            c = Counter(r for i,e in enumerate(T) if vivos[i] for r in e)
            vivos = [3*d<=i<31-3*d and vivos[i] and all(c[r]>=2 for r in e)
                     for i,e in enumerate(T)]
        assert not vivos[15]
    print('Ventanas distintas de ancho 31',len(todas),'fases puras',len(puras))


def ordenar(m,parcial,rng):
    """Realizar dos órdenes de borde con centros interiores a la fibra."""
    ordenes = dict(parcial)
    assert len(ordenes)<=2
    for k in range(3):
        if len(ordenes)<2 and k not in ordenes:
            ordenes[k] = rng.sample(range(m),m)
    # En orden de papeles z creciente, x decreciente, y creciente.
    coordenadas = []
    for i in range(m):
        z,x,y = (None if k not in ordenes else ordenes[k].index(i) for k in range(3))
        if x is not None:
            x = -x
        if z is None:
            y *= m+1
            z = x-y
        elif x is None:
            z *= m+1
            x = z+y
        else:
            z *= m+1
            y = x-z
        assert z==x-y
        coordenadas.append((z,-x,y))
    for k in range(3):
        valores = [t[k] for t in coordenadas]
        assert len(set(valores))==m
        if k in parcial:
            assert sorted(range(m),key=valores.__getitem__)==parcial[k]


def recubrir(T,pasos,rng,perfecto):
    n = len(T)
    m = [4]*n if perfecto else [rng.randint(1,7) for _ in T]
    puntos = lambda r: range(m[r[0]])
    familias = []
    for E in T:
        h = 4 if perfecto else rng.randint(0,min(m[p] for p,k in E))
        familias.append(list(zip(*(rng.sample(puntos(r),h) for r in E))))
    O = {}
    for i,r in pasos:
        a,b = [s for s in T[i] if s!=r]
        assert r not in O
        for s in (a,b):
            if s not in O:
                O[s] = rng.sample(puntos(s),len(puntos(s)))
        # Ordenar en sentido inverso al primer papel ya fijado.
        f = {l[T[i].index(a)]:l[T[i].index(r)] for l in familias[i]}
        prefijo = [f[j] for j in reversed(O[a]) if j in f]
        O[r] = prefijo+[j for j in puntos(r) if j not in prefijo]
    for E,A in zip(T,familias):
        vectores = [tuple(O[r].index(p) for r,p in zip(E,t)) for t in A]
        for u,v in combinations(vectores,2):
            assert any(i<j for i,j in zip(u,v)) and any(i>j for i,j in zip(u,v))
    for p in range(n):
        ordenar(m[p],{k:O[p,k] for k in range(3) if (p,k) in O},rng)
    return sum(map(len,familias))


def ejecutar():
    B = leer()
    controles(B)
    ventanas(B)
    rng = Random(3701)
    dist = Counter()
    a = b = t = 0
    for r,q in product(range(10,20),list(range(11))+[20,50,100]):
        T = ciclo(B,r,q,64)
        assert T==ciclo(B,r,q,32)
        d,pasos = plan(T)
        dist[d] += 1
        if q<=5:
            a += recubrir(T,pasos,rng,True)
            b += recubrir(T,pasos,rng,False)
            t += 1
    print('Ciclos con centros racionales en bases 64 y 32',sum(dist.values()),'por rondas',sorted(dist.items()))
    print('Recubrimientos perfectos',t,'ternas',a)
    print('Familias parciales',t,'ternas',b)


if __name__=='__main__':
    ejecutar()
