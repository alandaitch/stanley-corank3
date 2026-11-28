"""Comprueba la identidad por relajación de rectas, con o sin clases paralelas."""
from itertools import combinations
from random import Random
from nbc import href,gamma


def anexar(dest,src,off):
    for i,z in enumerate(src): dest[off+i]+=z


def main():
    rng=Random(29126)
    checks=0
    for m in range(4,15):
        for _ in range(20):
            w=[rng.randint(1,5) for p in range(m)]
            disponibles=set(combinations(range(m),2))
            lines=[]
            for _ in range(80):
                b=set(rng.sample(range(m),rng.randint(3,min(m-1,6))))
                pares=set(combinations(sorted(b),2))
                if pares<=disponibles: lines.append(b); disponibles-=pares
            val=href(lines,w)
            for b in lines:
                sub=[w[p] for p in sorted(b)]
                anexar(val,href([],sub),sum(w)-sum(sub))
            assert val==href([],w)
            checks+=1
    print('identidades con control por numeradores de flats:',checks)
    L=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
    w=[2**i for i in range(7)]
    got=gamma(list(range(7)),L,w); ref=href(L,w)
    i=next(i for i,(a,b) in enumerate(zip(got,ref)) if a!=b)
    print('Fano, orden natural, primera diferencia:',i,got[i],ref[i], 'tipos:',got[-1],ref[-1])
if __name__=='__main__':main()
