"""Pulsos por filas, control independiente. Python 3.10 o posterior."""
from collections import Counter
from random import Random


def pulse(k,c,d,j,plus=True):
    for y in range(c+d):
        row=[int(y in (0,c))]*k
        row[j]=int(y in (c-1,c))
        for x in range(j):
            i=j-x
            row[x]=int(y in (c+d-i,c+d-1) if plus else
                       (y in (c-i-1,c) or (i==1 and y==c-1)))
        yield row


def measure(prev,row):
    right=10**8
    ages=[]
    for top,bit in zip(reversed(prev),reversed(row)):
        right=0 if bit else 1+min(right,top)
        ages.append(right)
    return ages[::-1]


def pet2():
    cnt=area=0
    rng=Random(33619)
    for k in range(3,15):
        for c in range(2,15):
            for d in range(2,15):
                for j in range(1,min(k-2,c-1,d-1)+1):
                    for plus in [True,False]:
                        prev=[rng.randrange(0,20) for _ in range(k)]
                        prev[:j]=[0 if plus else j+rng.randrange(8) for _ in range(j)]
                        hist=Counter()
                        for row in pulse(k,c,d,j,plus):
                            prev=measure(prev,row)
                            hist.update(prev)
                        expect=Counter(range(c))+Counter(range(d))
                        for age in expect:
                            expect[age]*=k
                        expect[0]+=-1 if plus else 1
                        expect[j]+=1 if plus else -1
                        assert hist==expect
                        cnt+=1
                        area+=sum(hist.values())
    print("PET2 casos",cnt,"área",area)


def target(blocks):
    # Suma de productos de intervalos tras retirar puntos sucesivos.
    ans=Counter()
    for line,count in blocks.items():
        w=0
        for a in line:
            for j in range(a):
                for h in range(w):
                    ans[j+h]+=count
            w+=a
    return ans


def pet1(b,s,mode):
    """A cada centro asignamos una recta excepcional y parejas sueltas."""
    e,k=len(b),sum(b)
    incidence=[(1+k,[0,1])]
    if e>=4:
        incidence.append((2,[1,2,3]))
    groups=[]
    used=set()
    for u,t in incidence:
        groups.append((u,[tuple(b[i] for i in t)]+[(b[i],) for i in range(e) if i not in t]))
        used.update((i,h) for i in t for h in t if i<h)
    free=[(b[i],b[h]) for i in range(e) for h in range(i+1,e) if (i,h) not in used]
    def simple(u,n):
        for z in b:
            blocks[(u,z)]+=n
    blocks=Counter(free)
    for u,parts in groups:
        for t in parts:
            blocks[(u,)+t]+=1
    spare=[k+3,1,2]
    for u in spare:
        simple(u,1)
    if mode=='A':
        rest=[k+i for i in range(4*k*k)]
        for u in rest:
            simple(u,1)
        extra=Counter(free)
        for u,parts in groups:
            extra.update(parts)
        desired=target(extra)
        pulses=sorted([j for j in desired.elements() if j],reverse=True)
    else:
        r=4*k**4
        tail=[]
        if mode=='B':
            simple(1,k*r)
            tail=list(b)
            tail.remove(s)
        else:
            simple(s,r)
        h,f=divmod(r*s-k*(len(groups)+len(free))-1,s)
        f+=1
        pulses=[]
        for j in reversed(range(1,s)):
            diff=k*(r-h)-sum(max(z-j-1,0) for z in b)*len(groups)
            diff-=sum(max(z-j-1,0) for t in free for z in t)
            assert diff>=0
            pulses+=[j]*diff
        assert 2*len(pulses)<h
    wanted=target(blocks)
    hist=Counter({0:sum(z*w for i,z in enumerate(b) for w in b[:i])})
    prev=[0]*(k-b[-1])+[10**8]*b[-1]
    def add(row):
        nonlocal prev
        prev=measure(prev,row)
        hist.update(prev)
    def ordinary(height,bars=None):
        marks=[0]*k
        cut=0
        for t in bars or [1]*k:
            cut+=t
            marks[cut-1]=1
        add(marks)
        for _ in range(height-1):
            add([0]*k)
    if mode=='A':
        for j in pulses:
            for row in pulse(k,rest.pop(),rest.pop(),j):
                add(row)
        for u,parts in groups:
            ordinary(rest.pop())
            ordinary(u,[sum(t) for t in parts])
        for u in rest+spare:
            ordinary(u)
    else:
        for u,parts in groups+[(0,[t]) for t in free]:
            for y in reversed(range(u+k)):
                row=[]
                for t in parts:
                    w=sum(t)
                    row.extend(int(x+y>=w+u-2) for x in range(w))
                add([1]*(k-len(row))+row)
        for _ in range(f):
            add([1]*k)
        for j in pulses:
            for row in pulse(k,s,s,j):
                add(row)
        for _ in range(h-2*len(pulses)):
            ordinary(s)
        for u in spare:
            ordinary(u,b)
        for u in tail:
            for _ in range(r):
                ordinary(u)
    assert hist==wanted
    return len(pulses),sum(hist.values())


def main():
    pet2()
    tests=[]
    for k in range(2,8):
        tests.append(pet1([1]*k,None,'A'))
        for s in range(1,k-1):
            tests.append(pet1([1]*k,s,'C'))
    for b in [[1,1],[1,2],[4,1],[2,1,2],[1,3,2],[1,1,4,1],[2,2,1,2]]:
        tests.append(pet1(b,max(b),'B'))
    print("PET1 casos",len(tests),"pulsos",sum(x for x,y in tests),"área",sum(y for x,y in tests))


if __name__=='__main__':
    main()
