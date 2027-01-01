"""Control independiente del pegado sobre una recta con rayos de hasta tres exteriores.

13 de diciembre de 2026. Codex. Ningún humano revisó este texto.
Uso: python3 control_rayos.py
Python estándar, sin archivos auxiliares. Índices exteriores desde 0.
"""
from collections import Counter
from itertools import combinations, product, permutations
from math import comb
from signal import SIGALRM, alarm, signal

# Nombre, v, peso exterior, rectas largas sin anfitrión,
# lista (peso en L, rayos no triviales de ese punto).
# Las clases de un punto se completan automáticamente.
CASOS = [
    ('cadena', 9, 4, ['0123'],
     [(3,'156 378 24'), (1,'04 27'), (2,'148 57 36'), (1,'068 45')]),
    ('un_liviano', 9, 3, [],
     [(5,'248 67 01'), (1,'37 68 12 05'), (4,'135 047'),
      (3,'178 36'), (3,'038 146 257')]),
    ('intercalados', 10, 4, ['0123'],
     [(4,'39 06 17'), (3,'047 259 368'), (1,'189'),
      (5,'48 15'), (2,'345 267'), (4,'058 16 49 37')]),
    ('lote_multiple', 9, 3, [],
     [(3,'068'), (3,'38 24'), (2,'257 134'), (4,'78 36 02'),
      (1,'458 126 037'), (6,'467 05 23 18')]),
    ('sin_livianos', 9, 2, [],
     [(4,'068'), (2,'38 24'), (2,'257 134'), (3,'78 36 02'),
      (5,'458 126 037'), (3,'467 05 23 18')]),
    ('borde', 9, 3, ['0123'],
     [(2,'458'), (3,'06 24'), (1,'367 28'), (2,'156 047 38'),
      (3,'05 26 17 34'), (1,'')]),
    ('lote_interno', 9, 3, ['0123'],
     [(1,'458'), (3,'06 24'), (4,'367 28'), (2,'156 047 38'),
      (3,'05 26 17 34')]),
    ('fin_creciente', 9, 3, ['0123'],
     [(1,'458'), (3,'06 24'), (4,'367 28'), (3,'156 047 38')]),
    ('casi_lapiz', 4, 3, [], [(2,'012'), (1,'03'), (5,'')]),
    ('Q_rango_dos', 3, 2, [], [(1,'012'), (4,''), (1,'')]),
    ('pesado_doble', 9, 2, [], [(1,'012 345 678'), (4,'036 14 27 58')]),
    ('minimos_empatados', 9, 2, [], [(1,'012 345 678'), (2,'036 14 27 58'),
                                     (4,'048 15 26 37')]),
    ('Q_rango_uno', 1, 3, [], [(2,''), (1,''), (5,'')]),
]


def rectas(n, largas):
    """Completa por pares y rechaza dos incidencias distintas del mismo par."""
    libres = set(combinations(range(n), 2))
    lineas = []
    for bloque in largas:
        linea = frozenset(bloque)
        assert len(linea) == len(bloque) and 2 <= len(linea) <= n
        assert linea <= set(range(n))
        for par in combinations(sorted(linea), 2):
            libres.remove(par)
        lineas.append(linea)
    return lineas + [frozenset(p) for p in sorted(libres)]


def serie(pesos, lineas):
    """Cuenta subconjuntos de COPIAS por cardinalidad y clausura en el original.

    El complemento es independiente en el dual si la clausura es todo el espacio.
    La transformada f -> h se aplica al final. No se usan perfiles ni escaleras.
    """
    n, masa = len(pesos), sum(pesos)
    if n < 3 or any(len(B) == n for B in lineas):
        return []
    por_par = {p: B for B in lineas for p in combinations(sorted(B), 2)}
    assert len(por_par) == comb(n, 2)
    todo = frozenset(range(n))
    estados = Counter({(frozenset(), 0): 1})
    for x, peso in enumerate(pesos):
        nuevo = estados.copy()
        for (cierre, grado), cantidad in estados.items():
            if x in cierre:
                unido = cierre
            elif not cierre:
                unido = frozenset([x])
            elif len(cierre) == 1:
                unido = por_par[tuple(sorted((*cierre, x)))]
            else:
                unido = todo
            for t in range(1, peso+1):
                nuevo[unido, grado+t] += cantidad * comb(peso, t)
        estados = nuevo
    assert sum(estados.values()) == 2**masa
    d = masa - 3
    f = [estados[todo, masa-i] for i in range(d+1)]
    return [sum((-1)**(j-i) * comb(d-i, j-i) * f[i] for i in range(j+1))
            for j in range(d+1)]


def vecino(p, i, t):
    return p[:i] + (p[i]+t,) + p[i+1:]


def verificar(G, h):
    if not h:
        assert not G
        return
    grados = Counter(map(sum,G))
    assert len(G) == sum(h) and [grados[i] for i in range(len(h))] == h
    for p in G:
        assert all(a >= 0 and (not a or vecino(p,i,-1) in G)
                   for i,a in enumerate(p))
        if not any(vecino(p,i,1) in G for i in range(3)):
            assert sum(p) == len(h)-1


def unitario(v, lineas, S):
    """Solo para estas muestras. Hay a lo sumo una recta con más de 3 puntos.

    Se construye la cara directamente en vez de usar un testigo de F′.
    El primer corte z < v-K absorbe la recta de longitud K > 3, si existe.
    Las ternas restantes se tratan por eliminaciones de grado máximo.
    """
    h = serie([1]*v, lineas)
    if not h:
        return set()
    grandes = [B for B in lineas if len(B)>3]
    assert len(grandes) <= 1
    d = v-3
    tope = v-len(grandes[0]) if grandes else d+1
    G = {(x,y,z) for x in range(d+1) for y in range(d+1-x)
         for z in range(min(tope,d+1-x-y))}
    pendientes = sum(len(B)==3 for B in lineas) - len(S)
    assert pendientes >= 0
    for p in sorted(G):
        if not pendientes:
            break
        if sum(p) != d or not p[2]:
            continue
        G.remove(p)
        if all(any(vecino(vecino(p,i,-1),j,1) in G for j in range(3))
               for i in range(3) if p[i]):
            pendientes -= 1
        else:
            G.add(p)
    assert not pendientes
    for j in S:
        G.remove((j,d-j,0))
    verificar(G,h)
    return G


def domina(p,q):
    return p[0] >= q[0] and sum(p) >= sum(q)


def composicion(v, perfil, siguiente=None, recuperar=0):
    t,b = perfil
    if siguiente is None:
        assert 0 <= recuperar <= b
        c = [3]*t + [2,1]*recuperar + [2]*(b-recuperar)
        assert sum(c) <= v
        return c + [1]*(v-sum(c))
    assert siguiente[:t] == [3]*t
    c = [3]*t
    for a in siguiente[t:]:
        if a >= 2 and b:
            c.extend([2] + [1]*(a-2))
            b -= 1
        else:
            c.extend([1]*a)
    assert not b
    return c


def ordenar(v,w,datos):
    perfiles = []
    for _,rayos in datos:
        partes = rayos.split()
        perfiles.append((sum(len(c)==3 for c in partes),sum(len(c)==2 for c in partes)))
    clave = lambda j: (perfiles[j][0],sum(perfiles[j]))
    leves = sorted((i for i,(a,_) in enumerate(datos) if a<w),key=clave)
    C = {}
    prox = None
    for i in reversed(leves):
        C[i] = composicion(v, perfiles[i], prox)
        prox = C[i]
    lotes = [[] for _ in range(len(leves)+1)]
    for j,(a,_) in enumerate(datos):
        if a>=w:
            k = next((k for k,i in enumerate(leves) if domina(perfiles[i],perfiles[j])),
                     len(leves))
            lotes[k].append(j)
    orden = []
    for k,lote in enumerate(lotes):
        lote.sort(key=clave)
        if k == len(leves) and lote and leves:
            t = perfiles[leves[-1]][0]
            minimo = perfiles[lote[0]][0]
            def apto(j):
                r,b = perfiles[j]
                unos = v-3*r-2*b
                return r == minimo and (datos[j][0]>=2*w or r>=t or unos>=t-r-1)
            primero = next(j for j in lote if apto(j))
            lote.remove(primero)
            lote.insert(0,primero)
        for pos,j in enumerate(lote):
            perdida = max(0, perfiles[orden[-1]][0]-perfiles[j][0]) if orden else 0
            prox = C[leves[k]] if pos+1 == len(lote) and k < len(leves) else None
            # Solo hacen falta d-1 unos. En la última terna perdida
            # alcanza con comenzar con un par. Si a >= 2w no hace falta nada.
            if prox is None:
                perdida = 0 if datos[j][0]>=2*w else max(0,perdida-1)
            C[j] = composicion(v,perfiles[j],prox,perdida)
            t = perfiles[j][0]
            assert C[j][t:t+2*perdida] == [2,1]*perdida
            orden.append(j)
        if k < len(leves):
            orden.append(leves[k])
    assert sorted(orden) == list(range(len(datos)))
    for j in orden:
        t,b = perfiles[j]
        assert sum(C[j]) == v and C[j][:t] == [3]*t
        assert C[j].count(3)==t and C[j].count(2)==b
    return orden,C


def probar(nombre,v,w,otras,datos):
    m = len(datos)
    anfitriones = list(range(v,v+m))
    conocidas = [anfitriones]+[list(map(int,c)) for c in otras]
    for p,(_,rayos) in zip(anfitriones,datos):
        for c in rayos.split():
            assert len(c) in (2,3) and all(0<=int(x)<v for x in c)
            conocidas.append([p,*map(int,c)])
    lineas = rectas(v+m, conocidas)
    Q = [B & set(range(v)) for B in lineas if len(B & set(range(v)))>=2]
    pesos = [w]*v+[a for a,_ in datos]
    orden,C = ordenar(v,w,datos)
    W,A = w*v,sum(pesos[v:])
    centro = set()
    anterior = None
    s = 0
    aumentos = []
    for j in orden:
        a = datos[j][0]
        s += a
        x = 0
        f = []
        S = set()
        for c in C[j]:
            if c==3:
                S.add(x//w)
            x += w*c
            f.extend([W-x]*(w*c))
        if anterior is not None:
            salto = max(h-g for h,g in zip(f,anterior))
            assert salto <= a and (a>=w or salto==0)
            aumentos.append(salto)
        anterior = f
        centro.update((x,y,z) for x,h in enumerate(f) for y in range(h+A-s)
                      for z in range(s-a,s))
    assert s==A
    U = unitario(v,Q,S)
    G = {(w*x+i,w*y+j,w*z+k) for x,y,z in U for i,j,k in product(range(w),repeat=3)}
    verificar(G,serie([w]*v,Q))
    assert all(y<f[x] for x,y,z in G if not z)
    pegado = centro | {(x,y,z+A) for x,y,z in G}
    assert len(pegado)==len(centro)+len(G)
    verificar(pegado,serie(pesos,lineas))
    print(nombre, 'orden',orden,'pisos', *(''.join(map(str,C[j])) for j in orden),
          'saltos',aumentos, 'inicios',sorted(S),'monomios',len(pegado))
    return len(pegado)


def obstaculo():
    # Mismas incidencias que pesado_doble, pero con peso 2 en vez de 4.
    # Recorre todos los órdenes de las clases y los dos sentidos.
    def altura(partes):
        f = []
        x = 0
        for a in partes:
            x += 2*a
            f += [18-x]*(2*a)
        return f
    f = altura([3,3,3])
    saltos = []
    for p in sorted(set(permutations([3,2,2,2]))):
        g = altura(p)
        saltos.append((max(y-x for x,y in zip(f,g)),max(x-y for x,y in zip(f,g))))
    assert all(a>2 and b>1 for a,b in saltos)
    print("Obstáculo de orden para pesos 1 y 2 con w=2", saltos)
    # Ejemplo de seis exteriores del texto. Ambos órdenes fallan.
    f = [9]*9+[0]*9
    g = [12]*6+[6]*6+[0]*6
    saltos = (max(y-x for x,y in zip(f,g)),max(x-y for x,y in zip(f,g)))
    assert saltos == (6,3)
    print("Obstáculo de seis exteriores, pesos 1 y 3 con w=3", saltos)


# Datos de dos brazos. Cada lista contiene los índices de puntos que van en
# ese brazo en orden. El parámetro "cadena" exige coalescencia en ambos.
PARTIDOS = [
    ("seis_exteriores", 6, 3, [], [(1,'012 345'), (3,'03 14 25')],
     [0], [1], False),
    ("maximos_empatados", 9, 4, [],
     [(1,'012 345'), (2,'036 14 25'), (3,'048 156 237'), (1,'057 138 246')],
     [0,2,3], [1], True),
    ("obstaculo_partido", 9, 2, [], [(1,'012 345 678'), (2,'036 14 27 58')],
     [0], [1], False),
    ("dos_livianos", 9, 3, [], [(1,'012 345 678'), (2,'036 14 27 58')],
     [0], [1], True),
    ("dos_cadenas", 10, 4, ['0123'],
     [(2,'39 06 17'), (3,'047 259 368'), (1,'189'),
      (2,'48 15'), (2,'345 267'), (1,'058 16 49 37')],
     [2,4,1], [3,0,5], True),
    ("dos_unos", 9, 3, [],
     [(1,'068'), (3,'38 24'), (3,'257 134'), (4,'78 36 02'),
      (2,'458 126 037')],
     [0,4], [1,3,2], False),
    ("mixto", 9, 3, [],
     [(1,'012'), (2,'036 147'), (3,'048 156 237'), (4,'057 13 24')],
     [0,1,2], [3], False),
]


def dos_caras(v,Q,S1,S2):
    # Construcción directa para las muestras, sin suponer el lema de Dos Caras.
    d = v-3
    grandes = [B for B in Q if len(B)>3]
    assert len(grandes) <= 1
    tope = v-len(grandes[0]) if grandes else d+1
    G = {(x,y,z) for x in range(tope) for y in range(d+1-x)
         for z in range(d+1-x-y)}
    quitar = {(j,d-j,0) for j in S1} | {(j,0,d-j) for j in S2}
    pendientes = sum(len(B)==3 for B in Q)-len(G & quitar)
    assert pendientes>=0
    G -= quitar
    for p in sorted(G):
        if not pendientes:
            break
        if sum(p) != d:
            continue
        G.remove(p)
        if all(any(vecino(vecino(p,i,-1),j,1) in G for j in range(3))
               for i in range(3) if p[i]):
            pendientes -= 1
        else:
            G.add(p)
    assert not pendientes and G.isdisjoint(quitar)
    verificar(G,serie([1]*v,Q))
    return G


def brazo(v,w,datos,indices,sigma,cadena):
    a = sum(datos[i][0] for i in indices)
    P = {}
    for i in indices:
        partes = datos[i][1].split()
        P[i] = (sum(len(c)==3 for c in partes),sum(len(c)==2 for c in partes))
    C = {}
    prox = None
    destino_liviano = False
    for i in reversed(indices):
        t,b = P[i]
        if prox is None or not (cadena or destino_liviano):
            prefijo = [] if not sigma else [2] if b else [1,1]
            b -= prefijo.count(2)
            C[i] = prefijo+[3]*t+[2]*b+[1]*(v-sigma-3*t-2*b)
        else:
            # Refinar una composición arbitraria: conservar las t primeras
            # ternas, partir las otras y retener b pares donde se pueda.
            C[i] = []
            for r in prox:
                if r==3 and t:
                    C[i].append(3)
                    t-=1
                elif r>=2 and b:
                    C[i].extend([2]+[1]*(r-2))
                    b-=1
                else:
                    C[i].extend([1]*r)
            assert not t and not b
        prox = C[i]
        destino_liviano = datos[i][0]<w
    A = set()
    s = 0
    anterior = None
    for i in indices:
        assert (C[i].count(3),C[i].count(2))==P[i] and sum(C[i])==v
        peso = datos[i][0]
        s += peso
        S = set()
        f = []
        for r in C[i]:
            if r==3:
                S.add(len(f)//w)
            f.extend([v*w-len(f)-r*w]*(r*w))
        if anterior is not None:
            salto = max(y-x for x,y in zip(anterior,f))
            assert salto<=peso and (not (cadena or peso<w) or salto==0)
        anterior = f
        A.update((x,y,z) for x,h in enumerate(f) for y in range(h+a-s)
                 for z in range(s-peso,s))
    assert S==set(range(sigma,sigma+3*len(S),3))
    return A,a,S,f


def desplazamientos(datos,der):
    return (0,2) if any(len(c)==3 for c in datos[der[-1]][1].split()) else (0,)


def partido(nombre,v,w,otras,datos,izq,der,cadena):
    m = len(datos)
    assert sorted(izq+der) == list(range(m)) and izq and der
    conocidas = [list(range(v,v+m))]+[list(map(int,c)) for c in otras]
    for i,(_,rayos) in enumerate(datos):
        for c in rayos.split():
            assert len(c) in (2,3) and all(0<=int(x)<v for x in c)
            conocidas.append([v+i,*map(int,c)])
    lineas = rectas(v+m,conocidas)
    Q = [B & set(range(v)) for B in lineas if len(B & set(range(v)))>=2]
    h = serie([w]*v+[a for a,_ in datos],lineas)
    cnt = 0
    for sigma in desplazamientos(datos,der):
        P,a,S1,f = brazo(v,w,datos,izq,0,cadena)
        R,b,S2,g = brazo(v,w,datos,der,sigma,cadena)
        assert len(S1)<=v//3 and len(S2)<v//3
        assert len(S1)+len(S2)<=sum(len(B)==3 for B in Q)
        U = dos_caras(v,Q,S1,S2)
        G = {(w*x+i,w*y+j,w*z+k) for x,y,z in U for i,j,k in product(range(w),repeat=3)}
        verificar(G,serie([w]*v,Q))
        assert all(y<f[x] and z<g[x] for x,y,z in G)
        caja = set(product(range(v*w),range(b),range(a)))
        H = (caja | {(x,y+b,z) for x,y,z in P} | {(x,z,y+a) for x,y,z in R}
             | {(x,y+b,z+a) for x,y,z in G})
        assert len(H)==len(caja)+len(P)+len(R)+len(G)
        verificar(H,h)
        print(nombre, 'sigma',sigma,'omisiones',sorted(S1),sorted(S2),'monomios',len(H))
        cnt += len(H)
    return cnt


def agotar(*args):
    raise TimeoutError('Tiempo máximo de control agotado')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar sin -O')
    signal(SIGALRM,agotar)
    alarm(20)
    obstaculo()
    print('Casos',len(CASOS),'monomios',sum(probar(*caso) for caso in CASOS))
    cantidad = sum(len(desplazamientos(c[4],c[6])) for c in PARTIDOS)
    print("Pegados partidos",cantidad,"monomios",sum(partido(*caso) for caso in PARTIDOS))
    alarm(0)
