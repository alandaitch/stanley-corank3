"""Construye cubos y extensiones principales para cinco rectas con concurrencias."""
from itertools import combinations,accumulate,product,permutations
from random import Random
from cinco_lineas_real import stair
from nbc import href
from collections import Counter

def run(R,case):
    # A,B,V0=XY,V1=YZ,V2=ZX. Los números del segundo componente etiquetan rectas.
    dirs=set(range(5));v0,v1,v2=2,3,4
    special=[{0,v1,v2}]+([{1,v0,v1}] if case==2 else [])
    if case==4:special=[{0,1,v1,v2}]
    mode=int(R.random()<.8)
    groups=special+[set(pair) for pair in combinations(range(5),2) if all(not set(pair)<=g for g in special)]
    if mode:groups+=[{q} for q in range(5)]
    m=len(groups);V=set(range(m))
    weights=[R.randrange(1,8) for _ in groups]
    def intersection(p,q):return next(i for i,g in enumerate(groups) if p in g and q in g)
    w=lambda s:sum(weights[i] for i in s)
    def wv(i):return weights[i]
    cand=[]
    for A,B,S,T,U in permutations(dirs):
        pivot=intersection(T,U);x=intersection(S,U);y=intersection(S,T)
        if len({pivot,x,y})<3:continue
        if not(A in groups[pivot]):continue
        if case==1:
            if len(groups[pivot])!=3 or B in groups[pivot] or max(len(groups[x]),len(groups[y]))>2:continue
        if case==2:
            if B not in groups[y] or len(groups[x])!=2:continue
        if case==4:
            if B not in groups[pivot]:continue
        if wv(intersection(A,S))>=wv(intersection(B,U)) or case==4:cand.append((A,B,S,T,U))
    assert cand
    A,B,S,T,U=cand[0];vs=[S,T,U]
    centers=[intersection(S,U),intersection(S,T),intersection(T,U)]
    Q={i for i,g in enumerate(groups) if (A in g or B in g) and i not in centers}
    Ac={i for i in Q if A in groups[i]};Bc={i for i in Q if B in groups[i]}
    cross=Ac&Bc
    x0=intersection(A,S);ax=[x0]+sorted(Ac-cross-{x0})
    if case!=2:
        y0=intersection(B,S);by=[y0]+sorted(Bc-cross-{y0})
    else:by=sorted(Bc-cross)
    if case!=4:
        yt=intersection(B,U);by.remove(yt);by.append(yt)
    W=w(Q);X=w(ax);Y=w(by)
    I=set();x=0
    for e in ax:
        f=x+wv(e);y=0
        for v in by:
            z=y+wv(v);I.update(product(range(x,f),range(y,z),range(W-f-z)));y=z
        x=f
    side=[{v for v in Q if j in groups[v]} for j in vs]
    ei=[[],[],[]]
    def compose(c,past,last):
        seen=set().union(*(past+[last]));assert seen<=Q
        # Los grupos grandes impuestos en c se fijan explícitamente.
        ei[c]=past+[{u} for u in sorted(Q-seen)]+([last] if last else [])
    if case==1:
        compose(0,[side[0]]+[{v} for v in by[1:-1]],side[2])
        compose(1,[side[0]]+[{v} for v in ax[1:]],side[1])
        compose(2,[Ac],side[1])
    elif case==2:
        compose(0,[side[0]]+[{v} for v in by[:-1]],side[2])
        compose(1,[{v} for v in ax],Bc)
        compose(2,[Ac],side[2])
        # El orden XY exige que la masa de V2 acote Y si está sobre el otro extremo.
        # En la pared Z el corte tras Ac vale X+d y su primer grupo alcanza w(V2).
    else:
        compose(0,[side[0]]+[{v} for v in by[1:]],set())
        compose(1,[side[0]]+[{v} for v in ax[1:]],set())
        compose(2,[Ac],Bc)
    flat=[{i for i,g in enumerate(groups) if l in g} for l in range(5)]
    for i,row in enumerate(ei):
        # Auditar que es realmente la composición de la contracción parcial.
        pts=centers[i]
        real=[(L&Q) for L in flat if pts in L and L&Q]
        if real:
            rest=Q-set.union(*real)
        else:rest=Q
        true={frozenset(s) for s in real+[{u} for u in rest]}
        assert {frozenset(s) for s in row}==true,(case,i,row,real)
    axes=[(1,2),(0,2),(0,1)];E=[stair([w(g) for g in p]) for p in ei]
    for i,(j,k) in enumerate(axes):assert all((v[j],v[k]) in E[i] for v in I),(case,i)
    wa=list(map(wv,centers))
    gen={tuple(n+v for n,v in zip(wa,p)) for p in I}
    for i,(r,j) in enumerate(axes):
        for h,(a,b) in product(range(wa[i]),E[i]):
            p=[0]*3;p[i]=h;p[r]=wa[r]+a;p[j]=wa[j]+b;gen.add(tuple(p))
    for i in range(3):
        j,r=(i+1)%3,(i+2)%3
        for a,b,c in product(range(wa[i]),range(wa[j]),range(W-w(side[i]))):
            o=[0]*3;o[i],o[j],o[r]=a,b,c+wa[r];gen.add(tuple(o))
    gen.update(product(*[range(g) for g in wa]))
    wall={}
    for i in range(3):
        j,r=(i+1)%3,(i+2)%3
        # La extensión en V_i usa el eje j, midiendo prefijos en r.
        row=ei[j] if axes[j][0]==r else ei[j][::-1]
        if side[i]:assert row[-1]==side[i],(case,i,row,side[i])
        mid=row[:-1] if side[i] else row
        wall[i]=[{centers[r]}]+[{u} for g in mid for u in sorted(g)]+[side[i]|{centers[i],centers[j]}]
    for i in (0,1,2):
        j,r=(i+1)%3,(i+2)%3
        sta=stair([w(g) for g in wall[i]])
        assert all((p[r],p[i]) in sta for p in gen),(case,i)
        if not mode:continue
        nw=next(v for v,g in enumerate(groups) if g=={vs[i]});ws=wv(nw)
        nxt={tuple(n+ws*(h==j) for h,n in enumerate(p)) for p in gen}
        for z,(a,b) in product(range(ws),sta):
            p=[0]*3;p[j],p[r],p[i]=z,a,b;nxt.add(tuple(p))
        gen=nxt
        for l in range(3):
            if l==i:next(g for g in wall[l] if centers[i] in g and centers[j] in g).add(nw)
            elif (l+2)%3==j:wall[l].insert(0,{nw})
            else:wall[l].append({nw})
    ref=href(flat,weights);hist=Counter(map(sum,gen))
    assert [hist[k] for k in range(len(ref))]==ref,(case,weights)
    assert all(sum(p)==sum(weights)-3 or any(tuple(z+(k==j) for k,z in enumerate(p)) in gen for j in range(3)) for p in gen)
    return len(gen)
if __name__=='__main__':
    R=Random(610);n=0
    for case in (1,2,4):
        ls=[run(R,case) for i in range(24)];n+=sum(ls);print(case,'espacios',len(ls),'monomios',sum(ls),flush=True)
    print('total',n)
