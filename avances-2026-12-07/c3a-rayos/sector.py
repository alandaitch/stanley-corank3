"""Prueba constructiva para 147 y 149. Ningún humano revisó este código."""
from itertools import combinations
from pathlib import Path
import signal,sys,random


def seleccionar(T,a,B,R):
    peso=lambda t:a[B[t]]
    grandes=[t for t in T if peso(t)>=R]
    chicos=[t for t in T if peso(t)<R]
    if grandes:
        return ([max(chicos,key=peso)] if chicos else []) + grandes
    u,v,w=sorted(T,key=peso)
    if peso(u)+peso(v)<=R:
        return [w]
    i,j=min(combinations(T,2),key=lambda q:abs(a[q[0]]-a[q[1]]))
    return sorted([i,j],key=peso)


def construir(T,d,e,A,B,X,Y,a):
    """T viene en orden de pesos a,b,c. A y B son anfitriones de d y e."""
    ta,tb,tc=T
    D,E=a[d],a[e]
    assert D>=a[tc]>=a[tb]>=a[ta]>=E
    assert min(a[u] for u in A.values())>=a[tc]
    L=set(A.values())|set(B.values())|{X,Y}
    etapas=[]
    def cl(*xs):return frozenset(x for x in xs if x is not None)
    def poner(u,*f):
        if u in L:
            L.remove(u)
            f=(*f,frozenset(L))
        etapas.append((u,[q for q in f if q]))
    corte=False
    yprimero=False
    if X==Y or a[Y]<E:
        P=seleccionar(T,a,B,D-(0 if X==Y else a[Y]))
    elif min(a[u] for u in B.values())>=E:
        P=seleccionar(T,a,B,D)
        yprimero=True
    else:
        s,t,r=sorted(T,key=lambda i:a[B[i]])
        P=[r] if a[B[s]]+a[B[t]]<=D else sorted([t,r],key=a.get,reverse=True)
        corte=True
    if corte:
        for i in P:
            otros=[j for j in T if j!=i]
            poner(B[i],cl(i,e),cl(d),*(cl(j) for j in otros))
        poner(Y,cl(i),cl(d,e),*(cl(j) for j in otros))
        poner(A[i],cl(i,d),cl(e),*(cl(j) for j in otros))
    else:
        # Orden de T en el cual el miembro de P activo ocupa un lugar fijo.
        centro=P[0]
        izq=[];der=[]
        for i,j in zip(P,P[1:]):
            (izq if a[j]>a[i] else der).append(j)
        orden=izq+[centro]+der+[t for t in T if t not in P]
        if yprimero:
            poner(Y,cl(d,e),*(cl(t) for t in orden))
        for i in P:
            j,k=orden.index(centro),orden.index(i)
            orden[j],orden[k]=orden[k],orden[j]
            centro=i
            poner(B[i],cl(d),*(cl(t,e if t==i else None) for t in orden))
        i=orden[0]
        poner(A[i],cl(d,i),*(cl(t) for t in orden[1:]),cl(e))
    for j in reversed(T):
        if j!=i:
            poner(A[j],cl(d,j),*(cl(t) for t in T if t!=j),cl(e))
    def H(t):return B[t] if B[t] in L else None
    y=Y if Y!=X and Y in L else None
    poner(d,cl(tc),*(cl(H(t)) for t in reversed(T)),cl(y,e if X!=Y else None),
          cl(ta),cl(tb),cl(X,e if X==Y else None))
    for k,u in enumerate(reversed(T)):
        poner(u,*(cl(H(t),e if t==u else None) for t in reversed(T)),cl(y),cl(X,*T[:2-k]))
    if len(L)>1:
        poner(e,*(cl(H(t)) for t in reversed(T)),cl(y),cl(X))
    return etapas


def control():
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'avances-2026-12-05'/'un-eje'))
    import uneje_lib as U
    rnd=random.Random(743)
    num=0
    for ci in (147,149):
        g,_,_=U.geo(ci,'c3a')
        T=g.R[2::-1];d,e=g.R[3:]
        def f(i,j):
            return next(u for u in g.L if any({u,i,j}<=l for l in g.lines))
        A={t:f(d,t) for t in T};B={t:f(e,t) for t in T};X=f(*T[:2]);Y=f(d,e)
        for k in range(1000):
            a=dict(zip([e]+T+[d],sorted(rnd.randint(1,25) for _ in range(5))))
            for u in g.L:a[u]=rnd.randint(a[T[-1]] if u in A.values() else 1,40)
            etapas=construir(T,d,e,A,B,X,Y,a)
            Q=set(g.points)
            for u,cs in etapas:
                assert not any(Q<=l for l in g.lines)
                assert set(g.classes(Q,u))==set(cs)
                Q.remove(u)
            assert any(Q<=l for l in g.lines)
            assert U.valida_num(a,*zip(*etapas)),(a,etapas)
            num+=1
    print('Clases y ventanas verificadas:',num)


if __name__=='__main__':
    signal.alarm(45)
    control()
