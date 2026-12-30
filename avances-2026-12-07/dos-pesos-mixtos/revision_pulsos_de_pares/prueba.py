"""Control de pulsos, cierres y retículo por la vecindad física."""
from collections import Counter


def rect(M,h):
    return [{2*i+1 for i in range(M)}]+[set() for _ in range(h-1)]


def measure(M,rows,c):
    age=[10**8]*(2*M+1)
    hist=[]
    for mask in rows:
        for x in reversed(range(2*M)):
            age[x]=0 if x in mask else 1+min(age[x],age[x+1])
        assert max(age[:-1])<=c
        hist.append(Counter(age[:-1]))
    total=sum(hist,Counter())
    assert total[1]==2*total[0]
    return hist


def tower(M,c,j,sign):
    part=rect(M,2 if sign==1 else c)
    pulses=[]
    for t in range(2*c):
        mask=set()
        for i in range(M):
            h=j-i
            if h<0:
                mark=t%c==0
            elif h==0:
                mark=t in (c-2,c)
            elif sign==1:
                mark=t in (2*c-2*h,2*c-2)
            else:
                mark=t in (c-2*h-2,c) or (h==1 and t==c-2)
            if mark:mask.add(2*i+1)
        pulses.append(mask)
    rows=part+pulses*3+rect(M,2)
    counts=measure(M,rows,c)
    expected=Counter([a+b for _ in range(2*M) for a in range(c) for b in range(2)])
    for a in (0,1):
        for b in (0,1):
            expected[2*j+a+b]+=sign
            expected[a+b]-=sign
    for i in range(3):
        lo=len(part)+2*c*i
        assert sum(counts[lo:lo+2*c],Counter())==expected
    return len(rows)*2*M


def cycle(M,c):
    T=2*c-2
    masks=[]
    odd=set(range(1,2*M,2))
    for t in range(5*T):
        row=set()
        for h in range(M):
            if h==0:
                mark=t%(c-1)==0
            else:
                mark=(t+1-(h-1)*(c-2))%T==0
            if mark:row.add(2*M-1-2*h)
        masks.append(row)
    masks[0]=odd
    masks[2]=masks[2]|masks[1]
    masks[1]=set()
    rows=rect(M,2)+masks+[odd-masks[-1],masks[-1],set()]+rect(M,2)
    hist=measure(M,rows,c)
    expected=Counter([a+b for _ in range(2) for a in range(c-1) for b in range(2)])
    for _ in range(M-1):
        for a in range(c):
            for b in range(2):expected[a+b]+=1 if a<2 else 2
    for i in range(2,5):
        lo=2+i*T
        assert sum(hist[lo:lo+T],Counter())==expected
    return len(rows)*2*M


def pieces(M,c):
    area=0
    def block(w,h,marks,limit):
        nonlocal area
        left=2*M-w
        rows=rect(M,2)
        for y in reversed(range(h)):
            mask={left+x for x,t in marks if y==t}
            if y%2:mask.update(range(1,left,2))
            rows.append(mask)
        rows+=rect(M,2)
        area+=2*M*len(rows)
        hist=sum(measure(M,rows,limit)[2:-2],Counter())
        assert hist[1]==2*hist[0]
        return hist
    marks={(x,y) for x in range(6) for y in range(6)
            if x%3==y%3 and x%3>0}
    assert block(6,6,marks,2)[0]==3*M-1
    marks={(x,y) for y in range(1,8) for x in range(1,8) if x%3==y%3}
    assert block(8,8,marks,2)[0]==4*M+1
    if c>=3:
        marks={(1,1),(4,1),(2,2),(5,3),(1,4),(3,4),(5,5)}
        assert block(6,6,marks,3)[3]==3
        assert block(2,6,{(1,2),(1,5)},3)[3]==2
    for d in range(4,c+1):
        h=d+3*(d%2)
        marks={(1,d-1),(1,h-1)}
        assert block(2,h,marks,d)[d]==1
    for d in range(4,c+1,2):
        if d==4:
            marks={(x,y+a) for a in (0,5) for x,y in [(1,1),(2,2),(1,4),(3,4)]}
            hist=block(4,10,marks,4)
        else:
            marks={(1,y) for y in range(1,d+2,2) if y!=3}
            marks|={(2,3),(3,1),(5,2),(5,d+1)}
            hist=block(6,d+2,marks,d)
        assert hist[d-1]<2*hist[d]
    return area


def main():
    a=Counter()
    for c in range(2,24):
        base=max(4,c+1 if c%2 else c//2+1)
        for M in [base,base+2]:
            a["piezas"]+=pieces(M,c)
            if c%2:
                a["cierres"]+=cycle(M,c)
            for j in range(1,c//2):
                for sign in [-1,1]:
                    a["pulsos"]+=tower(M,c,j,sign)
    for k,v in sorted(a.items()):print("Celdas de",k,v)


if __name__=="__main__":main()
