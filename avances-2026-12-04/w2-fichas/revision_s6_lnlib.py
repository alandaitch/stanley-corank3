from revision_nrp_base import *
import sys
def cutsof(o,a): 
    ws=[sum(a[y] for y in c) for c in o]; return set(itertools.accumulate(ws[:-1]))
def pila_existe(lines,N,a,sig):
    Ns=set(N); st=[]
    for x in sig:
        cl=clases(lines,frozenset(Ns),x); st.append([cutsof(p,a) for p in itertools.permutations(cl)]); Ns.discard(x)
    ok=[True]*len(st[-1])
    for s in range(len(sig)-2,-1,-1):
        w=a[sig[s+1]]
        ok2=[]
        for c in st[s]:
            ok2.append(any(ok[j] and all(any(lp<=l<=lp+w for l in c) for lp in st[s+1][j]) for j in range(len(st[s+1]))))
        ok=ok2
    return any(ok)
def F_existe(pos,Lpts,a,sig):
    k=len(sig)
    idx={x:i for i,x in enumerate(sig)}
    def p(s,t): return pos[frozenset({sig[s][1],sig[t][1]})]
    for w in itertools.permutations(Lpts):
        good=True
        for s in range(k-1):
            for c in range(1,len(w)):
                P=set(w[:c])
                D=sum(a[sig[t]] for t in range(s+1,k) if p(s,t) in P)-sum(a[sig[t]] for t in range(s+2,k) if p(s+1,t) in P)
                if not(0<=D<=a[sig[s+1]]): good=False;break
            if not good: break
        if good: return True
    return False
