"""Reemplazo independiente de bloques dentro de un ideal uniforme ponderado de tres cortes."""
from collections import Counter
from itertools import combinations,product,accumulate
from random import Random


def ideal(top):
    return set().union(*(set(product(*(range(a+1) for a in v))) for v in top))


def U(w):
    total=sum(w);P=list(accumulate(w))[:-1]
    return ideal([(i-1,j-i-1,total-j-1) for i,j in combinations(P,2)])


def escal(w):
    W=sum(w)
    return set().union(*(set(product(range(i),range(W-i))) for i in list(accumulate(w))[:-1]))


def simple_largo():
    cells=list((i,j,4-i-j) for i in range(5) for j in range(5-i))
    for top in combinations(cells,8):
        I=ideal(top)
        if len(I)==28:
            return I
    assert False


F=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
Ibin=ideal([(1,1,5),(1,3,3),(1,4,2),(1,5,1),(3,1,3),(6,0,1),(6,1,0),(7,0,0)])
Isimp=simple_largo()


def muestra(kind,rng):
    if kind==0:
        # Los pesos del ideal conocido son tres doses consecutivos. Reetiquetar Fano.
        order=[0,1,3,2,4,5,6]
        return [2,2,2,1,1,1,1],[{order.index(z) for z in l} for l in F],Ibin
    if kind==1:
        q=rng.randint(1,3)
        H={(q*x+i,q*y+j,q*z+k) for x,y,z in Isimp for i,j,k in product(range(q),repeat=3)}
        return [q]*7,F,H
    if kind==2:
        w=[rng.randint(1,5) for _ in range(rng.randint(2,4))]
        return w,[set(range(len(w)))],set()
    w=[rng.randint(1,3) for _ in range(rng.randint(3,5))]
    return w,[],U(w)


def main():
    rng=Random(89021);stats=Counter()
    for rep in range(55):
        Ws=[];Ls=[];Hs=[];p=0
        for _ in range(rng.randint(2,4)):
            w,l,h=muestra(rng.randrange(4),rng)
            Ws.append(w);Hs.append(h)
            Ls.extend({p+x for x in b} for b in l)
            p+=len(w)
        w=sum(Ws,[]);n=sum(w);pairs=set(combinations(range(p),2))
        for l in Ls:pairs-=set(combinations(sorted(l),2))
        L=Ls+[set(pair) for pair in pairs]
        I=U(w);X=0
        for wg,Ig in zip(Ws,Hs):
            Z=n-X-sum(wg)
            slab={v for v in I if v[0]>=X and v[2]>=Z}
            assert slab=={(X+x,y,Z+z) for x,y,z in U(wg)}
            I.difference_update(slab)
            I.update((X+x,y,Z+z) for x,y,z in Ig)
            X+=sum(wg)
        h=Counter(map(sum,I))
        for x,y,z in I:
            if x:assert (x-1,y,z) in I
            if y:assert (x,y-1,z) in I
            if z:assert (x,y,z-1) in I
            if x+y+z<n-3:
                assert any(nb in I for nb in ((x+1,y,z),(x,y+1,z),(x,y,z+1)))
        tgt=Counter({0:1})
        for l in L:tgt[n-sum(w[x] for x in l)]-=1
        for v,q in enumerate(w):tgt[n-q]+=sum(v in l for l in L)-1
        assert all(h[i]-3*h[i-1]+3*h[i-2]-h[i-3]==tgt[i] for i in range(n-2))
        stats.update(dict(casos=1,monomios=len(I)))
    print(dict(stats))


if __name__=='__main__':main()
