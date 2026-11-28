"""Todas las multiplicidades son variables en el cono de una transversal dominante."""
from collections import Counter
from itertools import accumulate
from random import Random
from recta_y_centro import check_h

def test(rng,time,st):
    n=rng.randint(2,6);m=rng.randint(2,6);r=rng.randint(2,7)
    c=sorted([rng.randrange(1,13) for k in range(m)],reverse=True)
    b=[max(sum(c[1:]),rng.randrange(1,18))]+[rng.randrange(1,17) for j in range(n-1)]
    mmax=max(b)
    a=[rng.randint(1,4)]+[mmax+c[1]-1+rng.randrange(5) for i in range(1,r)]
    # Reservar C0-B0 para última fila. No repetir ninguna pareja transversal.
    taken={(0,0)};pairs=[]
    for i in range(r):
        order=list(range(n));rng.shuffle(order);left=list(range(m));rng.shuffle(left)
        if i==r-1:
            order.remove(0);left.remove(0)
        match=[(j,v) for j,v in zip(order,left) if (j,v) not in taken and rng.randrange(6)]
        taken.update(match)
        if i==r-1:match+=[(0,0)]
        pairs.append(match)
    profiles=[];coverage=Counter()
    for matches in pairs:
        groups=[(j,v) for j,v in matches]
        groups.extend((j,None) for j in range(n) if all(k!=j for k,w in matches))
        groups.extend((None,v) for v in range(m) if all(w!=v for k,w in matches))
        rng.shuffle(groups);groups.sort(key=lambda g:g[1]!=0)
        coverage.update(['C_unida' if groups[0][0] is not None else 'C_suelta'])
        profiles.append(list(accumulate((0 if j is None else b[j])+(0 if v is None else c[v]) for j,v in groups)))
    assert all(all(any(x<=z<=x+a[i] for z in profiles[i-1]) for x in profiles[i]) for i in range(1,r))
    native=[(y-1,z-1) for y in accumulate(sorted(b,reverse=True)) for z in accumulate(c)]
    assert all(min(z1-1-z for z1 in profiles[-1] if z1>z)<=y+1 for y,z in native)
    p=r+n+m
    lines=[[p,*range(r)],[p,*range(r,r+n)],[p,*range(r+n,p)]]
    lines += [(i,r+j,r+n+v) for i,l in enumerate(pairs) for j,v in l]
    W=a+b+c+[rng.choice((1,2,11))]
    tot=sum(W);pos=0;marks=set()
    for h,cs in zip(a,profiles):
        pos+=h
        marks.update((pos-1,z-1) for z in cs)
    marks.update((pos+y,z) for y,z in native)
    st['monomios']+=check_h([(tot-x-z-2,x+1,z+1) for x,z in marks],p+1,lines,W)
    st.update(coverage);st['geometrias']+=1
    st['3_rayos_heterogeneos']+=all(len(set(q))>1 for q in (a,b,c))
if __name__=='__main__':
    st=Counter();rng=Random(447122)
    for i in range(60):test(rng,i,st)
    print(dict(st))
