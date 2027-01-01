"""Controles auxiliares de Tres caídas por densidad. Python 3, sin -O."""
from collections import Counter
from itertools import product
from random import Random

def hcat(a,b):
    assert len(a)==len(b)
    return tuple(x+y for x,y in zip(a,b))

def vertical(n):
    return ('0'*n,'1'*n,'2'*n)*2

def options(n):
    a="00000 00111 11222 22210 21021 21002".split()
    b="101000 212111 210222 021210 121021 221002".split()
    c=['10']*3+['00','11','22']
    return [vertical(n),hcat(vertical(n-5),a),hcat(vertical(n-6),b),
            hcat(vertical(n-2),c)]

def age(rows):
    above=[6]*len(rows[0])
    t=Counter()
    for s in rows:
        assert len(s)==len(above)
        right=6
        for i in reversed(range(len(s))):
            z=int(s[i])
            if z: assert z==1+min(above[i],right)
            above[i]=right=z
            t[z]+=1
    return t

def changes():
    choices=[]
    for w in range(6,12):
        for p,dc,dj in zip(options(w),(0,0,1,-2),(0,-1,1,1)):
            a=age(p)
            assert a[2]==2*w+dc and a[1]==2*w+dj
            assert max(p[0])<='1'
            for i,s in enumerate(reversed(p)):
                if i%3==0:
                    assert s[0]!='0'
                else:
                    assert s[-1]<='1'
            choices.append(p)
    n=cells=0
    for r,s in product(choices,repeat=2):
        assert age(hcat(r,s))==age(r)+age(s)
        n+=1
        cells+=6*(len(r[0])+len(s[0]))
    for w in range(6,12):
        for r,s in product(options(w),repeat=2):
            assert age(r+s)==age(r)+age(s)
            n+=1
            cells+=12*w
    print("Pares de ajustes",n,"celdas",cells)

def groups(cuts,delta,mode):
    W=delta+sum(cuts)
    B=max(cuts,default=0)
    K=W-B
    assert K>=1000
    if mode=='A':
        G=cuts.count(1)
        e=int(delta+G==1)
        q=(delta+G-e)%2
        p=(delta+G-e-3*q)//2
        items=[(2,1)]*p+[(3,1)]*q+[(t,0) for t in cuts if t>=2]
    else:
        G=e=p=q=0
        items=[(1,1)]*delta+[(t,0) for t in cuts]
    small=[]
    rest=[]
    large=[]
    for i,(t,gap) in enumerate(items):
        v=(t+(e and i==0),t+(e and i==1),gap,t)
        if t>=6:
            large.append([v])
        else:
            rest.append(v)
            if sum(a[3] for a in rest)>=6:
                small.append(rest)
                rest=[]
    if rest:
        if small: small[-1]+=rest
        else: large[0]=rest+large[0]
    gr=small+large
    runs=[]
    start=0
    for body in gr:
        w=sum(a[0] for a in body)
        b=sum(a[1] for a in body)
        assert w>=6 and b>=6
        inside=0
        v=b
        for x,y,s,_ in body:
            v-=y
            inside+=x*(v+y*s)
        runs.append((w,b,inside))
        start+=w
    assert start==W and sum(b for w,b,c in runs)==W
    inner=sum(c for w,b,c in runs)
    assert inner<=16*(K+5)+6*(K+1)
    upper=board=0
    last=W
    height=W
    blocks=0
    for j,(w,b,c) in enumerate(runs[:-1]):
        height-=b
        bnext,within=runs[j+1][1:]
        r=max(6,bnext if within else 0)
        h=r+(height-r)%12
        assert 6<=h<=27 and h<=height
        free=height-h
        assert free<=last and free%12==0
        if within: assert free<=height-bnext
        last=free
        board+=height*w
        upper+=h*w
        blocks+=(free//12)*(w//6)
    assert inner+upper<=50*K
    area=W*(W+1)//2-sum(t*(t+1)//2 for t in cuts)+G+p+3*q
    assert board+inner==area and 72*blocks<=board-upper<=132*blocks
    return blocks

def boards():
    r=Random(314159)
    n=blocks=0
    for j in range(500):
        s=r.choice([1,2,3,4,5,6,12,36,50,123,999])
        cuts=[r.randint(1,s) for _ in range((3000+s)//s)]
        if j%4==0: cuts=[r.randint(6,max(6,s)) for _ in cuts]+[5]
        if j%7==0: cuts.append(10**8)
        d=j%5
        if j%11==0: cuts=[];d+=1100
        if sum(cuts)+d-max(cuts,default=0)<1000:d+=1000
        cuts.sort()
        for mode in ('A','B'):
            blocks+=groups(cuts,d,mode)
            n+=1
    print("Agrupamientos",n,"bloques contados",blocks)

def margins():
    for K in list(range(1000,5000))+[10**j for j in range(4,40)]:
        assert 43*(K+5)+6*(K+1)<=50*K
        assert 6*5000*K-60*K-4>=132*225*K
        assert 10*K+12+9*132+50*K<=62*K
        assert 10*K+4+4*132+100*K<=6*20*K
        assert K+1+529<2*K and 62*K+4*529+30<=65*K
        assert 24*K-15>17*K
        assert 60*K+1+4*132+21*132<=64*K
        assert 3*(60*K+25*132)+64*K<=3*100*K
        assert 2*74936*K>132*1000*K
    assert 2200000000*2>(35000+5)*120000
    print("Valores de K para los costes",4036)

changes()
boards()
margins()
