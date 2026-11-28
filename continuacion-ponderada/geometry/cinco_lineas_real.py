"""Construye ideales ponderados completos sobre cinco rectas en posición general."""
from collections import Counter
from itertools import accumulate,combinations,permutations,product
from random import Random
from nbc import href

def stair(parts):
    w=sum(parts);return {(x,y) for c in list(accumulate(parts))[:-1] for x in range(c) for y in range(w-c)}
def run(R,mode):
    # Usamos coordenadas racionales de las cinco rectas y sus intersecciones.
    # y=h x+h²; los cinco parámetros enteros producen cruces distintos sin triple concurrencia.
    import fractions
    F=fractions.Fraction
    h=sorted(R.sample(range(1,25),5));coords=[];names=[]
    for i,j in combinations(range(5),2):
        coords.append((F(-h[i]-h[j]),F(-h[i]*h[j])));names.append((i,j))
    def col(a,b,c):return (b[0]-a[0])*(c[1]-a[1])==(c[0]-a[0])*(b[1]-a[1])
    # Los parámetros se rechazan si producen incidencias adicionales.
    for u,v,z in combinations(range(10),3):
        if col(coords[u],coords[v],coords[z])!=bool(set(names[u])&set(names[v])&set(names[z])):return run(R,mode)
    weights={s:R.randrange(1,7) for s in names}
    if mode:
        for side in range(5):
            line=[v for v,t in enumerate(names) if side in t];x=1
            while True:
                pt=F(x),F(h[side]*x+h[side]**2)
                if not any(col(coords[u],coords[v],pt) for u,v in combinations(range(len(coords)),2) if u not in line or v not in line):break
                x+=1
            key=(side,side);names.append(key);coords.append(pt);weights[key]=R.randrange(1,6)
    def edge(i,j):return tuple(sorted((i,j)))
    for A,B,S,T,U in permutations(range(5)):
        d=edge(A,B);ss=[S,T,U];a=[edge(A,i) for i in ss];b=[edge(B,i) for i in ss]
        if weights[a[1]]<=min(weights[d],weights[b[0]]) and weights[b[2]]<=min(weights[d],weights[a[0]]):break
    else:assert False
    def w(part):return sum(weights[q] for q in part)
    X=[a[0],a[2]]+([(A,A)] if mode else [])+[a[1]]
    Y=[b[0],b[1]]+([(B,B)] if mode else [])+[b[2]]
    Q=set(X+Y+[d]);W=w(Q)
    I=set()
    x=0
    for u in X:
        xp=x+weights[u];y=0
        for v in Y:
            yp=y+weights[v];I.update(product(range(x,xp),range(y,yp),range(W-xp-yp)));y=yp
        x=xp
    # S=XY, T=YZ, U=ZX; cada pared usa el eje indicado para las sumas parciales.
    side=[{a[j],b[j]} for j in range(3)]
    xy=[[side[2]]+[{v} for v in X if v not in side[1]|side[2]]]
    if weights[b[2]]<weights[a[1]]:xy[0].append({d})
    P=[None]*3
    P[2]=xy[0]
    P[1]=[side[0]]+[{v} for v in X if v not in side[0]|side[1]]
    P[0]=[side[0]]+[{v} for v in Y if v not in side[0]|side[2]]
    end=[side[2],side[1],side[1]]
    for j in range(3):
        used=set.union(*P[j])|end[j];P[j]+=[{v} for v in sorted(Q-used)]+[end[j]]
    axes=[(1,2),(0,2),(0,1)]
    centers=[edge(U,S),edge(S,T),edge(T,U)];wa=[weights[j] for j in centers]
    EI=[stair([w(g) for g in p]) for p in P]
    for i,(r,j) in enumerate(axes):assert all((u[r],u[j]) in EI[i] for u in I)
    out={tuple(t[i]+wa[i] for i in range(3)) for t in I}
    for i,(r,j) in enumerate(axes):
        for a0,(dr,dj) in product(range(wa[i]),EI[i]):
            p=[0]*3;p[i]=a0;p[r]=dr+wa[r];p[j]=dj+wa[j];out.add(tuple(p))
    for i in range(3):
        j=(i+1)%3;r=(i+2)%3
        for aa,bb,cc in product(range(wa[i]),range(wa[j]),range(W-w(side[i]))):
            p=[0]*3;p[i]=aa;p[j]=bb;p[r]=cc+wa[r];out.add(tuple(p))
    out.update(product(*[range(x) for x in wa]))
    H=[None]*3
    for i in range(3):
        j=(i+1)%3;r=(i+2)%3
        # Medimos prefijos en r. El último grupo debe ser side[i].
        op=P[i] if axes[i][0]==r else P[i][::-1]
        assert op[-1]==side[i]
        H[i]=[{centers[r]}]+[{v} for part in op[:-1] for v in sorted(part)]+[side[i]|{centers[i],centers[j]}]
    if mode:
        for i in [1,0,2]:
            j=(i+1)%3;r=(i+2)%3;t=(ss[i],ss[i]);sz=weights[t];wall=stair([w(g) for g in H[i]])
            assert all((p[r],p[j]) in wall for p in out)
            nxt={tuple(u+sz*(k==i) for k,u in enumerate(v)) for v in out}
            for ac,(rc,jc) in product(range(sz),wall):
                p=[0]*3;p[i]=ac;p[r]=rc;p[j]=jc;nxt.add(tuple(p))
            out=nxt
            for l in range(3):
                if l==i:
                    next(g for g in H[l] if centers[l] in g and centers[(l+1)%3] in g).add(t)
                elif (l+2)%3==i:H[l].insert(0,{t})
                else:H[l].append({t})
    lines=[{i for i,v in enumerate(names) if l in v} for l in range(5)]
    ref=href(lines,[weights[n] for n in names]);got=Counter(map(sum,out))
    assert [got[k] for k in range(len(ref))]==ref
    assert all(sum(p)==sum(weights.values())-3 or any(tuple(v+(j==i) for j,v in enumerate(p)) in out for i in range(3)) for p in out)
    return len(out)
if __name__=='__main__':
    R=Random(7531);ls=[run(R,mode) for mode in (0,1) for _ in range(15)]
    print('espacios racionales',len(ls),'monomios verificados',sum(ls),'máximo de un ideal',max(ls))
