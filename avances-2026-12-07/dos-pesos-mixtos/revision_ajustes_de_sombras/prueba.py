"""Control de los tres mosaicos y verificación independiente de las cotas."""
from itertools import product
from collections import Counter
import z3 as z


def shadow(S):
    return {(x-a,y-b) for x,y in S for a,b in ((0,0),(1,0),(0,1)) if x>=a and y>=b}


def tiles():
    for w,h in ((6,6),(6,12),(12,12)):
        left=set(product(range(w),range(h)))
        if h==6:
            S={(x,y) for x,y in left if x%3==y%3!=0}
        else:
            S={(x,y) for x,y in left if min(x,y)>0 and (x-y)%3==0}
        one=shadow(S)
        assert len(one)==3*len(S)
        assert shadow(one)==left
        # Ningún exterior salvo filas o columnas contiguas puede interferir.
        border={(i,j) for i,j in product(range(w+4),range(h+4))
                if i>w or j>h or (i==w and j==h)}
        assert not shadow(border)&left
        print('Pieza',w,h,'marcas',len(S),'edad dos',len(left-one))


def parts(n,m=1):
    if not n:
        yield ()
    for k in range(m,n+1):
        for rest in parts(n-k,k):
            yield (k,)+rest


def board(P,l):
    W=sum(P)+l
    U=[k for k in P if k%2==0]
    J=[k for k in P if k%2]
    t=len(J)
    B=max(P,default=0)
    e=(t+l)//2
    odds=[0]*l+J
    V=sum(max(1,k) for k in odds[:e])
    if W%2:
        short=odds[:e]
        long=odds[e:]
        odds=[x for p in zip(long,short) for x in p]+long[-1:]
        want=sum(U)+2*V+e+l-4*min(l,e)
    else:
        odds=[x for p in zip(odds[:e],odds[e:]) for x in p]
        want=sum(J)+(3*l-t)//2
    seq=U+odds if B%2 else odds+U
    assert seq[-1]==B
    # Un cero es una celda libre. Enumerar por altura de columna.
    H=[]
    for x in seq:
        H += [W-len(H)-x]*max(x,1)
    Q=Counter((x//2,y//2) for x,h in enumerate(H) for y in range(h))
    N=Counter(Q.values())
    L=sum(H)-4*N[4]
    sigma=2*(N[1]+N[3])
    assert L==want and sigma==abs(t-l-W%2)
    assert 2*L-sigma<=2*W
    F4=2*L+3*sigma
    assert F4 <= 2*W+(4*max(l,t)+4 if W%2 else max(4*l,2*t))
    assert 4*(L+F4//4)==12*(N[1]+N[2]+2*N[3]) and F4%4==0


def check(s,*conclusions):
    s.push()
    s.add(z.Not(z.And(*conclusions)))
    r=s.check()
    assert r==z.unsat,(r,s.model() if r==z.sat else '')
    s.pop()


def bounds():
    for u in (6,7,8):
        for a in range(2,u):
            v=u-a
            b=max(2,min(a,v+1))
            d,y,l,t,F=z.Ints('d y l t F')
            W=2*d+u-4
            k=2*y+v
            s=z.SolverFor('QF_LIA')
            s.add(d>=32,y>=0,y<=d,y+v>=6,l>=0,t>=0,t+l<=W,l<=k,t<=k+(a%2))
            s.add(2*F>=2*v*(d-y-1)+2*u*y-b*(k-l))
            extra=t-7 if u==7 and a<=4 else 0
            s.add(2*F>=2*u*(d-1)-(4 if u==7 and a<=4 else a)*(W-l)+2*extra)
            check(s,F>=l+8,2*F>=W+2*l+8+2*(u%2),2*F>=W+(2*t+2 if u%2 else t)+8)
    print('Cotas de F para todos los valores de a y u')


def criterion():
    q,D,g,F,F0,L,sig,W,T,l,t,u=z.Ints('q D g F F0 L sigma W T l t u')
    s=z.SolverFor('QF_LIA')
    s.add(W>=66,T>=8,W>=T,u>=6,u<=8,W%2==u%2,L>=0,l>=0,t>=0,l<=T,g>=0)
    s.add(4*F0==2*L+3*sig,F>=F0+4,F>=l+8,F-g>=t-l+u-3)
    s.add(sig==z.If(t-l-W%2>=0,t-l-W%2,l-t+W%2),2*L-sig<=2*W)
    s.add(8*(q-D)==F+3*g-2*L,q>=0,D>=0)
    s.push()
    s.add(D>q)
    p=(D-q+2)/3
    b=q+3*p-D
    check(s,F>=F0+2*b,p<=(W+15)/16,
          z.Implies(2*T<=W,p<=(W-4)/12),
          z.Implies(2*T>=W,p<=2*((T-15)/6)))
    s.pop()
    s.add(D<=q,F<W+T-2)
    n=(g-F+sig+7)/8
    p=z.If(n<=0,0,z.If(n<(q-D)/3,n,(q-D)/3))
    b=q-3*p-D
    check(s,F>=F0+2*b,g>=8*p,4*p<=T+2)
    check(s,z.Implies(T>=28,2*((T-2)/6)>=(T+3)/4))
    print('Redondeos y cotas del criterio en ambos regímenes')


def packing():
    for T in range(8,401):
        W=max(66,T)
        area=max(T*(W-T),W*T/2)
        assert area/4-W/2-7*T/8>=6*T+12
        Lmax=min(W+T,1.5*W)
        assert (area-Lmax)/4>=15*((W+15)//16)+2
        counts=[]
        for x in range(0,T-7,6):
            # Usar todos los puntos de las franjas exteriores necesarias.
            y=0
            while all((i<T and j<W-T) or i+j<T
                      for i,j in ((x+7,y+11),(x+5,y+13))):
                y+=12
            counts.append(y//12)
        M=sum(counts)
        allowed=set(range(M+1))
        if len(counts)>=2 and min(counts[:2])>=2:
            for k in (1,2):
                allowed.update(range(5*k,M+3*k+1))
        assert set(range((T+3)//4+1))<=allowed,(W,T,counts)
    print('Capacidad comprobada en 393 valores de T')


if __name__=='__main__':
    tiles()
    cases=0
    for W in range(1,19):
        for l in range(W+1):
            for P in parts(W-l):
                board(P,l)
                cases+=1
    print('Listas de cortes y posiciones libres',cases)
    bounds()
    criterion()
    packing()
