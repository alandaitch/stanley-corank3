"""41 CSP numéricos sobre las permutaciones completas de cada fila."""
from itertools import permutations, accumulate, combinations,product
from functools import cache
import sys


def familias(ac,w,rows):
    return [[tuple(accumulate(seq))[:-1] for seq in sorted(set(permutations(
            [ac[i]+sum(w[p] for p in g) for i,g in enumerate(row)])))] for row in rows]


def revision(weights=(2,1,1,1,1,56,14,28,7),order=(1,2,3,4,0),report=True):
    anchors=range(5,9);allpoints=set(range(9))
    flats=[set(anchors),{0,1,2,5},{0,4,6},{1,3,6},{0,3,7},{1,4,7},{2,3,4,8}]
    for i,j in combinations(range(9),2):
        fit=[l for l in flats if {i,j}<=l]
        assert len(fit)<=1
        if not fit:flats.append({i,j})
    row=[];total=[];remain=allpoints.copy()
    for p in order:
        assert not any(remain<=l for l in flats)
        remain.remove(p);g=[sum(weights[k] for k in l&remain) for l in flats if p in l and l&remain]
        assert len(g)==4
        row.append([tuple(accumulate(seq))[:-1] for seq in set(permutations(g))])
        total.append(sum(g))
    assert any(remain<=l for l in flats)
    axes=[tuple(j for j in range(3) if i!=j) for i in range(3)]
    patterns=[d for d in product(range(3),repeat=5) if d[0]==0 and all(x<=max(d[:i])+1 for i,x in enumerate(d) if i)]
    pos=0
    for d in patterns:
        active=[(1<<len(r))-1 for r in row];allowed={}
        for lo in range(4):
            dx,dy=axes[d[lo]];v=[0,0,0]
            for hi in range(lo+1,5):
                ex,ey=axes[d[hi]];P=[]
                for cuts in row[hi]:
                    corners=[]
                    for j in cuts:
                        q=list(v)
                        q[ex]+=total[hi]-1-j;q[ey]+=j-1
                        corners.append((q[dx],q[dy]))
                    P.append(corners)
                Plo=[[(total[lo]-1-c,c-1) for c in cuts] for cuts in row[lo]]
                allowed[lo,hi]=[sum(1<<j for j,upper in enumerate(P)
                    if all(any(u<=x and v<=y for x,y in lower) for u,v in upper)) for lower in Plo]
                v[d[hi]]+=weights[order[hi]]
        def gs(lo,a):
            if lo==len(a):return True
            m=a[lo]
            while m:
                k=m&-m;m^=k;j=k.bit_length()-1
                b=a.copy()
                for h in range(lo+1,len(a)):b[h]&=allowed[lo,h][j]
                if all(b[lo+1:]) and gs(lo+1,b):return True
            return False
        pos+=gs(0,active)
    if report:print('orden',order,'pesos',weights,'patrones',len(patterns),'SAT',pos,'UNSAT',len(patterns)-pos)
    return pos
if __name__=='__main__':
    if len(sys.argv)==10:revision(tuple(map(int,sys.argv[1:])))
    else:
        assert revision()==0
        assert revision((1,)*9)>0
