# Geometrías propias: subconjuntos de PG(2,q), q primo, unidades en L0, dobles fuera.
import itertools, random
from rv_lib import *
def pg(q):
    pts=[]
    for v in itertools.product(range(q),repeat=3):
        if any(v):
            f=[c for c in v if c][0]; inv=pow(f,q-2,q)
            w=tuple(c*inv%q for c in v)
            if w not in pts: pts.append(w)
    lines=[frozenset(i for i,p in enumerate(pts) if sum(a*b for a,b in zip(p,L))%q==0) for L in pts]
    return pts,lines
_cache={}
def perfil(q,rng,maxn=60,umin=0):
    if q not in _cache: _cache[q]=pg(q)
    pts,lines=_cache[q]
    L0=rng.choice(lines)
    L0p=list(L0); rng.shuffle(L0p)
    k0=rng.randint(2,len(L0p)); chosen0=L0p[:k0]
    W={}
    u0=rng.randint(umin,k0)
    for i,p in enumerate(chosen0): W[p]=1 if i<u0 else 2
    off=[p for p in range(len(pts)) if p not in L0]
    xs=rng.randint(3,len(off)); X=rng.sample(off,xs)
    for p in X: W[p]=2
    n=sum(W.values())
    if n>maxn: return None
    NL=[]
    for L in lines:
        S=frozenset(p for p in L if p in W)
        if len(S)>=2: NL.append(S)
    L0s=frozenset(chosen0)
    if len(L0s)<2 or L0s not in NL: return None
    K=sum(W[p] for p in L0s)
    if K<3: return None
    x=len(X)
    sec=[S for S in NL if S!=L0s]
    odd=[S for S in sec if any(W[p]==1 for p in S)]; even=[S for S in sec if S not in odd]
    mo=[sum(1 for p in S if p in X) for S in odd]
    me=[sum(1 for p in S if p in X)-(0 if (S&L0s) else 1) for S in even]
    if sum(n-2*s for s in range(1,x+1))!=sum(m*m for m in mo)+sum(m*(m+1) for m in me): return None
    bO=sum(1 for m in mo if m>=1); bE=len(even)
    Kmax=max(sum(W[p] for p in S) for S in NL)
    return dict(W=W,NL=NL,n=n,K=K,x=x,mo=mo,me=me,bO=bO,bE=bE,u0=u0,a0=k0-u0,maxL0=(K==Kmax))
