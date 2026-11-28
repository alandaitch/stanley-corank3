"""Cuenta distancias en mosaicos sin imponer restricciones a los caminos entre baldosas."""
from collections import Counter
from itertools import accumulate,product
from random import Random
def tile(w,h,typ):
    base={(w-1,y) for y in range(h)}
    if typ=='R':return base
    if typ in ('C','LR','CH'):
        side={(0,y) for y in range(h)}
        rest=tile(w-1,h,{'LR':'R','C':'D','CH':'H'}[typ])
        return side|{(x+1,y) for x,y in rest}
    top={(x,h-1) for x in range(w) if typ!='H' or x>=w//2}
    if typ=='D*':return (top|base)-{(0,h-1),(w-1,0)}
    return top|base
def hist(w,h,m):
    D={};nums=Counter()
    for y in reversed(range(h)):
        for x in reversed(range(w)):
            d=0 if (x,y) in m else 1+min(D.get((x+1,y),10**6),D.get((x,y+1),10**6))
            D[x,y]=d;nums[d]+=1
    return nums
def run():
    r=Random(87);st=Counter()
    for c in range(2,25):
        d=c+1;change=[2*j-c for j in range(d)]
        base=hist(c,c,tile(c,c,'D'))
        for frac in ([1,2] if c%2==0 else [1]):
            seq=['D*']*(c//frac)+(['LR','C'] if frac==1 else ['CH'])
            num=sum((hist(c,c,tile(c,c,typ)) for typ in seq),Counter())
            assert all(frac*(num[j]-len(seq)*base[j])==dlt for j,dlt in enumerate(change))
        for _ in range(9):
            n=r.randint(4,8);lengths=sorted(r.choices([c,d],k=n))
            baseX=[0]+list(accumulate(lengths));E=set();marks=set();expected=Counter()
            complete=[('D','R') if d%2==0 else ('D','R','H')][0]
            for i in range(n):
                for j in range(i+1,n):
                    w=lengths[j];h=lengths[i]
                    typ=r.choice(complete if w==d else ['D','D*','LR','C']+(['CH'] if c%2==0 else []))
                    m=tile(w,h,typ)
                    # Las coordenadas X de cada columna corresponden al sufijo en orden inverso.
                    x0=sum(lengths[j+1:]);y0=baseX[i]
                    E.update((x0+x,y0+y) for x,y in product(range(w),range(h)))
                    marks.update((x0+x,y0+y) for x,y in m);expected.update(hist(w,h,m))
            D={};num=Counter()
            for x,y in sorted(E,key=lambda v:-sum(v)):
                D[x,y]=0 if (x,y) in marks else 1+min(D.get((x+1,y),10**6),D.get((x,y+1),10**6))
                num[D[x,y]]+=1
            assert num==expected,(c,lengths,num-expected,expected-num)
            st['mosaicos']+=1;st['sitios']+=len(E)
    print(dict(st))
if __name__=='__main__':run()
