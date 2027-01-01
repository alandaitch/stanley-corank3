"""Revisión del refuerzo por prefijos con y sin reserva común."""
from itertools import combinations_with_replacement as listas, product, combinations, accumulate
from collections import Counter

def directo(zonas,r,f):
    for indices in combinations(range(len(r)+len(f)),len(r)):
        x=j=k=0
        for i in range(len(r)+len(f)):
            if i in indices:
                s,d=zonas[j]
                if x>s or x+r[j]<s+d:break
                x+=r[j]
                j+=1
            else:
                x+=f[k]
                k+=1
        else:return True
    return False

def comparar():
    cuenta=Counter()
    for b in range(1,6):
        for k in range(1,4):
            for d in product(range(2,b+2),repeat=k):
                for r in product(*(range(v,b+2) for v in d)):
                    for offset in range(3):
                        s=offset
                        Z=[]
                        for i,v in enumerate(d):
                            Z.append((s,v))
                            s+=v+b+i
                        T=[s-sum(r[:i]) for i,(s,v) in enumerate(Z)]
                        L=[x-y for x,y in zip(r,d)]
                        for f in listas(range(1,b+2),3):
                            A=tuple(accumulate(f,initial=0))
                            ok=all(any(t-l<=p<=t for p in A) for t,l in zip(T,L))
                            assert ok==directo(Z,r,f)
                            B=min(L)
                            comun=sum(x for x in f if x<=B+1)>=T[-1]-B
                            assert not comun or ok
                            cuenta[ok,comun]+=1
    print('Intercalación y reserva común',sorted(cuenta.items()))


def presupuestos():
    tot=pos=0
    for u,v,w in product(range(3),repeat=3):
        for a,b in product(range(1,4),repeat=2):
            for G,H in product([(0,),(2,),(1,4),(0,2,4),(0,3),(3,5)],repeat=2):
                def cubre(t,x,y,F):
                    return all(any(0<=t+e-f<=y for f in F) for e in range(x+1))
                posibles=[(x,y,z) for x in range(u+1) for y in range(v+1) for z in range(w+1)
                          if cubre(a,x,y,G) and cubre(b,y,z,H)]
                z=w
                y=max((q for q in range(v+1) if cubre(b,q,z,H)),default=-1)
                x=max((p for p in range(u+1) if cubre(a,p,y,G)),default=-1)
                assert bool(posibles)==(x>=0)
                tot+=1
                if posibles:
                    pos+=1
                    assert (x,y,z)==tuple(map(max,zip(*posibles)))
    print('Presupuestos',tot,'factibles',pos)


if __name__=='__main__':
    assert __debug__
    comparar()
    presupuestos()


def sueltas():
    total=pos=0
    for c in range(1,10):
        for k in range(1,8):
            for f in listas(range(1,c+1),4):
                if 2*sum(f)<(k-3)*c:continue
                total+=1
                A=tuple(accumulate(f,initial=0))
                for t in range((k-1)*c//2+1):
                    assert t-max(p for p in A if p<=t)<=c
                if k>1 and 2*sum(f)<(k-1)*c:pos+=1
    print('Listas de sueltas',total,'por debajo de la masa para grupos separados',pos)


if __name__=='__main__':
    sueltas()
