"""Busca una trayectoria de casillas que permita reducir un peso tras la dilatación."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate,combinations
from random import Random
from tablero_rayos import allocate
from una_clase_doble import affine,finish

def floors(chains,n,k,rng):
    # Una pareja (i,x) identifica una cadena todavía activa; −1 indica una unidad ordinaria.
    blocks=[(i,1+len(chain)) for i,chain in enumerate(chains)]
    units=n-1-sum(x for i,x in blocks)
    if units<0:return
    blocks += [(-1,1)]*units;rng.shuffle(blocks)
    out=[]
    for s in range(1,k+1):
        if len(blocks)<2:return
        out.append([size for _,size in blocks])
        if s==k:break
        shrink=[i for i,(j,x) in enumerate(blocks) if j>=0 and s in chains[j]]
        if shrink:
            last=max(shrink)
            new=[]
            for i,(j,x) in enumerate(blocks):
                if i not in shrink:new.append((j,x));continue
                new.append((j if x>2 else -1,x-1))
                if i!=last:new.append((-1,1))
            blocks=new
        else:
            ids=[i for i,b in enumerate(blocks) if b[0]<0]
            if not ids:return
            blocks.pop(rng.choice(ids))
    return out
def path(rows,want,cap=300000):
    colors=[sum(([v]*v for v in row),[]) for row in rows]
    keys=sorted(want);target=tuple(want[v] for v in keys)
    pos={v:i for i,v in enumerate(keys)};budget=0
    @lru_cache(None)
    def search(s,v,cnts):
        nonlocal budget
        budget+=1
        if budget>cap:return
        h=colors[s][v];p=pos.get(h)
        if p is None or not cnts[p]:return
        new=cnts[:p]+(cnts[p]-1,)+cnts[p+1:]
        if s==len(colors)-1:return (v,)
        for w in (v-1,v):
            if 0<=w<len(colors[s+1]):
                suf=search(s+1,w,new)
                if suf is not None:return (v,)+suf
    for v in range(len(colors[0])):
        found=search(0,v,target)
        if found:return found

def scenario(ls,p,rng,tries=6):
    S=set().union(*ls);n=len(S)
    rays=sorted((line for line in ls if p in line),key=len,reverse=True)
    for A in rays[:2]:
        k=n-len(A);second=[len(l) for l in ls if l!=A];J=max(second)-2
        R=[sum(max(v-j-1,0) for v in second) for j in range(1,J+1)]
        mode,_,_,chains=allocate([k]*len(A)+list(range(k-1,0,-1)),R)
        if mode!='ok':continue
        want=Counter(j for l in rays if l!=A for j in range(1,len(l)))
        assert sum(want.values())==k
        for _ in range(tries):
            rows=floors(chains,n,k,rng)
            if not rows:continue
            seam=path(rows,want,30000)
            if seam:return A,rows,seam
def verify(n,ls,p,A,rows,seam,b,a):
    delta=b-a;k=n-len(A);cuts_prev=[];W_prev=0;boxes=[]
    for s,(parts,v) in enumerate(zip(rows,seam),1):
        ends=list(accumulate(parts));j=next(i for i,c in enumerate(ends) if c>v)
        big=[b*l-(delta if i==j else 0) for i,l in enumerate(parts)]
        W=sum(big);cuts=list(accumulate(big))[:-1]
        if s>1:
            assert all(any(0<=t-u<=b for t in cuts_prev) for u in cuts)
        cuts_prev=cuts;boxes.extend((W-u,u,s*b) for u in cuts)
    from pathlib import Path
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'local'))
    from recta_y_centro import check_h
    order=sorted(set().union(*ls));ids={k:i for i,k in enumerate(order)}
    long=[[ids[v] for v in l] for l in ls if len(l)>=3]
    return check_h(boxes,n,long,[a if q==p else b for q in order])
if __name__=='__main__':
    rng=Random(38017);sc=Counter()
    for case in range(210):
        n=rng.randrange(5,27);used=set();lines=[]
        if case%3==0:
            field=rng.choice((3,5,7));pts=list(range(field*field))
            rng.shuffle(pts);pts=pts[:max(5,min(n,len(pts)))];ls=[frozenset(pts)&frozenset(line) for line in affine(field) if len(set(pts)&set(line))>=2]
        else:
            for j in range(2*n):
                g=tuple(sorted(rng.sample(range(n),rng.randint(3,min(8,n-1)))))
                pair=set(combinations(g,2))
                if not pair&used:lines.append(g);used.update(pair)
            ls=finish(n,lines)
        V=set().union(*ls);p=rng.choice(sorted(V));ret=scenario(ls,p,rng)
        if not ret:sc['sin_costura_en_muestra']+=1;continue
        sc['espacios']+=1;r,rows,seam=ret
        sc['pasos_izquierda']+=sum(a>b for a,b in zip(seam,seam[1:]))
        for b,a in [(3,1),(5,4)]:
            sc['monomios']+=verify(len(V),ls,p,r,rows,seam,b,a)
    print(dict(sc))
