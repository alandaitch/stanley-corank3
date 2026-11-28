"""Comprueba grupos sucesivos sobre geometrías con triples incompletas genuinas."""
from collections import Counter
from itertools import accumulate,combinations,product
from random import Random
from capas_transversales import shape,true_h
from columnas_transversales import matrix


def test(r,t,random,stats):
    dirs=list(range(r+1));random.shuffle(dirs);full=dirs[:t];extra=dirs[t:]
    def value(i,x,y):return y if i==r else (x+i*y)%r
    source=[{(i,value(i,x,y)) for i in dirs} for x,y in product(range(r),repeat=2)]
    R=set()
    for i in extra:
        choices=[v for v in range(r) if not any((i,v) in l and len(l&R)>=3 for l in source)]
        if choices:R.add((i,random.choice(choices)))
    assert R
    p=(-1,0);b=random.randint(1,3);c=random.randint(1,8);a=random.randint(1,12);P=t*b
    core={(i,v) for i in full for v in range(r)};allp=core|R|{p}
    lines=[l&(core|R) for l in source]+[{u for u in allp if u[0]==i}|{p} for i in dirs if any(u[0]==i for u in allp)]
    hits=Counter(x for l in lines for x in combinations(sorted(l),2));assert len(hits)==len(allp)*(len(allp)-1)//2 and max(hits.values())==1
    weights={u:(b if u in core else c) for u in core|R};weights[p]=a
    boxes=[];A=matrix(t-1,r);n=a+r*P
    for i in range(1,t):
        lengths=[k+1 for k,num in enumerate(A[i-1]) for _ in range(num)]
        if i==t-1:lengths.remove(t-1);lengths.insert(0,t-1)
        for xx in accumulate(lengths):
            X=xx+(t-1-i)*r
            for Y in range(1,1+i*r):boxes.append((b*X,b*Y,a+b*(t*r-X-Y)))
    served=set();zprev=0;before=[]
    while served!=R:
        def over(q):return sum(q in l and len(l&served)==2 for l in source)
        q=min(R-served,key=lambda u:(over(u),u));z=over(q);s=len(served);assert z>=zprev
        load=[2,0]*z+[1]*(s-2*z)+[0]*(r-s)
        parts=[P+c*v for v in load]+[a];cuts=list(accumulate(parts))[:-1]
        actual=[sum(weights[y] for y in l&(served|core|{p})) for l in lines if q in l];assert sorted(parts)==sorted(actual)
        assert all(0<=d-e<=c for d,e in zip(cuts,before));assert all(any(y<=d<=n-zz for d in cuts) for x,y,zz in boxes)
        before=cuts;zprev=z;boxes=[(x+c,y,zz) for x,y,zz in boxes]+[(c,d,n-d) for d in cuts];n+=c;served.add(q)
    h=shape(n,boxes);assert h==true_h(n,lines,weights)
    stats['matroides']+=1;stats['con_triples']+=any(len(l&R)==3 for l in source);stats['monomios']+=sum(h)

def main():
    random=Random(616);stats=Counter()
    for r in (5,7,11,13,17):
        for t in sorted({2,3,r//2}):
            for j in range(8):test(r,t,random,stats)
    print(dict(stats))
if __name__=='__main__':main()
