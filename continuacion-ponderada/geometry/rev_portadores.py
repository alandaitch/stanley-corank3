"""Verifica el pegado de rayos ponderados mediante el ideal completo."""
from itertools import combinations,product
from collections import Counter
from random import Random
from nbc import href


def control(rng,res):
    n=rng.randint(4,11)
    M=set(range(n))
    centrales=[]
    for i in range(n):
        if len(centrales)<2 or rng.random()<.46:centrales.append([i])
        else:rng.choice(centrales).append(i)
    ex=[]
    for _ in range(25):
        U=set(rng.sample(range(n),3))
        if all(len(U&set(q))<=1 for q in centrales+ex):ex.append(U)
    for x in combinations(range(n),2):
        if all(len(set(x)&set(q))<=1 for q in centrales+ex):ex.append(set(x))
    # Construcción independiente de marcas del núcleo exterior.
    E=set();c=0
    for G in centrales[:-1]:
        c+=len(G);E.update(product(range(n-c),range(c)))
    C=sorted(x for x in E if sum(x)%2!=(n-2)%2)
    t=sum(len(L)==3 for L in ex)
    marks=E-set(rng.sample(C,t))
    rays=[];nxt=n
    for _ in range(rng.randint(1,4)):
        R=list(range(nxt,nxt+rng.randint(1,4)));nxt+=len(R)
        rays.append(R)
    w=[1]*n+[rng.randint(1,6) for _ in range(n,nxt)]+[rng.randint(1,6)]
    p=nxt
    lines=[set(g)|{p} for g in centrales+rays]+list(ex)
    for v in [z for r in rays for z in r]:
        usados=set()
        cand=list(ex);rng.shuffle(cand)
        for L in cand:
            # Cada pareja seleccionada del núcleo se amplía con un punto portador.
            if len(L)>2 or L&usados or rng.random()>.15:continue
            line=next(l for l in lines if L<=l)
            if line!=L: continue
            lines.remove(line);lines.append(L|{v});usados|=L
    grupos=rays+centrales
    W=sum(w[:-1]);Y=0;Ecompleto=set();U=set()
    for i,G in enumerate(grupos[:-1]):
        for v in G:
            if i>=len(rays):break
            bloques=[]
            xyz=set()
            for L in lines:
                if v in L and p not in L:
                    ext=L&M
                    if ext:bloques.append(len(ext));xyz|=ext
            bloques.extend([1]*(n-len(xyz)))
            rng.shuffle(bloques)
            for sig in reversed(rays[i+1:]):
                bloques.extend([w[z] for z in sig])
            X=0
            for ancho in bloques:
                X+=ancho;U.add((X-1,Y+w[v]-1))
            Ecompleto.update(product(range(X),range(Y,Y+w[v])));Y+=w[v]
    Ecompleto|={(x,Y+y) for x,y in E}
    U|={(x,Y+y) for x,y in marks}
    dp={}
    for x,y in sorted(Ecompleto,key=sum,reverse=True):
        dp[x,y]=0 if (x,y) in U else 1+min(dp[u] for u in ((x+1,y),(x,y+1)) if u in dp)
    h=Counter()
    for (x,y),d in dp.items():
        for z in range(W+w[p]-2-x-y-d):h[x+y+z]+=1
    assert [h[i] for i in range(W+w[p]-2)]==href(lines,w)
    res['casos']+=1;res['monomios']+=sum(h.values());res['max_rayos']=max(res['max_rayos'],len(rays))
if __name__=='__main__':
    rng=Random(8752);res=Counter()
    for _ in range(75):control(rng,res)
    print(dict(res))
