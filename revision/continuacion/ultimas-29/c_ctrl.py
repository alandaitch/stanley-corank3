# Control del Teorema R con codigo propio. Solo usa geom.catalogo para las rectas largas.
import os, sys, random, itertools
from itertools import combinations, product
AQUI=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI,'..','..','..','avances-2026-11-28','estrategia')))
import geom
from math import comb

def all_lines(m,big):
    L=[frozenset(x) for x in big]
    for a,b in combinations(range(m),2):
        if not any(a in x and b in x for x in L): L.append(frozenset((a,b)))
    return L
def hvec(m,lines,p,a):
    els=[q for q in range(m) for _ in range(a if q==p else 1)]
    n=len(els); poly=[0]*(n+1)
    for r in range(3,n+1):
        for A in combinations(range(n),r):
            P=set(els[i] for i in A)
            if len(P)<3 or any(P<=L for L in lines): continue
            for k in range(r-2):
                poly[n-r+k]+=comb(r-3,k)*(-1)**k
    return poly[:n-2]
def stair(row):
    W=sum(row); cells=set(); s=0
    for c in row[:-1]:
        s+=c
        for x in range(s):
            for y in range(W-s): cells.add((x,y))
    return cells
def notch(row,j):
    W=sum(row); L0=sum(row[:j]); return (L0, W-L0-row[j])
def comp(a,b): return (a[0]<=b[0] and a[1]<=b[1]) or (a[0]>=b[0] and a[1]>=b[1])
def busca(m,lines,p,L,lim=20000):
    cnt=[0]
    def blocks(Q,j):
        out=[];rest=set(Q)
        while rest:
            q=min(rest); ln=next(l for l in lines if j in l and q in l)
            B=frozenset(rest & ln); out.append(B); rest-=B
        return out
    def rec(Q,prev,rows,elec,cad):
        cnt[0]+=1
        if cnt[0]>lim: return None
        fuera=[j for j in Q if j not in L]
        if not fuera: return rows,elec
        for j in fuera:
            Q2=Q-{j}; Bs=blocks(Q2,j)
            if len(Bs)<2: continue
            for perm in set(itertools.permutations(Bs)):
                row=[len(b) for b in perm]
                if prev is not None and not stair(row)<=stair(prev): continue
                jp=next(i for i,b in enumerate(perm) if p in b)
                q=notch(row,jp)
                if not all(comp(q,r) for r in cad): continue
                r=rec(Q2,row,rows+[row],elec+[jp],cad+[q])
                if r: return r
                if cnt[0]>lim: return None
        return None
    return rec(frozenset(range(m)),None,[],[],[])
def H(T,deg):
    S=set()
    for t in T:
        for u in product(*[range(c+1) for c in t]): S.add(u)
    c=[0]*(deg+1)
    for u in S: c[sum(u)]+=1
    return c,S
def control(m,big,p):
    lines=all_lines(m,big)
    for L in sorted([l for l in lines if p in l],key=len,reverse=True):
        r=busca(m,lines,p,L)
        if r: break
    else: return 'sin pila'
    rows,elec=r
    G=set((x,y,z) for z,row in enumerate(rows) for (x,y) in stair(row))
    d=m-3
    T=[g for g in G if sum(g)==d]
    c0,clos=H(T,d)
    ideal = clos==G
    maxi=[g for g in G if not any(tuple(g[i]+(i==k) for i in range(3)) in G for k in range(3))]
    puro = all(sum(g)==d for g in maxi)
    # cadena y (N1)
    qs=sorted([notch(rows[z],elec[z]) for z in range(len(rows))],key=sum)
    cadena=all(comp(a,b) for a in qs for b in qs)
    W=m-1; h=len(rows)
    rays=[len(l)-1 for l in lines if p in l]
    cz=[rows[z][elec[z]] for z in range(h)]
    N1=all(sum(1 for c in cz if c==v)+(1 if 2<=v<=W-h else 0)==sum(1 for g in rays if g>=v) for v in range(2,W+1))
    # camino por las muescas y particion s_P
    path=[(0,0)];cur=(0,0)
    for q in qs:
        while cur[0]<q[0]: cur=(cur[0]+1,cur[1]); path.append(cur)
        while cur[1]<q[1]: cur=(cur[0],cur[1]+1); path.append(cur)
    while len(path)<4*m+20:
        cur=(cur[0]+1,cur[1]) if len(path)%2 else (cur[0],cur[1]+1); path.append(cur)
    f=[{},{}]
    for t in range(len(path)-1):
        i=0 if path[t+1][0]>path[t][0] else 1
        f[i][path[t][i]]=t
    s=lambda u: 0 if f[0][u[0]]>f[1][u[1]] else 1
    res=[]
    for a in (1,2,3):
        Ta=[tuple(t[i]+(a-1)*(i==s(t)) for i in range(3)) for t in T]
        ha=hvec(m,lines,p,a)
        res.append(H(Ta,d+a-1)[0]==ha)
    return dict(L=len(L),pisos=h,ideal=ideal,puro=puro,cadena=cadena,N1=N1,a123=res)
random.seed(29)
pares=[]
for m,k in ((5,6),(6,10),(7,14)):
    cat=list(geom.catalogo(m))
    todos=[(gi,p) for gi in range(len(cat)) for p in range(m)]
    for gi,p in random.sample(todos,min(k,len(todos))): pares.append((m,cat[gi],gi,p))
ok=0
for m,big,gi,p in pares:
    r=control(m,big,p)
    print(m,gi,p,r,flush=True)
    if isinstance(r,dict) and all([r['ideal'],r['puro'],r['cadena'],r['N1']]+r['a123']): ok+=1
print('pares completos',ok,'de',len(pares))
