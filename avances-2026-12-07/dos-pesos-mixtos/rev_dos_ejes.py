"""Control de Inserción por dos ejes, en Python 3 sin dependencias."""
from collections import Counter
from itertools import permutations, product
from math import comb


def exigir(c, *datos):
    if not c:
        raise ValueError(datos)


def serie_dual(pesos, rectas):
    """Cuenta independientes duales por el soporte del complemento.
    Las rectas dadas son las de al menos tres puntos en la simplificación.
    Se desarrolla el polinomio h por la definición de complejo simplicial.
    """
    n = sum(pesos)
    if n < 3:
        return ()
    indep = Counter()
    for mask in range(1 << len(pesos)):
        sop = {i for i in range(len(pesos)) if mask & (1 << i)}
        if len(sop) < 3 or any(sop <= l for l in rectas):
            continue
        c = Counter({0: 1})
        for i in sop:
            d = Counter()
            for j in range(1,pesos[i]+1):
                for k,v in c.items():
                    d[k+j] += comb(pesos[i],j)*v
            c = d
        for k,v in c.items():
            indep[n-k] += v
    if not indep:
        return ()
    return tuple(sum((-1)**(j-k)*comb(n-3-k,j-k)*v for k,v in indep.items() if k<=j)
                 for j in range(n-2))


def caja(M):
    return set(product(*(range(t+1) for t in M)))


def maxima(G):
    out = set()
    for a in G:
        terminal = True
        for i in range(3):
            b = list(a)
            if a[i] > 0:
                b[i] -= 1
                exigir(tuple(b) in G, "sin divisor",a,b)
            b[i] = a[i]+1
            if tuple(b) in G:
                terminal = False
        if terminal:
            out.add(a)
    return out


def comprobar(G, pesos, rectas):
    top = maxima(G)
    grados = Counter(map(sum,G))
    observado = tuple(grados[d] for d in range(max(grados,default=-1)+1))
    esperado = serie_dual(pesos,rectas)
    exigir(observado==esperado, "serie",observado,esperado)
    exigir(all(sum(v)==sum(pesos)-3 for v in top),"impuro",top)
    return top,observado


def vale(G,d,pares):
    D = sum(d)
    a = 0
    R = Q = D
    for m,(r,q) in zip(d,pares):
        if not (0<=r<=R and 0<=q<=Q and r+q==D-a-m):
            return False
        if (r,a,q) in G or (r*q>0 and (r-1,a+m-1,q-1) not in G):
            return False
        a += m
        R,Q = r,q
    return a==D and len(d)==len(pares)


def enumerar(G,d):
    # Búsqueda directa de todas las particiones. No emplea la recurrencia de la nota.
    cotas = [sum(d[j+1:]) for j in range(len(d))]
    for rs in product(*(range(h+1) for h in cotas)):
        pares = tuple((r,h-r) for h,r in zip(cotas,rs))
        if vale(G,d,pares):
            yield pares


def construir(G,d,pares,w):
    A,B = set(),set()
    top = maxima(G)
    generadores = []
    y0 = 0
    for ancho,(r,q) in zip(d,pares):
        y1 = y0 + ancho
        for y in range(y0,y1):
            A.update(product(range(r),[y],range(w)))
            B.update(product(range(w),[y],range(q)))
            for x,b,z in G:
                if b != y:
                    continue
                if x<r:
                    A.add((x,y,z+w))
                if z<q:
                    B.add((x+w,y,z))
        for x,y,z in top:
            if y0<=y<y1:
                if x<r:
                    generadores.append((x,y,z+w))
                if z<q:
                    generadores.append((x+w,y,z))
        if not q and r:
            generadores.append((r-1,y1-1,w-1))
        if not r and q:
            generadores.append((w-1,y1-1,q-1))
        y0 = y1
    I = A | B
    exigir(len(generadores)==len(set(generadores))==len(top)+len(d)-1,
           "cantidad de máximos",generadores)
    exigir(I==set().union(*(caja(v) for v in generadores)), "diferencia entre modelos")
    exigir(maxima(I)==set(generadores),"lista de máximos")
    return I


def simplex(n,huecos):
    return {p for p in product(range(n+1),repeat=3) if sum(p)<=n} - set(huecos)


def probar(nombre,G,pesos,rectas,rayos,pares,mostrar=True):
    top,h = comprobar(G,pesos,rectas)
    f = len(pesos)
    d = tuple(sum(pesos[i] for i in l) for l in rayos)
    lineas_n = [l for l in rectas if not any(l<=u for u in rayos)]
    lineas_n += [l|{f} for l in rayos if len(l)>1]
    exigir(vale(G,d,pares),"condiciones",nombre)
    print(nombre,"pesos previos",pesos,"rayos",d,"h previo",h)
    print("máximos previos",sorted(top))
    for w in (1,2,5,9):
        I = construir(G,d,pares,w)
        M,H = comprobar(I,pesos+(w,),lineas_n)
        print("peso",w,"h",H)
        if mostrar:
            print("máximos",sorted(M))


def ejemplos():
    l = [{0,1,2},{3,4,5}]
    mal = simplex(3,[(1,1,1),(2,1,0)])
    t,h = comprobar(mal,(1,)*6,l)
    for perm in permutations(range(3)):
        gg = {tuple(a[i] for i in perm) for a in mal}
        exigir(not list(enumerar(gg,(3,3))),"el primer obstáculo no se verificó",perm)
    print("seis, ausencia de partición",h,"máximos",sorted(t))
    otro = simplex(3,[(1,0,2),(0,3,0)])
    probar("seis, otro ideal",otro,(1,)*6,l,l,((1,2),(0,0)))
    siete = simplex(4,[(2,0,2),(0,3,1)])
    for perm in permutations(range(3)):
        gg = {tuple(a[i] for i in perm) for a in siete}
        proyeccion = {(x,y) for x,y,z in gg if x+y==4}
        exigir(len(proyeccion)>3,"proyección",perm)
        for d in set(permutations((3,3,1))):
            for pares in enumerar(gg,d):
                exigir(any(x and z for x,z in pares),"un solo eje",perm,d,pares)
    for sec in set(permutations((3,3,1))):
        for ant in ((1,)*6,)+tuple(set(permutations((2,1,1,1,1)))):
            viejo = [sum(ant[:i]) for i in range(len(ant)+1)]
            nuevo = [sum(sec[:i]) for i in range(len(sec)+1)]
            exigir(any(all(not a<=b<=a+1 for b in nuevo) for a in viejo),
                   "transición final",ant,sec)
    probar("siete",siete,(1,)*7,l,l+[{6}],((2,2),(0,1),(0,0)))
    probar("tres pesos",caja((1,2,4)),(2,3,5),[],[{1},{0},{2}],((2,5),(0,5),(0,0)))
    probar("rango dos",set(),(2,3,1),[{0,1,2}],[{0},{1},{2}],((4,0),(1,0),(0,0)))
    probar("dos puntos",set(),(1,1),[],[{0},{1}],((0,1),(0,0)))


if __name__=="__main__":
    ejemplos()
