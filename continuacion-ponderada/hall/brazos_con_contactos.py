"""Construye el diagrama por regiones y comprueba todo el ideal en geometrías genuinas."""
from bisect import bisect_right
from collections import Counter
from itertools import accumulate, combinations
from random import Random
from disenos_y_caps import ranked
from una_septuple_por_doble import completo


def cuts(values):
    return tuple(accumulate(values))[:-1]


def rank3(lines,points):
    return len(points)>=3 and not any(points<=L for L in lines)


def kernel(r,n,kind):
    points=list(range(n));D=n-3
    if kind=='recta':
        return [set(points[:-1])],[(c,n-1-c,1) for c in range(1,n-1)]
    seen=set();tri=[]
    triples=list(combinations(points,3));r.shuffle(triples)
    for t in triples:
        es=set(combinations(t,2))
        if not es&seen and r.randrange(4)==0:
            seen|=es;tri.append(set(t))
    # Una sola paridad de y entre los monomios quitados deja un sucesor al vecino inferior.
    top=[(a+1,b+1,D-a-b+1) for a in range(D+1) for b in range(D+1-a)]
    removable=[m for m in top if m[1]%2];assert len(removable)>=len(tri)
    removed=set(r.sample(removable,len(tri)))
    return tri,[b for b in top if b not in removed]


def memberships(boxes):
    return {(x,y,z) for X,Y,Z in boxes for x in range(X) for y in range(Y) for z in range(Z)}


def sample(r,i,counterexample=False):
    n=r.randint(3,9);F=set(range(n));weights=[1]*n
    longs,seed=kernel(r,n,'recta' if i%5==0 else 'triples')
    arms=[]
    for j in range(3):
        m=r.randint(2,5);arm=list(range(len(weights),len(weights)+m))
        weights.extend(r.randint(2,6) for _ in arm);arms.append(arm)
        # Rectas consecutivas internas, que pueden compartir un único extremo.
        pos=0
        while pos+2<m:
            end=r.randrange(pos+2,m)
            longs.append(set(arm[pos:end+1]));pos=end
    used=set()
    for L in longs:used.update(combinations(sorted(L),2))
    allc=[]
    for a,b in combinations(arms,2):
        for u in a:
            for v in b:
                if u==a[-1] or v==b[-1]:
                    allc.extend((u,v,f) for f in F)
    r.shuffle(allc)
    if counterexample:
        allc=[(arms[0][0],arms[1][0],0)]
    for uvf in allc:
        pairs=set(combinations(sorted(uvf),2))
        if not used & pairs and (counterexample or r.randrange(4)==0):
            used|=pairs;longs.append(set(uvf))
    return weights,completo(weights,longs),F,arms,seed


def check(data,stats,obstruction=False):
    w,lines,F,arms,seed=data;C=sum(w[x] for x in F);mass=lambda pts:sum(w[p] for p in pts)
    assert all(len([L for L in lines if x in L and y in L])==1
               for x,y in combinations(range(len(w)),2))
    sizes=list(map(mass,arms));W=sum(w);T=[list(accumulate(w[x] for x in A)) for A in arms]
    words={};locals_=[];core=memberships(seed)
    direct=lambda u,x,y,z: next(k for k in (x,y,z) if k==u)
    for i,A in enumerate(arms):
        side=[k for k in range(3) if k!=i];active=set(F);boxes=list(seed);total=C;old=[]
        for q in reversed(A):
            parts=sorted((set(L)&set(A)&active for L in lines if q in L),
                         key=lambda a:min(a,default=10**9))
            native=[mass(g) for g in parts if g]
            parts=[1]+native+[1]*(C-1)
            assert sorted(parts)==sorted(mass(L&active) for L in lines if q in L and L&active)
            cs=cuts(parts);assert all(any(box[side[0]]<=c<=total-box[side[1]] for c in cs) for box in boxes)
            for c in cs:
                b=[0]*3;b[i]=0;b[side[0]]=c;b[side[1]]=total-c
                boxes.append(tuple(b))
            boxes=[tuple(v+int(k==i)*w[q] for k,v in enumerate(b)) for b in boxes]
            active.add(q);total+=w[q];words[q]=cs
        locals_.append(memberships(boxes))
    hist=Counter();cells=set();pairs={};line_of={tuple(sorted((u,v))):L for L in lines for u,v in combinations(sorted(L),2)}
    for i,j in combinations(range(3),2):
        for a,u in enumerate(arms[i]):
            for b,v in enumerate(arms[j]):
                rem=F|set(arms[i][a+1:])|set(arms[j][b+1:]);L=line_of[tuple(sorted((u,v)))]
                pairs[i,j,a,b]=mass(rem-L)
                if F&L:stats['contactos']+=1
    for x in range(W-2):
        for y in range(W-2-x):
            for z in range(W-2-x-y):
                P=(x,y,z);low=[i for i in range(3) if P[i]<sizes[i]]
                Q=tuple(P[i]-(0 if i in low else sizes[i]) for i in range(3))
                if not low:inc=Q in core
                elif len(low)==1:inc=Q in locals_[low[0]]
                elif len(low)==2:
                    i,j=low;k=3-i-j
                    inc=Q[k]<pairs[i,j,bisect_right(T[i],P[i]),bisect_right(T[j],P[j])]
                else:inc=True
                if inc:cells.add(P);hist[x+y+z]+=1
    assert [hist[d] for d in range(W-2)]==ranked(lines,w,set(range(len(w))))
    for p in cells:
        for i in range(3):
            if p[i]>0:
                q=list(p);q[i]-=1;assert tuple(q) in cells
    nongenerators=[]
    for p in cells:
        if sum(p)==W-3:continue
        if all(tuple(x+(i==j) for i,x in enumerate(p)) not in cells for j in range(3)):
            nongenerators.append(p)
    if obstruction:
        assert nongenerators;return sorted(nongenerators)
    assert not nongenerators
    stats['espacios']+=1;stats['monomios']+=len(cells)


def main():
    r=Random(9372);print('Fallo al permitir un contacto interior:',check(sample(r,0,True),Counter(),True))
    stats=Counter()
    for i in range(110):check(sample(r,i),stats)
    print(dict(stats))
if __name__=='__main__':main()
