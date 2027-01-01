"""Control independiente de HCLX1 y HCLX2. Reutiliza el control independiente de ATRX."""
from collections import Counter, defaultdict
from itertools import product, combinations
from random import Random
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parents[1]/"revision_asignar_tres_rayos"/"revision.py"
atrev = run_path(str(base))
caras = atrev['caras']
verificar = atrev['verificar']
R = range(3)
rng = Random(20270101)


def normal(C,ar,t):
    if t:
        return C[t[0]]
    if ar[0]:
        y = C[ar[0][0]][1]
    if ar[1]:
        x = C[ar[1][0]][0]
    if ar[2]:
        a,b = C[ar[2][0]]
        if not ar[0]:
            y = x-a+b
        if not ar[1]:
            x = y+a-b
    return x,y


def soporte(c,k):
    x,y = c
    return [(y,-x),(x,-y),(x-y,x)][k]


def refinar(fijo,A,B,F,eleg):
    # A son las listas de entrada. B son las listas de salida.
    niveles = []
    exponente = 0
    for i in R:
        a = A[i]
        elegido = eleg.get(i)
        k = a.index(elegido) if i in eleg else min(B[i].index(p) for p in F)
        negativos = [-(4**(exponente+j+1)) for j in range(k)]
        exponente += k
        h = len(a)-k-int(i in eleg)
        positivos = [4**(exponente+j+1) for j in range(h)]
        exponente += h
        deltas = negativos[::-1]+([0] if i in eleg else [])+positivos
        assert len(deltas)==len(a) and len(set(deltas))==len(a)
        niveles.append(dict(zip(a,deltas)))
    funcion = set()
    for i in R:
        j,k = i-2,i-1
        for a,b in product(set(niveles[j].values())|{0},set(niveles[k].values())|{0}):
            d = [0,0,0]
            d[i],d[j],d[k] = -a-b,a,b
            funcion.add(tuple(d))
    salida = []
    for d in sorted(funcion):
        # Elegir lambda con lambda_3=0.
        l = [-d[1],d[0],0]
        ar = [set() for _ in R]
        g = [v.copy() for v in fijo]
        for i in R:
            j,k = i-2,i-1
            assert d[i]==l[j]-l[k]
            for p,z in niveles[i].items():
                if d[i]==z:
                    ar[i].add(p)
                else:
                    g[j if d[i]>z else k].append(p)
        tri = []
        M = [j for j in R if l[j]==max(l)]
        if len(M)==3:
            tri = F
            assert {p for a in ar for p in a}==set(eleg.values())
        elif len(M)==2:
            ar[3-sum(M)].update(F)
        else:
            g[M[0]].extend(F)
        if not tri:
            if sum(map(bool,ar))<2:
                continue
            assert sum(map(bool,ar))==2
        listas = [[p for p in B[i] if p in ar[i]] for i in R]
        assert list(map(set,listas))==ar
        salida.append((g,listas,tri,[]))
    return salida


def comprobar(C,tamanos,completos,elegir,huecos=None):
    assert len(C)==len(set(C))
    F = {}
    n = 0
    for c,s in zip(C,tamanos):
        F[c] = list(range(n,n+s))
        n += s
    masas = [rng.randint(1,3) for _ in range(n)]
    D = {}
    for fijo,ar,t in caras(C):
        c = normal(C,ar,t)
        assert c not in D
        D[c] = ([[p for a in g for p in F[C[a]]] for g in fijo],
                [{p for a in g for p in F[C[a]]} for g in ar])
    assert set(C)<=set(D)
    A = {c:[[] for _ in R] for c in D}
    B = {c:[[] for _ in R] for c in D}
    E = {c:{} for c in C}
    usadas = {}
    for i in R:
        soportes = defaultdict(list)
        for c in D:
            if c in F or D[c][1][i]:
                s,v = soporte(c,i)
                soportes[s].append((v,c))
        for eventos in soportes.values():
            lista = []
            anterior = None
            for v,c in sorted(eventos):
                assert set(lista)==D[c][1][i]
                A[c][i] = lista[:]
                if c in F:
                    if c in completos and len(lista)>1:
                        assert anterior in completos and anterior not in usadas
                        assert all(not D[anterior][1][j] for j in R if j!=i)
                        usadas[anterior] = c
                    p = None if c in completos else elegir(c,i,F,lista)
                    if p is not None:
                        assert p in lista
                        E[c][i] = p
                        pos = lista.index(p)+rng.randrange(2)
                    else:
                        pos = rng.randrange(len(lista)+1)
                    lista[pos:pos] = rng.sample(F[c],len(F[c]))
                B[c][i] = lista[:]
                anterior = c
    L = {c: F[c]+(sum(A[c],[]) if c in completos else list(E[c].values())) for c in C}
    for q,p in usadas.items():
        assert set(L[q])<set(L[p])
    largas = [L[c] for c in C if c not in usadas and len(L[c])>=2]
    externas = {}
    if huecos:
        m,puntos = huecos
        for c in puntos:
            assert c in A and c not in F
            assert min(map(len,A[c]))>=m
            externas[c] = [a for a in product(range(m),repeat=3) if sum(a)==3*(m-1)//2]
            for a in externas[c]:
                largas.append([A[c][i][a[i]] for i in R])
    pares = set(combinations(range(n),2))
    for l in largas:
        assert len(l)==len(set(l))
        for par in combinations(sorted(l),2):
            pares.remove(par)
    if any(len(l)==n for l in largas):
        return 0,F,largas
    piezas = []
    for c,(fijo,_) in D.items():
        if c in completos:
            piezas.append((fijo,A[c],F[c],[]))
        elif c in F:
            piezas.extend(refinar(fijo,A[c],B[c],F[c],E[c]))
        else:
            piezas.append((fijo,A[c],[],externas.get(c,[])))
    T = verificar((largas,largas+sorted(pares),piezas),masas)
    return T,F,largas


def rejilla(m,s):
    C = list(product(range(1,m+1),repeat=2))

    def elegir(c,i,F,lista):
        x,y = c
        if 1<x<m and 1<y<m:
            q = [(x+1,y),(x,y+1),(x-1,y-1)][i]
            return F[q][i%s]

    T,F,L = comprobar(C,[s]*len(C),set(),elegir)
    grandes = [l for l in L if len(l)==s+3]
    assert len(grandes)==(m-2)**2
    assert len(L)==len(grandes)+(4*m-4)*(s>=2)
    grados = Counter(p for l in grandes for p in l)
    for c in product(range(3,m-1),repeat=2):
        for p in F[c]:
            assert grados[p]>=1+3//s
    return T


def brazos(m,con_clases=False):
    C = [(0,0)]+[(r,0) for r in range(1,m+1)]+[(0,r) for r in range(1,m+1)]
    C.extend([(-r,-r) for r in range(1,m+1)])
    completos = set(C)
    C += [(r,-2*m-t) for r,t in product(range(1,m+1),repeat=2)]

    def elegir(c,i,F,lista):
        r,y = c
        t = -2*m-y
        if i==1:
            return F[r,0][0]
        if r<m and t<m:
            z = (r+1,y) if i==0 else (r-1,y-1)
            if z in F:
                return F[z][0]

    tam = [rng.randint(1,3) if con_clases and c in completos else 1 for c in C]
    T,F,L = comprobar(C,tam,completos,elegir)
    colineales = {p for c in completos for p in F[c]}
    assert set(max(L,key=len))==colineales
    for r in range(2,m):
        p = F[r,0][0]
        assert sum(len(l)==4 and p in l for l in L)==m-1
    return T


def varios():
    def elegir(c,i,F,lista):
        if lista and rng.randrange(4):
            return rng.choice(lista)

    total = sitios = 0
    zona = list(product(range(3),repeat=2))
    for m in range(3,10):
        for C in combinations(zona,m):
            T,_,_ = comprobar(C,[rng.randint(1,3) for _ in C],set(),elegir)
            total += T>0
            sitios += T
    print('Subconjuntos de la cuadrícula de tres por tres. Rango tres',total,'sitios',sitios)


def vacias(m):
    n = 48*m*m
    lado = 8*m
    C = [(x,y) for x,y in product(range(1,lado+1),repeat=2) if x%2==0 or y%2==0]
    assert len(C)==n
    puntos = list(product(range(2*m+1,6*m+1,2),repeat=2))
    assert len(puntos)==4*m*m

    def elegir(c,i,F,lista):
        x,y = c
        if 3<=x<=lado-2 and 3<=y<=lado-2:
            dx,dy = [(1,0),(0,1),(-1,-1)][i]
            for d in (1,2):
                q = x+d*dx,y+d*dy
                if q in F:
                    return F[q][0]
            raise AssertionError

    T,F,L = comprobar(C,[1]*n,set(),elegir,(m,puntos))
    assert set(map(len,L))=={3,4}
    cuenta = sum(len(l)==3 for l in L)
    assert cuenta==4*m*m*((3*m*m+3)//4) and 768*cuenta>=n*n
    grados = Counter(p for l in L if len(l)==4 for p in l)
    for (x,y),[p] in F.items():
        if 5<=x<=lado-4 and 5<=y<=lado-4:
            assert grados[p]==4
    print('Con huecos. Centros',n,'ternas',cuenta,'sitios',T)


if __name__=='__main__':
    varios()
    print('Cuadrículas de lado 5 a 8 y clases de 1 a 3. Sitios',
          sum(rejilla(m,s) for m,s in product(range(5,9),range(1,4))))
    print('Tres brazos con m de 2 a 9. Sitios',sum(brazos(m) for m in range(2,10)))
    print('Tres brazos con clases de 1 a 3. Sitios',sum(brazos(m,True) for m in range(2,10)))
    vacias(1)
    vacias(2)
    vacias(3)
