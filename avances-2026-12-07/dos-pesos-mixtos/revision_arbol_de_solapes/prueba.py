"""Cilindros, árboles de solapes y defectos. Python 3.10 o posterior."""

from collections import Counter
from functools import cache
from itertools import combinations, product

axes = range(3)


@cache
def level(d):
    return tuple((x,y,d-x-y) for x in range(d+1) for y in range(d-x+1))


def lower(x,y):
    return x[0]<=y[0] and x[1]<=y[1] and x[2]<=y[2]


@cache
def boxes(S):
    return frozenset(x for s in S for x in product(*(range(v) for v in s)))


@cache
def move(p,i,a):
    return p[:i]+(p[i]+a,)+p[i+1:]


def transverse(r):
    # Ideales binarios contenidos en el triángulo de grado <=r.
    def columns(h,l,S):
        if l==0:
            yield S
            return
        for a in range(min(h,l)+1):
            yield from columns(a,l-1,S+tuple((r+1-l,y) for y in range(a)))
    return columns(r+1,r+1,())


def compatible(n):
    A=list(transverse(n-2))
    layers=[[(T,{p[:i]+(n-2-sum(p),)+p[i:] for p in T}) for T in A] for i in axes]
    for (T,P),(U,Q) in product(*layers[:2]):
        if P & Q:
            continue
        for V,W in layers[2]:
            if (P|Q)&W or not (T or U or V):
                continue
            yield [tuple(p[:i]+(0,)+p[i:] for p in L) for i,L in enumerate((T,U,V))]


def graph(n,C,want_edges=False):
    B=tuple(x for k in range(1,n) for x in level(k)
            if x not in C and all(move(x,i,-1) in C for i in axes if x[i]))
    assert all(min(x[i] for x in B)==0 for i in axes)
    pairs=[]
    for p,q in combinations(B,2):
        z=tuple(map(max,p,q))
        pairs.append((sum(z),z,p,q))
    def mst(desc):
        parts={p:p for p in B}
        out=[]
        E=[]
        for _,z,p,q in sorted(pairs,key=lambda h:(h[0],h[1],h[2]) if not desc
                             else (h[0],tuple(-x for x in h[1]),tuple(-x for x in h[2]))):
            a,b=parts[p],parts[q]
            if a==b:
                continue
            parts={v:(a if w==b else w) for v,w in parts.items()}
            out.append(z)
            E.append((p,q))
        assert len(E)==len(B)-1
        for i in axes:
            for t in {p[i] for p in B}:
                V={p for p in B if p[i]<=t}
                assert sum(p in V and q in V for p,q in E)==len(V)-1
        return Counter(out),E
    J,F=mst(False)
    assert J==mst(True)[0]
    if want_edges:return F
    assert all(sum(z)<=n for z in J)
    profile=Counter(n-sum(x) for x in B)
    profile.subtract(n-sum(u) for u in J.elements())
    assert sum(k*v for k,v in profile.items())==n
    ray=all(profile[k]>=0 for k in range(1,n))
    return B,J,profile,ray


def local(n,B,J,stats):
    # Cada elemento de needed es un conjunto de posiciones.
    # Se exige al menos una disponible en cada conjunto.
    needed=[]
    for u,t in J.items():
        d=n-sum(u)
        parts=[]
        for a in B:
            if not lower(a,u):
                continue
            P={i for i in axes if a[i]<u[i]}
            assert P
            for Q in parts[:]:
                if P&Q:
                    parts.remove(Q)
                    P.update(Q)
            parts.append(P)
        assert len(parts)==t+1
        shape=tuple(sorted(map(len,parts)))
        stats[(shape,'bajo' if d else 'alto')]+=1
        if not d:
            needed.append({u})
        elif shape==(1,1):
            i,j=sorted(set.union(*parts))
            k=3-i-j
            needed.extend([{move(u,k,d)},{move(move(u,i,a),j,d-a) for a in range(d+1)}])
        elif shape==(1,2):
            for i in next(x for x in parts if len(x)==2):
                needed.append({move(u,i,d)})
        else:
            assert shape==(1,1,1)
            needed.extend({move(u,i,d)} for i in axes)
    return [L for L in needed if all(min(z)>0 for z in L)]


def extend(A,U,f):
    result=set(A)
    for i,base in enumerate(U):
        for x in base:
            while x in A:
                x=move(x,i,1)
            result.update(move(x,i,l) for l in range(f))
    tops=result-{move(p,i,-1) for p in result for i in axes if p[i]}
    return result,tops


def defect(A,U,C,f):
    owner={v:i for i,V in enumerate(U) for v in C-A if move(v,i,-v[i]) in V}
    predicted=set()
    for x in A:
        todo={i for i in axes if move(x,i,1) in C}
        while todo:
            Z={todo.pop()}
            while True:
                add={j for j in todo if any(move(move(x,i,1),j,1) in C for i in Z)}
                if not add:break
                Z.update(add)
                todo.difference_update(add)
            row={move(x,i,1) for i in Z}
            if not row&A:
                k,={owner[y] for y in row}
                predicted.add(move(x,k,f))
    for x,i in owner.items():
        if x[i]==0 and all(move(x,j,1) not in C for j in axes if j!=i):
            predicted.add(move(x,i,f-1))
    return predicted


def arms(n,B,C,G,J,stats):
    edges=graph(n,C,True)
    adj={v:set() for v in B}
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    tips=[min(B,key=lambda a:a[i]) for i in axes]
    def route(a,b,p=None):
        if a==b:return [a]
        for v in adj[a]-{p}:
            path=route(v,b,a)
            if path:return [a]+path
    roots=[set(route(tips[i],tips[(i+1)%3])) for i in axes]
    z,=set.intersection(*roots)
    unused=list(B)
    link={}
    step={z:n-sum(z)}
    tests=[]
    witnesses=[]
    for i in axes:
        line=route(z,tips[i])
        for t,(a,b) in enumerate(zip(line,line[1:])):
            j,k=(i+1)%3,(i+2)%3
            assert b[i]<a[i] and b[j]>=a[j] and b[k]>=a[k]
            if b[j]==a[j]:j,k=k,j
            assert b[j]>a[j]
            p=tuple(map(max,a,b))
            step[b]=a[i]-b[i]
            if J[p]>1:assert t==0
            d=n-sum(p)
            if not d:
                tests.append({p})
                continue
            w=next(v for v in unused if n-sum(v)==d)
            unused.remove(w)
            link[b]=w
            tests.append({move(p,k,d)})
            witnesses.append(move(p,k,d))
            if J[p]>1:
                tests.extend([{move(p,i,d)},{move(p,j,d)}])
            elif b[k]>a[k]:
                tests.append({move(p,j,d)})
            else:
                tests.append({u for u in level(n) if u[k]==p[k] and lower(p,u)})
    assert len(set(witnesses))==len(witnesses)
    assert set(step)==set(B) and sum(step.values())==n
    assert Counter(n-sum(v) for v in unused)==+G
    for v in unused:
        x=v
        paid=step[v]
        while x in link:
            assert sum(link[x])>sum(x)
            x=link[x]
            paid+=step[x]
        assert paid==n-sum(v)
    stats["árboles de brazos"]+=1
    return [A for A in tests if min(map(min,A))>0],set(witnesses)


def check(n):
    stats=Counter()
    types=Counter()
    for U in compatible(n):
        C={move(p,i,a) for i,F in enumerate(U) for p in F for a in range(n-sum(p))}
        B,J,P,ray=graph(n,C)
        stats["árboles"]+=1
        if not ray:continue
        stats["perfiles de rayos"]+=1
        needed=local(n,B,J,types)
        tests,cert=arms(n,B,C,P,J,stats)
        W=tuple(tuple(i+1 for i in x) for x in level(n-3) if x in C)
        for mask in range(1,1<<len(W)):
            sites=tuple(w for i,w in enumerate(W) if mask>>i&1)
            S=set(sites)
            accepted=all(S&V for V in needed)
            assert accepted==all(S&V for V in tests)
            if accepted:assert cert<=S
            A=boxes(sites)
            stats["pares"]+=1
            stats["admisibles"]+=int(accepted)
            result,tops=extend(A,U,1)
            expected=Counter(sum(x) for x in C if sum(x)<=n-2)
            expected.subtract(sum(x)+1 for x in C if sum(x)<n-2)
            expected.update(sum(x)+1 for x in A)
            same=Counter(map(sum,result))==expected
            actual=same and all(sum(x)==n-2 for x in tops)
            assert actual==accepted
            if same:
                assert defect(A,U,C,1)==tops
                stats["defectos contrastados"]+=1
    print(n,sorted(stats.items()),sorted(types.items()),flush=True)


def example(n,B,S,rays,ok):
    C={x for k in range(n) for x in level(k) if not any(lower(b,x) for b in B)}
    U=[tuple(x for x in sorted(C) if not x[i] and
       all(any(x[j]<b[j] for j in axes if i!=j) for b in B)) for i in axes]
    assert C=={move(x,i,t) for i,F in enumerate(U) for x in F for t in range(n-sum(x))}
    vertices,J,P,valid=graph(n,C)
    assert valid and set(B)==set(vertices)
    target=Counter(rays)
    target[0]=1-len(rays)
    assert P==target
    needed=local(n,B,J,Counter())
    assert sum(not S.intersection(L) for L in needed)==int(not ok)
    A=boxes(tuple(sorted(S)))
    assert A<=C
    for f in (1,3):
        out,tops=extend(A,U,f)
        expected=Counter(sum(x) for x in C if sum(x)<=n-2)
        expected.subtract(sum(x)+1 for x in C if sum(x)<n-2)
        series=Counter(sum(x)+f for x in A)
        for m,v in expected.items():
            for t in range(f):
                series[m+t]+=v
        assert Counter(map(sum,out))==series
        assert all(sum(x)==n+f-3 for x in tops)==ok
        assert defect(A,U,C,f)==tops
    return A


def extras():
    B={move((2,2,2),i,-1) for i in axes}|{move((3,3,3),i,-3) for i in axes}
    S={x for x in level(7) if min(x)}
    example(7,B,S,[1,2,2,2],True)
    example(7,B,S-{(3,2,2)},[1,2,2,2],False)
    print("Tres bloques de masa positiva. Con y sin el primer ápice.")
    count=0
    for a in range(1,4):
        for b,c in product(range(2*a+1,2*a+4),repeat=2):
            n=2*a+b+c
            B={(n-a,0,0),(a,a,0),(0,b,c)}
            S={(a,b,a+c),(a,a+b,c),(a+b,a,c)}
            A=example(n,B,S,[2*a,b+c],True)
            T={(2*a,b,c),(a,a+b,c),(a,b,a+c)}
            assert Counter(map(sum,A))==Counter(map(sum,boxes(tuple(sorted(T)))))
            for i in axes:
                assert max(x[i] for x in S)>2*a
                assert all(x[i] not in (2*a,b+c) for x in S)
            count+=1
    print("Separación de dos ejes",count)


def general():
    cases=Counter()
    for a,r in product(range(1,4),repeat=2):
        for W in ([r,2],[r,1,3],[r,2,1,r],[a+r,1,1,a+r],[a+r+1,a+r+1]):
            for k in range(1,len(W)):
                b,c=sum(W[:k]),sum(W[k:])
                T=b+c
                n=T+a+r
                labels={(n-r,0,0),(a,r,0),(0,b,c)}
                V=W[:k]+[r]+W[k:]
                S={(a,sum(V[:i]),sum(V[i:])) for i in range(1,len(V))}
                S.update((a+sum(W[:i]),r,sum(W[i:])) for i in range(1,len(W)))
                A=example(n,labels,S,[a+r,T],True)
                H=Counter(i+j+t for i in range(a) for j in range(r) for t in range(T))
                stair=boxes(tuple((sum(W[:i]),sum(W[i:])) for i in range(1,len(W))))
                H.update(sum(x)+a+j for x in stair for j in range(r))
                H.update(sum(x)+r+i for x in stair for i in range(a))
                assert Counter(map(sum,A))==H
                cases["muestras"]+=1
                cases["b=r"]+=int(b==r)
                if min(b,c)>a+r and min(W[0],W[-1])>max(a,r):
                    assert all(a+r<max(v[i] for v in S)<T for i in axes)
                    cases["separaciones"]+=1
    print("Familia de dos exteriores",sorted(cases.items()))



def disjoint():
    stats=Counter()
    for a in (1,2):
        for R in ([1,1],[1,2,1],[2,1,1],[2,2,2]):
            r=sum(R)
            P=a+r
            for u in (r-R[-1],r):
                for W,k in (([u,r-u or 1,r],2),
                            ([u,r-u or 1,a+1,1,P+2],3),
                            ([u,1,1,1,a+1,P+2],5),
                            ([u,r-u or 1,a+1,r-R[0]],3)):
                    b,c=sum(W[:k]),sum(W[k:])
                    B=b+c
                    n=P+B
                    labels={(n-r,0,0),(a,r,0),(0,b,c)}
                    V=W[:k]+[r]+W[k:]
                    S={(a,sum(V[:j]),sum(V[j:])) for j in range(1,len(V))}
                    for i in range(1,len(R)+1):
                        rho=sum(R[i:])
                        if rho:S.add((a+rho,r-rho,B))
                        S.update((a+rho+sum(W[:j]),r-rho,sum(W[j:])) for j in range(1,len(W)))
                    A=example(n,labels,S,[P,B],True)
                    H=Counter(map(sum,A))
                    for t in range(3):
                        H.subtract(Counter({k+1:v for k,v in H.items()}))
                    goal=Counter({0:1})
                    L=[a]+R
                    goal.subtract([P,B])
                    goal.subtract(n-u-v for u,v in product(L,W))
                    goal.update(n-u for u,v in product(L,W))
                    goal.update(n-v for u,v in product(L,W))
                    goal[n]-=len(L)*len(W)-1
                    assert goal==H
                    stats["muestras"]+=1
                    stats["b=r"]+=int(b==r)
                    if min(b,c)>P and W[-1]>max(r,a+r-R[0]):
                        if u!=r:
                            assert all(max(v[i] for v in S)>P and max(v[i] for v in S)!=B for i in axes)
                            assert {(x,P-x) for x in range(P+1)}-{(a,r)}=={(x,y) for x,y,z in A if z==0 and x+y==P}
                            stats["separaciones"]+=1
                        else:
                            assert (a,r,B) in S
                            example(n,{(a,r,0),(0,0,B)},S,[P,B],True)
                            stats["ordinaria cuando u₁=r"]+=1
    print("Rectas de tamaños mayores",sorted(stats.items()))


if __name__=="__main__":
    for n in range(3,6):check(n)
    extras()
    general()
    disjoint()
