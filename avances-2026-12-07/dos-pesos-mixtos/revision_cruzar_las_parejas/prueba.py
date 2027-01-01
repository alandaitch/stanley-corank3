"""Prueba propia por escalera explícita para CRUZAR_LAS_PAREJAS. Python 3."""
from collections import Counter
from itertools import combinations


def cotas():
    total = excepciones = 0
    for G in range(86, 129):
        assert G*(G-1) <= (G+4)*(G-4)
        A = G*(G-1)//2
        q = sum((G-2-j)//2 for j in range(0,G-1,2))
        assert A-4*q < 2*G <= A//5
        for c in range((G-1)//3+1):
            for b in range((G-1-3*c)//2+1):
                a = G-1-3*c-2*b
                d = b+3*c
                for cruce in (0,1):
                    if cruce and not a+b:
                        continue
                    unos = a if not cruce else (a-1 if a else 1)
                    doses = b-(cruce and a==0)
                    s = (1 << (unos+1))-1
                    for _ in range(doses):
                        s |= s << 2
                    for _ in range(c):
                        s |= s << 3
                    for X in range(cruce,G-1,2):
                        Z,Y = X-cruce,G-1-X
                        if Y==1 and 2*d>G-1 or cruce and Z<18 and d>G-5:
                            continue
                        total += 1
                        if Y == 1:
                            assert unos > 0
                        if s >> Z & 1:
                            continue
                        excepciones += 1
                        assert c >= 28 and Z not in (0,18)
                        assert not cruce or Z >= 20
                        assert {(1,1):(0,1),(1,2):(0,0),(2,1):(0,0),(2,2):(1,0)}[Z%3,Y%3]==(unos,doses)
                        if Z >= 20:
                            assert Z-(3-Y%3)-unos-2*doses >= 18
                        else:
                            assert Y >= G-17
    print("Repartos y excepciones",total,excepciones)


def rect(tab,x,y,w,h):
    for i in range(w):
        for j in range(h):
            assert (x+i,y+j) not in tab
            tab[x+i,y+j] = w+h-2-i-j


def comienzo(G,forzar):
    t = {}
    if forzar:
        rect(t,0,0,2,4)
        rect(t,2,0,2,2)
        for i in range(23):
            rect(t,0,4+i,2,1)
    for x in range(G):
        for y in range(G-1-x):
            t.setdefault((x,y),0)
    return t


def directas(G,modo):
    # Todos los rayos tienen un unitario y un triple.
    # Una clase especial usa juntas varias incidencias de su triple.
    clases = [(i,G+i) for i in range(G)]
    especiales = []
    if modo == 1:
        # El primer cruce consume una parte dos.
        assert G%2 == 1
        pts = [i for i in range(G) if i != 1]
        especiales = [(G+1,*pts[j:j+2]) for j in range(0,len(pts),2)]
    elif modo == 2:
        # El triple de R en X=4 recibe solo ternas.
        assert G == 88
        pts = [i for i in range(G) if i != 4]
        especiales = [(G+4,*pts[j:j+3]) for j in range(0,len(pts),3)]
    aristas = {tuple(sorted((x,y))) for C,D in combinations(clases,2) for x in C for y in D}
    for l in especiales:
        for p in combinations(sorted(l),2):
            aristas.remove(p)
    esperado = Counter()
    for l in especiales+list(aristas):
        b = [3 if x>=G else 1 for x in l]
        assert sum(b) <= 6
        for k,v in enumerate(b):
            for i in range(v):
                esperado.update(range(i,i+sum(b[k+1:])))
    return esperado

def cruce(G,modo):
    T = comienzo(G,modo==2)
    for X in range(G):
        desplazar = X%2 and X<G-1
        x = 4*X
        Y = G-1-X
        h = x-desplazar
        Z = h-3*X
        # Desde la base de la escalera, las marcas de las celdas
        # anteriores que cruzan el corte no se usan hasta el final.
        if desplazar:
            assert T.pop((h,Y)) == 0
        T = {(a,b+3) if a<h else (a+3,b):v for (a,b),v in T.items()}
        if desplazar:
            doble = X==1 and modo==1
            rect(T,h,Y,1,4 if doble else 3)
            if not doble:
                rect(T,h,Y+3,1,1)
        if modo==2 and X==4:
            for i in range(X+1):
                rect(T,3*i,0,3,3)
            rect(T,h-1,0,1,2)
            rect(T,h-1,2,1,1)
            for i in range(3):
                rect(T,h+i,0,1,2)
            for j in range(2,Y,3):
                rect(T,h,j,3,3)
        else:
            adelanto = any(T[3*i,3]==0 for i in range(X))
            assert not adelanto or Z
            for a in range(adelanto):
                rect(T,a,0,1,3)
            for i in range(X):
                rect(T,adelanto+3*i,0,3,3)
            for a in range(adelanto+3*X,h):
                rect(T,a,0,1,3)
            if X==1 and modo==1:
                for j in range(0,Y-1,2):
                    rect(T,h,j,3,2)
                rect(T,h,Y-1,3,1)
            else:
                for j in range(Y):
                    rect(T,h,j,3,1)
    assert Counter(T.values()) == directas(G,modo)
    for (x,y),v in T.items():
        assert y < 4*(G-1-x//4)
        if v:
            assert v==1+min(T.get((x+1,y),7), T.get((x,y+1),7)), (x,y,v)
    print("G, modalidad, celdas",G,modo,len(T))


if __name__ == '__main__':
    cotas()
    for G,modo in ((86,0),(87,1),(88,2),(89,1)):
        cruce(G,modo)
