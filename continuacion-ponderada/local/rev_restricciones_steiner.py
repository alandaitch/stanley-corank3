"""Cuenta todas las incidencias de restricciones explícitas del plano afín primo."""
from collections import Counter
from math import sqrt
from random import Random
import numpy as np
from rev_steiner_firmado import verify


class Restricted:
    def __init__(self,q,xs,ys,weights):
        self.d=q+1;self.v=len(xs);self.r=q
        self.selected_degrees=dict.fromkeys(weights,0)
        self.hist=Counter();sizes=Counter();maximum=0
        incidence=sum(weights.values())-len(weights)
        def line_fiber(idx,marked):
            nonlocal maximum
            size=np.bincount(idx,minlength=q)
            exc=np.zeros(q,dtype=np.int64)
            for p,h in marked.items():
                if size[h]>=2:
                    self.selected_degrees[p]+=1
                    exc[h]+=weights[p]-1
            maximum=max(maximum,int(exc.max()))
            masses=(size+exc)[size>=2]
            self.hist.update({i:int(c) for i,c in enumerate(np.bincount(masses)) if c})
            sizes.update({i:int(c) for i,c in enumerate(np.bincount(size)) if c})
        for slope in range(q):
            line_fiber((ys-slope*xs)%q,{p:(p[1]-slope*p[0])%q for p in weights})
        line_fiber(xs,{p:p[0] for p in weights})
        self.B=self.hist.total()
        b0=q*(q+1);mu=self.v/q
        assert sizes.total()==b0
        assert sum(s*c for s,c in sizes.items())==self.v*(q+1)
        assert sum(s*(s-1)*c for s,c in sizes.items())==self.v*(self.v-1)
        assert maximum<=self.d//100 and len(weights)<=self.d//100
        assert mu>=100 and max(weights.values())<=mu+1-sqrt(mu/3)
        assert 4*sum(c for s,c in sizes.items() if s>=max(weights.values()))>=b0
        assert self.v<=self.B
        print('q',q,'m',self.v,'fracción',round(self.v/(q*q),3),'mínima y máxima',
              (min(s for s in sizes if s>=2),max(sizes)),'longitudes',len(sizes),
              'incidencias sujetas a corrección',self.selected_degrees,
              'exceso total',incidence,'exceso máximo lineal',maximum,flush=True)

    def histogram(self,w):
        return self.hist.copy()


def main():
    rng=Random(637012);np_rng=np.random.default_rng(91211)
    total=Counter()
    for q in [401,503]:
        xx,yy=np.indices((q,q))
        for den in [2,4]:
            for pattern in ['aleatorio','bandas']:
                if pattern=='aleatorio':
                    keep=np_rng.random((q,q))<1/den
                else:
                    keep=(xx<q//den+1)&((yy+xx*xx)%q!=0)
                # La recta x=0 contiene tres puntos distinguidos.
                keep[0,1:4]=True
                x,y=np.nonzero(keep)
                if len(x)<100*q:
                    keep[-1,:]=True
                    x,y=np.nonzero(keep)
                support=[(0,j) for j in (1,2,3)]
                while len(support)<(q+1)//100:
                    j=rng.randrange(len(x))
                    p=(int(x[j]),int(y[j]))
                    if p[0]!=0 and p not in support:support.append(p)
                w={p:(2 if i<3 else 3) for i,p in enumerate(support)}
                S=Restricted(q,x,y,w)
                rounds,strict=verify(S,w)
                total.update(geometrias=1,rondas=rounds,pendientes=strict)
    print('Totales',dict(total))
if __name__=='__main__':main()
