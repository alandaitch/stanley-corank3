"""Ensayo independiente con capacidades dispersas y acumulación por nivel."""
from collections import Counter
from math import isqrt,comb


class Capacidades:
    def __init__(self,n):
        self.maximo = n-1
        self.usados = set()
        self.libres = n-1
        self.suma=comb(n,2)
        self.exceso=0
    def contiene(self,v):
        return 1<=v<=self.maximo and v not in self.usados
    def consumir(self,x,y):
        assert self.contiene(x) and 0<y<=x
        self.suma-=x
        self.exceso+=x-y
        self.libres-=1
        if x!=self.maximo:
            self.usados.add(x)
        else:
            self.maximo-=1
            while self.maximo in self.usados:
                self.usados.remove(self.maximo)
                self.maximo-=1
    def minimo(self,v):
        x=v
        while not self.contiene(x):
            x+=1
            assert x<=self.maximo
        self.consumir(x,v)
    def altas(self,t):
        v=[]
        x=self.maximo
        while len(v)<t:
            if self.contiene(x):v.append(x)
            x-=1
        return v


def plano(q,menor):
    n=q*q+q+1
    return n,({q+1:menor},{q+1:n-menor})


def parametros(n,listas):
    demandas=[]
    picos=[]
    h=0
    b=0
    r=0
    assert sum(a*comb(m,2) for L in listas for m,a in L.items()) == comb(n,2)
    for L in listas:
        h+=max(L)-1
        b+=sum(L.values())
        v=[sum(a*max(0,m-1-i) for m,a in L.items()) for i in range(1,max(L)-1)]
        demandas.append(v)
        t=isqrt(2*v[0])
        r+=t
        picos.append(L[max(L)]-t)
    D=min(picos)-2*h
    P=1+isqrt(1+2304*h*h//D)
    apto=D>=40*h and b>=r+14*h+4*h*P+comb(P+1,2)
    return demandas,h,b,r,D,P,apto


def ejecutar(n,listas):
    demandas,h,b,r,D,P,apto=parametros(n,listas)
    C=Capacidades(n)
    cuenta=Counter()
    pendientes=comb(n,2)-b
    ultimo=False
    for e,valores in enumerate(demandas):
        v=valores[:]
        saldo=[0]*len(v)
        cola=[]
        while v or cola:
            F=C.libres
            assert pendientes==C.suma+C.exceso-b
            assert C.maximo==F+len(C.usados)
            if v:
                p=len(v)
                assert F>p
                assert all(x-y>=D for x,y in zip(v,v[1:]))
                f=C.altas(p+1)
                assert all(F-i<=x<=F+2*h-i for i,x in enumerate(f))
                final=F<32*h
                if final and not ultimo:
                    ultimo=True
                    vivos=p+sum(len(t) for t in demandas[e+1:])
                    assert vivos<=P or not apto
                    assert C.exceso<=r+10*h
                    cuenta['vivos']=vivos
                z=0
                while z<p:
                    if final:
                        if v[z]<f[z+1]:break
                    elif v[z]<=2*F-18*h:
                        break
                    z+=1
                nueva=[0]*p
                for j in range(z):
                    x=f[j+1]
                    if not j:C.consumir(f[0],x)
                    C.consumir(x,x)
                    nueva[j]=x
                    v[j]-=x
                proxima=[0]*(p-z)
                if final:
                    proxima=[]
                    for j in reversed(range(z,p)):
                        x=v[j]
                        C.minimo(x)
                        if j==0:C.minimo(x)
                        nueva[j]=x
                else:
                    limite=cola[0] if cola else 0
                    for j in reversed(range(z,p)):
                        bajo=max(v[j]//2+1,limite+1)
                        x=max(bajo,nueva[j+1]+1 if j+1<p else 1)
                        while not (C.contiene(x) and C.contiene(v[j]-x)):
                            x+=1
                            assert x<=bajo+5*h
                        assert x-bajo<=5*h
                        y=v[j]-x
                        assert 0<y<x<=F-2*h
                        C.consumir(x,x)
                        C.consumir(y,y)
                        cuenta['dobles']+=1
                        cuenta['desplazamiento máximo']=max(cuenta['desplazamiento máximo'],x-bajo)
                        nueva[j]=x
                        proxima[j-z]=y
                        if j==0:
                            C.minimo(x)
                            C.minimo(y)
                v=v[:z]
                if v and v[-1]==0:v.pop()
                assert not v or v[-1]>0
                if proxima:assert len(v)==z
            else:
                nueva=[]
                proxima=[]
            cadena=nueva+cola
            assert all(x>y for x,y in zip(cadena,cadena[1:]))
            for i,x in enumerate(cadena):
                saldo[i]+=x
            for i,x in enumerate(nueva):
                pendientes-=x*(2 if i==0 else 1)
            for j,x in enumerate(proxima,z if proxima else 0):
                pendientes-=x*(2 if j==0 else 1)
            cola=proxima
        assert saldo==valores
    assert pendientes==0 and C.suma+C.exceso==b
    if apto:
        assert C.exceso<=r+14*h+2*h*P
    print(n,'apto',apto,'D',D,'P',P,'W',C.exceso,dict(cuenta))


if __name__=='__main__':
    assert __debug__
    for q in (256,512,2048):
        n=q*q+q+1
        ejecutar(*plano(q,n//2))
