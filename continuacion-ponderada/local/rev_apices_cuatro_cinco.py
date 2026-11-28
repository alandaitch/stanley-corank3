"""Reconstruye ideales por columnas y enumera lápices en espacios efectivos."""
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
from gzip import decompress
from random import Random

def main():
    src=Path(__file__).resolve().parents[1]/'raiz'
    pending={tuple(map(int,s.split()[1:])) for s in (src/'cuatro_cinco_sin_cadenas.dat').read_text().splitlines()}
    found=set();st=Counter()
    for s in decompress((src/'cuatro_ideales_cinco.dat.gz').read_bytes()).decode().splitlines():
        left,right=s.split('|');j,k,K,e,c,*counts=map(int,left.split()[1:]);key=(j,k,K,e,c,*counts)
        assert j==3 and key in pending and key not in found;found.add(key)
        W=K+k;D=W-3
        towers=[[-1]*(D+1) for t in range(D+1)];tops=set()
        for point in right.split():
            x,y,z=map(int,point.split(','))
            assert min(x,y,z)>=0 and x+y+z==D and (x,y,z) not in tops;tops.add((x,y,z))
            for a in range(x+1):
                for b in range(y+1):towers[a][b]=max(towers[a][b],z)
        # Una columna de altura +1 da un intervalo completo de grados.
        diff=[0]*(D+2)
        for a,line in enumerate(towers):
            for b,h in enumerate(line):
                if h>=0:diff[a+b]+=1;diff[a+b+h+1]-=1
        one=0
        for d in range(D+1):
            one+=diff[d];B=lambda n:comb(n+2,2) if n>=0 else 0
            correct=B(d)-B(d-W+K)-sum(q*B(d-W+m) for m,q in enumerate(counts,3))
            assert one==correct;st['monomios']+=one
        st['ideales']+=1;st['apices']+=len(tops)
    assert found==pending
    rng=Random(44871)
    for M in (4,5):
        for _ in range(200):
            n=rng.randrange(17,26);elements=set(range(n));D=set(range(4))
            a=rng.randrange(5);g=rng.randrange(max(0,7-2*a),min(n-8,10)+1)
            principal=set(range(a))|set(range(4,4+g));cls=[principal]
            for t in range(100):
                sizes=(3,3,4,5) if M==5 else (3,3,4)
                line=set(rng.sample(range(n),rng.choice(sizes)))
                if len(line)+len(D&line)<=M and all(len(line&l)<=1 for l in cls):cls.append(line)
            covered={tuple(sorted(pair)) for l in cls for pair in combinations(l,2)}
            cls.extend(set(pair) for pair in combinations(sorted(elements),2) if pair not in covered)
            pure=[L for L in cls if L.isdisjoint(D)];H=max((len(L) for L in pure),default=0)
            outside=(elements-D)-principal;inside=principal-D
            if max((len(q)+len(q&D) for q in cls[1:]),default=0)!=M:continue
            purelinks=sum(len(q)-1 for q in pure if q!=principal)
            crosslimit=0;truecross=0;f=h=0
            for p in D:
                sec=[q for q in cls[1:] if p in q]
                singles=[q-D for q in sec if len(q&D)==1]
                marked=[q for q in sec if len(q&D)>1 and len(q-D)]
                assert all(len(q-D)==1 for q in marked)
                t=len(marked);n_p=sum(map(len,singles))
                ina=p in principal
                assert n_p==(len(outside) if ina else len(elements-D))-t
                assert len(singles)>=max(0,H-t-int(ina and bool(inside)),0 if ina else len(inside)-t)
                f+=sum(len(q)==2 for q in singles);h+=sum(len(q)==3 for q in singles)
                actual=sum(len(q&inside)*len(q&outside) for q in singles)
                if not ina:
                    cap=min(n_p,2*len(inside),2*len(outside))
                    assert actual<=cap;crosslimit+=cap
                else:assert actual==0
                truecross+=actual
            assert len(inside)*len(outside)<=purelinks+min(f+2*h,crosslimit)
            assert truecross<=min(f+2*h,crosslimit)
            st['espacios_efectivos']+=1;st['con_cruces']+=truecross>0;st['segundas_cinco']+=M==5
    print(dict(st))
if __name__=='__main__':main()
