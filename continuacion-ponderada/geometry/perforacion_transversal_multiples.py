"""Diseños con d+1 grupos de Q puntos, donde d divide Q."""
from collections import Counter
from random import Random
from perforacion_parcial_transversal import pack
from techos_de_franjas import roof,quo

def field(a,x,b,Q,p):
    if p==2:return quo(a,x,Q)^b
    # Sólo usamos Q=p² para primos impares; elegimos un no-cuadrado ν.
    nu=next(k for k in range(2,p) if pow(k,(p-1)//2,p)!=1)
    z,y=divmod(a,p);t,s=divmod(x,p);hi,lo=divmod(b,p)
    return p*((z*s+y*t+hi)%p)+(y*s+nu*z*t+lo)%p

def main():
    rng=Random(942819);stats=Counter()
    for d,Q,p in [(5,25,5),(7,49,7),(8,16,2),(4,16,2)]:
        for h in {0,1,d//2,d//2+1,d,d+1}:
            chosen=set(rng.sample(range(d+1),h))
            removed=[rng.randrange(Q) if i in chosen else None for i in range(d+1)]
            rest=[];hit=[]
            for a in range(Q):
                for b in range(Q):
                    ls=[field(a,x,b,Q,p) for x in range(d)]+[a]
                    subset=[j for j in chosen if removed[j]==ls[j]]
                    if len(subset)>=2:hit.append(subset)
                    if d+1-len(subset)>=2:rest.append([i for i in range(d+1) if i not in subset])
            groups=[Q]*(d+1-h)+[Q-1]*h
            area,_=roof(groups,rest,d,keep_order=True,packed_filler=lambda v,t:pack(d,h,hit,v,t,stats,Q//d))
            assert area==(sum(groups)**2-sum(s*s for s in groups))//2
            stats['casos']+=1;stats['casillas']+=area
    print(dict(stats))
if __name__=='__main__':main()
