"""Construye las marcas, mide distancias globales y recupera los h por incidencias."""
from collections import Counter
from itertools import product,combinations,accumulate
from math import comb
from random import Random


def plane(q):
    # F4 y F8 se realizan con x²+x+1 y x³+x+1.
    a={4:7,8:11}.get(q)
    def mul(x,y):
        if not a:return x*y%q
        out=0
        while y:
            if y&1:out^=x
            y>>=1;x<<=1
            if x>=q:x^=a
        return out
    def add(a0,b0):return a0^b0 if a else (a0+b0)%q
    vs=list(product(range(q),repeat=2));idv={v:i for i,v in enumerate(vs)};lines=[];O=q*q
    for slope,h in product(range(q),repeat=2):
        lines.append(frozenset([idv[x,add(mul(x,slope),h)] for x in range(q)]+[O+slope]))
    for x in range(q):lines.append(frozenset([idv[x,y] for y in range(q)]+[O+q]))
    inf=frozenset(range(O,O+q+1));lines.append(inf)
    cap=frozenset([idv[x,mul(x,x)] for x in range(q)]+[O+q]+([O] if a else []))
    assert all(len(cap&L)<=2 for L in lines)
    return frozenset(range(O+q+1)),lines,cap


def board(c,n,m,rng,long_line=False):
    d=c+1;N=comb(n,2);A=comb(m,2);P=N-A;twice=2*N//(c+2)
    assert 2*N%(c+2)==0
    reserved=comb(c+2,2) if long_line else 0
    twice-=2*reserved//(c+2)
    g=[c]*m+[d]*(n-m);rect=[]
    # Pared de contracción: cada x de grupos posteriores, cada y de anteriores.
    for j in range(n):
        for i in range(j):
            rect.append((sum(g[j+1:]),sum(g[:i]),g[j],g[i]))
    classes={i:'D' for i in range(len(rect))}
    rich=[i for i,(_,_,w,h) in enumerate(rect) if w==d];poor=[i for i in classes if i not in set(rich)]
    rng.shuffle(rich);rng.shuffle(poor)
    if long_line:
        protected=poor[:reserved];poor=poor[reserved:]
        for i in protected[:(c+2)//2]:classes[i]='R'
        if c%2:classes[protected[(c+2)//2]]='half'
    used=min(len(rich),twice//2)
    for i in rich[:used]:classes[i]='R'
    half=(twice-2*used)%2
    if len(rich)>used and half:
        classes[rich[used]]='half';half=0;twice-=1
    rem=twice//2-used
    use=['D*']*(c*rem)+['LR']*rem+['LD']*rem
    if half:assert c%2==0;use+=['D*']*(c//2)+['LH']
    assert len(use)<=len(poor)
    for i,label in zip(poor,use):classes[i]=label
    if long_line:
        for left in set(x for x,y,w,h in rect if w==c):
            ids=sorted((i for i,(x,y,w,h) in enumerate(rect) if x==left and w==h==c),key=lambda i:rect[i][1])
            labels=sorted((classes[i] for i in ids),key=lambda t:t not in ('LD','LR','LH'))
            for i,t in zip(ids,labels):classes[i]=t
    wall=set();seeds=set()
    for i,(xx,yy,w,h) in enumerate(rect):
        typ=classes[i]
        for x,y in product(range(w),range(h)):
            pt=(xx+x,yy+y);wall.add(pt)
            if typ=='D*':mark=(x==w-1 or y==h-1) and (x,y) not in [(0,h-1),(w-1,0)]
            elif typ=='R':mark=x==w-1
            elif typ=='half':mark=x==w-1 or y==h-1 and x>=(w-1)//2
            elif typ in ('LR','LD','LH'):
                mark=x in (0,w-1) or y==h-1 and (typ=='LD' or typ=='LH' and x>=1+(w-2)//2)
            else:mark=x==w-1 or y==h-1
            if mark:seeds.add(pt)
    freq=Counter();dst={};remset=wall-seeds;front=seeds
    while front:
        j=len(freq);freq[j]=len(front);dst.update((v,j) for v in front)
        front=remset & ({(x-1,y) for x,y in front}|{(x,y-1) for x,y in front});remset-=front
    assert not remset
    ordinary=2*d*N//(d+1);small=A;medium=m*(n-m);large=ordinary-small-medium
    if long_line:
        small-=reserved;medium+=c*(c+2);large-=c*(c+1)//2
    assert large>=0
    for j in range(c+2):
        assert freq[j]==sum(e*max(0,l-1-j) for e,l in [(small,c),(medium,d),(large,d+1)])
    return g,dst,Counter(classes.values())


def ranked(lines,w,universe):
    W=sum(w[v] for v in universe);summ=Counter({0:1});degs=Counter();part=[]
    for L in lines:
        v=L&universe
        if len(v)<2:continue
        part.append(v);degs.update(v);summ[W-sum(w[p] for p in v)]-=1
    for p in universe:summ[W-w[p]]+=degs[p]-1
    h=[summ[k] for k in range(W-2)]
    for _ in range(3):h=list(accumulate(h))
    return h


def run(U,lines,E,b,c,rng,stats):
    p=next(iter(E));F=U-E;n=sum(p in l for l in lines);m=len(E)-1
    g,dist,types=board(c,n,m,rng);stats.update(types)
    fw=len(F);diff=Counter()
    for (x,y),distval in dist.items():
        z=fw-2-x-y-distval;assert z>=0
        diff[x+y]+=1;diff[x+y+z]-=1
    base=list(accumulate(diff[i] for i in range(fw-2)))
    assert base==ranked(lines,{u:1 for u in F},F)
    w={s:rng.randint(1,12) if s in E else b for s in U}
    h=ranked(lines,w,F);alive=set(F);rest=sorted(E-{p});rng.shuffle(rest)
    groups=[x*b for x in g];available=[i for i,x in enumerate(g) if x==c];rng.shuffle(available)
    for y in [p]+rest:
        real=sorted(sum(w[s] for s in l&alive) for l in lines if y in l and l&alive)
        assert real==sorted(groups)
        W=sum(groups);diff=Counter({0:1,W:len(groups)-1})
        for q in groups:diff[W-q]-=1
        P=list(accumulate(accumulate(diff[i] for i in range(W-1))))
        k=w[y];new=[0]*k+h;hh=[0]*(len(new)+1)
        for i,f in enumerate(P):hh[i]+=f;hh[i+k]-=f
        h=[a+t for a,t in zip(new,accumulate(hh))]
        alive.add(y)
        if available:groups[available.pop()]+=k
    assert h==ranked(lines,w,U)
    stats.update(disenos=1,sitios=len(dist),monomios=sum(h),excepcionales=len(E))


def main():
    rng=Random(58132);stats=Counter()
    for q in [3,4,5,7,8,11]:
        U,L,E=plane(q)
        for affine in (False,True):
            if affine:
                if q==3:continue
                inf=next(l for l in L if not l&E);uu=U-inf;ls=[l-inf for l in L if l!=inf]
            else:uu,ls=U,L
            for i in range(8):
                cap=E if i%3==0 else frozenset(rng.sample(sorted(E),rng.randint(1,len(E))))
                run(uu,ls,cap,rng.randint(1,3),q-2 if affine else q-1,rng,stats)
    print(dict(stats),flush=True)
    count=Counter()
    for c in range(2,18):
        for n in range(c+2,21):
            if n*(n-1)%(c+2):continue
            for m in {0,n//2,n-1,n}:
                g,dist,lab=board(c,n,m,rng);count.update(lab);count.update(tableros=1,sitios=len(dist))
    print('Parámetros aritméticos adicionales',dict(count),flush=True)
if __name__=='__main__':main()
