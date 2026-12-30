"""Controles de Períodos generales. Python 3.12 y z3-solver sin -O."""
from collections import Counter, deque
from functools import lru_cache
from itertools import combinations_with_replacement

import z3

from control_periodos_con_triples import triangulo


def rect(a,b,d):
    return [min(i+1,a,b,max(0,a+b-1-i)) for i in range(d+1)]


@lru_cache(None)
def cuatro(a,u):
    w, h, c = 2*a+u, 2*a-u, a-2*u
    def pos(x,y):
        t, f = divmod(y,h)
        return (x+t*c) % w, f
    A = (0,0)
    B = (-a,u)
    C = (u,a-u)
    J = (u-a,a)
    fuentes = {pos(*p) for p in (A,B,C,J)}
    assert len(fuentes) == 4
    # Distancias por arcos inversos en el toro oblicuo.
    cola = deque(fuentes)
    dist = {p:0 for p in fuentes}
    while cola:
        x,y = cola.popleft()
        for p in (pos(x-1,y), pos(x,y-1)):
            if p not in dist:
                cola.append(p)
                dist[p] = 1+dist[x,y]
    assert len(dist) == w*h and max(dist.values()) <= 2*a-2
    q = Counter(dist.values())
    grande = rect(a,a,2*a-2)
    chico = rect(u,u,a-2)
    assert [q[i] for i in range(2*a-1)] == [
        4*v - (chico[i-a] if i>=a else 0) for i,v in enumerate(grande)]
    # Reconstruir las clases de partida de la tabla del §2.
    candidatos = (
        (A,[a]*u+[a-u]*(a-u)),
        (B,[a]*a),
        (C,[h]*u+[a-u]*(a-u)),
        (J,[a]*u+[a-u]*a+[u]*(a-2*u)))
    ocupadas = set()
    for (x,y),cols in candidatos:
        for i,altura in enumerate(cols):
            for j in range(altura):
                p = pos(x-i,y-j)
                assert p not in ocupadas and dist[p] == i+j
                ocupadas.add(p)
    assert len(ocupadas) == w*h
    return tuple(q[i] for i in range(2*a-1))


def filtrar(a,b):
    # Inecuaciones de soporte usando todos los exponentes, sin las
    # identidades auxiliares de los §§4 y 5.
    L = a+b
    D = L-2
    v = z3.Reals(' '.join('x'+str(i) for i in range(a,D+1)))
    w = [z3.Real('y')] + [0]*(a-1) + v
    slv = z3.SolverFor('QF_LRA')
    def valor(q):
        return z3.Sum([t*c for t,c in zip(w,q) if c!=0])
    slv.add(valor(rect(a,b,D)) == 0)
    slv.add(z3.Or(w[0] != 0, *[t!=0 for t in v]))
    for u in range(1,1+a//2):
        slv.add(valor(cuatro(a,u)) <= 0)
    for p,q in combinations_with_replacement(range(a,b+1),2):
        if p+q <= L:
            slv.add(valor(rect(p,q,D)) <= 0)
    for p,q,r in combinations_with_replacement(range(a,L+1),3):
        for s in range(max(r+1,p+q+r-L), (p+q+r)//2+1):
            t = p+q+r-s
            perfil = [j+1+sum(max(0,j+1-i) for i in (s,t))
                      -sum(max(0,j+1-i) for i in (p,q,r)) for j in range(D+1)]
            assert min(perfil) >= 0
            slv.add(valor(perfil) <= 0)
    if b > 2*a:
        h = triangulo(a,b)
        slv.add(valor([h[j] for j in range(D+1)]) <= 0)
    assert slv.check() == z3.unsat, (a,b)


if __name__ == '__main__':
    assert __debug__
    for a in range(2,49):
        for u in range(1,1+a//2):
            cuatro(a,u)
    print('Patrones de cuatro marcas para 2 <= a <= 48. Total',cuatro.cache_info().currsize)
    casos = 0
    for b in range(2,15):
        for a in range(2,b+1):
            filtrar(a,b)
            casos += 1
    print('Conos verificados en aritmética racional para 2 <= a <= b <= 14. Total',casos)
