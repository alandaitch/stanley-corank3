"""Control de DMREX1–2 a partir de las cajas máximas. Python 3.12."""
from collections import Counter
from random import Random
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from propagar_en_rayos import dos, verificar


def media(q,D,C,r):
    """Cada sitio se crea una sola vez y subsiste en las secciones inferiores."""
    P = []
    for j in range(1,r+1):
        if j==r and D<(r-1)*C:
            P.extend((j*D,(q-j)*D+t*C,(q-t)*C) for t in range(q))
            continue
        for t in range(q-j+1):
            P.append((j*D,(q-j)*D+t*C,(q-t)*C))
        for u in range(1,j):
            P.append(((j-1)*D+u*C,(q-j)*(D+C)+D,(j-u)*C))
    return P


def proyeccion(cajas,z):
    h = 0
    E = []
    for x,y,t in cajas:
        if t>=z and y>h:
            h = y
            E.append((x,y))
    return E[::-1]


def revisar(q,D,C,r,stats):
    s = q-r
    assert 0<r<q and min(D,C)>0 and D>=(max(r,s)-2)*C
    if D<(max(r,s)-1)*C:
        stats['ajustes'] += 1
    I = set(media(q,D,C,r))
    J = {(y,x,z) for x,y,z in media(q,D,C,s)}
    assert I&J=={(r*D,s*D,q*C)}
    P = sorted(I|J,reverse=True)
    assert len(P)==q*q-1
    S = D+C
    for x,y,z in P:
        assert min(x,y,z)>0 and x+y+z==q*S
        assert (x+S-1)//S+(y+S-1)//S<=q
    E = []
    for t in range(q):
        M = q*D+t*C
        prev = set(E)
        E = proyeccion(P,(q-t)*C)
        if not t:
            assert E==[(j*D,(q-j)*D) for j in range(1,q)]
        hist = Counter({0:1})
        a = 0
        for x,y in E:
            hist[a+y] -= 1
            hist[x+y] += 1
            if x+y<M:
                assert (x,y) in prev
                stats['herencia'] += 1
            a = x
        hist[a] -= 1
        objetivo = Counter({0:1,M:q-1+int(t>0)})
        objetivo[M-D] -= q
        if t:
            objetivo[M-t*C] -= 1
        assert hist==objetivo
        if t==q-1:
            baja = sum(D==(j-1)*C for k in [r,s] for j in range(1,k+1))
            assert len(E)==q+sum(0<(j-1)*C<D for k in [r,s] for j in range(1,k+1))
            stats['una supresión' if baja==1 else 'dos supresiones' if baja==2 else 'estricto'] += 1
    stats['filas'] += q
    return P


def ensayos():
    stats = Counter()
    for q in range(2,25):
        for C in (1,2,5):
            for extra in (0,1,C-1,C,C+1,2*C):
                r = q//2
                D = max(1,((q-r)-2)*C+extra)
                revisar(q,D,C,r,stats)
    print('Secciones',sorted(stats.items()))
    rng = Random(41622)
    stats.clear()
    for q in range(2,13):
        for modo in range(6):
            if q<=8:
                pesos = sorted([rng.randint(1,40) for _ in range(q+1)],reverse=True)
            else:
                pesos = [q*q+1,1]
                while len(pesos)<q+1:
                    pesos.append(rng.randint(1,sum(pesos)//((q+1)//2-2)))
            P = dos(q,*pesos[:2])
            for j,c in enumerate(pesos[2:],2):
                D = sum(pesos[:j])
                Q = revisar(q,D,c,q//2,stats)
                P = [(x,y,z+q*c) for x,y,z in P]+Q
                verificar(q,pesos[:j+1],P)
                stats['series'] += 1
                stats['sitios'] += len(P)
    print('Cadenas completas',sorted(stats.items()))
    from itertools import combinations
    q = 13
    a = [31,29]+list(range(12,0,-1))
    total = (q**3-q**2)*sum(x*y*z for x,y,z in combinations(a,3))
    total += q*q*(q-1)//2*sum(x*x*(sum(a)-x) for x in a)
    print('Bases',total,'coeficientes',q*sum(a)-2)


if __name__=='__main__':
    ensayos()
