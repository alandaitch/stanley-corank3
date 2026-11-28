"""Ensaya dos listas de puntos colineales, cada una con su propia pared."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from tres_rectas_libres import verifica_vector

def cortar(w,gr):
    return list(accumulate(sum(w[i] for i in g) for g in gr))[:-1]

def reconstruir(w,parejas,masas,filas):
    Q=len(w);V=sum(w);P=list(accumulate(w))[:-1]
    # Las paredes son XZ e YZ. El último eje mide sus cortes.
    base=[(V-q,q-p,p) for p,q in combinations(P,2)]
    ap=base;V0=0;hist=[];sigs=[iter(x) for x in filas]
    active=[next(t,None) for t in sigs]
    def cs(i,old):
        k=active[i]
        if k is None:return []
        return cortar(w,parejas[k])+([V] if old else [])
    def check(i,old):
        if active[i] is None:return
        C=cs(i,old);T=V+old
        assert all(any(u[2]<=t<=T-u[1-i] for t in C) for u in ap)
    for i in (0,1):check(i,0)
    while any(a is not None for a in active):
        i=next(j for j in ((len(hist)%2),1-len(hist)%2) if active[j] is not None)
        k=active[i];v=masas[k];T=V+V0;C=cs(i,V0)
        old=ap;ap=[tuple(d+(v if j==i else 0) for j,d in enumerate(b)) for b in old]
        for t in C:
            box=[0,0,t];box[i]=v;box[1-i]=T-t
            if min(box)>0:ap.append(tuple(box))
        hist.append(k);V0+=v;active[i]=next(sigs[i],None)
        for j in (0,1):check(j,V0)
    Ls=[set(range(Q,Q+len(hist)))] if len(hist)>=2 else []
    for k,groups in enumerate(parejas):
        Ls.extend({Q+k,*g} for g in groups if len(g)==2)
    return verifica_vector(ap,[*w,*masas],Ls)

def armar(rng,n):
    w=[rng.randrange(1,8) for t in range(n)]
    w[-1]=max(w)+rng.randrange(0,3)
    par=lambda i,j: tuple(sorted((i,j)))
    C=[par(i,i+1) for i in range(0,n,2)]
    B=[par(n-1,0),*[par(i,i+1) for i in range(1,n-1,2)]]
    # Con Z=primer eje de la fórmula usual, YZ pide los cortes rojos.
    gs=[B,C];seen=set(B+C);planes=[[0],[1]];weights=[1,1]
    for _ in range(rng.randrange(2,8)):
        I=rng.randrange(2);perm=list(range(n));rng.shuffle(perm);g=[]
        while perm:
            x=perm.pop()
            cand=[y for y in perm if par(x,y) not in seen and rng.randrange(3)]
            if cand:
                y=cand[0];perm.remove(y);e=par(x,y);g.append(e);seen.add(e)
            else:g.append((x,))
        if len(g)==n:continue
        before=planes[I][-1]
        a=cortar(w,gs[before]);b=cortar(w,g)+[sum(w)]
        cost=max((min(q-p for q in b if q>=p) for p in a),default=0)
        weights[before]=max(1,cost)+rng.randrange(3)
        planes[I].append(len(gs));gs.append(g);weights.append(rng.randrange(1,8))
    return reconstruir(w,gs,weights,planes)
if __name__=='__main__':
    rng=Random(662702);s=Counter()
    for i in range(120):
        s['monomios']+=armar(rng,2*rng.randint(2,6));s['incidencias']+=1
    print(dict(s))
