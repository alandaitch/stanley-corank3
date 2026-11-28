"""Reconstrucción independiente del pegado por camino, con pesos."""
from collections import Counter
from itertools import accumulate,combinations,product
from math import comb
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import independent_h,test_ideal

def rank2groups(vertices,center,blocks):
    exterior=set(vertices)-{center}
    big={frozenset((set(B)&exterior)) for B in blocks if center in B and len(set(B)&exterior)>1}
    rest=exterior-set().union(*big)
    return big|{frozenset([p]) for p in rest}

def vertices_of(cuts,total):
    return [(total-c-1,c-1) for c in cuts]

def main():
    rng=Random(8201551)
    stat=Counter()
    for rep in range(40):
        # Para la prueba tomamos el primer núcleo en posición general y agregamos caminos.
        blocks=[]
        old=list(range(3+rng.randrange(3)))
        history=[(x,None) for x in old]
        n=len(old)
        for phase in range(1+rng.randrange(2)):
            a,b=rng.sample(old,2)
            s=rng.randrange(2,6)
            pivots=list(range(n,n+s-1));n+=s-1
            private=[]
            for i in range(s):
                count=rng.randrange(1,3)
                private.append(list(range(n,n+count)));n+=count
            for i in range(s-2, -1, -1):
                history.append((private[i][0],None))
            for i in range(s):
                left=a if i==0 else pivots[i-1]
                right=b if i==s-1 else pivots[i]
                blocks.append({left,right,*private[i]})
                seq=private[i][:] if i==s-1 else private[i][1:]+[right]
                for x in seq:history.append((x,left))
            old=list(range(n))
        w=[rng.randrange(1,4) for i in range(n)]
        y,order=None,[]
        seen=[]
        ideal=set()
        for x,flag in history:
            if len(seen)<2:
                seen.append(x)
                continue
            parts=rank2groups(seen+[x],x,blocks)
            if y is None:flat=seen[:]
            else:
                flat=[z for G in order for z in sorted(G)]
                if flag is None:
                    flat.insert(0,y)
                else:
                    special=next(G for G in parts if y in G)
                    rest=special-{y}
                    if rest:
                        offset=min(flat.index(v) for v in rest)
                    else:
                        offset=0
                    flat.insert(offset,y)
            # Reagrupación por incidencia recalculada. Ninguna parte puede quedar intercalada.
            def at(v):return next(G for G in parts if v in G)
            order=[]
            for v in flat:
                G=at(v)
                if not order or G!=order[-1]:order.append(G)
            assert len(order)==len(parts)
            sums=[sum(w[v] for v in G) for G in order]
            cuts=list(accumulate(sums))[:-1]
            eq=set()
            for i,j in vertices_of(cuts,sum(sums)):
                eq.update(product(range(i+1),range(j+1)))
            assert all((i,j) in eq for i,j,z in ideal)
            ideal={(i,j,z+w[x]) for i,j,z in ideal}|{(i,j,z) for i,j in eq for z in range(w[x])}
            seen.append(x);y=x
        all_lines=blocks[:]
        for a,b in combinations(range(n),2):
            if not any(a in B and b in B for B in blocks):
                all_lines.append({a,b})
        if n<12:
            h=independent_h(w,all_lines)
        else:
            total=sum(w); d=total-3
            terms=Counter({0:1})
            for B in all_lines:terms[total-sum(w[i] for i in B)]-=1
            for i,val in enumerate(w):terms[total-val]+=sum(i in B for B in all_lines)-1
            h=tuple(sum(z*comb(i-j+2,2) for j,z in terms.items() if j<=i) for i in range(d+1))
        test_ideal(ideal,h)
        stat['sistemas']+=1;stat['monomios']+=len(ideal);stat['caminos']+=phase+1
    print(dict(stat))
if __name__=='__main__':main()
