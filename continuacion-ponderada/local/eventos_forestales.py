"""Construcción por columnas cuando cada extremo derecho participa en un solo evento."""
from itertools import combinations
from random import Random
from ancla_doble_siempre import validate
from anclas_por_columnas import realize
def blocks_in_row(n,B):
    return {(i,j):s for s,b in enumerate(B) for i,j in b}
def construct(n,B):
    hist=blocks_in_row(n,B);H=set();N=len(B);a=[0]*n
    mandatory=[[0]*n for _ in range(N+1)]
    for k in range(1,n):
        vs=[i for i in range(k) if (i,k) in hist]
        if not vs:continue
        assert len(vs)==1
        v=vs[0];s=hist[v,k]
        for t in range(s+1,N+1):mandatory[t][v]+=1
        def interval(i):
            d=[u[i]-u[i+1] for u in mandatory]
            return -min(d),1-max(d)
        L=R=0
        if v>0:
            l,h=interval(v-1); old=a[v-1]-a[v]
            if l>h:return None
            L=max(0,l-old);assert L<=1 and l<=old+L<=h
        if v<k-1:
            l,h=interval(v); old=a[v]-a[v+1]
            if l>h:return None
            R=max(0,old-h);assert R<=1 and l<=old-R<=h
        elif interval(v)[1]<0:return None
        for i in range(k):
            if (i<v and L) or (i>v and R):
                a[i]+=1;H.add((i,k))
    ret=realize(n,H)+list(B)+list(reversed(realize(n,set(combinations(range(n),2))-H-set(hist))))
    validate(range(n),ret)
    return ret
if __name__=='__main__':
    rng=Random(18475);cnt=0;maxb=0
    for n in range(8,41):
        for step in range(6):
            seq=list(range(n));rng.shuffle(seq);k=rng.randrange(4,n//2+1)
            edges=[tuple(sorted((seq[2*i],seq[2*i+1]))) for i in range(k)]
            blocks=[]
            while edges:
                b=2 if len(edges)==4 else rng.randrange(2,min(5,len(edges))+1)
                if len(edges)-b==1:b+=1
                blocks.append(tuple(edges[:b]));del edges[:b]
            assert construct(n,blocks) is not None;cnt+=1;maxb=max(maxb,len(blocks))
    print('Emparejamientos divididos en bloques',cnt,'máximo de bloques',maxb,'máximo exterior',n)
