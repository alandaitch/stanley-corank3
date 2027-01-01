"""Nueve exteriores con centros de una terna, un par o ningún rayo no trivial.

13 de diciembre de 2026. Codex. Ningún humano revisó este texto.
Usa Python estándar sin optimización y tiene un límite de veinte segundos.
"""
from collections import Counter
from itertools import accumulate,combinations,product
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



def tabla():
    cols = ['00001112','00121221','00001122','01111000']
    cols.extend('0'*(i-1)+'1'+'0'*(8-i) for i in (6,1,2,3,4,8))
    cols.append('00001122')
    filas = [[0]*len(cols)] + [list(map(int,f)) for f in zip(*cols)]
    for i in range(1,9):
        delta = list(accumulate(x-y for x,y in zip(filas[i],filas[i-1])))
        assert set(delta)<={0,1} and sum(filas[i])==i
        print(i,''.join(map(str,delta)))
    return filas


def geometria(w,abc,extra):
    # Los tres números de extra cuentan centros con cero rayos múltiples,
    # con un par y con una terna. Los demás pares o ternas quedan puros.
    z,p,t = extra
    assert z>=0 and 0<=p<=6 and 0<=t<=5
    pesos = [w]*9 + list(abc) + [1+i%3 for i in range(z+p+t)]
    largas = [list(range(9,len(pesos)))]
    for i,datos in enumerate(('12 34 56 78','146 25 38','135 247')):
        largas.extend([9+i,*[int(c)-1 for c in grupo]] for grupo in datos.split())
    for cantidad,base,datos in ((p,12+z,'18 49 57 59 69 89'),
                                (t,12+z+p,'179 239 268 367 458')):
        for i,grupo in enumerate(datos.split()):
            puntos = [int(c)-1 for c in grupo]
            if i<cantidad:
                puntos.append(base+i)
            largas.append(puntos)
    return pesos,rectas(len(pesos),largas)


def pila(w,abc,extra,pesos,filas):
    a,b,c = abc
    assert a+b<=3*w
    bases = [b,0,0,a]+[0]*6+[c]
    z,p,t = extra
    pisos = []
    masa = sum(pesos)-9*w
    for i,partes in enumerate([[1]*9]*z+[[2]+[1]*7]*p+[[3]+[1]*6]*t):
        r = pesos[12+i]
        masa -= r
        pisos.append((r,[w*u for u in partes]+[masa]))
    for fila in reversed(filas):
        pisos.append((w,[base+w*u for base,u in zip(bases,fila) if base+w*u]))
    G = set()
    altura = 0
    anteriores = None
    for r,partes in pisos:
        total = sum(partes)
        altura += r
        assert total+altura==sum(pesos)
        cortes = list(accumulate(partes))[:-1]
        if anteriores is not None:
            assert all(any(x<=y<=x+r for y in anteriores) for x in cortes)
        anteriores = cortes
        for x0,x1 in zip([0]+cortes,cortes):
            G.update(product(range(x0,x1),range(total-x1),range(altura-r,altura)))
    return G


def brazo(w,datos):
    masa = sum(r for r,c in datos)
    G = set()
    s = 0
    for r,partes in datos:
        assert sum(partes)==9
        s += r
        x = 0
        for u in partes:
            x += w*u
            G.update(product(range(x-w*u,x),range(9*w-x+masa-s),range(s-r,s)))
    return G,masa


def doble(w,abc,extra,pesos,direccion):
    a,b,c = abc
    z,p,t = extra
    primera = [[1]*9]*z + [[2]+[1]*7]*p + [[3]+[1]*6]*t
    P,X = brazo(w,list(zip(pesos[12:],primera))+[(c,[3,3,1,1,1])])
    A = (a,[2,1,2,2,2])
    B = (b,[3,2,2,1,1])
    if direccion=='AB':
        assert b>=w
        R,Y = brazo(w,[A,B])
    else:
        assert a>=w and direccion=='BA'
        R,Y = brazo(w,[B,A])
    # Hay ocho ternas en Q. Se descartan ocho monomios de color cero.
    U = {(x,y,z) for x,y,z in product(range(7),repeat=3) if x+y+z<=6}
    color = {u for u in U if sum(u)==6 and (u[1]-u[2])%3==0}
    omitir = {(0,6,0),(3,3,0),(0,0,6)}
    assert len(color)==10 and omitir<=color
    U -= omitir | set(sorted(color-omitir)[:5])
    caja = set(product(range(9*w),range(Y),range(X)))
    exterior = {(x*w+i,y*w+j+Y,z*w+k+X) for x,y,z in U
                for i,j,k in product(range(w),repeat=3)}
    G = caja | exterior | {(x,y+Y,z) for x,y,z in P} | {(x,z,y+X) for x,y,z in R}
    assert len(G) == len(caja)+len(exterior)+len(P)+len(R)
    return G


def control():
    filas = tabla()
    casos = [
        ('pila',1,(1,1,7),(0,0,0)),
        ('pila',2,(1,3,2),(1,6,0)),
        ('pila',2,(4,2,3),(1,6,5)),
        ('pila',3,(4,5,3),(0,0,2)),
        ('AB',2,(5,2,1),(2,6,0)),
        ('BA',2,(6,1,1),(0,0,0)),
        ('AB',2,(1,2,1),(1,2,3)),
        ('BA',3,(3,1,1),(1,3,5))
    ]
    total = 0
    for forma,w,abc,extra in casos:
        pesos,lineas = geometria(w,abc,extra)
        G = (pila(w,abc,extra,pesos,filas) if forma=='pila' else
             doble(w,abc,extra,pesos,forma))
        verificar(G,serie(pesos,lineas))
        total += len(G)
        print(forma,'w',w,'ABC',abc,'extras',extra,'monomios',len(G))
    print('Ideales',len(casos),'monomios',total)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Se requiere Python sin -O')
    alarm(20)
    control()
    alarm(0)
