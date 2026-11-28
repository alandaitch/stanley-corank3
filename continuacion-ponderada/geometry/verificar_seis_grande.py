"""Verificación exacta de polígonos por barrido. Sólo biblioteca estándar."""
from fractions import Fraction as F
from itertools import combinations
from functools import cache
from pathlib import Path

@cache
def pulse(word,j):
    P=len(word);assert P>0 and word[0]=='0' and all(b=='0' or int(b)==int(a)+1 for a,b in zip(word,word[1:]))
    assert set(word)<=set('01234')
    h=word.count(str(j))
    def V(n):
        return P*P*sum(n-1-i for i in range(n-1) if int(word[i%P])==j)-P*h*(n*(n-1)//2)
    D=[V(i)-F(i*V(P),P) for i in range(P)]
    assert all(V(i+P)-V(i)==V(P) for i in range(2*P))
    return tuple(D),P,h

def cap(word,W,tail,j):
    D,P,h=pulse(word,j)
    if not tail:
        delta=max(D[g%P]/g+(D[g%P]-D[W%P])/(W-g) for g in range(1,W-4))
    else:
        M=max(D);A=max(D[g%P]/g for g in range(1,P+1));E=max((D[r]-D[(r+gap)%P])/gap for r in range(P) for gap in range(5,P+5))
        delta=max(A+2*(M-min(D))/W,E+2*M/W)
    return F(h,P)-2*delta/(P**2*W)

def strip(spec):
    mode,*words=spec;tail=mode[0]=='T';W=int(mode[1:] if tail else mode)
    qs=[];lines={(0,F(0)),(1,F(0))};absc={F(0),F(1)}
    for w in words:
        a,b,c,d=[cap(w,W,tail,j) for j in range(1,5)]
        L=10-30*a;G=30*b-5;H=30*c;M=15*d
        qs.append((L,G,H,M));lines.update([(-1,L),(-3,H),(0,M)])
        if 0<G<1:absc.add(G)
    for (i,a),(j,b) in combinations(lines,2):
        if i==j:continue
        t=(b-a)/(i-j)
        if 0<t<1:absc.add(t)
    cuts=sorted(absc)
    for left,right in zip(cuts,cuts[1:]):
        v=(left+right)/2
        ranges=sorted((max(0,L-v),min(v,H-3*v,M)) for L,G,H,M in qs if v<=G)
        reach=0
        for u,z in ranges:
            if u<=z:
                assert u<=reach or reach==v,(mode,v,reach,u)
                if u<=reach:reach=max(reach,z)
        assert reach==v,(mode,v,reach)
    return len(cuts)-1,len(words)
if __name__=='__main__':
    tags=[];n=t=0
    for row in Path(__file__).with_name('seis_cubiertas.cert').read_text().splitlines():
        spec=row.split();tags.append(spec[0]);d,w=strip(spec);n+=d;t+=w
    assert len(set(tags))==58 and set(tags)=={str(x) for x in range(43,100)}|{'T100'}
    print('dominios cubiertos',len(tags),'palabras con repetición',t,'franjas racionales',n)
