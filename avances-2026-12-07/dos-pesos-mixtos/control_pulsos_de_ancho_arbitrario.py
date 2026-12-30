"""Control auxiliar de PLAR1. Python 3.10 o superior."""
from collections import Counter

def repartir(d,k):
    n,r=divmod(d,k)
    assert n>=r
    return [k]*(n-r)+[k+1]*r

def periodo(a,b,P,marcas):
    q=Counter()
    derecha=None
    for m in marcas:
        vals=[0]*P
        i=min(m)
        for j in range(1,P):
            x=(i+j)%P
            if x not in m:
                v=vals[x-1]+1
                if derecha is not None:
                    v=min(v,a+derecha[x])
                vals[x]=v
        assert max(vals)<b
        assert all(vals[x-1]>=a-1 for x in m)
        q.update(vals)
        derecha=vals
    return q

def recorrido(a,b):
    n=0
    for j in range(1,b//a):
        for signo in (-1,1):
            m=[{0,b},{b-a,b}]
            for h in range(1,j+1):
                if signo==1:
                    m.append({2*b-h*a,2*b-a})
                else:
                    m.append({b-h*a-a,b}|({b-a} if h==1 else set()))
            q=periodo(a,b,2*b,m)
            for t in range(b):
                assert q[t]==2*(j+2)+signo*((j*a<=t<(j+1)*a)-(t<a))
            n+=1
    return n

def perdida(a,l,M):
    P=2*l-a
    m=[{0,l-a}]+[{(j*(l-a))%P} for j in range(1,M)]
    q=periodo(a,l,P,m)
    for t in range(l):
        assert q[t]==1+(t<l-a)+(M-1)*(2-(t<a))

def cuadro(a,W,H,m,D,cajas):
    arriba=[D+2]*(W+2)
    actual=Counter()
    parcial=Counter()
    for y in range(H,0,-1):
        for x in range(W,0,-1):
            v=0 if (x,y) in m else 1+min(arriba[x],arriba[x+1])
            assert v<=D,(a,x,y,v,D)
            assert y<H or v<a
            arriba[x]=v
            actual[v]+=1
            for x0,y0,p,h,u,d in cajas:
                i,j=x-x0,y-y0
                if 1<=i<=p and 1<=j<=h and (i>u or j>d):
                    assert v==p+h-i-j,(i,j,v,p,h)
                    parcial[v]+=1
    assert actual[0]==len(m)
    assert all(actual[j]==len(m)*(j+1) for j in range(a))
    return actual,parcial

def F(n):
    return Counter({i:n-i-1 for i in range(n-1)})

def recorte(a,l,p,h,u,v):
    m=set()
    cajas=[]
    X=a+p
    H=a+h
    for z in (0,2*l):
        cajas.append((a,z+a,p,h,u,v))
        m.update([(X,z+H),(a+u,z+a+v)])
        y=a+v
        for k in repartir(h-v,a):
            y+=k
            m.add((a,z+y))
        assert y==H
        for k in repartir(2*l-H-a,a)+[a]:
            y+=k
            for x in range(a,X+1,a):
                m.add((x,z+y))
        assert y==2*l
    for x in range(a,X+1,a):
        m.add((x,4*l+a))
    for j in range(5):
        m.add((X+a,a+j*l))
    total,q=cuadro(a,X+a,4*l+a,m,a+l-2,cajas)
    t=F(p+h-u)
    t.update(F(p+h-v))
    for i in (p+h-u-v,p,h):
        t.subtract(F(i))
    assert q==t+t
    for j in range(4*a,a+l-1):
        assert total[j]==q[j]+4*min(j+1,a,a+l-j-1)
    return t

def cancelacion(a,k,r):
    l=a*k+r
    t=recorte(a,l,2*a,a*k-r,a-r,a-r)
    t.update(recorte(a,l,a,(k-1)*a,r,a-r))
    t.update(F(l))
    t.subtract(F(l-a))
    t.update(F(a))
    t.update(F(2*a))
    t.update(F((k-1)*a))
    t.update(F((k-1)*a))
    assert t==F((k+1)*a)+F((k+1)*a)

def esquina(a,s):
    H=s+2
    m={(a,a+1),(2*a,a+1),(3*a,a),(3*a,H)}
    y=a+1
    for i in repartir(H-y,a+1):
        m.update([(a,y+a),(2*a-1,y+i)])
        y+=i
    assert y==H
    m.update((j*a,H+a+1) for j in range(1,4))
    total,q=cuadro(a,3*a,H+a+1,m,s,[(2*a-1,a,a+1,s-a+2,1,1)])
    for j in range(2*a+1,s+1):
        assert total[j]==q[j]

if __name__=='__main__':
    n=p=c=e=0
    for a in range(2,13):
        for b in range(2*a,10*a+1):
            n+=recorrido(a,b)
            perdida(a,b,b//a+3)
            p+=1
        for s in range(2*a*(a+1),2*a*(a+1)+2*a+1):
            esquina(a,s)
            e+=1
        for k in (a+4,10*a):
            for r in range(1,a):
                cancelacion(a,k,r)
                c+=1
    print('Separaciones de 2 a 12')
    print('Pulsos',n,'períodos de pérdida',p)
    print('Parejas de recortes',c,'esquinas de una celda',e)
