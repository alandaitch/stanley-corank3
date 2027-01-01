"""Control de q3 = 1 en tres brazos con una recta exterior de cuatro puntos.

13 de diciembre de 2026. Codex. Ningún humano revisó este texto.
Ejecutar con Python 3 sin optimización. Solo biblioteca estándar.
"""
from collections import Counter
from itertools import combinations, product, accumulate
from math import comb
from signal import alarm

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



def control(caso, sigma):
    w = 3
    W = 9*w
    T = [(9,10,11),(12,13,14),(15,16)]
    grupos = {
        1: [(2,1,4),(1,3,1),(5,2)],
        2: [(2,2,2),(2,2,2),(2,2)],
        3: [(2,4,3),(2,2,2),(2,2)]
    }[caso]
    pesos = [w]*9 + [a for grupo in grupos for a in grupo]
    largas = [*T, (0,1,2,3), (11,0,4,5), (11,3,6,8), (14,1,6,7), (16,2,4,8)]
    if caso != 1:
        largas += [(9,12,15),(9,13,16),(10,12,16),
                   (10,14,15),(11,14,16),(11,13,15)]
    lineas = rectas(17, largas)
    Q = [B & set(range(9)) for B in lineas if len(B & set(range(9)))>=2]
    # Una recta de cuatro puntos trunca x en 5. Cuatro ternas quitan
    # cuatro monomios. La primera omisión coincide en los brazos 1 y 3.
    G = {(x,y,z) for x,y,z in product(range(7),repeat=3)
         if x+y+z<=6 and x<5}
    # Si sigma = 0, la segunda cara ya omite (6,0,0) por el corte en x.
    for p in [(0,6,0),(0,3,3),(4,0,2) if sigma else (0,0,6),(1,1,4)]:
        G.remove(p)
    verificar(G,serie([1]*9,Q))

    # Tablas. Cada índice es una posición de tramo, numerada desde cero.
    cobros = set()
    if caso==2:
        for i,j in combinations(range(3),2):
            for u,v in product(range(len(T[i])),range(len(T[j]))):
                distancia = len(T[i])+len(T[j])-2-u-v
                if distancia%2 and len(cobros)<6:
                    cobros.add((i,j,u,v))
    if caso==3:
        cobros = {(0,j,u,0) for j in [1,2] for u in range(3)}
    assert len(cobros)==(0 if caso==1 else 6)

    # Los tres rayos finales son los únicos con clases no triviales.
    P = [[3,3,1,1,1], [1]*sigma+[3]+[1]*(6-sigma), [3]+[1]*6]
    ejes = [(2,1),(2,0),(0,1)]
    A = list(map(sum,grupos))
    datos = []
    for i,grupo in enumerate(grupos):
        tramos = []
        for u,s in enumerate(accumulate(grupo)):
            comp = P[i] if u+1==len(grupo) else [1]*9
            rayos = sorted(len(B & set(range(9))) for B in lineas
                            if T[i][u] in B and min(B)<9)
            assert rayos==sorted(comp)
            alturas = [w*(9-fin) for c,fin in zip(comp,accumulate(comp))
                       for _ in range(w*c)]
            tramos.extend([(u,A[i]-s,alturas)]*grupo[u])
        datos.append(tramos)

    def pertenece(p):
        X = [a-b for a,b in zip(p,A)]
        peq = [i for i in range(3) if X[i]<0]
        if not peq:
            return tuple(x//w for x in X) in G
        if len(peq)==3:
            return True
        if len(peq)==2:
            i,j = peq
            u,g,_ = datos[i][p[i]]
            v,h,_ = datos[j][p[j]]
            return X[3-i-j] < W+g+h-2*((i,j,u,v) in cobros)
        i, = peq
        j,k = ejes[i]
        _,g,f = datos[i][p[i]]
        return X[j]<W and X[k]<g+f[X[j]]

    # El mayor exponente de cualquier región es menor que la masa total.
    Gtotal = {p for p in product(range(sum(pesos)),repeat=3) if pertenece(p)}
    verificar(Gtotal,serie(pesos,lineas))
    print('Caso',caso,'sigma',sigma,'monomios',len(Gtotal))
    return len(Gtotal)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar sin -O')
    alarm(20)
    print('Total',sum(control(caso,sigma) for caso in (1,2,3) for sigma in (0,2)))
    alarm(0)
