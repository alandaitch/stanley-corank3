"""Control independiente. Solo usa biblioteca estándar."""
from collections import Counter
from itertools import combinations,product
from random import Random
from math import comb
rng=Random(89357)
def cd(a,b):return -(-a//b)
def T(a):return a*(a+1)//2
pieces=0
cells=0
def verify(rows,free=False):
    global pieces,cells
    rows=[[int(x) for x in row]for row in rows]
    height,width=len(rows),len(rows[0])
    assert all(len(r)==width for r in rows)
    for border in (0,9):
        above=[border]*width
        for r in rows:
            nxt=9 if free else border
            for j in reversed(range(width)):
                x=r[j]
                nxt=0 if not x else 1+min(above[j],nxt)
                assert x==nxt<=3
                above[j]=nxt
    pieces+=1
    cells+=height*width
    c=Counter(x for r in rows for x in r)
    return (c[0],c[1],c[2],c[3])
def motifs():
    assert verify(['0000000000','0011100000','0022210000','1121021000','2221002100',
                   '2102100210','2100211210','0210022210','0021121000','0002221000'])==(53,23,24,0)
    assert verify(['101010101010','212121212121','323232323210','103210210321',
                   '212101321210','323212210321','321023321210','102121032321',
                   '213232110210','322103221321','210212102210','321323213321'])==(23,46,49,26)
    for n in range(1,8):
        for widths in product((1,2),repeat=n):
            for final in (True,False):
                row=[''.join(''.join(str(h+x)for x in reversed(range(d)))for d in widths)for h in range(3)]
                if final:row=[s+c for s,c in zip(row,'001')]
                assert verify(row,not final)==(n+2*final,sum(widths)+final,sum(widths),widths.count(2))
    for q in (1,2,5,21):
        assert verify(['100']+['210','321']*q)==(q+2,2*q+1,2*q,q)
        assert verify(['0','1']*q)==(q,q,0,0)
    for e,z,v,q in product(range(7),range(7),range(7),(0,1,2,5)):
        if e+z+v<6:continue
        cap='100'*e+'00'*z+'0'*v
        r1='210'*e+'10'*z+'0'*v
        r2='321'*e+'21'*z+'1'*v
        assert verify([cap]+[r1,r2]*q)==(len(cap)-e+q*(e+z+v),e+q*(2*e+2*z+v),q*(2*e+z),q*e)
    pattern=['0211','0022','1110','2221','2102','2100']
    for K in range(6,96):
        for P in (1,2,5,9):
            for wide in (False,True):
                w=K//4 if wide else 1
                r=K-4*w
                body=[(('012'[i%3] if wide else '0')*r+''.join(pattern[(i+j)%6]for j in range(w)))for i in range(6*P)]
                cap=''.join('1' if b=='2' else '0' for b in body[0])
                _,J,C,k=verify(['0'*K,cap]+body,True)
                assert k==0 and J-C==-w*P+cap.count('1')
                assert C==((2*K+w) if wide else 9)*P
    print("piezas",pieces,"celdas",cells)
def geom():
    used=0
    for _ in range(1600):
        w=[1]*rng.randrange(5,16)+[2]*rng.randrange(8)+[3]*rng.randrange(1,6)
        n=len(w)
        edges=set(combinations(range(n),2))
        lines=[]
        for _ in range(rng.randrange(15)):
            p=sorted(rng.sample(range(n),rng.randrange(3,6)))
            e=set(combinations(p,2))
            if e<=edges:
                lines.append(p)
                edges-=e
        lines.extend(sorted(edges))
        W=sum(w)-5
        fs=Counter(i for p in lines for i in p)
        nums=Counter({0:1-n+sum(len(p)-1 for p in lines)})
        nums[W+5]=-1
        for i,a in enumerate(w):nums[a]-=fs[i]-1
        ls=[sum(w[i]for i in p)for p in lines]
        hs=[sum(w[i]==3 for i in p)for p in lines]
        for v in ls:nums[v]+=1
        co=[sum(comb(j-d+2,2)*x for d,x in nums.items()if d<=j)for j in range(5)]
        t=w.count(3)
        B=max(0,max(ls)-5)
        K=W-B
        T0,ht1,ht2,H,ht4=co
        delta=H-ht4
        assert delta==W-sum(max(0,s-5)for s in ls)
        assert H==T(W)-sum(T(max(0,s-5))for s in ls)
        if delta<0 or K<6:continue
        k=H-ht2
        C=ht2-ht1
        J=ht1-T0
        F=sum(fs[i]-1 for i,a in enumerate(w)if a==1)
        F3=sum(fs[i]-1 for i,a in enumerate(w)if a==3)
        M=J-2*C+k
        assert k==sum(v>=5 for v in ls)-1-delta
        assert M==ls.count(3)-F3 and C==2*k+ls.count(4)+delta
        assert F==2*T0-J and 2*H==8*C+3*M+F-k
        tau=1-t+sum(max(0,h-1)for h in hs)
        R=sum(h==0 and l>=3 for h,l in zip(hs,ls))
        assert 0<=tau<=K and J-C==R-tau and C==sum(max(0,l-3)for l in ls)-(W+2)
        assert M<=F+1 and -M<=t*(W+3) and k-F<=K+1-M
        assert 4*F>=w.count(1)*W-sum(max(0,l-5)*sum(w[i]==1 for i in p)for l,p in zip(ls,lines))
        m=max(hs)
        e=t-m
        if t>=2:
            assert tau<=e*(t-1)
            assert C>=e*(sum(w)-3*t+(m-1)*(m-3))+3*tau
            if not e:assert C>=K
        elif C>0:assert R>=1
        used+=1
    print("geometrías",used)
def bounds():
    n1=n2=n3=0
    for t in (1,2,5,70,10000):
        for K in (1000*(t+1),1001*(t+1),100000*(t+1)):
            for W in (max(10000*(t+1)-2,K),10*K,100*K):
                Y=(t+1)*W
                w=K//2
                for C in (100,199,1500,4*Y,7*Y):
                    s=C//1000+cd(C,w-2)
                    assert 24*s+52*cd(s,3)<=42*s+35<=C
                    assert 54*C+45*w<=W*w
                    n1+=1
            i=10000*(t+1)-7
            l=cd(i*K,10)
            Y=(t+1)*l+K*K
            L=3*i+9*t+17*K
            assert 500*Y<=l*K and 69*3*Y<=l*K
            assert (i-1)*K-12>=4*(2*L+10) and L<=l
            assert ((K-3)//8)*((i+2*l-5)//14)>=3*Y
            n2+=1
    for K in range(6,321):
        for e in range(K//3+1):
            rho=K-3*e
            z=rho//2
            v=rho-2*z
            t=max(e,1)
            G=K+t
            i=5000*G
            if rho*10>=K:
                if e:
                    P=K+e+1
                    assert 9*P<=14*K<=e*(i-K)
                    assert 6*P+2<=10*G
                assert i*rho-48*K*G>0
                assert i*((2*v+z)*K-rho)>=113*K*G*K
            else:
                w=K//4
                P=400*G
                assert (2*K+w)*P<=900*K*G<=e*(i-K)
                assert w*P-2*K-e>=0
                assert i*v+w*P-47*K*G>=K
            n3+=1
    print("datos extremos",n1,n2,n3)
motifs()
geom()
bounds()
