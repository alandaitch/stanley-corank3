"""Audita los certificados de dos multiplicidades usando todas las matrices proyectivas."""
from itertools import product,accumulate
from fractions import Fraction
from json import loads
from pathlib import Path
from rev_pg_bandas import proj

P=sorted(v for v in product(range(3), repeat=3) if next((x for x in v if x),0)==1)
ls=proj()
M=(1<<13)-1
car=lambda v:sum(1<<k for k in v)
fich={car(L) for L in ls}
Q=loads((Path(__file__).resolve().parents[1]/'local'/'pg_ternario_binario_certificados.json').read_text())
reps=list(map(int,Q))


def normal(v):
    t=next(x for x in v if x)
    return tuple(x*t%3 for x in v)


def orbita():
    pts=set(product(range(3),repeat=3))-{(0,0,0)}
    cub=set();permut=set()
    for v in P:
        for w in pts:
            if normal(w)==v:continue
            plano={tuple((i*x+j*y)%3 for x,y in zip(v,w)) for i in range(3) for j in range(3)}
            for u in pts-plano:
                A=(v,w,u)
                indice=tuple(P.index(normal(tuple(sum(x*y for x,y in zip(p,c))%3 for c in A))) for p in P)
                permut.add(indice)
    for g in permut:
        assert {car(g[i] for i in L) for L in ls}==fich
        for mask in reps:
            cub.add(sum(1<<j for i,j in enumerate(g) if mask>>i&1))
    assert len(cub)==8192
    return len(permut)


def check(H,r,wit):
    vs=[r.numerator if H>>i&1 else r.denominator for i in range(13)]
    old=M;last=[]
    for i,rows in wit:
        assert old>>i&1
        old^=1<<i
        assert set(rows)=={old&F for F in fich if F>>i&1 and old&F}
        begins=list(accumulate(sum(vs[j] for j in range(13) if row>>j&1) for row in rows))[:-1]
        if last and any(all(not(u<=v<=u+vs[i]) for v in last) for u in begins):return False
        last=begins
    assert any((old&F)==old for F in fich)
    return True


if __name__=='__main__':
    n=orbita()
    crit=sorted({Fraction(b,a) for a in range(1,14) for b in range(a,14)})
    mid=[Fraction(a.numerator+b.numerator,a.denominator+b.denominator) for a,b in zip(crit,crit[1:])]
    samples=crit+mid+[2*crit[-1]]
    for h in reps:
        for r in samples:assert any(check(h,r,W) for W in Q[str(h)])
    print('automorfismos distintos',n,'rotulaciones',8192,'representantes',len(reps),'razones por representante',len(samples),'certificaciones',len(reps)*len(samples))
