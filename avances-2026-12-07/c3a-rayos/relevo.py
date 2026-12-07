"""G1 para c3a147/149. Ningún humano revisó este código.
Devuelve solo propuestas que pasan las ventanas en el vector dado.
"""
from itertools import permutations, combinations, accumulate
from functools import lru_cache


def propuestas(g,a,limite=8):
    T=tuple(sorted(g.R[:3],key=lambda v:(-a[v],v)))
    if len(g.R)!=5 or not any(set(T)<=l for l in g.lines):
        return []
    def centro(i,j):
        return next((u for u in g.L if any({i,j,u}<=l for l in g.lines)),None)
    X=centro(*T[:2]);Y=centro(*g.R[3:])
    d,e=sorted(g.R[3:],key=lambda v:(-a[v],v))
    A={t:centro(d,t) for t in T}
    B={t:centro(e,t) for t in T}
    if len({*A.values(),*B.values(),X})!=7 or {None,Y}&{*A.values(),*B.values()} or None in (X,Y):
        return []
    if set(g.L)!={*A.values(),*B.values(),X,Y}:return []
    def F(*p):return frozenset(x for x in p if x is not None)
    def fila(*cs):return tuple(u for u in cs if u)
    def cortes(f):return tuple(accumulate(sum(a[v] for v in c) for c in f))[:-1]
    def vale(C,R,h):return all(any(y<=x<=y+h for x in C) for y in R)
    P=tuple(B.values())+((Y,) if X!=Y else ())
    R=sum(a[p] for p in g.R)
    ops={}
    for t in T:
        i=A[t];j=B[t];q=[s for s in T if s!=t]
        ops[i]=[(F(d,t),F(r),F(s),F(e)) for r,s in permutations(q)]
        ops[j]=[(F(d),)+tuple(F(s,e if s==t else None) for s in perm) for perm in permutations(T)]
    if X!=Y:ops[Y]=[(F(d,e),)+tuple(F(t) for t in perm) for perm in permutations(T)]
    op={u:[(f,cortes(f)+(R,)) for f in fs] for u,fs in ops.items()}
    @lru_cache(None)
    def atras(resto,restod,nec,h):
        if not resto and not restod:return ()
        us=restod if restod else resto
        for u in us:
            for f,C in op[u]:
                if not vale(C,nec,h):continue
                cam=atras(tuple(p for p in resto if p!=u),tuple(p for p in restod if p!=u),C,a[u])
                if cam is not None:return cam+((u,f),)
        return None
    out=[]
    for m in range(len(P)+1):
        for pref in combinations(P,m):
            vivos=set(g.L)-set(pref)-set(A.values())
            if sum(a[u] for u in vivos-{X})>a[d]+(a[e] if X==Y else 0):continue
            def Bv(t):return B[t] if B[t] in vivos else None
            y=Y if Y!=X and Y in vivos else None
            for t in (T,(T[0],T[2],T[1]),(T[1],T[0],T[2]),(T[2],T[0],T[1])):
                w=t[0]
                if a[w]<a[e]:continue
                ds=fila(F(w),*(F(Bv(u)) for u in t),F(y,e if Y!=X else None),
                        *(F(u) for u in t[1:]),F(X,e if X==Y else None))
                pre=atras(pref,tuple(A[z] for z in reversed(T)),cortes(ds),a[d])
                if pre is None:continue
                vivo=set(g.L);etapas=[]
                for u,f in pre:
                    vivo.remove(u)
                    etapas.append((u,f+(frozenset(vivo),)))
                etapas.append((d,ds))
                for k,z in enumerate(t):
                    etapas.append((z,fila(*(F(Bv(p),e if z==p else None) for p in t),F(y),F(X,*t[k+1:]))))
                if len(vivo)>1:
                    etapas.append((e,fila(*(F(Bv(u)) for u in t),F(y),F(X))))
                if not all(vale(cortes(f),cortes(ff),a[z]) for (_,f),(z,ff) in zip(etapas,etapas[1:])):continue
                out.append(dict(familia='G1',orden=[u for u,f in etapas],filas=[list(f) for u,f in etapas]))
                if len(out)>=limite:return out
                break
    return out
