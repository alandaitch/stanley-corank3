"""Construye cajas por rayos consecutivos y coteja los coeficientes por incidencias."""
from collections import Counter
from itertools import combinations,accumulate
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'local'))
from rev_pegado_masa_cinco import lines_on,rank,seed
from recta_y_centro import check_h

class LargestFirst:
    def __init__(self,random):self.random=random
    def shuffle(self,groups):
        self.random.shuffle(groups)
        groups.sort(key=len,reverse=True)

def build(w,long,random):
    p=0;units=[q for q in range(1,len(w)) if w[q]==1]
    S=[p]+units;W=sum(w[q] for q in S);L=lines_on(range(len(w)),long)
    rays=[set(line)-{p} for line in L if p in line]
    rays.sort(key=lambda G:-len(G.intersection(units)))
    boxes=None;stats=Counter()
    def staircase(cuts,n,z):return [(n-c,c,z) for c in cuts]
    def prefixes(parts):return list(accumulate(parts))[:-1]
    if rank(S,long)==3:
        if rank(units,long)==3:
            # El constructor de semillas almacena los ejes horizontales en orden opuesto.
            old,_=seed(units,S,p,w,long,LargestFirst(random))
            boxes=[(y,x,z) for x,y,z in old]
        else:
            boxes=staircase(prefixes([1]*len(units)),len(units),w[p])
        stats['semilla_rango_tres']+=1
        assert max(x for x,y,z in boxes)<=len(units)-max(len(g.intersection(units)) for g in rays)
    for G in rays:
        for q in sorted(i for i in G if w[i]>1):
            pr=rank(S+[q],long)
            if pr==3:
                if boxes is None:
                    # El centro nuevo es colazo del simplificado en esta restricción.
                    parts=[w[p]]+[w[i] for i in S if i!=p]
                    boxes=staircase(prefixes(parts),W,w[q])
                    stats['semilla_prisma']+=1
                else:
                    groups=[set(line)&set(S) for line in L if q in line]
                    groups=[g for g in groups if g]
                    groups.sort(key=lambda g:p not in g)
                    parts=[sum(w[i] for i in g) for g in groups]
                    assert p in groups[0] and sum(parts)==W and len(parts)>=2
                    normal=min(z for x,y,z in boxes)
                    cuts=prefixes(parts)
                    assert max(parts[1:])<=normal+1
                    assert max(x for x,y,z in boxes)<=W-parts[0]
                    assert all(any(y<=c<=W-x for c in cuts) for x,y,z in boxes)
                    boxes=[(x,y,z+w[q]) for x,y,z in boxes]+staircase(cuts,W,w[q])
                    stats['pegados']+=1
                    stats['parte_excepcional_larga']+=parts[0]>normal+1
            S.append(q);W+=w[q]
    assert boxes
    stats['monomios']=check_h(boxes,len(w),long,w)
    stats['espacios']=1
    stats['peso_maximo_rayo']=max(sum(w[i] for i in g)+w[p] for g in rays)
    return stats
def sample(rng,step):
    nr=rng.randint(3,6);p=0;w=[rng.randint(2,14)];rays=[];heavy=[]
    for j in range(nr):
        nu=(rng.randint(0,3) if step%3==0 else rng.randint(0,6) if j==0 else int(step%3==1)*rng.randint(0,1))
        nh=rng.randint(1,5);start=len(w)
        w.extend([1]*nu+[2]*nh);heavy.extend(range(start+nu,len(w)));rays.append([0,*range(start,len(w))])
    long=[g for g in rays if len(g)>=3];used={e for g in rays for e in combinations(g,2)}
    for _ in range(120):
        g=sorted(rng.sample(range(1,len(w)),rng.randint(3,5)))
        if sum(w[i] for i in g)>5:continue
        edges=set(combinations(g,2))
        if edges&used:continue
        long.append(g);used.update(edges)
    return w,long
if __name__=='__main__':
    rng=Random(128411);allstats=Counter();maxray=0
    for i in range(270):
        w,L=sample(rng,i);st=build(w,L,rng)
        maxray=max(maxray,st.pop('peso_maximo_rayo'));allstats.update(st)
    print(dict(allstats),'mayor masa de rayo',maxray)
