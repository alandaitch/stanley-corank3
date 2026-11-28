"""Reconstruye tres rayos ponderados en cuadrados latinos cíclicos y de grupos vectoriales."""
from collections import Counter
from itertools import accumulate, combinations
from random import Random
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes


def prueba(rng,k,vector,divisible,est):
    grupos=[list(range(k*i,k*(i+1))) for i in range(3)];A,B,C=grupos
    p=3*k;L=[set(G)|{p} for G in grupos];t=[]
    b=rng.randrange(1,8);c=b*rng.randrange(1,6) if divisible else rng.randrange(1,12)
    pes=[rng.randrange(1,11) for a in A]+[b]*k+[c]*k+[1]
    for i,a in enumerate(A):
        tc=0
        for j,x in enumerate(B):
            if rng.random()<.2:continue
            z=(i^j) if vector else (i+j)%k
            L.append({a,x,C[z]});tc+=1
        t.append(tc)
    pair={p for l in L for p in combinations(sorted(l),2)}
    L.extend(set(q) for q in combinations(range(p+1),2) if q not in pair)
    m=max(t);N=sum(pes);R=sum(pes[v] for v in A)
    gruesa=[b+c]*m+[b]*(k-m)+[c]*(k-m)
    # Buscamos directamente un subconjunto de grupos cercano a kb.
    alcanzable={0:[]}
    for j,v in enumerate(gruesa):
        alcanzable.update({s+v:J+[j] for s,J in list(alcanzable.items())})
    zc=min(alcanzable,key=lambda v:abs(k*b-v));dif=abs(zc-k*b)
    for plana in (False,True):
        if plana and c%b and b%c:continue
        t0,t1=b,c
        objetos=list(enumerate(gruesa))
        if plana:
            if c%b:t0,t1=c,b
            ap=1
        else:
            ap=max(dif,1); pes[p]=ap
            ids=set(alcanzable[zc])
            objetos.sort(key=lambda r:r[0] not in ids)
            if zc<k*b:
                objetos.reverse();t0,t1=c,b
        pes[p]=ap;W=sum(pes)
        ancla={(y-1,z-1) for y in range(t1,t1*k+1,t1) for z in range(t0,t0*k+1,t0)}
        nuevo=set();off=0
        for i in sorted(A,key=t.__getitem__):
            componentes=[];hechas=0
            for ind,valor in objetos:
                if ind<m:
                    if hechas<t[i]:componentes.append(valor)
                    else:componentes.extend((b,c))
                    hechas+=1
                else:componentes.append(valor)
            off+=pes[i]
            for paso in accumulate(componentes):nuevo.add((off-1,paso-1))
        if plana:
            M=nuevo|{(R+y,z) for y,z in ancla}
            boxes=[(x+1,W-2-x-z,z+1) for x,z in M]
        else:
            boxes=[(x+1,W-2-x-z,z+1) for x,z in nuevo]+[(W-2-y-z,y+1,z+1) for y,z in ancla]
        H=volumeboxes(boxes,W)
        assert H==ranked(L,pes,set(range(p+1)))
        est['placas']+=1;est['plana']+=plana;est['monomios']+=sum(H)


if __name__=='__main__':
    r=Random(19167);res=Counter()
    for i in range(40):
        v=i%3==0;k=r.choice((4,8)) if v else r.randrange(3,10)
        prueba(r,k,v,i%2==0,res)
    print(dict(res))
