"""Prolongaciones de una máxima y clases ponderadas sobre una recta exterior."""
from bisect import bisect_left
from itertools import accumulate,combinations
from collections import Counter
from random import Random
from dos_pesos_mixtos import lineas_completas
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes

def matriz(rs):
    rs=sorted(rs,reverse=True);r=rs.pop(0);k=sum(rs)
    agujeros={sum(max(v-j,0) for v in rs) for j in range(1,rs[0])}
    return [u for u in range(1,k) if u not in agujeros]+[k]*r,agujeros

def dchain(rs,ext):
    rows,ag=matriz(rs);k=rows[-1];cap=max(map(len,ext))
    ds=[sum(max(0,len(l)-j-1) for l in ext) for j in range(1,cap-1)]
    cs=[]
    while ds:
        h=len(ds);assert len(rows)>h
        vals=[min(k,rows[-1-h]+h-i) for i in range(1,h+1)]
        j=next((i for i in range(h) if ds[i]<vals[i]),h)
        cs.append(vals[:j]+ds[j:])
        if j:
            del rows[-j-1:]
        for i in range(j,h):
            for _ in range(1+(i==0)):
                idx=bisect_left(rows,ds[i]);assert idx<len(rows);rows.pop(idx)
        ds=[ds[k]-vals[k] for k in range(j)]
        while ds and ds[-1]==0:
            ds.pop()
    return cs

def seed(rs,a,cs):
    n=sum(rs)+a
    rows,ag=matriz(rs)
    ts=[('ray',a,ag)]+[(j,1,c) for j,c in enumerate(cs[1:],1)]
    if cs:ts.append((0,1,cs[0]))
    order=[j for j,b,v in ts]
    parts={j:b+len(v) for j,b,v in ts};ones=n-1-sum(parts.values())
    order[max(1,len(order)-1):max(1,len(order)-1)]=[None]*ones
    boxes=[];before=None
    for s in range(1,rows[-1]+1):
        sizes=[1 if j is None else parts[j] for j in order]
        cuts=list(accumulate(sizes))[:-1]
        assert sum(sizes)==n-s
        assert before is None or all(v in before or v+1 in before for v in cuts)
        boxes.extend((v,n-s-v,s) for v in cuts);before=set(cuts)
        if s==rows[-1]:break
        shrink={j for j,b,vals in ts if s in vals}
        if not shrink:
            order.remove(None);continue
        for j in shrink:parts[j]-=1
        out=[];to_shrink=len(shrink)
        for j in order:
            if j in shrink:
                to_shrink-=1
                out.append(None if parts[j]==1 and j!='ray' else j)
                if to_shrink:out.append(None)
            else:out.append(j)
        order=out
    return boxes

def run(r,i,st):
    W=r.randint(8,23);p=W;a=r.randint(1,15);qs=list(range(W+1,W+1+r.randint(2,6)))
    ell=i%6;Lt=set(range(ell))|set(qs)
    ls=[Lt];pairs=set(combinations(sorted(Lt),2))
    def add(l):
        l=frozenset(l)
        es=set(combinations(sorted(l),2))
        if pairs&es:return False
        pairs.update(es);ls.append(l);return True
    rg={q:set() for q in qs}
    todo=set(range(ell,W))
    for q in qs:
        rt=set(r.sample(sorted(todo),r.randint(0,min(len(todo),4))))
        if rt:assert add(rt|{p,q})
        rg[q]=rt;todo-=rt
    for q in qs:
        pts=list(set(range(ell,W))-rg[q]);r.shuffle(pts)
        for x,y in zip(pts[::2],pts[1::2]):
            if r.randrange(3):add({q,x,y})
    for _ in range(5*W):
        sz=r.randint(3,min(8,W));add(r.sample(range(W+1),sz))
    ls=lineas_completas(qs[-1]+1,ls)
    F=set(range(W+1));Q=[s&F for s in ls if len(s&F)>=2]
    rr=[l-{p} for l in Q if p in l];ext=[l for l in Q if p not in l]
    K=max(map(len,ext));T=max(ext,key=len);cc=dchain([len(l) for l in rr],ext)
    w={u:1 for u in F};w[p]=a
    w.update({u:r.randint(1,15) for u in qs});N=W+a
    box=seed(list(map(len,rr)),a,cc)
    assert volumeboxes(box,N)==ranked(Q,w,F)
    qr=sorted(qs,key=lambda q:-len(next((s&F)-{p} for s in ls if q in s and p in s)))
    for q in qr:
        LL=[s for s in ls if q in s and s&F]
        linep=next(s for s in LL if p in s)
        loc=next((s for s in LL if len(s&{*qs})>=2),None)
        mids=[len(s&F) for s in LL if s!=linep and s!=loc]
        assert all(v in (1,2) for v in mids)
        r.shuffle(mids);parts=[sum(w[y] for y in linep&F),*mids]
        if loc:parts.append(sum(w[y] for y in loc&F))
        cuts=list(accumulate(parts))[:-1]
        assert all(any(x<=k<=N-z for k in cuts) for x,y,z in box)
        wei=w[q]
        box=[(x,y+wei,z) for x,y,z in box]+[(k,wei,N-k) for k in cuts]
        F.add(q);N+=wei
        actual=volumeboxes(box,N);assert actual==ranked(ls,w,F)
        st.update(insertados=1,monomios=sum(actual),sin_grupo_previo=not loc)
    # Ensayo independiente de PROLONGAR_MAXIMA sobre la misma semilla.
    rs=[len(R) for R in rr]
    for it in range(3):
        r2=sorted(rs,reverse=True)[1]
        idx=next((j for j,R in enumerate(rr) if not T&R and rs[j]<r2),None)
        if idx is None or it%2:rr.append({W+it+1});rs.append(1)
        else:rs[idx]+=1;rr[idx]=rr[idx]|{W+it+1};st.update(rayo_existente=1)
        T=T|{W+it+1}
        if cc:cc[0]=[x+1 for x in cc[0]]+[1]
        else:cc=[[1]]
        fl,_=matriz(rs)
        need=sorted((u for chain in cc for u in [chain[0],*chain]),reverse=True)
        assert len(fl)>=len(need) and all(x<=y for x,y in zip(need,reversed(fl)))
        for j in range(len(cc[0])):
            expected=max(0,len(T)-j-2)+sum(max(0,len(line)-j-2) for line in ext if not line<=T)
            assert expected==sum(chain[j] for chain in cc if len(chain)>j)
        st.update(prolongaciones=1)
    st['espacios']+=1

def main():
    rand=Random(937251);st=Counter()
    for i in range(160):run(rand,i,st)
    print(dict(st))
if __name__=='__main__':main()
