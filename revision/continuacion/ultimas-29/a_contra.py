# Control del contraejemplo a E(par) y de las Proposiciones A' y C (codigo propio).
import itertools
from itertools import combinations, product

def hvec(pts_w, lines):
    # pts_w: pesos por punto; lines: lista de conjuntos de puntos (todas las rectas, incl. de 2)
    # h por conteo de conjuntos generadores: sum y^{n-|A|} (1-y)^{|A|-3}
    els=[p for p,w in enumerate(pts_w) for _ in range(w)]
    n=len(els)
    def rk(S):
        P=set(els[i] for i in S)
        if len(P)<=1: return len(P)
        for L in lines:
            if P<=L: return 2
        return 3
    poly=[0]*(n+1)
    from math import comb
    for r in range(n+1):
        for A in combinations(range(n),r):
            if rk(A)==3:
                # y^{n-r}(1-y)^{r-3}
                for k in range(r-3+1):
                    poly[n-r+k]+=comb(r-3,k)*(-1)**k
    return poly[:n-2]

def H(T,deg):
    # cuenta divisores por grado
    S=set()
    for t in T:
        for m in product(*[range(c+1) for c in t]): S.add(m)
    c=[0]*(deg+1)
    for m in S: c[sum(m)]+=1
    return c

def monotone(T,s):
    for t in T:
        k=s[t]
        for u in T:
            if u[k]>=t[k] and all(u[j]<=t[j] for j in range(3) if j!=k) and s[u]!=k: return False
    return True

def e(i):
    v=[0,0,0]; v[i]=1; return tuple(v)
def add(a,b): return tuple(x+y for x,y in zip(a,b))

U34=[{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}]
print('h(1,1,1,2)=',hvec([1,1,1,2],U34))
print('h(1,1,1,3)=',hvec([1,1,1,3],U34))
T=[(0,0,2),(1,0,1),(1,1,0)]   # z^2, xz, xy
print('H(T)=',H(T,2))
target=hvec([1,1,1,3],U34)
ok=0;tot=0
for sig in product(range(3),repeat=3):
    s=dict(zip(T,sig))
    if not monotone(T,s): continue
    tot+=1
    U=[add(t,e(s[t])) for t in T]
    if len(set(U))==3 and H(U,3)==target: ok+=1; print('valido',U)
print('firmas monotonas',tot,'pasos validos',ok)
# repetir los otros puntos (peso 1 -> 2)
t2=hvec([2,1,1,2],U34); print('h(2,1,1,2)=',t2)
ok2=[]
for sig in product(range(3),repeat=3):
    s=dict(zip(T,sig))
    if not monotone(T,s): continue
    U=[add(t,e(s[t])) for t in T]
    if len(set(U))==3 and H(U,3)==t2: ok2.append(U)
print('repetir punto de peso 1: pasos validos',len(ok2))
# alcanzabilidad: palabra p,q,r,p,s
print('h(N_4)=pesos (2,1,1) en 3 puntos:',hvec([2,1,1],[{0,1},{0,2},{1,2}]))
print('H({z})=',H([(0,0,1)],1))
# paso con s generico: z->z^2, V={xz,xy}; regla de la recta
t=(0,0,1);k=2
for v in [(1,0,1),(1,1,0)]:
    viol = v[k]-1>=t[k] and all(v[j]<=t[j] for j in range(3) if j!=k)
    print('regla de la recta',v,'viola' if viol else 'cumple')
# todos los pasos desde {z} al insertar s: firmas y V posibles
cands=[m for m in product(range(3),repeat=3) if sum(m)==2]
res=[]
for kk in range(3):
    u=add(t,e(kk))
    for V in combinations([c for c in cands if c!=u],2):
        okr=all(not(v[kk]-1>=t[kk] and all(v[j]<=t[j] for j in range(3) if j!=kk)) for v in V)
        if okr and H([u]+list(V),2)==[1,3,3]: res.append(sorted([u]+list(V)))
print('estados T5 alcanzables desde {z}:',len(res))
