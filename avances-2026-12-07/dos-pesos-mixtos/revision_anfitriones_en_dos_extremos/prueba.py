"""Revisión independiente de las palabras, la entrada por Cubo y los ideales."""
from itertools import accumulate, combinations, product
from math import comb
from random import Random
from collections import Counter
from sys import version_info
rnd = Random(411694)
datos = Counter()

def prefijos(p):
    return list(accumulate(p))[:-1]

def construir(D, H, L, d, c, pesos, comun, extras):
    # comun[i][j] es la masa del anfitrión en la recta entre i y j.
    r = len(pesos)
    assert D > L >= H >= d >= 0
    assert min(pesos[:-1]) >= max(2*H+L-1, 2*H+2*L-2-d)
    filas = []
    guardados = [[],[]]
    for m in range(r):
        # El lado cero es el extremo izquierdo. Fila cero con reserva izquierda.
        alto = m%2
        bajo = 1-alto
        v = comun[m]
        resto = [x for x in v[m+2:] if x]+extras[m]
        rnd.shuffle(resto)
        assert all(1 <= x <= L for x in resto)
        segmentos = [[],[]]
        if m+1 < r and v[m+1]:
            segmentos[alto].append(v[m+1])
        if m:
            W = pesos[m-1]
            # Solo se permite retirar si todas las filas siguientes lo admitirán.
            for pila in guardados:
                while (m > 2 and pila and pesos[pila[-1]] + H <= min(pesos[m-1:-1])+1
                       and rnd.randrange(3)):
                    pila.pop()
                    datos['retiros'] += 1
            guardados[bajo].insert(0,m-1)
            activos = set(guardados[0]+guardados[1])
            fuera = [i for i in range(m) if i not in activos]
            assert D >= H+L-1+sum(c[i] for i in activos)+sum(v[i] for i in fuera)
            assert all(v[i]+pesos[i] <= W+1 for i in fuera)
            for lado in (alto, bajo):
                bloque = segmentos[lado]
                E = 0
                aporte = sum(bloque)
                for idx,i in enumerate(guardados[lado]):
                    assert v[i] <= c[i] and d <= c[i] <= H
                    E += c[i]
                    if lado == alto:
                        lo,hi = E+H,E+H+L-1
                    elif idx == 0:
                        lo,hi = 0,v[i]
                    else:
                        lo,hi = E-L+1,E
                    aporte += v[i]
                    while aporte < lo:
                        bloque.append(resto.pop())
                        aporte += bloque[-1]
                    assert lo <= aporte <= hi
                    bloque.append(pesos[i]+v[i])
            resto += [pesos[i]+v[i] for i in fuera]
            rnd.shuffle(resto)
        fila = segmentos[0]+resto+segmentos[1][::-1]
        assert len(fila)>1 and sum(fila) == D+sum(pesos[:m])
        cortes = prefijos(fila)
        if m:
            # Unión de los intervalos de cortes viejos permitidos.
            for x in prefijos(filas[-1]):
                assert any(0 <= y-x <= W for y in cortes)
                datos['ventanas'] += 1
        if m == 2:
            a,b = pesos[:2]
            h = v[1]
            for X in range(a+D-h):
                ultimo_Z = min(D-1,a+D-2-X)
                assert any(X<y<sum(fila)-ultimo_Z for y in cortes)
                datos['puntos del techo (5)'] += 1
        filas.append(fila)
    return filas

def muestreo():
    for _ in range(3000):
        r = rnd.randint(3,10)
        H = rnd.randint(1,7)
        L = H+rnd.randint(0,8)
        d = rnd.choice([H, rnd.randint(0,H)])
        c = [rnd.randint(d,H) for _ in range(r)]
        D = max(L+1, H+L-1+sum(c[:-1]))
        if rnd.randrange(2):
            D += rnd.randint(1,20)
        B = max(2*H+L-1,2*H+2*L-2-d)
        pesos = [B+rnd.randint(0,2*B) for _ in range(r-1)]+[1]
        v = [[0]*r for _ in range(r)]
        for i,j in combinations(range(r),2):
            v[j][i] = v[i][j] = rnd.randint(0,c[i])
        D = max(D, max(map(sum,v)))
        extras = []
        for m in range(r):
            f = D-sum(v[m])
            fila = []
            while f:
                fila.append(rnd.randint(1,min(L,f)))
                f -= fila[-1]
            extras.append(fila)
        construir(D,H,L,d,c,pesos,v,extras)
        datos['sistemas de masas'] += 1

def serie(pesos, rectas):
    """Enumerar soportes de subconjuntos de rango tres del matroide expandido."""
    N = sum(pesos)
    cuenta = [0]*(N+1)
    for size in range(3,len(pesos)+1):
        for A in combinations(range(len(pesos)),size):
            if any(set(A) <= L for L in rectas):
                continue
            pol = [1]
            for i in A:
                w = pesos[i]
                nuevo = [0]*(len(pol)+w)
                for k,n in enumerate(pol):
                    for j in range(1,w+1):
                        nuevo[k+j] += n*comb(w,j)
                pol = nuevo
            for i,n in enumerate(pol):
                cuenta[i] += n
    h = [0]*(N-2)
    for i in range(3,N+1):
        for j in range(i-2):
            h[N-i+j] += cuenta[i]*(-1)**j*comb(i-3,j)
    return h

def agregar(G, fila, peso):
    # En el plano X,Z se arma la unión de los rectángulos de cortes.
    capa = set()
    for c in prefijos(fila):
        capa.update(product(range(c),range(peso),range(sum(fila)-c)))
    assert all((x,0,z) in capa for x,y,z in G)
    return capa | {(x,y+peso,z) for x,y,z in G}

def pared(n,w,comun,otros):
    # Caso de prueba Q uniforme, tamaños de rayo uno o dos.
    assert sum(otros)+comun == n and max(otros) <= 2
    j = [a for u in sorted(otros,reverse=True) for a in reversed(range(u))]
    assert j[0] == max(otros)-1
    return {(x,z) for i,v in enumerate(j)
            for x in range(w*(n-i-1-v)) for z in range(w*i,w*(i+1))}

def cubo(grupos,w,pesos,comun):
    a,b = pesos[:2]
    n = sum(grupos[0])
    d = comun[0][1]//w
    A = max(grupos[0])
    assert A >= max(grupos[1])
    partes = [g.copy() for g in grupos[:2]]
    partes[0].remove(A)
    if d:
        partes[1].remove(d)
    P = pared(n,w,A,partes[0])
    Q = pared(n,w,d,partes[1])
    G = set(product(range(a),range(b),range(w*(n-d))))
    G.update((x,y+b,z) for y,z in P for x in range(a))
    G.update((x+a,y,z) for x,z in Q for y in range(b))
    G.update((x+a,y+b,z) for x,y,z in product(range(w*(n-2)),repeat=3)
             if x//w+y//w+z//w <= n-3)
    h = comun[1][2]
    assert all(x < a+n*w-h and z < n*w and x+z <= a+n*w-2
               for x,y,z in G if not y)
    return G

def ideal(tipos,pesos,rectas,uniforme):
    n,r = len(tipos),len(pesos)
    base = set(range(n))
    D = sum(tipos)
    comun = [[0]*r for _ in range(r)]
    extras, grupos = [],[]
    for m in range(r):
        sobrantes = base.copy()
        sueltos = []
        tamanos = []
        for linea in rectas:
            if n+m not in linea:
                continue
            inter = linea & base
            assert inter <= sobrantes
            sobrantes -= inter
            otros = linea-base-{n+m}
            masa = sum(tipos[i] for i in inter)
            if otros:
                comun[m][next(iter(otros))-n] = masa
            else:
                sueltos.append(masa)
            tamanos.append(len(inter))
        extras.append(sueltos+[tipos[i] for i in sobrantes])
        grupos.append(tamanos+[1]*len(sobrantes))
    K = max(max(map(max,comun)),max(map(max,extras)))
    assert D >= (r+1)*K-1
    pesos = [3*K-1+i for i in pesos[:-1]]+[pesos[-1]]
    filas = construir(D,K,K,K,[K]*r,pesos,comun,extras)
    if uniforme:
        G = cubo(grupos,tipos[0],pesos,comun)
        inicio = 2
    else:
        G = set()
        inicio = 0
    for i in range(inicio,r):
        G = agregar(G,filas[i],pesos[i])
    h = serie(tipos+pesos,rectas)
    medidas = Counter(map(sum,G))
    assert h == [medidas[i] for i in range(len(h))]
    for x,y,z in G:
        assert not x or (x-1,y,z) in G
        assert not y or (x,y-1,z) in G
        assert not z or (x,y,z-1) in G
        if (x+1,y,z) not in G and (x,y+1,z) not in G and (x,y,z+1) not in G:
            assert x+y+z == len(h)-1
    datos['ideales con Cubo' if uniforme else 'ideales con base recta'] += 1
    datos['coeficientes'] += len(h)
    datos['monomios'] += len(G)

def ejemplos():
    for w in (1,2):
        for d in (0,1,2):
            for e in (0,1,2):
                n = 8
                lineas = [{0,1,n},{2,3,n+1}]
                if d:
                    lineas.append({n,n+1}|set(range(4,4+d)))
                if e:
                    lineas.append({n+1,n+2}|set(range(6,6+e)))
                ideal([w]*n,[0,2,1],lineas,True)
    for r in range(3,6):
        n = r+3
        for _ in range(4):
            tipos = [2]*(n-1)+[1]
            lineas = [set(range(n))]
            usados = [set() for i in range(r)]
            for i,j in combinations(range(r),2):
                xs = sorted(set(range(n))-usados[i]-usados[j])
                if xs and rnd.randrange(4):
                    x = rnd.choice(xs)
                    usados[i].add(x)
                    usados[j].add(x)
                    lineas.append({x,n+i,n+j})
            ideal(tipos,[rnd.randrange(5) for _ in range(r-1)]+[1],lineas,False)

if __name__ == '__main__':
    print("Python", '.'.join(map(str,version_info[:3])))
    muestreo()
    ejemplos()
    for k,v in sorted(datos.items()):
        print(k,v)
