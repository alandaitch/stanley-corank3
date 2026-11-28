"""Construye pisos, verifica divisibilidad y pureza, y cuenta complementos etiquetados."""
from bisect import bisect_left
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from rev_una_doble import all_lines

def solve(K,k,needs,delta,st):
    rows=list(range(1,k))+[k]*K;active=needs[:];chains=[];q0=None;lows=0
    while any(active):
        while not active[-1]:active.pop();st['podas']+=1
        p=len(active)
        assert p<len(rows) and all(s>t for s,t in zip(active,active[1:]))
        heights=[min(k,rows[-p-1]+p-i) for i in range(1,p+1)]
        q=next((i for i in range(p) if active[i]<heights[i]),p)
        if q0 is None:
            q0=q
            assert q<=delta+1
        chain=heights[:q]+active[q:];chains.append(chain)
        if q:del rows[-q-1:]
        if q>=2:lows+=int(heights[1]<k)
        if p>=2 and active[1]>0:assert active[0]>active[1]
        for i in range(q,p):
            for _ in range(1+(i==0)):
                rows.pop(bisect_left(rows,chain[i]))
        active=[a-b for a,b in zip(active[:q],chain)]
        if len(active)>1 and active[1]>0:assert lows<delta
    assert all(sum(c[i] for c in chains if len(c)>i)==v for i,v in enumerate(needs))
    return chains

def floors(n,k,chains):
    spans=[(i,len(c)+1) for i,c in enumerate(chains)]
    spans.extend([(None,1)]*(n-1-sum(d for _,d in spans)))
    histdiff=[0]*(n+1);prior=[]
    for level in range(1,k+1):
        w=n-level;assert len(spans)>=2 and sum(d for _,d in spans)==w
        width=[0]*w;start=0
        for _,d in spans[:-1]:
            stop=start+d
            for y in range(start,stop):width[y]=w-stop
            start=stop
        for y,x in enumerate(width):
            if not x:continue
            degree=level-1+y
            histdiff[degree]+=1;histdiff[degree+x]-=1
            if level>1:assert y<len(prior) and x<=prior[y]
            if y+1==len(width) or x>width[y+1]:
                assert degree+x-1==n-3
        prior=width
        if level==k:break
        cuts=[j for j,(tag,d) in enumerate(spans) if tag is not None and level in chains[tag]]
        if not cuts:spans.pop(next(j for j,(_,d) in enumerate(spans) if d==1))
        else:
            for j in reversed(cuts):
                tag,d=spans[j];spans[j]=(tag,d-1)
                if j!=cuts[-1]:spans.insert(j+1,(None,1))
    h=[];value=0
    for dx in histdiff[:n-2]:value+=dx;h.append(value)
    return h

def directly(n,degrees,dp):
    r=n-3
    # Un complemento de tamaño 3 cabe en varias rectas sólo si es la clase de p.
    fc=[comb(n,j)-sum(comb(s,n-j)*v for s,v in degrees.items() if s>=n-j)
        +(dp-1)*(n-j==3) for j in range(r+1)]
    return [sum((-1)**(i-j)*comb(r-j,i-j)*fc[j] for j in range(i+1)) for i in range(r+1)]

def test(W,long,p,st):
    lines=all_lines(W+1,long);n=W+3
    d=Counter(len(l) if p not in l else len(l)+2 for l in lines)
    values=sorted(d.elements(),reverse=True);K=values[0];J=values[1]-2;k=n-K
    ray=[len(l)-1 for l in lines if p in l];ext=[len(l) for l in lines if p not in l]
    if J>=k:
        assert len(ray)<=2 or sorted(ray)[-3]<=1
        st['geometrias_de_dos_rayos_principales']+=1;return
    e=len(ext);delta=sum(v>=3 for v in ext);S=sum(max(0,l-3) for l in ext)
    if delta<3 or e<=W+1:st['criterios_geometricos_previos']+=1;return
    assert e>=k//2+comb(J,2)
    needs=[sum(max(0,l-j-1) for l in values[1:])-(len(ray)-1)*max(0,2-j)
           for j in range(1,J+1)]
    if len(needs)>=2:
        assert needs[0]-needs[1]==delta and needs[1]==k+S
    if S>delta+3*comb(delta,2):
        st['excede_vida_original']+=1
        st['principal_exterior_dificil' if K in ext else 'principal_por_p_dificil']+=1
    chains=solve(K,k,needs,delta,st)
    h=floors(n,k,chains)
    assert h==directly(n,d,len(ray))
    st['pila_construida']+=1;st['monomios']+=sum(h);st['maximo_puntos']=max(W+1,st['maximo_puntos'])

def sparse(ell,ray_size,r):
    # Rectas exteriores disjuntas. Sus puntos se distribuyen en rayos compatibles.
    blocks=[];p=0;idx=1
    for _ in range(r):
        blocks.append(set(range(idx,idx+ell)));idx+=ell
    for i in range(min(ell,7)):
        ray={p}|{1+j*ell+i for j in range(r)}
        if i==0:
            ray.update(range(idx,idx+ray_size));idx+=ray_size
        blocks.append(ray)
    return idx-1,blocks,p

def main():
    rng=Random(18651);st=Counter()
    for r in range(3,9):
        for bias in (0,2,20):
            for m in (2*r+1,3*r+2):
                W,ls,p=sparse(m,bias+m if bias else 0,r)
                test(W,ls,p,st)
    for W in range(4,42):
        for _ in range(12):
            lines=[];used=set()
            for _ in range(3*W):
                l=tuple(sorted(rng.sample(range(W+1),rng.randint(3,min(W,9)))))
                edges=set(combinations(l,2))
                if not used&edges:lines.append(l);used|=edges
            test(W,lines,rng.randrange(W+1),st)
    print(dict(st))
if __name__=='__main__':main()
