"""Revisa las pilas exactas para todas las dos multiplicidades del plano cuaternario."""
from itertools import product
from fractions import Fraction
from pathlib import Path
from json import loads

mult=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
gr=range(4);P=sorted(v for v in product(gr,repeat=3) if next((x for x in v if x),0)==1)
card=lambda seq:sum(1<<i for i in seq)
L={card(i for i,p in enumerate(P) if (mult[u][p[0]]^mult[v][p[1]]^mult[t][p[2]])==0) for u,v,t in P}
data=loads((Path(__file__).resolve().parents[1]/'local'/'pg_cuaternario_binario_certificados.json').read_text())
def norm(t):
    u=next(x for x in t if x);return tuple(mult[mult[u][u]][y] for y in t)

def orbitar():
    gs=[];Q=list(map(int,data))
    for g in (lambda x,y,z:(z,x,y),lambda x,y,z:(x,z,y),lambda x,y,z:(x^mult[2][y],y,z),
              lambda x,y,z:(x,mult[2][y],z),lambda x,y,z:(mult[x][x],mult[y][y],mult[z][z])):
        perm=[P.index(norm(g(*p))) for p in P]
        assert {card(perm[i] for i in range(21) if m>>i&1) for m in L}==L
        gs.append([[card(perm[7*j+i] for i in range(7) if m>>i&1) for m in range(128)] for j in range(3)])
    vis=bytearray(1<<21);total=0
    for h in Q:
        t=[h]
        if vis[h]:continue
        vis[h]=1;total+=1
        for a in t:
            s0=a&127;s1=(a>>7)&127;s2=a>>14
            for b,c,d in gs:
                z=b[s0]+c[s1]+d[s2]
                if not vis[z]:t.append(z);vis[z]=1;total+=1
    return total


def encode(H,stack):
    R=(1<<21)-1;ant=None;st=[]
    def wt(bit):return ((bit&H).bit_count(),(bit&~H).bit_count())
    for i,seq in stack:
        assert R>>i&1;R^=1<<i
        assert set(seq)=={B&R for B in L if B>>i&1 and B&R}
        cuts=[];c=0
        for g in seq[:-1]:
            c|=g;cuts.append(wt(c))
        if ant is not None:
            h,u=wt(1<<i)
            for ch,cu in cuts:
                st.append([(a-ch,b-cu,ch+h-a,cu+u-b) for a,b in ant])
        ant=cuts
    assert any(R&~B==0 for B in L)
    return st


def vale(st,r):
    d=r.denominator;n=r.numerator
    return all(any(a*n+b*d>=0 and c*n+j*d>=0 for a,b,c,j in cho) for cho in st)
if __name__=='__main__':
    tot=orbitar();assert tot==2**21
    rep=0;cap=0
    for sh,ss in data.items():
        H=int(sh);v=[encode(H,s) for s in ss];h=H.bit_count()
        roots=sorted({Fraction(1)}|{Fraction(j,i) for i in range(1,h+1) for j in range(i,22-h)})
        test=roots+[Fraction(a.numerator+b.numerator,a.denominator+b.denominator) for a,b in zip(roots,roots[1:])]+[roots[-1]*2]
        for r in test:assert any(vale(s,r) for s in v)
        rep+=1;cap+=len(roots)
    print('rotulaciones',tot,'representantes',rep,'cámaras',cap,'extremos y representantes evaluados',2*cap)
