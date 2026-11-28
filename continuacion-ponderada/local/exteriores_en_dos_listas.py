"""Two lists of refinements for a line with arbitrary weights and k equal points outside."""
from collections import Counter
from functools import cache
from itertools import combinations,permutations,accumulate
from math import comb
from sys import argv

@cache
def partitions(n,upper):
    if n==0:return ((),)
    return tuple((j,)+a for j in range(1,min(n,upper)+1) for a in partitions(n-j,j))
@cache
def splits(finer,coarse):
    if not coarse:return not finer
    if len(finer)<len(coarse):return False
    u=coarse[0]
    for mask in range(1,1<<len(finer)):
        if sum(x for i,x in enumerate(finer) if mask>>i&1)==u:
            rem=tuple(x for i,x in enumerate(finer) if not(mask>>i&1))
            if splits(rem,coarse[1:]):return True
    return False
@cache
def cuts(shape):
    return tuple(sorted(set(tuple(accumulate(perm))[:-1] for perm in permutations(shape))))

def hilbert(k,lines):
    num=[0]*(k-2);num[0]=1
    for L in lines:
        if k-L<=k-3:num[k-L]-=1
    for _ in range(3):num=list(accumulate(num))
    return tuple(num)

@cache
def data(k):
    return [tuple((i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)) for d in range(k-2)]

@cache
def cut_wall(k,shape,axis):
    result={}
    for K in cuts(shape):
        alive=0
        for i,m in enumerate(data(k)[-1]):
            x,y,z=[v+1 for v in m]
            bound=x if axis==0 else y
            if any(z<=c<=k-bound for c in K):alive|=1<<i
        result[alive]=K
    return result

@cache
def restrictions(k,shape,axis):return tuple(cut_wall(k,shape,axis))

@cache
def store_ideal(k,H,allowed):
    D=k-3;levels=data(k);N=H[-1];possible=[i for i in range(len(levels[D])) if allowed>>i&1]
    for indices in combinations(possible,N):
        use=sum(1<<i for i in indices)
        layer=use
        for d in range(D,0,-1):
            shadow=0
            for i in range(len(levels[d])):
                if not(layer>>i&1):continue
                for j,parent in enumerate(levels[d-1]):
                    if all(a<=b for a,b in zip(parent,levels[d][i])):shadow|=1<<j
            layer=shadow
            if shadow.bit_count()!=H[d-1]:break
        else:return use
    return 0

@cache
def certify(k,H,head1,head2):
    S=() if not head1 else restrictions(k,head1,0)
    T=() if not head2 else restrictions(k,head2,1)
    full=(1<<len(data(k)[-1]))-1
    for a in S or (full,):
        for b in T or (full,):
            if store_ideal(k,H,a&b):return True
    return False

def search(k,lines,types):
    H=hilbert(k,lines);types=sorted(types,key=len);gaps=set()
    def visit(i,A,B):
        if i>=len(types):
            if certify(k,H,A[0] if A else (),B[0] if B else ()):return A,B
            return None
        c=types[i]
        if not A or splits(c,A[-1]):
            path=visit(i+1,A+[c],B)
            if path is not None:return path
        if A and (not B or splits(c,B[-1])):
            path=visit(i+1,A,B+[c])
            if path is not None:return path
        return None
    return visit(0,[],[])

def profiles(k):
    # Cota de cada exterior respecto de una recta máxima. Las particiones son virtuales.
    P=comb(k,2)
    def rec(prefix,maxi,remaining):
        K=prefix[0] if prefix else 0
        if not K or sum(comb(j-1,2) for j in prefix[1:])<=comb(k-K,2):
            yield (*prefix,*([2]*remaining))
        else:return
        for z in range(3,min(maxi,k-1)+1):
            cost=comb(z,2)
            if cost<=remaining and (not K or z+K<=k+1):
                yield from rec(prefix+[z],z,remaining-cost)
    return rec([],k,P)

def main(k):
    counts=Counter();res=[]
    alltypes=partitions(k,k-1);pieces=[Counter(x for x in shape if x>=2) for shape in alltypes]
    for lines in profiles(k):
        inventory=Counter(lines);seen=set()
        def subsets(start,left,current):
            extended=False
            for j in range(start,len(alltypes)):
                transverse=all(z<=len(alltypes[j]) or times<=pieces[j][z] for z,times in inventory.items())
                if transverse and not(pieces[j]-left):
                    extended=True
                    yield from subsets(j+1,left-pieces[j],current+(j,))
            if not extended:yield current
        subs=sorted({frozenset(cs) for cs in subsets(0,inventory,())},key=lambda c:-len(c))
        maxima=[]
        for cs in subs:
            if any(cs<=t for t in maxima):continue
            maxima.append(cs);types=tuple(alltypes[j] for j in sorted(cs))
            result=search(k,lines,types) is not None;counts[result]+=1
            if not result:res.append((tuple(j for j in lines if j>=3),types))
    print('Exteriores',k,'perfiles máximos por inventario',dict(counts),'residuos',res[:12],flush=True)
if __name__=='__main__':
    for k in map(int,argv[1:]):main(k)
