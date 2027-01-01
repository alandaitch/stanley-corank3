"""Auditoría independiente de CPDO1 y CPDO2. Python 3.10 o posterior."""
from itertools import combinations, combinations_with_replacement
from collections import Counter
from random import Random

r = Random(30121397)
def preparar(w):
    imp = [i for i, x in enumerate(w) if x % 2]
    if len(imp) <= 1:
        return "RPDG2", None
    i0, i1 = w.index(min(w)), w.index(max(w))
    a = next((i for i in imp if i not in (i0, i1)), None) if sum(w)%2 else None
    W = sum(x for i,x in enumerate(w) if i != a)
    b = max(w)
    m = min(w)
    assert W%2 == 0 and a not in (i0, i1)
    if m == 1:
        s = 2 if a is not None else 0
        assert W-s >= max(2,b)+1
        return "RPC1", a
    assert b>=3 and W>=max(8,2*m+2,b+2)
    return ("RPC2" if m < b else "PDP1"), a

def bloques(n):
    assert n >= 2
    return [2]*((n-3*(n%2))//2)+[3]*(n%2)

def rect(marcas,x,y,a,b):
    u = x
    for dx in bloques(a):
        v = y
        for dy in bloques(b):
            marcas.add((u+dx-1,v+dy-1))
            if dx == dy == 3:
                marcas.add((u+1,v+1))
            v += dy
        u += dx

def capa(marcas,y,w,d):
    u = 0
    for x in w:
        u += x
        marcas.add((u-1,y+d-1))
    return y+d

def linea(marcas,x,y,n,l,H):
    # Se marcan las columnas desde la derecha, espaciadas de dos en dos.
    alto = l-(1+(n%2))+1
    for j in range(n-1,0,-2):
        for a in range(l-j,alto,2):
            assert a>=1
            marcas.add((x+j,y+a))
    rect(marcas,x,y+alto,n,H-alto)

def objetivo(L):
    # T(L) por convolución en orden contrario al usado en el tablero.
    total = 0
    q = Counter()
    for m in L:
        q.update(i+j for i in range(total) for j in range(m))
        total += m
    return q

def geometria(w):
    n = len(w)
    pares = list(combinations(range(n),2))
    disponibles = set(pares)
    r.shuffle(pares)
    clases = [[],[],[]]
    libres = []
    for p in pares:
        if p not in disponibles:
            continue
        grupo = set(p)
        for j in r.sample(range(n),n):
            if r.randrange(3)==0 and all(tuple(sorted((j,i))) in disponibles for i in grupo):
                grupo.add(j)
        disponibles.difference_update(combinations(sorted(grupo),2))
        t = r.randrange(5)
        if t>=len(clases) or any(set(g)&grupo for g in clases[t]):
            libres.append(grupo)
        else:
            clases[t].append(grupo)
    for clase in clases:
        for i in set(range(n)).difference(*clase):
            clase.append({i})
    centros = [(d,[[w[i] for i in g] for g in clase])
               for d,clase in zip([1,2,r.choice([3,45,231])],clases)]
    return centros,[[w[i] for i in g] for g in libres]

def prueba(w,centros,libres,U):
    caso, j = preparar(w)
    assert caso in ("RPC2","PDP1")
    K = sum(w)
    b = max(w)
    f = 0 if j is None else w[j]
    M = (K-f)//2
    assert U%M == 0
    pie = [1,3,19,1,1]
    marcas = set()
    q = Counter()
    y = 0
    for d in pie:
        y = capa(marcas,y,w,d)
        for x in w:
            q.update(objetivo([d,x]))
    y = capa(marcas,y,bloques(K),b-1)
    # Ajuste sin intervención de RPC2 ni PDP1.
    t = y
    if j is not None:
        for i in range(U):
            marcas.add((f-1,t+2*i+1))
    for i,x in enumerate(w):
        if i != j:
            for a in range(U//M):
                t += x
                marcas.update((h,t-1) for h in range(f+1,K,2))
    assert t-y == 2*U
    y = capa(marcas,t,bloques(K),b-1)
    ancho_d = []
    chicas = list(libres)
    for d,grupos in centros:
        for g in grupos:
            q.update(objetivo([d]+g))
            if d == 1:
                ancho_d.append(sum(g))
    for g in libres:
        q.update(objetivo(g))
    cortas = [sum(g)-2 for g in chicas]+[a-1 for a in ancho_d]
    altas = [l for l in cortas if l>b]
    extra = 2*(b-1)+(K+2)*len(altas)+len(ancho_d)*2+sum(K if d>=2 else -d for d,g in centros)
    lam = (extra+3)//2
    espacio = 2*lam-extra
    assert espacio in (2,3)
    rect(marcas,0,y,K,espacio)
    y += espacio
    for d,grupos in centros:
        if d < 2:
            continue
        x = 0
        for g in grupos:
            a = sum(g)
            linea(marcas,x,y,a,a+d-2,K+d)
            x += a
        assert x == K
        y += K+d
    for l in altas:
        a = max(2,l-b)
        rect(marcas,0,y,K-a,K+2)
        linea(marcas,K-a,y,a,l,K+2)
        y += K+2
    for _ in ancho_d:
        marcas.update({(1,y+1),(2,y+1)})
        rect(marcas,3,y,K-3,2)
        y += 2
    assert y == sum(pie)+sum(d for d,g in centros)+2*(lam+U)
    for x in w:
        for k,v in objetivo([2,x]).items():
            q[k] += (lam+U)*v
    # Los rectángulos de la escalera se recorren por columnas.
    altos = []
    x = 0
    for i,a in enumerate(w):
        t = y
        for n in w[i+1:]:
            rect(marcas,x,t,a,n)
            t += n
        altos += [t]*a
        x += a
    assert sum(q.values()) == sum(altos)
    diferencia = q.copy()
    derecha = {}
    for x in reversed(range(K)):
        actual = {}
        for y in reversed(range(altos[x])):
            edad = 0 if (x,y) in marcas else 1+min(actual.get(y+1,10**6),derecha.get(y,10**6))
            assert edad < 10**6
            diferencia[edad] -= 1
            actual[y] = edad
        derecha = actual
    assert sum(diferencia.values())==0 and diferencia[1]==2*diferencia[0]
    assert all(not v for k,v in diferencia.items() if k>b)
    return sum(altos),diferencia

def main():
    ramas = Counter()
    for n in range(6,10):
        for w in combinations_with_replacement(range(1,10),n):
            ramas[preparar(w)[0]] += 1
    print("Listas por rama", sorted(ramas.items()))
    total = gps = celdas = altas = apartados = 0
    for i in range(120):
        n = r.randint(6,9)
        w = [r.randint(2,7) for _ in range(n)] if i%7 else [3+2*(i%3)]*n
        caso,j = preparar(w)
        if caso == "RPDG2":
            continue
        centros,libres = geometria(w)
        M = (sum(w)-(w[j] if j is not None else 0))//2
        a,v = prueba(w,centros,libres,M)
        h,u = prueba(w,centros,libres,3*M)
        assert v == u
        celdas += a+h
        gps += sum(len(g) for d,g in centros)+len(libres)
        altas += sum(sum(g)>max(w)+2 for g in libres)
        apartados += int(j is not None)
        total += 1
    print("Instancias dobles",total,"con índice apartado",apartados)
    print("Grupos excepcionales",gps,"rectas libres altas",altas)
    print("Celdas",celdas)
    print("Concuerdan área, alturas, déficits y cambios para los dos tamaños.")

if __name__=="__main__":
    main()
