"""Comprueba el presupuesto firmado en planos y restricciones proyectivas auténticas."""
from collections import Counter
from itertools import combinations
from math import comb,isqrt
from random import Random
from tablero_rayos import allocate

def plane(q,x,y):
    if x==q:
        return [q*(q+1)]+(list(range(y*q,(y+1)*q)) if y<q else list(range(q*q,q*q+q)))
    return [s*q+(y-s*x)%q for s in range(q)]+[q*q+x]

def signed(q,hist,weight,counts,stats,build=False):
    v=sum(weight.values());n=sum(w*c for w,c in weight.items());B=sum(hist.values())
    A=max(hist);sec=hist.copy();sec[A]-=1
    J=max(w for w in sec if sec[w])-2;k=n-A
    high=max(weight);budget=B-1-sum(counts.values())
    L=sum(c for w,c in hist.items() if w>=high)
    direct=B>=6400 and 100*n<=101*B and 10000*(J+2)**2<=109**2*B and (q+1)**2<=4*B and 20*sum(counts.values())<=B and 4*L>=B and J<k
    R=[sum(c*max(0,w-i-1) for w,c in sec.items())-sum(d*max(0,w-i-1) for w,d in counts.items()) for i in range(1,J+1)]
    if not R or k<=J:return
    low=min((u-v for u,v in zip(R,R[1:]+[0])),default=0)
    life=all(u<=k or u-k<=(d:=R[j-1]-u)+(j+2)*comb(d,2) for j,u in enumerate(R[1:],1)) if low>=0 else False
    if low>=0:
        T=k//2
        if J>=2:T=min(T,(k+1+isqrt(R[0]-R[1]))//3)
        necessary=life and budget>=T+comb(J,2)
    else:necessary=False
    if direct:
        assert necessary and min(R)>0
        stats['criterio']+=1
    if not necessary:return
    stats['presupuesto']+=1
    assert k*A+comb(k,2)==budget+R[0]+sum(R)
    if not build:return
    mode,left,unused,chains=allocate([k]*A+list(range(k-1,0,-1)),R)
    assert mode=='ok' and not left
    P=Counter()
    for c in chains:
        for j,z in enumerate(c,1):P[j+1]+=z-(c[j] if j<len(c) else 0)
    assert all(P[w]-P[w-1]-int(w==A)==-hist[w]+counts[w] for w in range(3,A+1))
    stats['tableros']+=1;stats['cadenas']+=len(chains)

def model(q,deleted,heavy,stats,build=False):
    assert not set(deleted)&set(heavy)
    total=q*q+q+1
    diff=Counter();mass=Counter()
    for p in deleted:diff.update(plane(q,*p))
    for p,w in heavy.items():
        for line in plane(q,*p):mass[line]+=w-1
    hist=Counter({q+1:total});changed=set(diff)|set(mass)
    weights=Counter(heavy.values());weights[1]=total-len(deleted)-len(heavy)
    degrees=Counter()
    for ident in changed:
        hist[q+1]-=1;v=q+1-diff[ident]
        if v>=2:hist[v+mass[ident]]+=1
    if not hist[q+1]:del hist[q+1]
    for p,w in heavy.items():
        d=sum(q+1-diff[L]>=2 for L in plane(q,*p))
        degrees[w]+=d-1
    if len(set(hist))>1:stats['longitudes_o_masas_variables']+=1
    signed(q,hist,weights,degrees,stats,build)
    return sum(hist.values()),max(weights),len(set(diff.values()))

def strip(q,width,heavy,stats):
    # Conservamos x=0,...,width-1, todos sus y y ningún punto al infinito.
    assert 2<=width<=q and all(0<=x<width and 0<=y<q for x,y in heavy)
    line_extra=Counter()
    for p,w in heavy.items():
        for L in plane(q,*p):line_extra[L]+=w-1
    hist=Counter({width:q*q})
    hist[q]+=width
    for line,surplus in line_extra.items():
        old=width if line<q*q else q
        hist[old]-=1;hist[old+surplus]+=1
    weights=Counter(heavy.values());weights[1]=q*width-len(heavy)
    degrees=Counter()
    for w in heavy.values():degrees[w]+=q
    old=stats['criterio'];signed(q,hist,weights,degrees,stats)
    assert stats['criterio']==old+1
    stats['bandas_restringidas']+=1

def main():
    rng=Random(824015);stats=Counter()
    for q in [5,7,11,17,31,59]:
        pts=[(x,y) for x in range(q) for y in range(q)]+[(q,t) for t in range(q+1)]
        for run in range(20):
            deleted=rng.sample(pts,rng.randint(0,len(pts)//4));outside=set(deleted)
            pts2=[v for v in pts if v not in outside]
            heavy={v:rng.randint(2,max(2,(q+1)//4)) for v in rng.sample(pts2,1+run%5)}
            model(q,deleted,heavy,stats,q<=31)
    for q in [101,211,401,601,1009,2003]:
        # Las incidencias de cada clase modificada se enumeran sobre F_q.
        assert all(q%p for p in range(2,isqrt(q)+1))
        slots=(q+1)//100
        for j in range(5):
            # El grupo inicial es colineal. Otros especiales pueden usar varias rectas.
            heavy={(0,i):2 for i in range(min(3,slots))}
            for i in range(len(heavy),slots):heavy[(i,(i*i)%q)]=max(2,slots//4+1)
            if sum(x-1 for x in heavy.values())>slots:stats['exceso_global_superior']+=1
            # Comprueba la cota por recta leyendo solamente los puntos ponderados.
            marked=Counter()
            for p,w in heavy.items():
                for L in plane(q,*p):marked[L]+=w-1
            assert max(marked.values())<=slots
            deleted={(x,(x*3+j)%q) for x in range(min(j*q//5,35)) if (x,(x*3+j)%q) not in heavy}
            old=stats['criterio'];model(q,deleted,heavy,stats)
            assert stats['criterio']==old+1
            if q>=401:strip(q,q//4+j,heavy,stats)
    print(dict(stats))
if __name__=='__main__':main()
