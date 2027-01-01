"""Pruebas finitas para CADENAS_DE_CENTROS_COLINEALES.md."""

from collections import Counter
from itertools import accumulate
from math import comb
from platform import python_version

from control_tres_unitarios_colineales import cortas, particiones, perfiles, redistribucion


rama = Counter()


def dividir(s, largas, C, u):
    """Devuelve dos cadenas de composiciones compatibles."""
    T = u*s-2*C-sum(largas)
    if u == 3:
        U,V,W = redistribucion(s,largas,C,T)
        return [U],[V,W]
    q = sum(largas)-s
    m = s-q-sum(k-3 for k in largas)
    i = 0
    if q>0 and m>=2:
        while sum(largas[:i])<q:
            i += 1
    elif q>0 and (m==0 or max(largas)>3):
        i = len(largas)//2
    elif q>0:
        assert m==1
        j = len(largas)//2
        return ([[3]*j+[1]*2,[3]+[1]*(s-3)]+[[1]*s for _ in range(u-3)],
                [[3]*j+[2]*C+[1]*(2-2*C)])
    primeras = [list(L)+cortas(s-sum(L)) for L in (largas[:i],largas[i:])]
    U,V = sorted(primeras,key=lambda A:sum(k%2 for k in A))
    P = sum((cortas(k) for k in U), [])
    X = [U] + [P.copy() for _ in range(u-2)]
    faltan = T-sum(L.count(1)for L in X+[V])
    assert faltan>=0 and not faltan%2
    for fila in [V]+X[::-1]:
        while faltan and 2 in fila:
            i = fila.index(2)
            fila[i:i+1] = [1,1]
            faltan -= 2
    assert not faltan
    return X,[V]


def comprobar(X,Y,s):
    for cadena in X,Y:
        cortes = set()
        for fila in cadena:
            assert sum(fila)==s and min(fila)>0
            siguientes = set(accumulate(fila))
            assert cortes <= siguientes
            cortes = siguientes


def reordenar(X,vertice):
    grupos = []
    for i,k in enumerate(X[0]):
        inicio = sum(X[0][:i])
        hijos = []
        for fila in X:
            previo = 0
            bloque = []
            for h in fila:
                if inicio<=previo<inicio+k:
                    bloque.append(h)
                previo += h
            assert sum(bloque)==k
            hijos.append(bloque)
        grupos.append((k,hijos))
    grupos.sort(reverse=vertice)
    return [sum((L[i] for _,L in grupos), []) for i in range(len(X))]


def construir(X,Y,s,g,otras):
    d = s+g
    if d<=2 or d in otras+sum(X+Y, []):
        rama["rango bajo"] += 1
        return set(),X,Y
    def margen(fila):
        return s-sum(k for k in fila if k>2)
    def ancho(fila):
        return max(0,max(fila)-2)
    if g+margen(X[0])<ancho(Y[0]) and g+margen(Y[0])<ancho(X[0]):
        rama["traspaso"] += 1
        if sum(k>=3 for k in X[0])<2:
            X,Y = Y,X
        if len(X)==1:
            X.append(Y.pop())
        k = min(h for h in X[0] if h>=3)
        X[0].remove(k)
        X[0].extend([1]*k)
        X[0].sort(reverse=True)
        X[1]=[k]+[1]*(s-k)
        assert X[0][0]>=k
    comprobar(X,Y,s)
    A,B = ancho(X[0]),ancho(Y[0])
    F = [k for k in sum(X[1:]+Y[1:],[]) if k>2]+otras
    falta = A+B+sum(k-2 for k in F)-d+2
    prohibidos = []
    vertice = False
    if falta>0 and A+B:
        rama["un vértice, activos "+str(int(A>0)+int(B>0))] += 1
        if not A:
            X,Y,A,B = Y,X,B,A
        A = 0
        vertice = True
    elif falta>0 and max(F)-2>=falta:
        rama["un vértice sin activos"] += 1
        k = max(F)
        F.remove(k)
        prohibidos.append((0,0,d-k))
    elif falta>0:
        rama["dos conos aislados"] += 1
        assert d>=7 and max(F)==3 and len(F)==d
        F = F[2:]
        prohibidos.extend([(0,0,d-3),(2,0,d-5)])
    else:
        rama["ordinario"] += 1
    X,Y = reordenar(X,vertice),reordenar(Y,False)
    comprobar(X,Y,s)
    for eje,fila in enumerate([X[0],Y[0]]):
        t = g
        for k in fila:
            if k>=3:
                prohibidos.append((t,0,d-k-t) if eje else (0,t,d-k-t))
            t += k
    if g>=3:
        prohibidos.append((0,0,d-g))
    for k in F:
        prohibidos.append((A,d-k-A,0))
        A += k-2
    assert A+B<=d-2 and all(min(p)>=0 for p in prohibidos)
    M=set()
    for x in range(d-2):
        for y in range(d-2-x):
            z=d-3-x-y
            num=sum(x>=i and y>=j and z>=k for i,j,k in prohibidos)
            assert num<=1
            if not num:
                M.add((x,y,z))
    return M,X,Y


def verificar(M,X,Y,s,g,otras,ax,ay,b):
    """Comprueba las esquinas y el polinomio por grado en la expansión."""
    d = s+g
    n = b*d+ax*len(X)+ay*len(Y)
    r = n-3
    num = Counter({0:1})
    masa_A = n-b*s
    num[n-masa_A] -= 1
    parejas = comb(d,2)-comb(g,2)
    inc = g
    for k in otras:
        parejas -= comb(k,2)
        inc += k
        num[n-b*k] -= 1
    M = {tuple(b*(t+1)-1 for t in m) for m in M}
    antes = 0
    for eje,(cadena,a) in enumerate(((X,ax),(Y,ay))):
        for fila in cadena:
            for k in fila:
                num[n-a-b*k] -= 1
                parejas -= comb(k,2)
            num[n-a] += len(fila)
            inc += s
            base = b*g+antes
            total = base+b*s
            partes = ([base] if base else [])+[b*k for k in fila]
            esquinas = [(c-1,total-c-1) for c in list(accumulate(partes))[:-1]]
            assert all(any((x if eje else y)<=p and z<=q for p,q in esquinas)
                       for x,y,z in M)
            if eje:
                M = {(x,y+a,z)for x,y,z in M} | {(i,a-1,j) for i,j in esquinas}
            else:
                M = {(x+a,y,z)for x,y,z in M} | {(a-1,i,j) for i,j in esquinas}
            antes += a
    assert parejas>=0
    num[n-2*b] -= parejas
    num[n-b] += inc+2*parejas-d
    h = [num[i] for i in range(r+1)]
    for _ in range(3):
        h = list(accumulate(h))
    for i in reversed(range(r+1)):
        assert h[i]==len(M)
        nivel = set()
        for x,y,z in M:
            assert x+y+z==i
            if x:
                nivel.add((x-1,y,z))
            if y:
                nivel.add((x,y-1,z))
            if z:
                nivel.add((x,y,z-1))
        M = nivel
    return r+1


def barrido():
    listas=0
    casos=0
    coef=0
    for u in range(3,9):
        for s in range(1,15):
            for L,C in perfiles(s):
                T = u*s-2*C-sum(L)
                if T<0 or (s%2 and T+sum(k%2 for k in L)<u):
                    continue
                X,Y = dividir(s,L,C,u)
                comprobar(X,Y,s)
                assert sorted(sum(X+Y,[]),reverse=True)==list(L)+[2]*C+[1]*T
                listas += 1
                if s>6:
                    continue
                for g in range(7-s):
                    d=s+g
                    limite=(2*s-C-sum(2*k-3 for k in L))//2
                    for z in range(limite+1):
                        for P in particiones(z,z):
                            otras=[k+2 for k in P]
                            largos=sorted([g,*L,*otras],reverse=True)
                            if sum(largos[:2])>d+1 or max(largos)>d:
                                continue
                            if sum(comb(k,2) for k in largos)+C > comb(d,2):
                                continue
                            M,U,V = construir([p.copy() for p in X],[p.copy() for p in Y],s,g,otras)
                            a,b = ((1,2),(2,1),(2,2),(1,3))[casos%4]
                            coef += verificar(M,U,V,s,g,otras,a,a,b)
                            casos += 1
    # Con núcleo de siete puntos, los siete triples de Fano ocupan todo el presupuesto.
    for L,C,otras in (((),0,[3]*7),((3,3,3,3),0,[]),((4,3),0,[4,3])):
        s = 7
        X,Y = dividir(s,L,C,5)
        if sum(comb(k,2)for k in list(L)+otras)>comb(s,2):
            continue
        M,U,V = construir(X,Y,s,0,otras)
        for a,b in ((3,2),(2,5),(5,3)):
            coef += verificar(M,U,V,s,0,otras,a,a,b)
            casos += 1
    print("Listas redistribuidas",listas)
    print("Comprobaciones de conos",dict(sorted(rama.items())))
    print("Expansiones",casos,"coeficientes",coef)


if __name__=='__main__':
    assert __debug__
    print("Python",python_version())
    barrido()
