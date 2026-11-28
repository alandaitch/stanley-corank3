"""Descarta tipos de recta sin extensión a las intersecciones de hasta cuatro testigos."""
from functools import cache
from itertools import combinations
from grados_sin_dobles import pairs,ceiling

@cache
def shared_cells(masks):
    t=len(masks);pairidx=list(combinations(range(t),2))
    if any((masks[i]&masks[j]).bit_count()>1 for i,j in pairidx):return ()
    options=[]
    for sub in range(1,1<<t):
        ix=tuple(i for i in range(t) if sub>>i&1)
        if len(ix)<2:continue
        if any(masks[i]&masks[j] for i,j in combinations(ix,2)):continue
        footprint=sum(1<<pairidx.index((i,j)) for i,j in combinations(ix,2))
        options.append((sub,footprint))
    result=[]
    def build(idx,spent,occupied):
        if idx==len(options):result.append(tuple(occupied));return
        sub,footprint=options[idx];build(idx+1,spent,occupied)
        if not spent&footprint:build(idx+1,spent|footprint,occupied+[sub])
    build(0,0,[])
    return tuple(result)

@cache
def compatible(J,V,e,H,groups):
    t=len(groups);masks=tuple(m for m,g in groups)
    if any(g<0 or g+m.bit_count()<2 for m,g in groups):return False
    ids=range(t)
    # Calculamos una vez por población potencial, antes de recorrer las incidencias.
    ds=[]
    for sub in range(1<<t):
        on=[i for i in ids if sub>>i&1];off=[i for i in ids if not sub>>i&1]
        used=sum(masks[i].bit_count() for i in on)
        covered=sum(groups[i][1]-1 for i in on)+(3-used)*max(0,J-1)
        missing=max(0,V-1-covered)
        floor=sum(not masks[i] for i in on)+(ceiling(missing,H-1) if H>1 else missing*(e+1))
        floor=max([floor]+[groups[i][1]+masks[i].bit_count()-3 for i in off])
        ds.append(floor)
    for substantial in shared_cells(masks):
        counts=[1 for _ in substantial];bins=list(substantial)
        for i in ids:
            w=groups[i][1]-sum(bool(sub>>i&1) for sub in substantial)
            if w<0:break
            bins.append(1<<i);counts.append(w)
        else:
            extra=V-sum(counts)
            if extra<0:continue
            bins.append(0);counts.append(extra)
            if any(ds[s]>e for s,z in zip(bins,counts) if z):continue
            if sum(z*pairs(ds[s]) for s,z in zip(bins,counts))>pairs(e):continue
            if e and sum(z*ds[s] for s,z in zip(bins,counts))>H+(e-1)*min(H,J+2):continue
            if any(sum(z*ds[s] for s,z in zip(bins,counts) if s>>i&1)>e+(groups[i][1]-1)*(not masks[i]) for i in ids):continue
            ok=True
            for i,j in combinations(ids,2):
                together=any(s>>i&1 and s>>j&1 for s in substantial)
                ni=groups[i][1]-together;nj=groups[j][1]-together
                if ni*nj-(3-(masks[i]|masks[j]).bit_count())*min(ni,nj)+(not masks[i])+(not masks[j])>e:
                    ok=False;break
            if ok:return True
    return False


def alternatives(J,k,K,e,H,a,col):
    V=k+K-6;A=(1<<a)-1
    if (a==2 and col) or (a==3 and not col) or (not a and H!=K) or (a and H>J+2):return
    second=set()
    for B in range(8):
        b=B.bit_count()
        if (b==2 and col) or (b==3 and not col) or (not b and H<J+2):continue
        key=(b,(A&B).bit_count())
        if key in second:continue
        second.add(key)
        base=((A,K-2*a),(B,J+2-2*b))
        if A and B and H:base+=((0,H),)
        if compatible(J,V,e,H,base):yield base


def restrict(J,k,K,e,H,a,col,s,base):
    # Mismo orden de variables que el constructor de pares y lápices.
    import numpy as np
    types=[(0,g) for g in range(2,min(H,J+2)+1)]
    for m in range(1,4):
        if (m==2 and col) or (m==3 and not col) or (m>1 and a==3):continue
        types.extend((m,g) for g in range(max(0,2-m),J+3-2*m))
    assert len(types)==len(s.caps)
    V=k+K-6
    needed=[(mask.bit_count(),g) for mask,g in base[1:]]
    for t,(m,g) in enumerate(types):
        at_least=needed.count((m,g))
        if at_least:
            vec=np.zeros(len(types),int);vec[t]=-1;s.le(vec,-at_least)
        if g<2:continue
        if not any(compatible(J,V,e,H,base+((mask,g),))
                   for mask in range(8) if mask.bit_count()==m):
            s.caps[t]=at_least
