"""Control independiente. Python 3, biblioteca estándar, semilla fija."""
import itertools
import math
import random
from collections import Counter
from functools import lru_cache


def arreglo(sizes):
    blocks = [set() for _ in sizes]
    uid = 0
    for a, b in itertools.combinations(range(len(sizes)), 2):
        blocks[a].add(uid)
        blocks[b].add(uid)
        uid += 1
    for target, block in zip(sizes, blocks):
        while len(block) < target:
            block.add(uid)
            uid += 1
    return uid, blocks


@lru_cache(None)
def plano(q):
    pts = [(a, b, 1) for a in range(q) for b in range(q)]
    pts += [(a, 1, 0) for a in range(q)] + [(1, 0, 0)]
    return [set(i for i,(x,y,z) in enumerate(pts)
                if (a*x+b*y+c*z) % q == 0) for a,b,c in pts]


def espacios():
    rng = random.Random(318172)
    for l in range(3, 13):
        for K in range(max(l-1, 4), 37):
            yield arreglo([K]*l)
            yield arreglo([K]+[rng.randint(max(3,l-1),K) for _ in range(l-1)])
    for q in (3,5,7,11,13):
        lines = plano(q)
        for _ in range(200):
            retained = sorted(set.union(*rng.sample(lines, rng.randint(3,q))))
            if rng.random() < 0.7:
                retained = sorted(rng.sample(retained,rng.randint(len(retained)//2,len(retained))))
            trans = {v:i for i,v in enumerate(retained)}
            yield len(retained), [{trans[u] for u in L if u in trans} for L in lines]


def perfil(n, blocks):
    blocks = sorted((s for s in blocks if len(s)>=3), key=len, reverse=True)
    pairs = set()
    for line in blocks:
        for pair in itertools.combinations(sorted(line), 2):
            assert pair not in pairs
            pairs.add(pair)
    # Cada par ausente determina una recta ordinaria de dos puntos.
    if not blocks:
        return
    K = len(blocks[0])
    k = n-K
    long = [len(s) for s in blocks[1:]]
    if not long or k == 0:
        return
    J = max(long)-2
    beta = [len(long)+math.comb(n,2)-len(pairs)]
    beta.extend(sum(m >= j+2 for m in long) for j in range(1,J+1))
    R = [sum(beta[i:]) for i in range(J+1)]
    return K,k,J,beta,R


def correr(data,tot):
    K,k,J,B,R = data
    for i in range(1,J+1):
        assert R[i]-k <= math.comb(B[i],2)-i*B[i]
    need = R[:]
    free = [k]*K+list(range(k-1,0,-1))
    first_holes = set()
    p = J
    t = 0
    while p:
        t += 1
        q = 0
        while q < p and q+1 < len(free) and free[q+1] <= need[q+1]:
            q += 1
        assert all(need[i]>need[i+1] or need[i]==need[i+1]==0 for i in range(q+1,p))
        if q<p and need[q+1]>0:
            top = free[q+1]
            for level in range(q+2,p+1):
                if need[level]:
                    # Criterio acumulado de Hall suficiente del anexo.
                    holes = (top-need[level])-sum(need[level]<=h<top for h in free)
                    assert top-need[level] >= level-q-1+holes
                    tot['prefijos_Hall'] += 1
        for i in range(1,min(p,len(free)-1)):
            inside = range(free[i+1]+1,free[i])
            early = sum(h in first_holes for h in inside)
            late = len(inside)-early
            assert early<=late+1
            tot['intervalos'] += 1
            tot['max_primeras_por_intervalo'] = max(early,tot['max_primeras_por_intervalo'])
        if q:
            for i in range(1,q+1):
                need[i] -= free[i]
            del free[:q+1]
        for i in range(q+1,p+1):
            if need[i]:
                for _ in range(1+(i==1)):
                    valid = [v for v in free if v>=need[i]]
                    assert valid
                    h = min(valid)
                    free.remove(h)
                    if t == 1:
                        # Sólo se requerirá si existe una segunda ronda.
                        if q:
                            assert h==need[i]
                            first_holes.add(h)
        p=q


if __name__=='__main__':
    tot=Counter()
    for n,bl in espacios():
        data=perfil(n,bl)
        if data:
            correr(data,tot)
            tot['espacios']+=1
    print(dict(sorted(tot.items())))
