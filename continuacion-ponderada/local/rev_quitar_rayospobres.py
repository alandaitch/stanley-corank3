"""Comprueba el reingreso de puntos pertenecientes sólo a su rayo no ordinario."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from perfil_simple import incidence,numerator


def bins(m,blocks):
    blocked=set()
    for L in blocks:
        assert list(L)==list(range(min(L),max(L)+1))
        blocked.update(combinations(L,2))
    return [(i+1,j-i-1,m-j) for i,j in combinations(range(m),2) if j-i>=2 and (i,j) not in blocked]


def check(rng):
    m=rng.randrange(5,13);a=rng.randrange(1,14);outlines=[];pos=0
    while m-pos>=3:
        k=rng.randint(1,min(5,m-pos));L=tuple(range(pos,pos+k))
        if k>=3:outlines.append(L)
        pos+=k
    gen=bins(m,outlines);W=m
    # p, de peso a, se incorpora como punto genérico en eje Y.
    gen=[(x,y+a,z) for x,y,z in gen]+[(W-c,a,c) for c in range(1,W)]
    groups=[[i] for i in range(m)];newpoint=m+1;checks=0
    def restore(i):
        nonlocal gen,W,newpoint,checks
        g=len(groups[i])
        assert all(z<=W-g for x,y,z in gen)
        # Todas las nuevas clases usan eje X. Z cuenta los prefijos unitarios.
        wall=[(c,W+a-c) for c in range(1,W-g+1)]
        for x,y,z in gen:
            assert any(z<=c and y<=h for c,h in wall)
            checks+=1
        gen=[(x+1,y,z) for x,y,z in gen]+[(1,h,c) for c,h in wall]
        assert all(sum(v)==W+a+1 for v in gen)
        groups[i].append(newpoint);newpoint+=1;W+=1
    n0=[rng.randrange(4) for _ in groups]
    for i in sorted(range(m),key=n0.__getitem__):
        for _ in range(n0[i]):restore(i)
    r=max(map(len,groups));assert all(z<=W-r for x,y,z in gen)
    for j in range(rng.randrange(3)):groups.append([])
    order=sorted(range(len(groups)),key=lambda i:-len(groups[i]))
    for i in order:
        for _ in range(rng.randrange(1 if not groups[i] else 0,4)):restore(i)
    extra=[(m,*v) for v in groups if len(v)>=2];lines=incidence(newpoint,outlines+extra)
    w=[1]*newpoint;w[m]=a;num=numerator(w,lines,0);desired=[num[k] for k in range(W+a-2)]
    for _ in range(3):desired=list(accumulate(desired))
    columns={}
    for x,y,z in gen:
        for i in range(x):
            for j in range(y):columns[i,j]=max(columns.get((i,j),0),z)
    hist=Counter()
    for (i,j),h in columns.items():hist[i+j]+=1;hist[i+j+h]-=1
    assert desired==list(accumulate(hist[k] for k in range(W+a-2)))
    return checks,sum(desired),len(outlines)


if __name__=='__main__':
    rng=Random(134679);ans=[check(rng) for _ in range(120)]
    print('Espacios',len(ans),'proyecciones',sum(x[0] for x in ans),
          'monomios',sum(x[1] for x in ans),'rectas largas exteriores',sum(x[2] for x in ans))
