"""Arma el núcleo transversal y las siete filas con dos puntos fijos en extremos."""
from pathlib import Path
from itertools import accumulate,combinations
from collections import Counter,defaultdict
from random import Random
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes
from rev_fano_fondo import variantes

def carga():
    root=Path(__file__).parent;d=defaultdict(list);pat=None
    for r in (root/'fano_dos_anclas.cert').read_text().splitlines():
        h,*rows=r.split(' / ');ll,pat=h.split(' : ')
        d[tuple(map(int,ll.split())),int(pat)].append([list(map(int,row.split())) for row in rows])
    for r in (root/'fano_dos_anclas_parches.cert').read_text().splitlines():
        if r.startswith('Firma '): _,pat,*li=r.split();key=tuple(map(int,li)),int(pat)
        elif '/' in r:d[key].append([list(map(int,z.split())) for z in r.split(' / ')])
    return d

def caso(T,n,r,st,D):
    x=7;y=8;A=set(range(7));F=set(range(9,9+n));U=A|{x,y}|F
    L=[];taken=set()
    def app(P):
        ps=set(combinations(sorted(P),2))
        if ps & taken:return False
        L.append(frozenset(P));taken.update(ps);return True
    for t in T:assert app(t)
    ids=[*A,x,y]
    for p,q in combinations(ids,2):
        if (p,q) in taken or not F or r.randrange(4)==0:continue
        opt=[b for b in F if (p,b) not in taken and (q,b) not in taken]
        if opt:assert app((p,q,r.choice(opt)))
    for p in ids:
        cand=list(combinations(sorted(F),2));r.shuffle(cand)
        for z in cand:
            if r.randrange(4)==0:app([p,*z])
    cand=list(combinations(sorted(F),3));r.shuffle(cand)
    for t in cand:
        if r.randrange(3)==0:app(t)
    L+=[frozenset(g) for g in combinations(sorted(U),2) if g not in taken]
    w=dict(enumerate(sorted(r.randrange(2,20) for q in A)))|{x:r.randrange(2,30),y:r.randrange(2,30)}|{b:1 for b in F}
    G=[]
    if len(F)>=3 and not any(F<=l for l in L):
        G=[(i+1,j+1,n-2-i-j) for i in range(n-2) for j in range(n-2-i)]
        high=[e for e in G if e[2]%2];r.shuffle(high)
        tos=set(high[:sum(l<=F and len(l)==3 for l in L)]);G=[z for z in G if z not in tos]
    S=set(F);W=n
    def plan(v):
        return [l&S for l in L if v in l and l&S]
    for p in [x,y]:
        groups=plan(p)
        groups.sort(key=lambda g:x not in g)
        parts=[sum(w[i] for i in g) for g in groups];cs=list(accumulate(parts))[:-1]
        if p==x:
            assert all(any(j<=c<=W-k for c in cs) for i,j,k in G)
            G=[(i+w[x],j,k) for i,j,k in G]+[(w[x],c,W-c) for c in cs]
        else:
            assert all(any(i<=c<=W-j for c in cs) for i,j,k in G)
            G=[(i,j,k+w[y]) for i,j,k in G]+[(c,W-c,w[y]) for c in cs]
        S.add(p);W+=w[p]
    assert all(i<=w[x]+n-1 and k<=w[y]+n-1 for i,j,k in G)
    pat=sum(1<<p for p in A if any({p,x}<=l and l&F for l in L))
    sig=tuple(sum(1<<i for i in t) for t in T)
    def peso(mask):return sum(w[i] for i in A if mask>>i&1)
    def comprobar(path):
        prev=[];u=0
        for q,*word in path:
            row=[peso(v)+((pat>>q)&1) for v in word]
            if not all(any(c<=d<=c+u for d in row) for c in prev):return False
            u=w[q];prev=row
        return True
    path=next(z for z in D[sig,pat] if comprobar(z))
    for p,*words in path:
        groups=plan(p);xg=next(g for g in groups if x in g);yg=next(g for g in groups if y in g)
        assert xg!=yg
        tgs={sum(1<<j for j in g&A):g for g in groups if g&A};mid=[len(g) for g in groups if g<=F];r.shuffle(mid)
        parts=[sum(w[v] for v in xg)]+[sum(w[v] for v in tgs[a^b]) for a,b in zip(words,words[1:])]+mid+[sum(w[v] for v in yg)]
        assert sum(parts)==W
        cs=list(accumulate(parts))[:-1]
        assert all(any(i<=c<=W-k for c in cs) for i,j,k in G)
        G=[(i,j+w[p],k) for i,j,k in G]+[(c,w[p],W-c) for c in cs]
        W+=w[p];S.add(p)
    got=volumeboxes(G,W);assert got==ranked(L,w,U)
    st.update(espacios=1,monomios=sum(got),fondo_hasta_dos=n<=2,firmas_con_parches=len(D[sig,pat])>1)

def main():
    r=Random(97183);D=carga();st=Counter()
    for t in variantes():
        for n in (0,1,2,4,7,12):caso(t,n,r,st,D)
    print(dict(st))
if __name__=='__main__':main()
