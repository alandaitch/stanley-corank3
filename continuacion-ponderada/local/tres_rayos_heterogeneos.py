"""Incidencias procedentes de cuadrados latinos parciales, con una clase de pesos libres."""
from collections import Counter
from itertools import accumulate
from math import gcd
from random import Random
from recta_y_centro import check_h

def trial(i,rng):
    n=rng.randint(3,11);aa=rng.randint(2,n);bb=rng.randint(2,n);cc=rng.randint(2,n)
    if i%3==0:aa=bb=cc=n
    A=list(range(aa));B=list(range(aa,aa+bb));C=list(range(aa+bb,aa+bb+cc));p=C[-1]+1
    b=rng.randint(1,5);c=b*rng.randint(1,4) if i%2==0 else rng.randint(2,8)
    w=[rng.randint(1,14) for x in A]+[b]*bb+[c]*cc+[1]
    lines=[[p,*G] for G in (A,B,C)];ts=[]
    for u in A:
        matches=0
        for j,v in enumerate(B):
            j0=(j+u)%n
            if j0<cc and (i%3==0 or rng.random()<.77):
                lines.append([u,v,C[j0]]);matches+=1
        ts.append(matches)
    t=max(ts);base=[('pair',b+c)]*t+[('b',b)]*(bb-t)+[('c',c)]*(cc-t)
    q=bb*b;s=cc*c;R=sum(w[u] for u in A)
    # Compara ambas orientaciones para la distancia al corte en la esquina.
    dp={0:()}
    for j,(_,v) in enumerate(base):dp.update({h+v:z+(j,) for h,z in list(dp.items())})
    found=min(dp,key=lambda z:abs(z-q));delta=abs(found-q)
    if found<q:
        z0=s;yb0=b;zb0=c;cut0=q+s-found;idx=set(range(len(base)))-set(dp[found])
    else:z0=q;yb0=c;zb0=b;cut0=found;idx=set(dp[found])
    def build(fixed,transpose=False):
        if transpose:old={(y-1,z-1) for y in range(b,bb*b+1,b) for z in range(c,cc*c+1,c)}
        else:old={(y-1,z-1) for y in range(c,cc*c+1,c) for z in range(b,bb*b+1,b)}
        offset=0;M=set();Cs=[]
        for v in sorted(A,key=ts.__getitem__):
            seq=[];count=0
            for name,value in fixed:
                if name=='pair':
                    count+=1
                    if count>ts[v]:seq.extend((b,c));continue
                seq.append(value)
            offset+=w[v];ccuts=set(accumulate(seq));Cs.append(ccuts)
            M.update((offset-1,z-1) for z in ccuts)
        assert all(y<=x for x,y in zip(Cs,Cs[1:]))
        return old,M
    chosen=[base[j] for j in sorted(idx)]+[v for j,v in enumerate(base) if j not in idx]
    old,M=build(chosen,found<q);vol=0
    for ap in {max(1,delta),max(2,delta+5)}:
        w[p]=ap;W=sum(w)
        boxes=[(W-2-y-z,y+1,z+1) for y,z in old]+[(x+1,W-2-x-z,z+1) for x,z in M]
        vol+=check_h(boxes,p+1,lines,w)
    planar=0
    if c%b==0 or b%c==0:
        old,M=build(base,b>c);plane=M|{(x+R,z) for x,z in old}
        w[p]=1;W=sum(w);vol+=check_h([(W-2-y-z,y+1,z+1) for y,z in plane],p+1,lines,w);planar=1
    if aa==bb==cc and t==n:
        assert delta==min((n*b)%(b+c),(-n*b)%(b+c))
    return Counter(geometrias=1,monomios=vol,muros_planos=planar,latinas_completas=int(i%3==0),
                   centros_sin_umbral=int(delta<=1),b_fondo_distinto_c=int(b!=c))
if __name__=='__main__':
    rng=Random(992834);st=Counter()
    for i in range(120):st+=trial(i,rng)
    print(dict(st))
