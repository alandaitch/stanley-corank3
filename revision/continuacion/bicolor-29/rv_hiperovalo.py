# Contraejemplo: dual de las rectas exteriores a un hiperóvalo de PG(2,8). Código propio.
import itertools, random, sys
from rv_lib import *
# GF(8) con x^3+x+1
def mul(a,b):
    r=0
    for i in range(3):
        if b>>i&1: r^=a<<i
    for i in (4,3):
        if r>>i&1: r^=0b1011<<(i-3)
    return r
inv={a:[b for b in range(1,8) if mul(a,b)==1][0] for a in range(1,8)}
def norm(v):
    for c in v:
        if c: 
            k=inv[c]; return tuple(mul(k,t) for t in v)
pts=sorted({norm(v) for v in itertools.product(range(8),repeat=3) if any(v)})
assert len(pts)==73
def dot(u,v):
    r=0
    for a,b in zip(u,v): r^=mul(a,b)
    return r
lines=pts  # recta [a,b,c] = {p: a.p=0}
on=lambda p,L: dot(p,L)==0
O=[norm((1,t,mul(t,t))) for t in range(8)]+[(0,0,1),(0,1,0)]
O=list(set(O)); assert len(O)==10
# hiperóvalo: cada recta corta 0 o 2
for L in lines: assert sum(on(p,L) for p in O) in (0,2)
ext=[L for L in lines if not any(on(p,L) for p in O)]
assert len(ext)==28
P=O[0]
thrP=[L for L in lines if on(P,L)]
assert len(thrP)==9
# N: puntos = ext (peso 2) + thrP (peso 1). Rectas de N = puntos Q del plano: rectas elegidas por Q.
W={}
for L in ext: W[('e',L)]=2
for L in thrP: W[('u',L)]=1
NL=[]
for Q in pts:
    S=frozenset(k for k in W if on(Q,k[1]))
    if len(S)>=2: NL.append(S)
# cada par en una sola recta
for a,b in itertools.combinations(W,2):
    assert sum(1 for S in NL if a in S and b in S)==1
L0=[S for S in NL if all(W[k]==1 for k in S)]
assert len(L0)==1; L0=L0[0]
n=sum(W.values()); K=sum(W[k] for k in L0); x=sum(1 for k in W if k not in L0)
masses=sorted(sum(W[k] for k in S) for S in NL)
print("n,K,x",n,K,x,"masas",{m:masses.count(m) for m in set(masses)})
sec=[S for S in NL if S!=L0]
odd=[S for S in sec if any(W[k]==1 for k in S)]; even=[S for S in sec if S not in odd]
mo=[sum(1 for k in S if W[k]==2) for S in odd]; me=[sum(1 for k in S if W[k]==2)-(0 if any(k in L0 for k in S) else 1) for S in even]
bO=sum(1 for m in mo if m>=1); bE=len(even)
print("impares",len(odd),"pares",len(even),"bO",bO,"bE",bE,"R^O",[Rvec(mo,c) for c in range(1,5)])
# (A)
assert sum(n-2*s for s in range(1,x+1))==sum(m*m for m in mo)+sum(m*(m+1) for m in me)
h=h_vector(W,NL)
print("h",h, "suma",sum(h))
res,msg=oe(x,K,mo,me)
print("OE",msg,res)
co,ce=res
r=check_system(x,n,K,mo,me,co,ce,bO,bE)
print({k:v for k,v in r.items() if k!='A'}); print("A",r["A"])
ok=0
for seed in range(int(sys.argv[1]) if len(sys.argv)>1 else 5):
    comps=build_pve(x,n,co,ce,bO,random.Random(seed))
    v=verify(comps,[2]*x,h); ok+=v[0]
    if not v[0]: print("FALLA",seed,v)
print("pilas verificadas",ok)
# sistema alternativo con a lo sumo u0 cadenas: ¿existe uno con (B3)?
