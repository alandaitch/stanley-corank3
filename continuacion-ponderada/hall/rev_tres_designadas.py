"""Reconstrucción por monomios, contracciones y subconjuntos generadores."""
from itertools import combinations,product,accumulate
from random import Random
from collections import Counter
from dos_pesos_mixtos import lineas_completas,interno,hgeo

def E(w,groups):
    parts=[sum(w[i] for i in group) for group in groups];n=sum(parts)
    return {(x,y) for c in list(accumulate(parts))[:-1] for x in range(c) for y in range(n-c)}

def seed(w):
    m=len(w);outside=list(range(3,m));W=sum(w[3:]);prefix=list(accumulate(w[3:]))[:-1];ans=set();gs=[]
    for i in range(3):
        r=(i+2)%3;j=(i+1)%3;out=outside if r<j else outside[::-1];gs.append([[r]]+[[x] for x in out]+[[i,j]])
    for Sbits in range(8):
        S=[i for i in range(3) if Sbits>>i&1];R=[i for i in range(3) if i not in S]
        if len(S)==3:face=[()]
        elif len(S)==2:face=[(x,) for x in range(W)]
        elif len(S)==1:face=E(w,[[x] for x in outside])
        else:face={v for x,y in combinations(prefix,2) for v in product(range(x),range(y-x),range(W-y))}
        for u in face:
            for lo in product(*(range(w[i]) for i in S)):
                v=[0]*3
                for i,a in zip(S,lo):v[i]=a
                for i,a in zip(R,u):v[i]=a+w[i]
                ans.add(tuple(v))
    return ans,gs,[{i,(i+1)%3} for i in range(3)]

def hsites(I,w,long):
    live=[i for i,z in enumerate(w) if z];actual=[set(l)&set(live) for l in long];actual=[l for l in actual if len(l)>2];m=len(live);lv={v:i for i,v in enumerate(live)};L=lineas_completas(m,[[lv[t] for t in l] for l in actual]);W=sum(w)
    if m<=2 or any(len(l)==m for l in L):assert not I;return
    wh=[w[i] for i in live];H=Counter(map(sum,I));assert [H[i] for i in range(W-2)]==hgeo(L,wh)
    assert all(all(tuple(t-(k==j) for k,t in enumerate(v)) in I for j in range(3) if v[j]) and (sum(v)==W-3 or any(tuple(t+(k==j) for k,t in enumerate(v)) in I for j in range(3))) for v in I)

def grow(w,I,gs,selected,allL,changes):
    vol=0;hsites(I,w,allL);m=len(w)
    for axis,a in changes:
        walls=[E(w,groups) for groups in gs]
        for i in range(3):
            x=(i+2)%3;y=(i+1)%3;assert all((q[x],q[y]) in walls[i] for q in I)
        x=(axis+2)%3;y=(axis+1)%3;up={tuple(t+a*(j==axis) for j,t in enumerate(q)) for q in I}
        for X,Y in walls[axis]:
            for z in range(a):
                q=[0]*3;q[axis]=z;q[x]=X;q[y]=Y;up.add(tuple(q))
        for j in range(3):
            if j==axis:next(g for g in gs[j] if set(g)==selected[j]).append(m)
            elif axis==(j+2)%3:gs[j].insert(0,[m])
            else:gs[j].append([m])
        selected[axis].add(m);w.append(a);m+=1;I=up;hsites(I,w,allL);vol+=len(I)
    return vol

def main():
    r=Random(555021);st=Counter()
    for run in range(68):
        n=r.randrange(6);w=[r.randrange(5) for _ in range(3)]+[r.randint(1,4) for _ in range(n)];I,gs,long=seed(w)
        st.update(triangulos=1,monomios=grow(w,I,gs,long,long,[(r.randrange(3),r.randint(1,4)) for _ in range(6)]))
    for run in range(22):
        n=6;long=[{0,1,2},{2,3,4}];L=lineas_completas(n,long);w=[1]*n
        K=interno(n,tuple(hgeo(L,w)));I={q for i,j in K for q in product(range(i+1),range(j-i),range(n-1-j))}
        sel=[set(t) for t in r.sample([t for t in L if len(t)==2],3)];long+=sel;gs=[]
        for i,S in enumerate(sel):
            groups=[list(S)]+[[j] for j in range(n) if j not in S];r.shuffle(groups);gs.append(groups)
        st.update(nucleos_con_triples=1,monomios=grow(w,I,gs,sel,long,[(r.randrange(3),r.randint(1,3)) for _ in range(6)]))
    print(dict(st))
if __name__=='__main__':main()
