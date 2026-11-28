"""Audita las plantillas de paridad y las diez cajas de un núcleo tricolor."""
from itertools import combinations,combinations_with_replacement,product,accumulate
from pathlib import Path
from collections import Counter
from math import comb
import json
def trio():
    w=(2,2,3,3,4,4);apices=[(1,3,11),(1,8,6),(3,9,3),(4,1,10),(5,2,8),(5,5,5),(7,3,5),(7,6,2),(9,3,3),(10,4,1)]
    W=sum(w);G=set().union(*(set(product(*[range(k+1) for k in v])) for v in apices))
    assert all(sum(v)==W-3 for v in apices)
    for a,b,c in apices:
        assert any(a+1<=v<=W-b-1 for v in (4,11))
        assert any(b+1<=v<=W-c-1 for v in (5,10))
        assert any(a+1<=v<=W-c-1 for v in (6,12))
    # Polinomio de h por rectas del uniforme.
    T=lambda z:comb(z+2,2) if z>=0 else 0
    for k,n in Counter(map(sum,G)).items():
        assert n==T(k)-sum(T(k-W+x+y) for x,y in combinations(w,2))+sum((len(w)-2)*T(k-W+x) for x in w)
    return len(G)
def shape(groups):
    return tuple(sorted(''.join(sorted(e)) for e in groups))
def odd():
    rows=json.loads((Path(__file__).resolve().parents[1]/'local'/'impar_binario.cert.json').read_text());seen=set();done=0
    for h,l,(a,b,c,(seq,bb,cc)) in rows:
        assert [shape(s) for s in (a,b,c)]==[shape(s) for s in (seq,bb,cc)]
        assert seq[0][0]==seq[-1][-1]=='H' and sum(s in ('HL','LH') for s in seq)==max(x.count('HL') for x in (a,b,c))
        key=(h,l,tuple(sorted(shape(x) for x in (a,b,c))));assert key not in seen;seen.add(key)
        for x in (0,1):
            # Posiciones lineales se controlan en rayos (H,L)=(1,1),(1,0).
            ws={'H':1,'L':x,'O':0};v=[ws[z] for g in seq for z in g];s=list(accumulate(v))
            y=list(accumulate(sum(ws[z] for z in g) for g in bb));z=list(accumulate(sum(ws[t] for t in g) for g in cc))
            for r in range(1,len(seq)):
                lo,hi=s[2*r-1],s[2*r-2]+1
                assert lo<=y[r-1]<=hi
                assert s[2*r]-1<=z[r-1]<=lo
                done+=1
        assert any(seq[i][-1]!='O' and seq[i+1][0]!='O' for i in range(len(seq)-1))
    for h in range(3,6):
        for l in range(1,6):
            if (h+l)%2==0:continue
            pool=[]
            for head in ('H','L'):
                for hl in range(min(h,l)+1):
                    a=h-hl-(head=='H');b=l-hl-(head=='L')
                    if min(a,b)>=0 and a%2==b%2==0:
                        pool.append(shape(['HH']*(a//2)+['LL']*(b//2)+['HL']*hl+[head+'O']))
            assert all((h,l,tuple(sorted(q))) in seen for q in combinations_with_replacement(pool,3))
    return len(seen),done
if __name__=='__main__':print('núcleo de tres masas, monomios',trio(),'ternas impares y ventanas por extremos',odd())
