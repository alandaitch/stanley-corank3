"""Control de las paredes reparadas. Ningún humano revisó este texto."""
from collections import Counter
from itertools import combinations, permutations, accumulate
from pathlib import Path
import signal
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'avances-2026-12-02'/'insercion'))
from gp5_4_ag_lib import escalera, check_gamma, hvec


class Geo:
    def __init__(self, pts, largas):
        self.points = list(pts)
        solos = set(combinations(self.points, 2))
        self.lines = list(map(frozenset, largas))
        for L in self.lines:
            for par in combinations(self.points,2):
                if set(par) <= L:
                    solos.remove(par)
        self.lines += list(map(frozenset,solos))

    def clases(self, Q, p):
        return {frozenset((L & Q)-{p}) for L in self.lines if p in L and len(L & Q)>1}


def verificar(a, largas, etapas, cambio):
    g = Geo(a, largas)
    vivo = set(a)
    filas = []
    for p, fila in etapas:
        assert not any(vivo <= L for L in g.lines)
        assert g.clases(vivo,p) == set(map(frozenset,fila))
        vivo.remove(p)
        ws = [sum(a[v] for v in c) for c in fila]
        filas.append((p,ws))
    assert any(vivo <= L for L in g.lines)
    pared = set()
    ideal = set()
    for p,ws in reversed(filas):
        H = escalera(ws)
        if p in cambio:
            nueva = escalera(cambio[p]) | pared
            assert Counter(map(sum,nueva)) == Counter(map(sum,H))
            assert nueva != H
        else:
            nueva = H
        assert pared <= nueva
        pared = nueva
        ideal = {(i,j,k+a[p]) for i,j,k in ideal}
        ideal.update((i,j,k) for i,j in pared for k in range(a[p]))
    ok,msg = check_gamma(ideal,hvec(g,a),sum(a.values()))
    assert ok,msg
    return len(ideal)


def ejemplo(gp):
    a = dict(zip('pqrabcd',(1,1,2,1,2,1,2)))
    largas = ['pqr','pab','pcd','qac']
    etapas = [('p',['qr','ab','cd']),('q',['r','ac','b','d'])]
    if gp:
        largas += ['rad']
        etapas += [('b',['c','r','a','d']),('c',['r','a','d'])]
    else:
        etapas += [('r',['a','b','c','d']),('a',['b','c','d']),('b',['c','d'])]
    assert not escalera([2]*4)<=escalera([3]*3)
    return verificar(a,largas,etapas,{'p':[3,1,5]})


def factor(m,i):
    if not m:
        return []
    n=2*m-1
    return [(n,i)] + [((i+j)%n,(i-j)%n) for j in range(1,m)]


def largo(w,m,s,t=1,b=None,y=1,u=1):
    assert m == s == 0 or m and s+2 <= 2*m-1
    b = w if b is None else b
    assert t <= y and 0 <= u <= t and b >= w
    a = dict(zip('pqabcde',(y,t,w,b,w+t,b+t,w+t+u)))
    a.update({i:w for i in range(2*m)})
    aux = ['h'+str(i) for i in range(s)]
    a.update({h:1 for h in aux})
    L = aux+['p','q']
    largas = [L,'pab','qde']
    etapas = []
    for i,h in enumerate(L):
        pares=factor(m,i)
        largas += [(h,u,v) for u,v in pares]
        if h == 'p':
            f = pares + ['ab','d','c','e','q']
        elif h == 'q':
            f = pares + ['c','de','a','b']
        else:
            f = pares + ['e', L[i+1:], 'c','b','a','d']
        etapas.append((h,f))
    exterior = [j for par in factor(m,s+1) for j in par] + list('cdeab')
    mx = max(exterior,key=a.get)
    orden = [mx] + [x for x in exterior if x != mx]
    etapas += [(q,[(v,) for v in orden[j+1:]]) for j,q in enumerate(orden[:-2])]
    return verificar(a,largas,etapas,{'p':[2*w]*m+[w+t+u,t,t,w+b,w+b+t]})


def negativas():
    for w in range(7,19):
        a = (w+2,w+1,w+1,2*w,1)
        b = (w+1,2*w+3,w,w)
        for h,f,g in [(1,a,b),(1,b+(1,),a[:-1]),(2,b+(2,),a[:-1])]:
            for u in set(permutations(f)):
                A = list(accumulate(u))[:-1]
                for v in set(permutations(g)):
                    B = list(accumulate(v))[:-1]
                    assert any(not any(y<=x<=y+h for x in A) for y in B)
    print('Órdenes puros descartados para m=0, 7≤w≤18, ambos sentidos.')


if __name__=='__main__':
    signal.alarm(70)
    print('Ejemplos chicos:',ejemplo(False),ejemplo(True),flush=True)
    negativas()
    casos=[(w,0,0) for w in range(7,19)] + [(w,m,s) for m in range(2,5) for s in range(1,2*m-2) for w in (s+7,s+8)]
    casos += [(7,2,1,2,11,3,i) for i in range(3)]
    print('Ideales de la familia:',len(casos),'monomios:',sum(largo(*c) for c in casos))
