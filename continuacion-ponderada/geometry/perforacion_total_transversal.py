"""Dobla las composiciones simples y recorre la escalera auténtica del diseño perforado."""
from collections import Counter
from itertools import accumulate,combinations
from pathlib import Path
from random import Random
import sys
from techos_de_franjas import roof
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'raiz'))
from tablero_rayos import allocate

def triangle(n,lines):
    counts=Counter(map(len,lines));K=max(counts);q=n-1
    if K==n:return K,{}
    counts[K]-=1;k=n-K
    J=max(w for w,c in counts.items() if c)-2
    R=[sum(max(0,w-i-1)*c for w,c in counts.items()) for i in range(1,J+1)]
    result,_,free,chains=allocate([k]*K+list(range(k-1,0,-1)),R)
    assert result=='ok'
    active=[(i,len(z)+1) for i,z in enumerate(chains)]+[(None,1)]*len(free)
    rows={}
    for v in range(q,K-1,-1):
        row=[w for i,w in active];rows[v]=row;assert sum(row)==v
        if v==K:break
        level=n-v
        shrinks=[j for j,(i,w) in enumerate(active) if i is not None and level in chains[i]]
        if not shrinks:active.remove((None,1));continue
        new=[]
        for j,(i,w) in enumerate(active):
            if j not in shrinks:new.append((i,w));continue
            new.append(((None if w==2 else i),w-1))
            if j!=shrinks[-1]:new.append((None,1))
        active=new
    for u in range(1,K):rows[u]=[u]
    rows[0]=[]
    return K,rows

def residual(q,deleted,active,stats):
    K,parts=triangle(q+1,deleted);m=q//2
    if not parts:fold=[]
    elif K<=m+1:
        # Hilera superior pequeña izquierda acorta. Derecha se refleja en ambos ejes.
        fold=[parts[v]+parts[q-v][::-1] for v in range(m+1)]
        stats['giro grande']+=1
    else:
        fold=[parts[q-v]+parts[v][::-1] for v in reversed(range(q-K+1))]
        stats['giro pequeño']+=1
    source=Counter({i:t for i,t in enumerate(active) if t})
    prefix=[[q] for _ in range(source[q])]
    for i in range(m,0,-1):
        h=source[q-i];assert h>0
        prefix.extend([[q-i,i]]*h)
    rows=prefix+fold
    count=Counter(t for row in rows for t in row)
    assert count==source,(q,K,count,source)
    cuts=[tuple(accumulate(row)) for row in rows]
    for old,new in zip(cuts,cuts[1:]):
        assert all(c in new or c+1 in new for c in old),(q,K,old,new)
    return cuts

def main():
    rng=Random(673002);stats=Counter()
    for q in (5,7,11,13,17,19,23,29,31):
        # Representación TD sobre F_q. Se distinguen q+1 grupos.
        for trial in range(8 if q<=17 else 3):
            removed=[rng.randrange(q) for _ in range(q+1)]
            if trial<=3:
                a,b=rng.randrange(q),rng.randrange(q)
                orig=[(a*x+b)%q for x in range(q)]+[a]
                for j in rng.sample(range(q+1),min(q+1,((q+1)//2+trial if trial else q+1))):
                    removed[j]=orig[j]
            hit=[];rest=[]
            for a in range(q):
                for b in range(q):
                    orig=[(a*x+b)%q for x in range(q)]+[a]
                    common=[i for i in range(q+1) if removed[i]==orig[i]]
                    if len(common)>=2:hit.append(common)
                    if q+1-len(common)>=2:rest.append([i for i in range(q+1) if i not in common])
            assert sum(len(l)*(len(l)-1)//2 for l in hit)==q*(q+1)//2
            area,profile=roof([q-1]*(q+1),rest,q,regular_filler=lambda v:residual(q,hit,v,stats))
            assert area==(q-1)**2*q*(q+1)//2
            stats['geometrías']+=1;stats['casillas']+=area
    print(dict(stats))
if __name__=='__main__':main()
