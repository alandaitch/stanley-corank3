"""Control auxiliar con cuádruples y exteriores mixtos, Python 3."""
from collections import Counter
from itertools import combinations,product
from math import comb
from random import Random

rng=Random(544610)

def perfil(u,d,t,b,z):
    e=Counter({1:u,2:d})
    K=u+2*d
    a=Counter({1:b,2:10**25*K**4+z,3:t,4:1})
    A=sum(i*v for i,v in a.items())
    n=A+K
    s=sum(a.values())
    r=sum(e.values())
    # Inicialmente todas las rectas salvo la larga son parejas.
    m=Counter()
    F={i:a[i]*r+e[i]*(s+r-2) for i in a}
    for i,j in product(a,e):m[tuple(sorted((i,j)))]+=a[i]*e[j]
    for i,j in product(e,e):
        if i<=j:m[i,j]+=comb(e[i],2) if i==j else e[i]*e[j]
    # Rectas largas en grupos disjuntos de exteriores, centros distintos.
    ext=[1]*u+[2]*d
    rng.shuffle(ext)
    libres=dict(a)
    for _ in range(z):
        w=rng.choice([0]+[i for i in a if libres[i]])
        if w:libres[w]-=1
        largo=rng.randint(3-int(w>0),5)
        if len(ext)<largo:break
        l=ext[:largo]+([w] if w else [])
        del ext[:largo]
        m[tuple(sorted(l))]+=1
        for i,j in combinations(sorted(l),2):m[i,j]-=1
        for i in l:F[i]-=len(l)-2
    assert min(m.values())>=0
    masas=Counter({A:1})
    for fila,v in m.items():masas[sum(fila)]+=v
    W=n-5
    def h(i):
        def c(w):return comb(max(0,w-1-i),2)
        return c(n)-sum(v*c(w) for w,v in masas.items())+sum(v*c(w) for w,v in F.items())
    T=h(0);J=h(1)-T;C=h(2)-h(1);H=h(3)
    k=H-h(2);delta=H-h(4)
    if delta<0 or k<=0 or 100*F[1]>H:return
    assert W>=10**25*K**4 and 0<k<=10**12*K
    L0=masas[3]+sum(v for f,v in m.items() if sum(f)==5 and max(f)<3)
    D=sum(v for f,v in m.items() if sum(f)>=6 and max(f)<3)
    S=m[1,3];R=m[1,4];V=masas[4]-S
    assert H==comb(W+1,2)-sum(v*comb(max(0,w-4),2) for w,v in masas.items())
    assert delta==K-sum(v*max(0,sum(f)-5) for f,v in m.items())
    assert k==sum(v for f,v in m.items() if sum(f)>=5)-delta
    assert F[1]==2*T-J
    assert 12*min(L0,V)>=W and F[4]<=R+K
    M=C-2*k;eta=J-C
    assert M==S+V+delta-F[4] and eta==L0+V+D
    assert F[1]-eta+M>=-1-2*K
    B=A-5;E=H-K*B
    assert 0<=E<=comb(K+1,2)
    q=10**13*K*K
    Q=M-15*q
    N2=eta-M-(7*K-28)*q
    f=F[1]-2*E-2*(3*K-6)*k-eta+M+8*q
    N1=f//2
    assert f%2==0 and Q>=0 and N2>=K and N1>=8*K*K
    c=Counter()
    for mult,row in [(E,(1,0,0,0)),(k,(3*K-5,2,2,1)),(q,(7*K-17,7*K+2,15,0)),
                     (Q,(1,2,1,0)),(N2,(1,1,0,0)),(N1,(1,0,0,0))]:
        for i,v in enumerate(row):c[i]+=mult*v
    assert [c[i] for i in range(4)]==[T,J,C,k]
    filas=3*k+14*q+12*(Q//(3*K))+2*(N2//K)+2*(Q%(3*K))+2*int(N2%K>0)
    assert filas<=B
    return K,t,z

res=[]
for u,d,t,b,z in product([1,2,4],[28,38,58,80,125],[1,2,4,9],[0,2,8],[0,1,3,5]):
    p=perfil(u,d,t,b,z)
    if p:res.append(p)
print('Perfiles mixtos comprobados',len(res))
print('K mínimo y máximo',min(s[0] for s in res),max(s[0] for s in res))
print('Perfiles con rectas adicionales',sum(s[2]>0 for s in res))
