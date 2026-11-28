"""Comprueba la estabilización con cajas de tres orientaciones y un uniforme matroidal."""
from collections import Counter
from itertools import combinations, accumulate,product
from random import Random
from nbc import href


def pol(cajas):
    gamma=set()
    for a,b,c in cajas: gamma.update(product(range(a),range(b),range(c)))
    H=Counter(map(sum,gamma))
    return resta_uno(H)

def resta_uno(H):
    out=Counter(H)
    for d,count in H.items():out[d+1]-=count
    return Counter({d:v for d,v in out.items() if v})

def planes(cajas,L,W):
    K=set()
    col={}
    for ano,r in enumerate(cajas):
        ax=max(range(3),key=lambda t:r[t])
        assert r[ax]>L
        tr=[g for g in range(3) if g!=ax]
        v,u=[r[d] for d in tr]
        assert max(v,u)<=L
        K.update(product(*(range(min(h,L)) for h in r)))
        for s,t in product(range(v),range(u)):
            key=(ax,s,t)
            col[key]=min(col.get(key,v+u),v+u)
    A=resta_uno(Counter(map(sum,K)))
    F=Counter()
    for (ax,s,t),mu in col.items():
        A[s+t+L]+=1
        F[s+t+W-mu]+=1
    A=Counter({d:v for d,v in A.items() if v})
    assert max(A)<=3*L-2
    assert min(F)>=W-2*L and max(F)<=W-2
    return A,F

def comprueba(cajas,a,L,W,actual):
    A,F=planes(cajas,L,W)
    for ap in (3*L-W,5*L+1,5*L+2):
        changes=[]
        for r in cajas:
            ax=max(range(3),key=lambda t:r[t])
            v=list(r);v[ax]+=ap-a
            changes.append(v)
        P=Counter(A)
        for d,k in F.items(): P[ap+d]-=k
        assert P==pol(changes)
        if actual:
            H=href([],[2,3,ap,1,2])
            assert P==resta_uno(dict(enumerate(H)))
    return len({max(range(3),key=lambda t:r[t]) for r in cajas})

def main():
    Q=[2,3,1,2];W=sum(Q)
    C=sum(a*b for a,b in combinations(Q,2))
    B=sum(a*b*c for a,b,c in combinations(Q,3))
    L=max(W,3*C,(3*B+W-1)//W); a=5*L+17
    w=Q[:2]+[a]+Q[2:]; acc=[0]+list(accumulate(w))
    cajas=[(acc[i],acc[j]-acc[i],acc[-1]-acc[j]) for i,j in combinations(range(1,len(w)),2)]
    assert comprueba(cajas,a,L,W,True)==3
    print('Uniforme heterogeneo: W,L,a,B,C',W,L,a,B,C)
    rng=Random(718)
    for _ in range(60):
        W=rng.randint(3,13);L=rng.randint(W,19);a=5*L+rng.randint(1,20)
        cajas=[]
        for _ in range(8):
            v,u=rng.randint(1,L),rng.randint(1,L)
            long=a+W-v-u
            row=[v,u];row.insert(rng.randint(0,2),long)
            cajas.append(row)
        comprueba(cajas,a,L,W,False)
    print('Sesenta uniones mixtas: validadas.')
if __name__=='__main__':main()
