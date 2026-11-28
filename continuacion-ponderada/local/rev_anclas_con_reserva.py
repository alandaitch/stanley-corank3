"""Verifica las ventanas reales de la extensión con unidades reservadas."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random

def cuts(g):return list(accumulate(g))[:-1]
def test(rng,i):
    t=rng.randrange(1,9);n=t+(0 if i%3==0 else rng.randrange(1,7));k=rng.randrange(1,6)
    X=list(range(n,n+t));A=list(range(n+t,n+t+k));centers=X+A
    weights=[1]*n+[rng.randrange(1,8) for _ in centers];reserved={x for x in X if i%3!=1 or rng.randrange(2)}
    lines=[];pairs=set()
    opts=[]
    for q in centers:
        if q in A and q!=A[0]:
            # Aporta contaminación real, auditable incluso cerca de la costura.
            opts.extend((q,a,b) for a in A if a<q for b in range(n))
        opts.extend((q,x,b) for x in reserved if x<q for b in range(n))
        opts.extend((q,b,c) for b,c in combinations(range(n),2))
    rng.shuffle(opts)
    for l in opts:
        elem=set(tuple(sorted(e)) for e in combinations(l,2))
        if not elem & pairs and rng.random()<0.05:
            lines.append(set(l));pairs|=elem
    def partition(q):
        L=[set(l)-{q} for l in lines if q in l and max(l)<=q]
        used=set().union(*L);return L+[{j} for j in range(q) if j not in used]
    prev=None;st=Counter()
    for q in centers:
        G=partition(q);by={j:g for g in G for j in g};ax=[x for x in X if x<q];ap=[a for a in A if a<q]
        eta=sum(len(by[a])-1 for a in ap);rp=sum(x in reserved for x in ax)
        ss=sum(len(g)==2 and max(g)<n for g in G)
        if n<rp+2*ss+eta:return None
        prefix=[sum(weights[v] for v in by[a]) for a in ap]
        mass=sum(weights[a] for a in ap)
        if prev is not None and prev[0] in A:
            previous,old,om,oe,op=prev
            def certified(z):
                return any(z<=u<=z+weights[previous] for u in accumulate(prefix))
            if any(not certified(z) for z in cuts(op)):return None
            if any(not certified(om+j) for j in range(oe,eta) if om+j>0):return None
        singles=n-eta-2*ss-rp
        tail=[1]*singles+[2]*ss;rng.shuffle(tail)
        for x in ax[::-1]:
            if x not in reserved:tail.append(weights[x]);assert len(by[x])==1
            elif len(by[x])==1:tail.extend([1,weights[x]])
            else:tail.append(1+weights[x])
        parts=prefix+tail
        assert sorted(parts)==sorted(sum(weights[j] for j in g) for g in G)
        if prev is not None:
            pq,old,*_=prev
            for z in cuts(old):
                assert any(z<=u<=z+weights[pq] for u in cuts(parts)),(q,pq,z,old,parts)
                st['ventanas']+=1
            if weights[pq]==1:st['centro_previo_unitario']+=1
        if eta:st['filas_contaminadas']+=1
        if n==rp:st['sin_fondo_residual']+=1
        prev=(q,parts,mass,eta,prefix)
    st['geometrias']=1;return st

def main():
    rng=Random(902312);st=Counter()
    for i in range(4000):
        k=test(rng,i)
        if k:st.update(k)
    print(dict(st));assert all(st[k]>0 for k in ('filas_contaminadas','sin_fondo_residual','centro_previo_unitario'))
if __name__=='__main__':main()
