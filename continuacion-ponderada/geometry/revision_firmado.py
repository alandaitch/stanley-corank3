"""Revisión del criterio firmado. Posiciones de las filas con orden ascendente."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'geometria'))
from revision_simple import ideal
from geometry import complete
from weights import triples
from nbc import href
from sim_firm_aux import *

def probar(lines,w,stats):
    W=sum(w);m=len(w)
    ans=sorted([sum(w[p] for p in l) for l in lines],reverse=True)
    K,*sec=ans;k=W-K;J=sec[0]-2
    if J<1 or J>=k:return
    grados=[sum(p in l for l in lines) for p in range(m)]
    beta=[sum(x>=j+2 for x in sec)-sum(d-1 for d,a in zip(grados,w) if a>=j+2) for j in range(J+1)]
    r=[sum(beta[i:]) for i in range(1,J+1)]
    if min(beta)<0 or beta[0]<k//2+comb(J,2)+J-1:return
    for i in range(2,J+1):
        b=beta[i-1]; R=r[i-1]
        if R not in (0,k) and (b==0 or R-k>b+(i+1)*comb(b,2)):return
    chains=sim(K,k,r);gamma=ideal(W,k,chains,return_elements=True)
    counts=Counter(map(sum,gamma))
    assert [counts[j] for j in range(W-2)]==href([l for l in lines if len(l)>2],w)
    stats['validos']+=1;stats['monomios']+=len(gamma)
    stats['pesos_maximos']=max(stats['pesos_maximos'],max(w))
    stats['tasas_firmadas_negativas']+=any(a<b for a,b in zip(beta,beta[1:]))

if __name__=='__main__':
    rng=Random(2531);stats=Counter()
    for m in range(7,23):
        for _ in range(18):
            tr=triples(m,rng) if rng.random()<.5 else []
            lines=complete(tr,range(m))
            w=rng.choices([1,2,3,4,5],weights=[15,2,1,1,1],k=m)
            probar(lines,w,stats)
    print(dict(stats))
