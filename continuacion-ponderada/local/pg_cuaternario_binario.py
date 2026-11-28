"""Extiende la certificación por intervalos al plano desarguesiano de orden cuatro."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import pg_ternario_binario as engine

def mul(a,b):
    v=0
    while b:
        if b&1:v^=a
        a*=2
        if a&4:a^=7
        b//=2
    return v

def normalize(v):
    h=next(i for i in v if i)
    inv=mul(h,h)
    return tuple(mul(inv,x) for x in v)

P=sorted({normalize(x) for x in product(range(4),repeat=3) if any(x)})
L=[sum(1<<i for i,v in enumerate(P) if not (mul(v[0],u[0])^mul(v[1],u[1])^mul(v[2],u[2]))) for u in P]
actions=[lambda x,y,z:(x,y^x,z),lambda x,y,z:(z,x,y),lambda x,y,z:(y,x,z),
         lambda x,y,z:(mul(x,2),y,z),lambda x,y,z:(mul(x,x),mul(y,y),mul(z,z))]
pm=[[P.index(normalize(f(*v))) for v in P] for f in actions]
assert len(P)==len(L)==21 and all(l.bit_count()==5 for l in L)
assert all({engine.apply(l,g) for l in L}==set(L) for g in pm)
ALL=(1<<len(P))-1
engine.P=P;engine.L=L;engine.ALL=ALL

def lookup_orbits():
    tables=[]
    for g in pm:
        tables.append([[sum(1<<g[7*b+i] for i in range(7) if x>>i&1) for x in range(128)] for b in range(3)])
    covered=bytearray(ALL+1)
    for h in range(ALL+1):
        if covered[h]:continue
        seed=[h];covered[h]=1;t=0
        while seed:
            x=seed.pop();t+=1
            a=x&127;b=x>>7&127;c=x>>14
            for A,B,C in tables:
                y=A[a]|B[b]|C[c]
                if not covered[y]:covered[y]=1;seed.append(y)
        yield h,t

def main():
    result={};nm=nc=ns=0
    for H,m in lookup_orbits():
        h=H.bit_count();u=21-h
        critical=sorted({Fraction(1)}|{Fraction(j,i) for i in range(1,h+1) for j in range(i,u+1)})
        checks=[(a+b)/2 for a,b in zip(critical,critical[1:])]+[critical[-1]+1]
        wits=[];total=0
        for r in checks:
            if any(engine.valid(H,r,w) for w in wits):continue
            w,states=engine.build(H,r);assert engine.valid(H,r,w)
            total+=states;wits.append(w)
        assert all(any(engine.valid(H,r,w) for w in wits) for r in critical)
        result[H]=wits
        nm+=m;nc+=len(checks);ns+=total
        print('orbita',H,'tam',m,'intervalos',len(checks),'pilas',len(wits),'estados',total,flush=True)
    assert nm==1<<21
    print('rotulaciones',nm,'orbitas',len(result),'intervalos',nc,'estados',ns,flush=True)
    Path(__file__).with_name('pg_cuaternario_binario_certificados.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
if __name__=='__main__':main()
