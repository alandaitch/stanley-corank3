"""Reconstituye la unión directamente mediante sumas de prefijos y sufijos."""
from collections import Counter
from itertools import accumulate
from random import Random
from rev_lapiz_transversal import verification

def run(a,b,p,c,stats):
    n=len(a);assert n==len(b)
    sa=list(accumulate(a,initial=0));sb=list(accumulate(b,initial=0))
    boxes=[];w=[p,c]+[x for pair in zip(a,b) for x in pair]
    for t in range(n):
        old=p+c+sa[t]+sb[t];A=sa[-1]-sa[t+1];B=sb[-1]-sb[t+1]
        for i in range(t+1):
            x=p+sb[t]-sb[i];y=p+sa[t]-sa[i]
            if a[t] and x<old:boxes.append((A+a[t],B+b[t]+x,old-x))
            if b[t] and y<old:boxes.append((A+a[t]+y,B+b[t],old-y))
        if a[t] and b[t] and old>p:
            # El ápice proyectado del doble intervalo sólo tiene rango dos.
            assert (A+a[t],B+b[t]+p,old-p) in boxes
    L={1,*range(2,2+2*n,2)};T={1,*range(3,2+2*n,2)}
    rays=[{0,2+2*t,3+2*t} for t in range(n)]
    verification(w,[L,T,*rays],boxes,stats)
    # Las dos paredes para el próximo paso derivan directamente de los prefijos anteriores.
    W=sum(w);CS=[(p+sb[-1]-sb[t],p+sa[-1]-sa[t]) for t in range(n+1)]
    for u in boxes:
        assert any(u[1]<=x and u[2]<=W-x for x,_ in CS if x<W)
        assert any(u[0]<=y and u[2]<=W-y for _,y in CS if y<W)
    stats['sistemas']+=1;stats['rondas']+=n
if __name__=='__main__':
    rng=Random(84612);stats=Counter()
    for k in range(200):
        n=rng.randint(2,11);c=rng.randint(0,5);p=rng.randint(1,9)
        a=[rng.choice([0,1,2,3,7,15]) for t in range(n)];b=[rng.choice([0,1,4,6,11]) for t in range(n)]
        run(a,b,p,c,stats)
    for c in (0,1,6):
        run([18,18,18,1,1],[13,13,13,13,2],17,c,stats)
    print(dict(stats))
