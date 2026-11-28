"""Pega clases de peso libre tras una pared unitaria; verifica el polinomio entero."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,accumulate
from random import Random
from recta_y_centro import check_h

def lines_on(S,large):
    lines={tuple(sorted(set(l)&set(S))) for l in large}
    lines={l for l in lines if len(l)>1}
    covered={e for l in lines for e in combinations(l,2)}
    return sorted(lines|{g for g in combinations(sorted(S),2) if g not in covered})

def rank(S,large):
    if len(S)<=2:return len(S)
    return 2 if any(set(S)<=set(g) for g in large) else 3

def cuts(groups,w):
    return list(accumulate(sum(w[x] for x in g) for g in groups))[:-1]

def stack(boxes,cuts,W,a):
    windows=0
    for x,y,z in boxes:
        assert any(x<=c<=W-y for c in cuts)
        windows+=1
    new=[(x,y,z+a) for x,y,z in boxes]+[(c,W-c,a) for c in cuts]
    assert min(z for x,y,z in new)>=2
    return new,windows

def seed(Q,S,p,w,large,rng,groups=None,max_length=5):
    W=len(Q);L=lines_on(S,large);G=[set(g)-{p} for g in L if p in g]
    if groups is None:rng.shuffle(G)
    else:G=groups
    C=cuts(G,w);E={(u,v) for c in C for u in range(c) for v in range(W-c)}
    f=[{q for q in E if W-2-sum(q)==i} for i in range(W-1)]
    demands=[sum(max(0,len(g)-1-j) for g in L if p not in g) for j in range(1,max_length-1)]
    @lru_cache(None)
    def search(i,last,rem):
        if not any(rem): return (0,)*(len(f)-i)
        if i==len(f):return None
        for value in (last+1,0):
            if value>len(demands):continue
            r=list(rem)
            if value:r[value-1]=max(0,r[value-1]-len(f[i]))
            tail=search(i+1,value,tuple(r))
            if tail is not None:return (value,)+tail
        return None
    word=(0,)+search(1,0,tuple(demands))
    missing=set();need=set()
    for j in range(len(demands),0,-1):
        cap=set().union(*(f[i] for i,v in enumerate(word) if v==j))
        assert need<=cap and len(need)<=demands[j-1]<=len(cap)
        sel=need|set(sorted(cap-need)[:demands[j-1]-len(need)])
        missing|=sel
        need={(u+dx,v+dy) for u,v in sel for dx,dy in [(1,0),(0,1)]}&E
    boxes=[(u+1,v+1,W-2-u-v) for u,v in E-missing if W-2-u-v>0]
    return stack(boxes,C,W,w[p])

def run(w,large,rng):
    Q=[i for i,a in enumerate(w) if a==1];order=[i for i,a in enumerate(w) if a>1];rng.shuffle(order)
    assert rank(Q+order,large)==3 and max(sum(w[i] for i in g) for g in lines_on(Q+order,large))<=5
    S=Q[:];W=sum(w[x] for x in S);boxes=None;orig=rank(S,large);vol=win=stages=0
    for p in order:
        old=S[:];S.append(p);L=lines_on(S,large);pr=rank(S,large)
        if pr<3:W+=w[p];continue
        if boxes is None and orig==3: boxes,count=seed(Q,S,p,w,large,rng)
        elif boxes is None:
            singles=[[i] for i in old];rng.shuffle(singles)
            boxes=[(c,W-c,w[p]) for c in cuts(singles,w)];count=0
        else:
            G=[set(g)-{p} for g in L if p in g];rng.shuffle(G)
            assert max(sum(w[i] for i in g) for g in G)<=3
            boxes,count=stack(boxes,cuts(G,w),W,w[p])
        loc={v:j for j,v in enumerate(S)}
        vol+=check_h(boxes,len(S),[[loc[v] for v in g] for g in L if len(g)>2],[w[v] for v in S])
        W+=w[p];win+=count;stages+=1
    return Counter(geometrias=1,ventanas=win,monomios=vol,pisos=stages,**{'rango_inicial_'+str(orig):1})

def main():
    rng=Random(85231);out=Counter()
    for c in range(310):
        mode=c%5;s=[0,1,2,rng.randint(4,5),rng.randint(5,12)][mode]
        t=rng.randint(3,8);w=[1]*s+[2]*t
        if c%3==0:w[-1]=3
        L=[list(range(s))] if mode==3 else []
        taken={e for g in L for e in combinations(g,2)}
        for _ in range(20*len(w)):
            g=sorted(rng.sample(range(len(w)),rng.randint(3,min(5,len(w)))))
            e=set(combinations(g,2))
            if not e&taken and sum(w[i] for i in g)<=5:L.append(g);taken|=e
        out.update(run(w,L,rng))
        if any(len(g)==5 for g in L):out['con_quintuple']+=1
        if 3 in w:out['con_peso_tres']+=1
    print(dict(out))

if __name__=='__main__':main()
