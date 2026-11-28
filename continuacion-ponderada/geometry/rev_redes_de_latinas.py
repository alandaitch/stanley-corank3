"""Planos racionales de tres rectas paralelas, y cuadrados latinos sobre cuerpos primos."""
from itertools import accumulate,product
from random import Random
from collections import Counter
from rev_dos_listas_y_cuotas import compare,complete,rational

def validate(aset,bset,cset,p,flats,masses,stats):
    rows=[]
    for u in aset:
        touched=[];free=0
        for v in bset:
            line=next(l for l in flats if {u,v}<=l)
            if line&cset:touched.append(masses[v])
        rows.append((Counter(touched),u))
    rows.sort(key=lambda x:sum(x[0].values()))
    assert all(x<=y for ((x,u),(y,v)) in zip(rows,rows[1:]))
    largest=rows[-1][0];groups=[];bvalues=sorted({masses[b] for b in bset},reverse=True)
    c=masses[next(iter(cset))];C=len(cset);B=sum(masses[b] for b in bset)
    for w in bvalues:
        active=largest[w]
        groups.extend([('mix',w,j) for j in range(active)]+[('b',w,0)]*(sum(masses[b]==w for b in bset)-active))
    groups.extend([('c',c,0)]*(C-sum(largest.values())))
    marks=[];x=0
    for desired,u in rows:
        x+=masses[u]
        v=[]
        for t,w,j in groups:
            if t=='mix' and j<desired[w]:v.append(w+c)
            elif t=='mix':v.extend((w,c))
            else:v.append(w)
        marks.extend((x,z) for z in accumulate(v))
    bx=list(accumulate(sorted((masses[b] for b in bset),reverse=True)))
    marks.extend((x+w,z) for w,z in product(bx,range(c,(C+1)*c,c)))
    n=sum(masses)
    bxs=[(n-u-v,u,v) for u,v in marks]
    stats['monomios']+=compare(masses,flats,bxs)
    stats['incidencias']+=1;stats['clases con peso libre']+=len(aset)+len(bset)+1

def main():
    stat=Counter();rng=Random(667120)
    for t in range(42):
        base=range(2+t%2);mid=range(1,3);end=sorted({2*y-x for x,y in product(base,mid)})
        sides=[list(range(len(base))),list(range(len(base),len(base)+len(mid)))]
        a,b=sides;cset=set(range(len(a)+len(b),len(a)+len(b)+len(end)));p=len(a)+len(b)+len(cset)
        coords=[(x,0,1) for x in base]+[(x,1,1) for x in mid]+[(x,2,1) for x in end]+[(1,0,0)]
        flats=rational(coords);scale=rng.randrange(1,4)
        masses=[rng.randrange(1,5) for u in a]+[scale*rng.randrange(1,5) for v in b]+[scale]*len(cset)+[rng.randrange(1,5)]
        validate(a,b,cset,p,flats,masses,stat)
    for t in range(24):
        n=3;a=list(range(n));b=list(range(n,2*n));cc=list(range(2*n,3*n));p=3*n
        long=[v+[p] for v in [a,b,cc]]
        for i,u in enumerate(a):
            for j,v in enumerate(b):
                if j<=i:long.append([u,v,cc[(i+j)%n]])
        flats=complete(p+1,long);c=rng.randrange(1,4)
        w=[rng.randrange(1,6) for _ in a]+[c*rng.randrange(1,4) for _ in b]+[c]*n+[rng.randrange(1,5)]
        validate(a,b,set(cc),p,flats,w,stat)
    print(dict(stat))
if __name__=='__main__':main()
