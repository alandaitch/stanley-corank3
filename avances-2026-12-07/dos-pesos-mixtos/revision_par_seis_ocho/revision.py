"""Control de PSEX1 por recurrencia de distancias y polinomios."""
from collections import Counter


def rect(a,b,k=0):
    return Counter(x+y+k for x in range(a) for y in range(b))


def verificar(c,A):
    P,L=c+2,c+4
    N=0
    for indice,(r,H,d,h) in enumerate([(3,c+6,c,3),(3,c+3,c-1,1),(c-1,3*c-3,c-3,c-1)]):
        puntas={(r,c),(P,H),(P+L,h+d)}
        j=d
        while j<L:
            puntas.add((P+j,h+d-j))
            j+=c
        m=(j-d)//c
        if indice==2:
            puntas.add((c,2*c-1))
        bases=(r,0,h-m*c)
        cimas=(c,H,h+d)
        for x,b,t in zip((0,P,P+L),bases,cimas):
            for k in range(4):
                puntas.add((x,b-k*c))
                puntas.add((x,t+(k+1)*c))
        for x,y in puntas:
            assert x+A>=c
            for a,b in puntas:
                if (x,y)<(a,b):
                    assert max(x+y,a+b)-x-min(y,b)>=c
        D={}
        Q=[Counter(),Counter(),Counter()]
        for y in range(max(cimas)+4*c,min(bases)-2*c,-1):
            for x in range(P+L,-A,-1):
                i=0 if x<=0 else 1 if x<=P else 2
                a=0 if (x,y) in puntas else 1+min(D.get((x+1,y),10**6),D.get((x,y+1),10**6))
                D[x,y]=a
                if not bases[i]-2*c<y<=cimas[i]+2*c:
                    continue
                N+=1
                assert a<=max(A,L)+c-2
                if y<=bases[i] or y>cimas[i]:
                    techo=bases[i] if y<=bases[i] else cimas[i]
                    assert a==(0,P,P+L)[i]-x+(techo-y)%c
                else:
                    Q[i][a]+=1
        assert Q[0]==rect(A,c-r,r)
        assert Q[2]==rect(L,d)+Counter({k:m*v for k,v in rect(L,c).items()})
        V=Q[1]+rect(P,d)
        V.subtract(rect(P,r))
        assert max(V)<=2*c+2
        assert all(V[i]==(i+1)*V[0] for i in range(c))
        assert (V[0],V[c]-c*V[0],V[c+1]-c*V[0],sum((-1)**i*v for i,v in V.items()))==(
            (2,1,2,2),(2,0,0,-2),(3,-3,-5,-2))[indice]
        if indice==1:
            F=rect(P,c-1)+rect(P,c-1)+rect(c-1,1,c-1)+rect(3,3,c-1)
            F.subtract(rect(3,2,c))
            assert V==F
    return N


for c in (6,8):
    n=sum(verificar(c,A) for A in range(c+2,8*c+3))
    print('c',c,'cruces',3*(7*c+1),'celdas',n)
