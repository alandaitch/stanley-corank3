"""Control de ventanas tras insertar masas libres en un corte, incluso en ambos bordes."""
from itertools import accumulate
from random import Random
from collections import Counter

def cuts(g):
    return list(accumulate(g))[:-1]
def profiles(v):
    P=cuts(v);R=cuts(v[::-1]);W=sum(v)
    return [list(zip(P,P[1:])),[(x,x+v[-1]) for x in P[:-1]],[(x,x+v[0]) for x in R[:-1]]]
def ok(seq,rows):
    return all(all(any(a<=c<=b for c in cuts(g)) for a,b in W) for g,W in zip(rows,profiles(seq)))
def certify(seq,rows,k,ac,new,st):
    P=cuts(seq);V=sum(seq);s=P[k-1];a,b,c=rows;M=seq[-1];N=seq[0]
    def splice(parts,where,ins):
        ix=list(accumulate(parts)).index(where)+1
        return parts[:ix]+ins+parts[ix:]
    # Se permite provisionalmente el extremo total; el corte nuevo sigue siendo propio.
    atb=next(z for z in accumulate(b) if s<=z<=s+M)
    atc=next(z for z in accumulate(c) if V-s<=z<=V-s+N)
    ex=[splice(a,ac,new),splice(b,atb,new),splice(c,atc,new[::-1])]
    assert ok(seq[:k]+new+seq[k:],ex)
    st['ensayos']+=1;st['exactos']+=ac==s;st['extremo usado']+=atb==V or atc==V;st['puntos agregados']+=len(new)
def parts(v,R):
    g=[];p=list(v)
    while p:
        n=R.choice((1,2));g.append(sum(p[:n]));del p[:n]
    return g
def main():
    R=Random(567);st=Counter()
    # Se permiten paredes no alineadas con el núcleo original.
    for _ in range(2500):
        n=R.randrange(3,21);seq=R.choices(range(1,15),k=n)
        a=parts(seq,R);b=parts(seq,R);c=parts(seq[::-1],R)
        if R.randrange(3)==0:R.shuffle(a)
        if R.randrange(2):R.shuffle(b)
        if R.randrange(2):R.shuffle(c)
        rows=[a,b,c]
        if not ok(seq,rows):continue
        P=cuts(seq);C=cuts(a)
        for k,x in enumerate(P,1):
            low,high=P[k-2] if k>1 else 0,P[k] if k<len(P) else sum(seq)
            near=min((z for z in C if low<=z<=high),key=lambda z:abs(z-x))
            eps=max(1,abs(near-x));new=R.choices(range(eps,eps+20),k=R.randint(1,10))
            certify(seq,rows,k,near,new,st)
    seq=[1,3,8,32];rows=[[3,8,33],seq,seq[::-1]]
    assert ok(seq,rows) and not set(cuts(seq))&set(cuts(rows[0]))
    certify(seq,rows,2,3,[1,7,44,119],st)
    print(dict(st))
if __name__=='__main__':main()
