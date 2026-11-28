"""Pared terminal y restauración de rectas disjuntas en diseños de líneas uniformes."""
from collections import Counter
from itertools import accumulate, combinations, product
from math import comb
from random import Random
from disenos_y_caps import ranked, plane
from recta_y_exteriores_disenos import affine3


def programa_marcas(c, n, m, rich, last_on_line, rng):
    k=c+2;d=c+1;N=comb(n,2);A=comb(m,2);P=N-A
    C0=rich*comb(k,2)
    if last_on_line:
        lam2=(2*N-2*d*n+m*(c+3))//k
        assert k*lam2==2*N-2*d*n+m*(c+3)
        gam2=-m
    else:
        lam2=(2*N-2*C0)//k
        assert lam2*k==2*N-2*C0
        gam2=rich*k
    gs=[c]*m+[d]*(n-m)
    pref=[0]+list(accumulate(gs))
    rect=[(pref[-1]-pref[j+1],pref[i],gs[j],gs[i]) for i,j in combinations(range(n),2)]
    etiquetas=['D']*N
    cortos=[i for i,(_,_,w,h) in enumerate(rect) if w==c]
    anchos=[i for i,(_,_,w,h) in enumerate(rect) if w==d]
    rng.shuffle(cortos);rng.shuffle(anchos)
    def resta(usados,etiqueta):
        etiquetas[usados.pop()]=etiqueta
    def negativos(usados,w,t):
        for _ in range(t//2):
            for u in range(w-1):
                resta(usados,u)
        if t%2:
            assert w%2
            for u in range((w-1)//2):
                resta(usados,u)
    if gam2<0:
        negativos(cortos,c,-gam2)
    else:
        for _ in range(gam2//2):
            resta(cortos,'R')
        if gam2%2:
            assert c%2
            resta(cortos,'H')
    if lam2<0:
        assert m==0
        negativos(anchos,d,-lam2)
    else:
        while anchos and lam2>=2:
            resta(anchos,'R');lam2-=2
        if anchos and lam2:
            assert d%2 and lam2==1
            resta(anchos,'H');lam2=0
        for _ in range(lam2//2):
            for tipo in ['D*']*c+['LR','LD']:
                resta(cortos,tipo)
        if lam2%2:
            assert not c%2
            for tipo in ['D*']*(c//2)+['LH']:
                resta(cortos,tipo)
    def orden(tipo):
        if isinstance(tipo,int):
            return 0
        return 1 if tipo in ('LR','LD','LH') else 2
    for xx in {x for x,y,w,h in rect if w==c}:
        l=sorted((i for i,(x,y,w,h) in enumerate(rect) if x==xx and w==h==c),key=lambda i:rect[i][1])
        vals=sorted((etiquetas[i] for i in l),key=orden)
        for i,v in zip(l,vals):
            etiquetas[i]=v
    dist={}
    for i,(xx,yy,w,h) in enumerate(rect):
        T=etiquetas[i]
        for x,y in product(range(w),range(h)):
            mark=x==w-1 or y==h-1
            if isinstance(T,int):
                mark |= (x,y)==(T,0)
            elif T=='R':
                mark=x==w-1
            elif T=='H':
                mark=x==w-1 or (y==h-1 and x>=(w-1)//2)
            elif T=='D*':
                mark &= (x,y) not in ((0,h-1),(w-1,0))
            elif T in ('LR','LD','LH'):
                mark=x in (0,w-1) or y==h-1 and (T=='LD' or T=='LH' and x>=1+(w-2)//2)
            dist[xx+x,yy+y]=0 if mark else 10**9
    for x,y in sorted(dist,reverse=True):
        if dist[x,y]:
            dist[x,y]=1+min(dist.get((x+1,y),10**9),dist.get((x,y+1),10**9))
        assert dist[x,y]<=d
    return gs,dist,Counter(str(t) if not isinstance(t,int) else 'corrección inferior' for t in etiquetas)


def caso(U,lines,rich,X,rng,stats):
    k=len(rich[0]);c=k-2;d=k-1;E=set().union(*rich,X);F=U-E
    assert len(set().union(*rich))==k*len(rich)
    assert all(L in rich or len(E&L)<=2 for L in lines)
    Xs=sorted(X);rng.shuffle(Xs);ls=[sorted(L) for L in rich]
    for vv in ls:
        rng.shuffle(vv)
    rev=[u for L in reversed(ls) for u in L]
    rev=Xs+rev
    terminal=rev[0];in_line=terminal not in X
    m=len(E)-1 if not in_line else k*(len(rich)-1)
    n=(len(U)-1)//d-int(in_line)
    gs,dist,types=programa_marcas(c,n,m,len(rich),in_line,rng)
    counts=Counter(len(L&F) for L in lines if terminal not in L and len(L&F)>=2)
    ct=Counter(dist.values())
    for t in range(k):
        assert ct[t]==sum(v*max(0,l-1-t) for l,v in counts.items())
    fw=len(F);dif=Counter()
    for (x,y),s in dist.items():
        z=fw-2-x-y-s
        assert z>=0
        dif[x+y]+=1;dif[x+y+z]-=1
    assert list(accumulate(dif[i] for i in range(fw-2)))==ranked(lines,{v:1 for v in U},F)
    b=rng.randrange(1,4);w={v:(b if v in F else rng.randrange(1,6*b+2)) for v in U}
    for v in ls[1:]:
        w[v[-1]]=rng.randrange(d*c*b,(d+2)*c*b)
    if X:
        w[Xs[-1]]=rng.randrange(c*b,4*c*b)
    waiting=[('line',j) for j in range(len(ls)-int(in_line)) for _ in range(k)]
    waiting += [('point',u) for u in Xs[1:]]
    assert len(waiting)==m
    group=list(zip(waiting+[None]*(n-m),[s*b for s in gs]))
    def first(z):
        return next(i for i,(t,s) in enumerate(group) if t==z)
    where={v:i for i,L in enumerate(ls) for v in L}
    alive=set(F);h=ranked(lines,w,F)
    def lateral(s):
        if s<0:
            return 0
        idx=first(('line',s));assert all(t==('line',s) for t,a in group[idx:idx+k])
        return idx+k
    for j,v in enumerate(rev):
        sizes=[s for t,s in group]
        true=sorted(sum(w[p] for p in L&alive) for L in lines if v in L and L&alive)
        assert true==sorted(sizes)
        N=sum(sizes);t=w[v];d2=Counter({0:1})
        for s in sizes:
            d2[N-s]-=1
        H2=list(accumulate(accumulate(d2[i] for i in range(N-1))))
        h=[0]*t+h;chg=Counter()
        for i,value in enumerate(H2):
            chg[i]+=value;chg[i+t]-=value
        h=[x+y for x,y in zip(h,accumulate(chg[i] for i in range(len(h))))]
        alive.add(v)
        if j+1==len(rev):
            break
        nxt=rev[j+1]
        if nxt in X:
            z=first(('point',nxt));group[z]=(None,c*b+t)
        elif v in X:
            z=first(('line',where[nxt]))
            group[z:z+k]=[(None,t+c*b)]+[(None,d*b)]*(k-2)
        elif where[nxt]==where[v]:
            tag=('actual',where[v])
            if tag in [tag0 for tag0,s in group]:
                z=first(tag);group[z]=(tag,group[z][1]+t)
            else:
                group.insert(lateral(where[v]-1),(tag,t))
        else:
            z=first(('line',where[nxt]))
            assert all(tag==('line',where[nxt]) for tag,val in group[z:z+k])
            assert group[z+k]==(('actual',where[v]),sum(w[x] for x in ls[where[v]] if x!=v))
            group[z:z+k+1]=[(None,c*b+w[x]) for x in [v]+[u for u in ls[where[v]] if u!=v]]
        old=list(accumulate(sizes))[:-1];new=list(accumulate(s for tag,s in group))[:-1]
        assert all(any(i<=zz<=i+t for zz in new) for i in old)
    assert h==ranked(lines,w,U)
    stats.update(types);stats.update(espacios=1,sin_X=in_line,varias_rectas=len(rich)>1,
                                  mas_de_dos_rectas=len(rich)>2,filas=len(rev),sitios=len(dist),monomios=sum(h))


def main():
    rng=Random(87722);stats=Counter()
    for q in (4,5,7):
        U,lines,_,_=affine3(q)
        def sq(i):
            return ([0,1,3,2][i] if q==4 else i*i%q)
        base=[{(i*q+sq(i))*q+z for z in range(q)} for i in range(q)]
        for r in sorted({1,2,3,q}):
            for xs in sorted({0,1,q-r}):
                if xs>q-r:
                    continue
                X={rng.choice(sorted(L)) for L in base[r:r+xs]}
                caso(U,lines,base[:r],X,rng,stats)
        U,L,_=plane(q)
        inf=L[-1];U=U-inf;lin=[l-inf for l in L if l!=inf]
        parallel=[l for l in lin if all(x//q==next(iter(l))//q for x in l)]
        for m in (1,2):
            caso(U,lin,parallel[:m],set(),rng,stats)
    print(dict(stats))


if __name__=='__main__':
    main()
