"""Construye la pared plana de redes latinas con dos rayos heterogéneos."""
from collections import Counter
from itertools import accumulate
from random import Random
from recta_y_centro import check_h

def trial(rng,i):
    n=rng.randint(3,9);m=n if i%3==0 else rng.randint(3,n);r=n if i%3==0 else rng.randint(2,n)
    A=list(range(r));B=list(range(r,r+m));C=list(range(r+m,r+m+n));p=r+m+n
    c=rng.choice((1,1,2,3));w=[rng.randint(1,14) for _ in A]+[c*rng.randint(1,7) for _ in B]+[c]*n+[1]
    # Matriz de emparejamientos anidada por el subconjunto de B obligado en cada A.
    order=B[:];rng.shuffle(order);deg={v:(m if i%3==0 else rng.randrange(m+1)) for v in A}
    lns=[[p,*g] for g in (A,B,C)]
    for v in A:
        for j in range(deg[v]):lns.append([v,order[j],C[(j+v)%n]])
    B.sort(key=lambda t:-w[t])
    E={(v-1,z-1) for v in accumulate(w[j] for j in B) for z in range(c,n*c+1,c)}
    walls=[];offset=0;M=set()
    for v in sorted(A,key=deg.__getitem__):
        label=[]
        for j,b in enumerate(order):
            if j<deg[v]:label.append(w[b]+c)
            else:label.extend((w[b],c))
        label.extend([c]*(n-m));cuts=set(accumulate(label));walls.append(cuts)
        offset+=w[v];M.update((offset-1,z-1) for z in cuts)
    assert all(x<=y for x,y in zip(walls[1:],walls))
    assert all(min(t-1-z for t in walls[-1] if t>z)<=y+1 for y,z in E)
    marks=M|{(x+offset,z) for x,z in E};vol=0
    for a in (1,rng.randrange(2,8)):
        w[p]=a;W=sum(w)
        vol+=check_h([(W-2-x-z,x+1,z+1) for x,z in marks],p+1,lns,w)
    return Counter(geometrias=1,monomios=vol,cuadrados_completos=int(i%3==0),ternas_transversales=sum(deg.values()),
                   ambos_rayosh=int(len(set(w[j] for j in A))>1 and len(set(w[j] for j in B))>1))
if __name__=='__main__':
    st=Counter();rng=Random(776892)
    for i in range(90):st+=trial(rng,i)
    print(dict(st))
