"""Audita las pérdidas de cuadrados, distancias interiores y desigualdades del umbral."""
from itertools import product
from random import Random
from collections import Counter
from math import comb


def main():
    r=Random(4984);st=Counter()
    for i in range(150):
        gs=[r.randint(1,12) for _ in range(r.randint(3,13))];W=sum(gs);k=0;board=set()
        for g in gs[:-1]:
            board.update(product(range(k,k+g),range(W-k-g)));k+=g
        free=set(board);loss=0
        for j in range(45):
            l=r.randint(7,14);a=r.randrange(k);b=r.randrange(W);d=l-2
            triangle={(a+s,b+t) for s in range(d+1) for t in range(d+1-s)}
            if triangle<=free:free-=triangle;st['triangulos']+=1;loss+=6*l+3
        starts={(x,y) for x,y in free if all((x+s,y+t) in free for s in range(4) for t in range(4))}
        assert len(starts)>=len(free)-6*W-loss
        phases=Counter((x%4,y%4) for x,y in starts);phase=max(phases,key=phases.get) if phases else (-1,-1)
        st['fases']+=16
        dis={}
        for x,y in starts:
            if (x%4,y%4)!=phase:continue
            w=r.randint(1,4)
            step=2 if w==1 else w
            for xx in range(x,x+5-step,step):
                for yy in range(y,y+5-w,w):
                    for s in range(step):
                        for t in range(w):dis[xx+s,yy+t]=int(s==0) if w==1 else max(0,w-s-t)
        observed={}
        for pt in sorted(free,key=sum,reverse=True):
            x,y=pt;actual=1+min(observed.get((x+1,y),100),observed.get((x,y+1),100)) if dis.get(pt) else 0
            assert actual==dis.get(pt,0);observed[pt]=actual
        st['sitios_con_distancia']+=sum(bool(v) for v in dis.values())
    for V in range(1,1400):
        for H in range(8,3*V):
            if H+V<352:continue
            b=V*(H+V-9) if 2*H+14>=V else V*(V-9)
            assert b>=2*(36*H+63*V+42)
            st['umbrales_enteros']+=1
        if V>4*352/7:assert V*(V-7)>=153*V+66
    print(dict(st))
if __name__=='__main__':main()
