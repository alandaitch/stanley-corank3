# in(K) para U_{3,4} con pesos (1,2,2,2) bajo cambios de coordenadas al azar (codigo propio).
import random, sys
from itertools import product, permutations
def mons(d): return [m for m in product(range(d+1),repeat=3) if sum(m)==d]
def pmul(f,g,q):
    r={}
    for a,c in f.items():
        for b,e in g.items():
            k=(a[0]+b[0],a[1]+b[1],a[2]+b[2]); r[k]=(r.get(k,0)+c*e)%q
    return {k:v for k,v in r.items() if v}
def ppow(f,k,q):
    r={(0,0,0):1}
    for _ in range(k): r=pmul(r,f,q)
    return r
def lin(v): return {(1,0,0):v[0],(0,1,0):v[1],(0,0,1):v[2]}
def det3(a,b,c,q):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))%q
def keyf(order,perm):
    def k(m):
        mp=tuple(m[i] for i in perm)
        if order=='lex': return mp
        return (sum(m),)+tuple(-x for x in reversed(mp))  # degrevlex
    return k
def lead_space(gens,d,q,key):
    # gens: polinomios de grado <=d; genera K_d = sum S_{d-deg g} g ; devuelve monomios lider
    rows=[]
    for g in gens:
        dg=sum(next(iter(g)))
        for m in mons(d-dg):
            rows.append(pmul({m:1},g,q))
    cols=sorted(mons(d),key=key,reverse=True)
    idx={c:i for i,c in enumerate(cols)}
    M=[[0]*len(cols) for _ in rows]
    for r,f in zip(M,rows):
        for k,v in f.items(): r[idx[k]]=v
    piv=[];R=0
    for c in range(len(cols)):
        p=next((i for i in range(R,len(M)) if M[i][c]),None)
        if p is None: continue
        M[R],M[p]=M[p],M[R]; inv=pow(M[R][c],q-2,q)
        M[R]=[x*inv%q for x in M[R]]
        for i in range(len(M)):
            if i!=R and M[i][c]:
                f=M[i][c]; M[i]=[(x-f*y)%q for x,y in zip(M[i],M[R])]
        piv.append(cols[c]); R+=1
    return set(piv)
def run(q,N,seed):
    random.seed(seed); stats={'marcos':0,'hilb_ok':0,'puros':0,'pares':0}
    while stats['marcos']<N:
        P=[tuple(random.randrange(q) for _ in range(3)) for _ in range(4)]
        if any(det3(*c,q)==0 for c in [(P[0],P[1],P[2]),(P[0],P[1],P[3]),(P[0],P[2],P[3]),(P[1],P[2],P[3])]): continue
        stats['marcos']+=1
        a=[1,2,2,2]; L=[lin(p) for p in P]
        gens=[]
        for i in range(4):
            for j in range(i+1,4):
                g={(0,0,0):1}
                for k in range(4):
                    if k not in (i,j): g=pmul(g,ppow(L[k],a[k],q),q)
                gens.append(g)
        anypure=False; hok=True
        for order in ('lex','degrevlex'):
            for perm in permutations(range(3)):
                key=keyf(order,perm)
                std={}
                for d in range(6):
                    G=[g for g in gens if sum(next(iter(g)))<=d]
                    lm=lead_space(G,d,q,key) if G else set()
                    std[d]=[m for m in mons(d) if m not in lm]
                h=[len(std[d]) for d in range(6)]
                if h!=[1,3,6,7,3,0]: hok=False
                S4=set(std[4]); pure=True
                for d in range(4):
                    Sd1=set(std[d+1])
                    for m in std[d]:
                        if not any(tuple(m[t]+(t==i) for t in range(3)) in Sd1 for i in range(3)): pure=False
                stats['pares']+=1
                if pure: stats['puros']+=1; anypure=True
        stats['hilb_ok']+=hok
    return stats
if __name__=='__main__':
    q=int(sys.argv[1]); N=int(sys.argv[2])
    print(q,run(q,N,q))
