"""Verificación auxiliar de DOS_MASAS_RESIDUALES_IMPARES con Python 3."""
from collections import Counter
from itertools import combinations


def reparto():
    # El bit i indica si las partes elegidas suman i.
    cuenta = 0
    fallos = Counter()
    for S in range(85, 121):
        for t in range(1+S//3):
            for d in range(1+(S-3*t)//2):
                u = S-3*t-2*d
                bits = (1 << (u+1))-1
                for i in range(d):
                    bits |= bits << 2
                for i in range(t):
                    bits |= bits << 3
                for X in range(2, S-1):
                    Y = S-X
                    if X % 2 == Y % 2 == 1:
                        continue
                    cuenta += 1
                    if (bits >> X) & 1:
                        continue
                    clave = X%3, Y%3
                    tabla = {(1,2):(0,0), (2,1):(0,0), (1,1):(0,1), (2,2):(1,0)}
                    assert tabla[clave] == (u,d) and t >= 28
                    h = {(1,2):1, (2,1):2, (1,1):4, (2,2):2}[clave]
                    v = 3-(h-u-2*d)
                    assert X >= h and Y >= v and (X-h)%3 == (Y-v)%3 == 0
                    if X >= 40:
                        assert X-h >= 30
                    fallos[clave] += 1
    print("Repartos", cuenta, "excepciones por residuos", *sorted(fallos.items()))


def capacidad():
    # Dos rayos impares, en los órdenes final e interior.
    casos = 0
    for r in range(1, 15, 2):
        for d in range(r, 30, 2):
            for base in ([4]*23, [2]*50, [26,32,46,8], [2,4,90,128], [94,94],
                         [12,8]*7, [46,60,70], [180,2,68,24]):
                G = r+d+sum(base)
                if G-max(base) < 85:
                    continue
                finales = [[]]
                if r == 1 and d <= 3:
                    validos = [b for b in base if 8 <= b <= sum(base)//2]
                    if validos:
                        finales.extend([[b] for b in validos])
                    else:
                        bloque = []
                        for b in base:
                            if b < 8 and sum(bloque) < 14:
                                bloque.append(b)
                        finales.append(bloque)
                for final in finales:
                    inicial = base[:]
                    for b in final:
                        inicial.remove(b)
                    Y = sum(final)
                    g = inicial + [r,d] + final
                    t = len(inicial)
                    altos = [sum(g[i+1:]) for i in range(len(g))]
                    A = sum(n*b for n,b in zip(g, altos))
                    L = A-4*sum((n//2)*(b//2) for n,b in zip(g,altos))
                    assert L == (2*Y+d if final else r-1+d)
                    b = [v for i, v in enumerate(altos) for j in range(g[i]//2)
                         if v and (not final or i < t)]
                    assert b[4] >= 76 and 2*sum(b) >= A-3*G
                    cap = [max(0, (v-3)//4) for v in b[2:]]+[0,0]
                    assert 8*sum(cap) >= A-13*G
                    for a in (0, 1, 2, 3, A//24, A//12):
                        f = []
                        resta = a
                        for c in cap:
                            n = min(c, resta, max(1,a//2))
                            f.append(n)
                            resta -= n
                        assert resta == 0
                        l = [f[0]*4]+[4*v for v in f[:-1]]
                        if a == 1:
                            l[1] = 2
                        w = [max(0,(v-o)//3) for v,o in zip(b[1:]+[0],l)]
                        assert 6*sum(w) >= A-8*a-9*G
                        assert 12*sum(j//2 for j in w) >= A-8*a-11*G >= 3*G
                        casos += 1
    print("Reservas en órdenes final e interior",casos)


def exponer(dic, x, y, w, h):
    for i in range(w):
        for j in range(h):
            p = x+i,y+j
            assert p not in dic
            dic[p] = w+h-2-i-j


def insertar(dic, x, horizontal, vertical):
    assert x == sum(horizontal)
    nuevo = {(i,j+3) if i < x else (i+3,j):a for (i,j),a in dic.items()}
    z = 0
    for a in horizontal:
        exponer(nuevo,z,0,a,3)
        z += a
    z = 0
    for b in vertical:
        exponer(nuevo,x,z,3,b)
        z += b
    return nuevo

def geometria(a,b):
    # Los rayos son los dobles de izquierda, R, D, y los dobles de derecha.
    i,j = range(a), range(a,a+b)
    U,V,T,W = a+b,a+b+1,a+b+2,a+b+3
    rayos = [list(i),[U,T],[V,W],list(j)]
    peso = [2]*(a+b)+[1,1,3,3]
    m = b-1-(a==b)
    rectas = [(U,V,i[0],j[0]), (V,T,i[-1]), (U,W,i[-1])]
    for k in range(m):
        rectas.extend([(U,i[k+1],j[k+1]), (V,i[k+1],j[(k+1)%m+1])])
    pares = {(x,y) for A,B in combinations(rayos,2) for x in A for y in B}
    pares = {tuple(sorted(p)) for p in pares}
    for R in rectas:
        for p in combinations(sorted(R),2):
            pares.remove(p)
    rectas.extend(pares)
    def hist(mitad):
        obj = Counter()
        for R in rectas:
            r = [peso[p] for p in R if not mitad or peso[p] != 3]
            assert sum(r) <= 6
            for k, x in enumerate(r):
                for z in range(x):
                    obj.update(range(z,z+sum(r[k+1:])))
        return obj
    return hist(True),hist(False)


def cotejar(dic, esperado):
    for (x,y),d in dic.items():
        assert d == 0 or d == 1+min(dic.get((x+1,y),9),dic.get((x,y+1),9))
    assert Counter(dic.values()) == esperado


def extremo(a,b):
    residual,obj = geometria(a,b)
    A = 4*a*b+4*a+4*b+1
    q = a*(b+1)
    beta = 2*(b-1-(a==b))
    gamma = a*b-1-beta
    x = 3+2*beta+gamma-q
    assert 2*x == beta and 4*x == A-4*q-2*(2*(1+(a==b)))-1
    tablero = {}
    # Una copia de altura cuatro, su cuadrado y 2x barras de altura tres.
    # Los cuadrados ordinarios ocupan todo el sobrante de parejas.
    restantes = x
    cuad = 0
    for i in range(a):
        y = 0
        if i < 2:
            y = 4 if i == 0 else 2
            exponer(tablero,2*i,0,2,y)
        while restantes and y+6 <= 2*b+2 and i+1 < a:
            for w in (y,y+3):
                exponer(tablero,2*i,w,2,3)
            y += 6
            restantes -= 1
        while y < 2*b+2:
            exponer(tablero,2*i,y,2,2)
            y += 2
            cuad += 1
    assert restantes == 0 and cuad == gamma
    for y in range(0, 2*b, 2):
        exponer(tablero,2*a,y,1,2)
        exponer(tablero,2*a+1,y,1,2)
    exponer(tablero,2*a,2*b,1,1)
    assert len(tablero) == A
    cotejar(tablero,residual)
    tablero = insertar(tablero,2*a,[2]*a,[3]+[2]*(b-1))
    tablero = insertar(tablero,2*a+4,[3,3]+[2]*(a-1),[2]*b)
    cotejar(tablero,obj)
    return x,len(tablero)


if __name__ == '__main__':
    reparto()
    capacidad()
    cantidad = 0
    total = 0
    for b in range(42, 76):
        for a in (b,b+1):
            x,c = extremo(a,b)
            if b < 44:
                print("Dobles", a,b,"ganancia",x,"celdas",c)
            cantidad += 1
            total += c
    print("Extremos",cantidad,"celdas finales",total)
