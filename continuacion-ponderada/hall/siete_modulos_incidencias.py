"""Comprueba el caso restante de siete triples con incidencias y cajas completas."""
from collections import Counter
from itertools import combinations,accumulate
from pathlib import Path
from random import Random
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes

def leer():
    d={}
    for line in Path(__file__).with_name('siete_modulos_liberados.cert').read_text().splitlines():
        head,*ws=line.split(' /');a,b=head.split(' :');ls=tuple(map(int,a.split()[1:]));m,par,h=map(int,b.split())
        d[ls,m,par]=(h,[list(map(int,w.split())) for w in ws])
    return d

def prueba(ls,n,r,reg,D):
    A=set(range(9));F=set(range(9,9+n));U=A|F;T=[];used=set()
    def add(g):
        g=frozenset(g);E=set(combinations(sorted(g),2))
        if E&used:return False
        T.append(g);used.update(E);return True
    for z in ls:assert add(i for i in A if z>>i&1)
    poss=list(combinations(sorted(U),3));r.shuffle(poss)
    for z in poss:
        if (set(z)&F) and r.randrange(3)==0:add(z)
    T+= [frozenset(z) for z in combinations(sorted(U),2) if z not in used]
    w=dict(enumerate(sorted(r.randrange(2,20) for i in range(9))))|{f:1 for f in F}
    pat=sum(1<<i for i in range(6) if any({i,6}<=t and F&t for t in T))
    eta=pat.bit_count();pa=(n-eta)%2;h,words=D[ls,pat,pa];V=[*range(7),h,15-h]
    G=[(i+1,j+1,n-2-i-j) for i in range(n-2) for j in range(n-2-i)]
    alt=[g for g in G if g[2]%2];r.shuffle(alt);gone=set(alt[:sum(len(t)==3 and t<=F for t in T)])
    G=[g for g in G if g not in gone];S=set(F);W=n;ref=0
    for j,q in enumerate(V):
        parts=[t&S for t in T if q in t and t&S]
        if j<6:
            r.shuffle(parts);groups=[sum(w[i] for i in t) for t in parts]
        else:
            heavy={sum(1<<i for i in t&A):sum(w[i] for i in t) for t in parts if t&A}
            unit=Counter(len(t) for t in parts if t<=F)
            opts=words[j-6];groups=[]
            if sum(unit.values()) and unit[1]%2:unit[1]-=1;single=True
            else:single=False
            modules=[(2,)]*unit[2]+[(1,1)]*(unit[1]//2);r.shuffle(modules)
            for z in opts:
                if z==1:assert single;single=False;groups.append(1)
                elif z==2:
                    b=modules.pop();groups.extend(b);ref+=len(b)==2
                else:
                    mask,e=divmod(z,16);width=heavy.pop(mask)
                    assert width==sum(w[i] for i in A if mask>>i&1)+e;groups.append(width)
            assert not heavy and not single
            for b in modules:groups.extend(b)
        assert sum(groups)==W;cuts=list(accumulate(groups))[:-1]
        assert all(any(x<=c<=W-y for c in cuts) for x,y,z in G)
        G=[(x,y,z+w[q]) for x,y,z in G]+[(c,W-c,w[q]) for c in cuts]
        W+=w[q];S.add(q)
    out=volumeboxes(G,W);assert out==ranked(T,w,U)
    reg.update(espacios=1,monomios=sum(out),contaminaciones=eta,dobletes_refinados=ref,cola_larga=n>=12)

def main():
    r=Random(172339);d=leer();ls=sorted({k[0] for k in d});reg=Counter()
    for i in range(180):prueba(r.choice(ls),(0,1,4,7,12,22)[i%6],r,reg,d)
    print(dict(reg))

if __name__=='__main__':main()
