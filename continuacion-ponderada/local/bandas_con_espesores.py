"""Dos lápices ponderados como semilla y bandas independientes sobre un tercer rayo."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from recta_y_centro import check_h
from rev_pegado_masa_cinco import lines_on

def trial(i,rng):
    m,n=[rng.randint(2,6) for _ in range(2)];nr=rng.randint(1,8)
    A=list(range(m));B=list(range(m,m+n));old=A+B;new=list(range(m+n,m+n+nr));p=new[-1]+1
    low=i%2==0;w=[rng.randint(1,2 if low else 6) for _ in old]+[rng.randint(3 if low else 12,24) for _ in new]+[1]
    if not low and nr>=3:w[new[0]]=1
    lines=[[p,*A],[p,*B],[p,*new]];used=set()
    for v in new:
        if low and v==new[-1]:continue
        ra=A[:];rb=B[:];rng.shuffle(ra);rng.shuffle(rb)
        for x,y in zip(ra,rb):
            if (x,y) not in used and rng.random()<.7:
                used.add((x,y));lines.append([x,y,v])
    G=lines_on(range(p+1),lines);ray1=list(accumulate(w[v] for v in A));ray2=list(accumulate(w[v] for v in B))
    native={(v-1,u-1) for u in ray1 for v in ray2}
    # E refleja y para B y z para A. p tiene sólo dos rayos inicialmente.
    k=sum(w[v] for v in old)
    groups=[[sum(w[u] for u in g if u in old) for g in G if v in g and p not in g] for v in new]
    for g in groups:rng.shuffle(g)
    assert all(sum(g)==k for g in groups)
    cuts=[list(accumulate(g)) for g in groups];pos=0;off=[]
    marks=set()
    for v,c in zip(new,cuts):
        off.append(pos);pos+=w[v];marks.update((pos-1,z-1) for z in c)
    M=pos
    for j in range(nr-1):
        assert all(any(c<=v<=c+w[new[j+1]] for v in cuts[j]) for c in cuts[j+1])
    d={};hist=Counter()
    for x in reversed(range(M)):
        j=next(j for j,l in reversed(list(enumerate(off))) if l<=x)
        for z in reversed(range(k)):
            D=0 if (x,z) in marks else 1+min(d.get((x+1,z),k+M),d.get((x,z+1),k+M))
            vid=min(v-1-z for v in cuts[j] if v>z)
            assert D==off[j]+w[new[j]]-1-x+vid
            d[x,z]=D;hist[D]+=1
    assert hist==Counter(h+j for v,g in zip(new,groups) for t in g for h in range(w[v]) for j in range(t))
    if low:
        flat=marks|{(y+M,z) for y,z in native};F=set(d)|{(y+M,z) for y in range(ray2[-1]) for z in range(ray1[-1])}
        native_d=Counter(u+v for b in B for a in A for u in range(w[a]) for v in range(w[b]))
        actual=Counter();top={}
        for x,z in sorted(F,reverse=True):
            h=0 if (x,z) in flat else 1+min(top.get((x+1,z),k+M),top.get((x,z+1),k+M))
            top[x,z]=h;actual[h]+=1
        assert actual==hist+native_d
    threshold=max(1,max(max(g)-1-(M-o-w[v]) for v,o,g in zip(new,off,groups)))
    vol=0
    for ap in {1 if low else threshold,rng.randint(max(6,threshold),24)}:
        w[p]=ap;total=k+M+ap
        boxes=[(total-2-y-z,y+1,z+1) for y,z in native]+[(x+1,total-2-x-z,z+1) for x,z in marks]
        vol+=check_h(boxes,p+1,lines,w)
        if low:vol+=check_h([(total-x-z-2,x+1,z+1) for x,z in flat],p+1,lines,w)
    return Counter(geometrias=1,monomios=vol,espesores_distintos=int(len(set(w[v] for v in new))>1),planas=int(low),
                   nucleo_heterogeneo=int(len(set(w[v] for v in old))>1))
if __name__=='__main__':
    rng=Random(9917);stats=Counter()
    for i in range(90):stats+=trial(i,rng)
    print(dict(stats))
