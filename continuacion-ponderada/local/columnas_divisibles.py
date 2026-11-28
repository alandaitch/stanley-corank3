"""Separas las bandas, repartís sus partes y contrastás los dos cilindros por incidencias."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from rev_pegado_masa_cinco import lines_on,seed
from recta_y_centro import check_h

def plate(cols,ends=()):
    r=len(cols);k=sum(cols[0]);cols=[sorted(c,reverse=True) for c in cols]
    sizes=sorted(set(t for c in cols for t in c));assert all(v%u==0 for u,v in zip(sizes,sizes[1:]))
    marks=set();o=0;stack=[0]*r
    while o<k:
        h=max(c[j] for c,j in zip(cols,stack));batch=[]
        for i in range(r):
            c=cols[i];z=0
            while z<h:
                t=c[stack[i]];batch.append(t);z+=t;stack[i]+=1
            assert z==h
        x=r-1;y=0
        for t in sorted(batch,reverse=True):
            y+=t;assert y<=h;marks.add((x,o+y-1))
            if y==h:x-=1;y=0
        assert x==-1;o+=h
    assert all((x,k-1) in marks for x in range(r))
    ds={};direct=Counter(t for c in cols for w in c for t in range(w))
    for x in reversed(range(r)):
        for z in reversed(range(k)):
            ds[x,z]=0 if (x,z) in marks else 1+min(ds.get((x+1,z),k+r),ds.get((x,z+1),k+r))
            assert ds[x,z]==min(v-z for a,v in marks if a==x and v>=z)
    assert Counter(ds.values())==direct
    for z in ends:assert all((x,z-1) in marks for x in range(r))
    return marks

def trial(i,rng):
    base=rng.choice((2,3));M=base if i%4==0 else base**2;r=rng.randint(2,8)
    align=i%2==0;ng=rng.randint(M,M+2)
    G=[];k=0
    for j in range(ng):
        s=M if align and j+1<ng else rng.randrange(1,6)
        G.append(list(range(k,k+s)));k+=s
    keep=rng.randrange(3);old=list(range(k,k+keep));add=list(range(k+keep,k+keep+r));p=add[-1]+1
    lines=[[p,*q] for q in G if len(q)>1]+[[p,*old,*add]]
    used={e for q in lines for e in combinations(sorted(q),2)}
    def take(q):
        edges=set(combinations(sorted(q),2))
        if edges&used:return False
        used.update(edges);lines.append(q);return True
    for u in add:
        for _ in range(14):
            h=rng.choice((base,M));take([u]+[rng.choice(g) for g in rng.sample(G,h)])
    for _ in range(10):take(rng.sample(range(k),3))
    full=lines_on(range(p+1),lines)
    cols=[[sum(v<k for v in g) for g in full if u in g and p not in g] for u in add]
    marks=plate(cols,list(accumulate(map(len,G))) if align else ())
    if old:G.append(old)
    prev=list(range(k+keep));sub=lines_on(prev+[p],lines);H=max(len(l) for l in sub if p not in l)
    try:gen,_=seed(prev,prev+[p],p,[1]*p+[2],lines,rng,G,max_length=H)
    except TypeError:return Counter(semilla_pendiente=1)
    E={(y-1,x-1) for x,y,z in gen};vol=0
    for a in {1 if align else M-1,rng.randint(M,20)}:
        n=a+p;boxes=[(n-2-y-z,y+1,z+1) for y,z in E]+[(x+1,n-2-x-z,z+1) for x,z in marks]
        vol+=check_h(boxes,p+1,lines,[1]*p+[a])
    return Counter(geometrias=1,monomios=vol,alineadas=int(align),secantes_de_nueve=int(any(9 in c for c in cols)))
if __name__=='__main__':
    stats=Counter();rng=Random(771412)
    for i in range(42):stats+=trial(i,rng)
    print(dict(stats))
