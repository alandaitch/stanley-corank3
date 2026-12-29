"""Cinco unitarios. Control de las sombras y un caso extremo realizado."""
from itertools import combinations,product
from collections import Counter
from math import comb
import z3 as z

rows=[[11],[1,3,6,8,10],[4,9],[1,6,8],[2,4,7],[6],
      [1,3,5],[4],[1,3],[2],[1],[0]]
patch={(x,y) for x,c in enumerate(rows) for y in c}


def down(S):
    return {(x-i,y-j) for x,y in S for i,j in ((0,0),(1,0),(0,1)) if x>=i and y>=j}


def geometry():
    # Diez rectas con dos unitarios y un doble.
    npoints=37
    u=5
    points=range(npoints)
    lines=[]
    avoid=[set() for _ in range(u)]
    for p,(a,b) in enumerate(combinations(range(5),2),5):
        lines.append((a,b,p))
        avoid[a].add(p)
        avoid[b].add(p)
    # Trece parejas de dobles por unitario sin repetir una pareja.
    used=set()
    for a in range(5):
        count=0
        for p,q in combinations(range(5,npoints),2):
            if p in avoid[a] or q in avoid[a] or (p,q) in used:
                continue
            avoid[a].update((p,q))
            used.add((p,q))
            lines.append((a,p,q))
            count+=1
            if count==13:
                break
        assert count==13
    incid=Counter(pair for L in lines for pair in combinations(L,2))
    assert max(incid.values())==1
    lines.extend(pair for pair in combinations(points,2) if pair not in incid)
    weights=[1]*u+[2]*(npoints-u)
    n=sum(weights)
    U=Counter({0:1})
    for L in lines:
        U[n-sum(weights[i] for i in L)]-=1
    for i,a in enumerate(weights):
        U[n-a]+=sum(i in L for L in lines)-1
    H=[sum(v*comb(d-j+2,2) for j,v in U.items() if j<=d) for d in range(n-2)]
    return H


def pack(z0,slots,disarm,extra,offset=0):
    W=65
    prefix=[2*(32-z0)] if z0<32 else []
    seq=prefix+[1]*(2*z0+1)
    heights=[]
    for a in seq:
        heights += [W-len(heights)-a]*a
    E={(x,y) for x,h in enumerate(heights) for y in range(h)}
    block=Counter((x//2,y//2) for x,y in E)
    q=Counter(block.values())[4]
    F0=3*z0+(32-z0)
    S=set()
    rest=E.copy()
    for i in range(slots):
        a=W-2*z0-1+12*i+offset
        b=W-a-13
        T={(a+x,b+y) for x in range(12) for y in range(12-x)}
        assert T<=rest
        rest-=T
        S.update((a+x,b+y) for x,y in patch)
    B=Counter((x//2,y//2) for x,y in rest)
    assert all(B[q]==block[q] for q in B)
    for x,y in rest:
        if (x%2==0 and (x+1,y) in rest) or (y%2==0 and (x,y+1) in rest):
            continue
        S.add((x,y))
    for s,num in ((4,disarm),(3,extra)):
        P=sorted(t for t,n in B.items() if n==s)
        assert len(P)>=num
        S.update((2*x,2*y) for x,y in P[:num])
    D=down(S)
    assert down(D)==E
    assert len(E)-len(D)==q+4*slots-disarm
    assert 3*len(S)-len(D)==F0-5*slots+2*disarm+3*extra
    return S


def check_patches():
    x=down(patch)
    assert down(x)=={(i,j) for i in range(12) for j in range(12-i)}
    print('Marcas, primera sombra y segunda sombra',len(patch),len(x),len(down(x)))
    print('Cuenta por columnas',[sum(a==i for a,b in x) for i in range(12)])
    n=0
    for z0 in range(7,33):
        for slots in range(1,min(z0//6,3)+1):
            for b,c in product(range(4),range(2)):
                if z0<6*slots+c:
                    continue
                pack(z0,slots,b,c)
                n+=1
    print('Ensayos de tableros',n)
    H=geometry()
    top=pack(32,3,3,1)
    layer={(x,y,len(H)-1-x-y) for x,y in top}
    for count in H[::-1]:
        assert count==len(layer)
        layer={p[:i]+(v-1,)+p[i+1:] for p in layer for i,v in enumerate(p) if v}
    D=H[-3]-H[-2]
    F=3*H[-1]-H[-2]
    assert D-496==9 and F==90
    print('Geometría de 37 puntos, últimos cuatro valores',H[-4:])


def estimates():
    w,d,t,l,f,h,s=z.Ints('w d t l f h s')
    for i in range(4):
        for j in range(60):
            c=max(0,i+2*j-4)
            assert 2*i*(j-1)<=3*c-c%2
    a=z.SolverFor('QF_LIA')
    a.add(w==2*d+1,d>=32,t>=0,l>=0,t+l<=w,l<t-1)
    a.add(2*f>=2*d-11+7*l-t,f<=3,h>=2,h<=4,2*s==3*h-f,s>0)
    j=(s+3)/4
    a.add(z.Or(l>=3,j>h,j>3,2*t-w<12*j+1,(t-l-1)/2-6*j<h-j))
    assert a.check()==z.unsat
    print('Cotas de holgura y capacidad válidas')
    for T in range(8,66):
        area=max(T*65/2,T*(65-T))
        assert area/4-65/2-(7*T-21)/8>=24*((T+2)//4)
        cap=sum(max(0,max(65-T,T-6*j-1)-2)//12 for j in range(1,(T-2)//6+1))
        if cap<(T+3)//4:
            assert 40<=T<=56 and cap>=6 and cap+6>=(T+3)//4
    print('Capacidades de W igual a 65 verificadas')


if __name__=='__main__':
    estimates()
    check_patches()
