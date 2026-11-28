"""Búsqueda de cortes sobre subconjuntos para antípodas y dos ciclos distintos."""
from collections import Counter
from random import Random

def verify(cycles,order,guards,w):
    n=len(w);total=0
    assert len(order)==n-2 and set(order)==set(range(n-2))
    for color in (0,1):
        edges=[(cy[i],cy[(i+1)%len(cy)]) for cy in cycles for i in range(color,len(cy),2)]
        states={0}
        for j in range(1,n//2):
            low=sorted(w[i] for i in order[:2*j]);up=sorted([w[i] for i in order[:2*j-1]]+[w[guards[color]]])
            maybe={used|(1<<k) for used in states for k in range(len(edges)) if not used>>k&1}
            states=set()
            for mask in maybe:
                vals=sorted(w[i] for k,e in enumerate(edges) if mask>>k&1 for i in e)
                if all(a<=b<=c for a,b,c in zip(low,vals,up)):states.add(mask)
            assert states;total+=len(states)
    return total

def antipode(n,w):
    r=n//2-1;x=n-2;y=n-1;A=list(range(r));D=list(range(r,n-2));cy=[x,*A,y,*D];bases=[]
    for j in range(r):
        picked=set(A[:j]+D[:j]);star=max(set(A+D)-picked,key=w.__getitem__);bases.append(picked|{star})
    bases.append(set(A+D));seq=[]
    for u,v in zip(bases,bases[1:]):
        seq.extend(sorted(u-set(seq)));seq.append(min(v-u,key=w.__getitem__))
    return verify((cy,),seq,(x,y),w)

def distinct(k,m,w,rng):
    n=k+m;N=n-2;M=n-1;A=list(range(k-1));D=list(range(k-1,n-2))
    lo=hi=rng.randrange(len(A));seq=[A[lo]]
    while len(seq)<len(A):
        if lo and hi+1<len(A):add=sorted((A[lo-1],A[hi+1]),key=w.__getitem__);lo-=1;hi+=1
        elif lo:add=[A[lo-1],A[lo-2]];lo-=2
        else:add=[A[hi+1],A[hi+2]];hi+=2
        seq+=add
    mid=len(D)//2;seq.append(D[mid])
    for j in range(1,mid+1):seq+=sorted((D[mid-j],D[mid+j]),key=w.__getitem__,reverse=True)
    return verify((A+[N],D+[M]),seq,(N,N),w)

def main():
    rng=Random(933);result=Counter()
    for n in (6,10,14,18):
        for _ in range(50):
            w=rng.sample(range(n-2),n-2)+[n-2,n-1]
            result.update(antipodas=1,estados=antipode(n,w))
    for k in range(2,11,2):
        for m in range(2,11,2):
            for _ in range(22):
                n=m+k;w=rng.sample(range(n-2),n-2)+[n-2,n-1]
                result.update(dos_ciclos=1,estados=distinct(k,m,w,rng))
    print(dict(result))
if __name__=='__main__':main()
