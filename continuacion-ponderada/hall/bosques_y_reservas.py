"""Recupera los grupos geométricos, los cortes y el h-vector de cada pila."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from dos_pesos_mixtos import lineas_completas,hgeo
from rev_nucleo_comun import volumeboxes


def make(r,forest):
    n=r.randrange(6,20);m=r.randrange(7,18);b=r.randrange(2,6)
    w=[r.randrange(b,b+12) for _ in range(n)]+[b]*m
    F=list(range(n,n+m));orient={};vertices=list(range(n));r.shuffle(vertices);parent={};children={}
    for v in vertices:
        if not parent or r.random()<.16:parent[v]=None
        else:parent[v]=r.choice(list(parent))
        children.setdefault(parent[v],[]).append(v)
    def walk(v,rev):
        kids=children.get(v,[])
        return [u for c in (reversed(kids) if rev else kids) for u in walk(c,rev)]+([v] if v is not None else [])
    order=walk(None,False) if forest else vertices[:];mirror=walk(None,True)
    w[order[0]]=r.randrange(1,b+1)
    if forest:
        edges={(p,q) for p,q in parent.items() if q is not None}
        T=set()
    else:
        ncover=r.randrange(2,min(n,m,8)+1);T=set(order[-ncover:])
        edges={(p,q) for i,p in enumerate(order) for q in order[i+1:] if q in T and r.random()<.32}
    used=set();triples=[]
    def put(z):
        mask=set(combinations(sorted(z),2))
        if mask&used:return False
        used.update(mask);triples.append(tuple(z));return True
    for p,q in edges:
        opts=F[:];r.shuffle(opts)
        if not any(put((p,q,c)) for c in opts):return None
    ft=list(combinations(F,3));r.shuffle(ft)
    for z in ft:
        if r.random()<.06:put(z)
    s={}
    for pos,p in enumerate(order):
        quota=m//2 if forest else (m-len(T&set(order[pos+1:])) )//2
        count=0;pairs=list(combinations(F,2));r.shuffle(pairs)
        for a,c in pairs:
            if count>=quota:break
            if r.random()<.34:count+=put((a,c,p))
        s[p]=count
    space=lineas_completas(m+n,triples)
    coretr=sum(all(x>=n for x in t) for t in triples)
    D=m-3;top=[(x,y,D-x-y) for x in range(D+1) for y in range(D-x+1)]
    free=[v for v in top if (v[0]+v[1]*2)%3!=0]
    omit=set(r.sample(free,coretr));boxes=[];bottom=0;old=None;adhered=0
    for idx,p in enumerate(order):
        future=set(order[idx+1:]);rem=F.copy();after=future|set(F);blocks=[];bottom+=w[p]
        for q in ([q for q in mirror if q in future] if forest else order[idx+1:][::-1]):
            if (p,q) in edges:
                blocks.append(w[q]+b);rem.pop();adhered+=1
            elif q in T:
                blocks.extend((w[q],b));rem.pop()
            else:blocks.append(w[q])
        parts=blocks+[b]*(len(rem)-2*s[p])+[2*b]*s[p];total=sum(parts)
        trueparts=[sum(w[i] for i in L&after) for L in space if p in L and L&after]
        assert sorted(parts)==sorted(trueparts)
        cuts=list(accumulate(parts))[:-1]
        assert not old or all(any(u<=q<=u+w[p] for q in old) for u in cuts)
        boxes.extend((bottom,v,total-v) for v in cuts)
        old=cuts
    for v in top:
        if v in omit:continue
        x,y,z=((u+1)*b for u in v)
        assert any(y<=t<=m*b-z for t in old)
        boxes.append((x+bottom,y,z))
    h=volumeboxes(boxes,sum(w));assert h==hgeo(space,w)
    return dict(casos=1,filas=n,uniones=adhered,monomios=sum(h),
                ramificaciones=sum(len(a)>=2 for p,a in children.items() if p is not None) if forest else 0)


def main():
    rng=Random(818547)
    for forest in (True,False):
        st=Counter()
        while st['casos']<130:
            got=make(rng,forest)
            if got:st.update(got)
        print('bosques' if forest else 'cubiertas',dict(st),flush=True)
if __name__=='__main__':main()
