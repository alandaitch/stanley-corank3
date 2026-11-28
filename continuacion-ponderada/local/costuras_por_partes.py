"""Caminos en partes, con cuotas agrupadas por peso y caja explícita."""
from collections import Counter,defaultdict
from itertools import combinations,accumulate,permutations
from random import Random
from rev_costura_de_pisos import floors,search
from rev_pegado_masa_cinco import lines_on
from prolongar_maxima import allocate
from recta_y_centro import check_h

def graph(prev,cur):
    old=list(accumulate(prev));new=list(accumulate(cur));C=set(old[:-1]);D=new[:-1]
    assert all(c in C or c+1 in C for c in D)
    def adj(i,j):
        end=old[i];beg=0 if not i else old[i-1]
        until=new[j];first=0 if not j else new[j-1]
        left=j==0 or any(d<=beg and d in C for d in (first,first+1))
        right=j+1==len(new) or any(d>=end and d in C for d in (until,until+1))
        truth=all(any(d in C and ((d>=end)==(c>=until)) for d in (c,c+1)) for c in D)
        assert (left and right)==truth
        return truth
    E=[[j for j in range(len(cur)) if adj(i,j)] for i in range(len(prev))]
    for i,ends in enumerate(E):
        for j in ends:
            for pos in range(0 if i==0 else old[i-1],old[i]):
                assert any((0 if j==0 else new[j-1])<=q<new[j]
                           and (pos not in D or pos+(q!=pos) in C)
                           for q in (pos,pos-1))
    for i,h in combinations(range(len(prev)),2):
        for j in E[i]:assert not any(t<j for t in E[h])
    return E
def solve(R,targets,overall):
    m=len(targets);upp=Counter()
    for t in targets:upp.update(t)
    S=sorted(upp);quota=tuple(upp[j] for j in S) if overall else tuple(v[j] for v in targets for j in S)
    n=len(quota);states=defaultdict(dict);pc=None
    for v in combinations(range(len(R[0])),m):states[v][(0,)*n]=()
    for I,row in enumerate(R):
        nxt=defaultdict(dict);E=graph(row,R[I+1]) if I+1<len(R) else None
        for inds,vectors in states.items():
            if any(row[j] not in S for j in inds):continue
            inc=[0]*n
            for p,j in enumerate(inds):inc[S.index(row[j])+(0 if overall else len(S)*p)]+=1
            for a,hist in vectors.items():
                q=tuple(x+y for x,y in zip(a,inc))
                if any(x>y for x,y in zip(q,quota)):continue
                path=hist+(inds,)
                if E is None:
                    assert q==quota;return path
                def rec(j,w):
                    if j==m:nxt[w].setdefault(q,path);return
                    for x in E[inds[j]]:
                        if not w or x>w[-1]:rec(j+1,w+(x,))
                rec(0,())
        states=nxt
        if not states:return None
    return None

def verify(rows,path,a,b,n,ls,marked):
    boxes=[];old=None
    for i,(G,sel) in enumerate(zip(rows,path)):
        vals=[v*b+(a-b)*(j in sel) for j,v in enumerate(G)]
        c=list(accumulate(vals))[:-1];total=sum(vals)
        if old:
            assert all(any(x<=d<=x+b for d in old) for x in c)
        old=c;boxes.extend((x,total-x,b*(i+1)) for x in c)
    return check_h(boxes,n,[q for q in ls if len(q)>=3],[a if j in marked else b for j in range(n)])

def main():
    rng=Random(556921);stats=Counter();best=None
    pts=[(0,0,1),(1,0,1),(0,1,1),(1,0,0),(0,1,0),(1,2,0)]
    def cross(a,b):
        return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))
    ls=set()
    for i,j in combinations(range(6),2):
        line=cross(pts[i],pts[j])
        ls.add(tuple(v for v,p in enumerate(pts) if sum(x*y for x,y in zip(line,p))==0))
    A=(3,4,5); mark=(3,4)
    assert {v for v in ls if len(v)>2}=={A,(0,1,3),(0,2,4)}
    targ=[Counter(s for L in ls if p in L and L!=A for s in range(1,len(L))) for p in mark]
    rows=[(2,1,1,1),(2,1,1),(1,1,1)]
    parts=solve(rows,targ,True)
    assert parts and all(solve(rows,t,False) is None for t in permutations(targ))
    mon=sum(verify(rows,parts,a,b,6,ls,mark) for a,b in [(1,1),(5,1),(1,3),(7,2)])
    print('Ejemplo de seis puntos',parts,'monomios',mon)
    for t in range(270):
        n=rng.randrange(7,15);lines=[];used=set()
        for j in range(3*n):
            g=sorted(rng.sample(range(n),rng.randint(3,min(6,n-1))));e=set(combinations(g,2))
            if not used&e:used|=e;lines.append(g)
        ls=lines_on(range(n),lines);A=max(ls,key=len);k=n-len(A)
        ch=allocate([len(A)]+[1]*k,[l for l in ls if l!=A]);R=floors(n,k,ch,rng)
        if not R:continue
        mark=rng.sample(A,min(1+t%3,len(A)))
        targets=[Counter(s for L in ls if v in L and L!=A for s in range(1,len(L))) for v in mark]
        joint=solve(R,targets,True)
        stats['geometrias']+=1
        if joint:
            stats['con_partes']+=1
            if len(mark)==1 and not search(R,targets[0],True):stats['mejora_sobre_atomos']+=1
            if len(mark)>1 and not any(solve(R,P,False) for P in permutations(targets)):
                stats['solo_por_suma']+=1
                cur=(n,len(mark),sum(map(len,R)),A,mark,[l for l in ls if len(l)>2],R,targets,joint)
                if best is None or cur[:3]<best[:3]:best=cur
            for a,b in [(11,1),(5,3),(1,4)]:
                stats['monomios']+=verify(R,joint,a,b,n,ls,mark)
    print(dict(stats));print('Menor separación observada',best)
if __name__=='__main__':main()
