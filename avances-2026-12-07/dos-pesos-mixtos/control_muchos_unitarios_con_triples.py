"""Comprobaciones auxiliares. Ejecutar con Python 3 sin -O."""
from collections import Counter

def revisar(filas, ancho, borde=False):
    """Distancias reales a las marcas internas y con toda la franja externa marcada."""
    assert all(len(r) == ancho for r in filas)
    for fuera in [1000, 0]:
        arriba = [fuera] * ancho
        for r in filas:
            a = [0] * ancho + [1000 if borde else fuera]
            for x in range(ancho-1, -1, -1):
                if r[x] != '0':
                    a[x] = 1 + min(a[x+1], arriba[x])
                assert a[x] == int(r[x]), (x, r, a[x])
            arriba = a
    T,J,C,k = map(''.join(filas).count, '0123')
    assert T+J+C+k == ancho*len(filas)
    return k, C, J, 2*T-J

def dibujos():
    diez = """0000000000 0011100000 0022210000 1121021000 2221002100
    2102100210 2100211210 0210022210 0021121000 0002221000"""
    doce = """101010101010 212121212121 323232323210 103210210321
    212101321210 323212210321 321023321210 102121032321
    213232110210 322103221321 210212102210 321323213321"""
    assert revisar(diez.split(),10)[:3] == (0,24,23)
    assert revisar(doce.split(),12) == (26,49,46,0)
    print("Piezas de diez y doce verificadas")
    for n in range(1,60):
        assert revisar(['100']+['210','321']*n,3,True) == (n,2*n,2*n+1,3)
        for f in range(n+1):
            barras = ['10'*f+'0'*(n-f), '21'*f+'1'*(n-f), '32'*f+'2'*(n-f)]
            assert revisar(barras,n+f,True)[:3] == (f,n+f,n+f)
            a = [r+d for r,d in zip(barras,'001')]
            assert revisar(a,n+f+1)[:3] == (f,n+f,n+f+1)
    print("Franjas y borde impar verificados")
    cant = 0
    for e in range(8):
        for z in range(8):
            for v in range(8):
                if e+z+v < 6:
                    continue
                K = 3*e+2*z+v
                ab = ['210'*e+'10'*z+'0'*v, '321'*e+'21'*z+'1'*v]
                for n in range(5):
                    r = ['100'*e+'00'*z+'0'*v]+ab*n
                    assert revisar(r,K)[:3] == (n*e,n*(2*e+z),n*(2*e+2*z+v)+e)
                    cant += 1
    print("Capas de dobles",cant)
    periodo = "0211 0022 1110 2221 2102 2100".split()
    cant = 0
    for K in range(6,121):
        w = K//4
        for completo in (False,True):
            for P in (1,2,7):
                r = []
                for i in range(6*P):
                    if completo:
                        c = str(i%3)*(K%4)+''.join(periodo[(i+j)%6] for j in range(w))
                    else:
                        c = '0'*(K-4)+periodo[i%6]
                    r.append(c)
                cap = ''.join('1' if c=='2' else '0' for c in r[0])
                k,C,J,F = revisar(['0'*K,cap]+r,K,True)
                assert k==0
                if completo:
                    assert C==(2*K+w)*P and J==2*K*P+cap.count('1')
                else:
                    assert C==9*P and J==8*P+1
                cant += 1
    print("Dibujos periódicos",cant)

def Q(n):
    return n*(n-1)//2

def ejemplos(i,l,m,v,z,e):
    """Una recta A y todas las otras ordinarias. Cómputo por multiplicidades."""
    u,b,t = i+v,l+z,m+e
    W,B = u+2*b+3*t-5,i+2*l+3*m-5
    K,G = W-B,W-B+t
    assert B>0 and K==v+2*z+3*e and v+z+e>=6 and t>0
    p,a = [0,u,b,t],[0,i,l,m]
    masses = Counter({B+5:1})
    R = int(m==0)
    for j in (1,2,3):
        for g in range(j,4):
            c = Q(p[j])-Q(a[j]) if j==g else p[j]*p[g]-a[j]*a[g]
            masses[j+g] += c
            if g<3 and j+g>=3:
                R += c
    delta = W-sum(max(0,h-5)*c for h,c in masses.items())
    H = Q(W+1)-sum(Q(max(0,h-5)+1)*c for h,c in masses.items())
    k = sum(c for h,c in masses.items() if h>=5)-delta-1
    if delta<0 or k<=0:
        return None
    C = m4 = masses[4]
    C += 2*k+delta
    d = v+z+e
    T = 1-(u+b+t)+sum(c for c in masses.values())+i+l+m-2
    F = i*d+v*(u+b+t-2)
    M = masses[3]-m*d-e*(u+b+t-2)
    J = 2*T-F
    eta = J-C
    tau = 1-t+max(0,m-1)+Q(t)-Q(m)
    assert C==sum(max(0,h-3)*c for h,c in masses.items())-W-2
    assert J-2*C+k==M and H==T+J+C+k and eta==R-tau
    D = W+K
    if K>=1000*(t+1) and u>=10000*(t+1):
        if F>=D:
            Y = (t+1)*W
            h = K//2
            q = h*((W+1)//2)-Q(h+1)-(W%2)*((K-delta)//2)
            assert 0<=H-4*q<=D
            p = max((k+11)//12, (C-q+2)//3,(k-F+D+6)//9,(-M+4)//5)
            assert H-7*D>=64*p
            if C>=19*p:
                assert max(k%3,k-9*p)<=F-D+2 and C-3*p<=q and M>=-5*p
                return '3a'
            assert C<=7*Y and F>=D+24*C and 1000*tau<=C
            if C>=100:
                s=tau+(C+h-3)//(h-2)
                assert 24*s+52*((s+2)//3)<=C
            else:
                assert R>=1 and t==1
            return '3b'
        assert v<=1 and 10*l>=i*K and 100*z>=49*K
        rho = 0 if K%2==0 else (1 if v else 3)
        q0=l-2*K
        if rho==3:
            H-=6*q0+3
            C-=2*q0
            k-=q0
            M+=q0-1
            F-=3
        elif rho==1:
            H-=2*q0
            M-=q0
            F-=q0
        h = (K-rho)//2
        q = h*((W+1)//2)-Q(h+1)-(W%2)*min(h,(K-delta)//2)
        L = H-4*q
        p = (t+1)*l+K*K
        assert F>=2*L+10 and 0<=L<=3*i+9*t+17*K
        assert 500*p<=l*K and 0<=k<=2*p and C>=69*p and M>=-3*p and M-F<=2*l
        assert (K-rho)//8*(B//14)>=3*p
        for MM in (M+5*p,M+8*p):
            FF=F-k%3
            j = (max(0,MM-FF+2*L)+7)//8
            assert j<=2*p and 8*j<=MM and 3*j<=q-16*p-(C-19*p)
        return '4.'+str(rho)
    assert i>=5000*G
    q0=max(l-2*K,0)
    k1=k-q0*e
    a1=m4+delta-q0*z
    eta1=eta-q0*(v+z)-e
    assert 0<=k1<=3*K*G and e*(i-K)<=a1<=i*e+3*K*G
    assert -K-e<=eta1<=i*z+4*K*G
    rho=v+2*z
    if 10*rho>=K:
        P=(K+e+1) if e else 0
        C0=9*P
        J1=eta1+P-int(P>0)
    else:
        P=400*G
        C0=(2*K+K//4)*P
        J1=eta1+(K//4)*P-K
        assert J1>=0
        J1+=K
    assert J1>=0 and C0<=a1
    filas = (k1+K//2-1)//(K//2)+(a1-C0+K-1)//K
    Nf = (B-2*q0-1-6*P-2*(P>0)-3*filas)*K
    assert Nf>=0
    if 10*rho>=K:
        assert 2*Nf-3*J1>=Nf//K+2*K
        return '5a' if e else '5a sin triples exteriores'
    assert Nf-2*J1>=K
    return '5b'

if __name__ == '__main__':
    dibujos()
    casos=[(0,0,2,40000,60000,1),(0,0,2,120000000,0,10998),
           (50000,10**9,3,0,2000,0),(50000,10**9,3,1,2000,0),
           (50000,10**9,2,0,2000,1)]
    for e in range(12):
        for z in range(10):
            for v in range(10):
                if v+z+e>=6:
                    K=v+2*z+3*e
                    for l in (0,2*K,2*K+1,10**8):
                        casos.append((5000*(K+4+e),l,4,v,z,e))
                        if e:
                            casos.append((5000*(K+e),l,0,v,z,e))
    res=Counter(ejemplos(*c) for c in casos)
    res.pop(None,None)
    assert len(res)==8
    print("Ejemplos con una recta y demás parejas ordinarias",dict(sorted(res.items())))
