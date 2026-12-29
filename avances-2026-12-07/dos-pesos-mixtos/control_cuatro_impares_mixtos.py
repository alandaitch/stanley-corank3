"""Pruebas auxiliares. Python 3, aserciones activas.

Para los tres casos de un triple numerados 0, 1 y 2 como en el texto,
ensayamos un reparto aritmético. Se relaja el presupuesto ignorando
las privadas del triple y el aporte de las libres tras descontar el
mínimo por los dobles desde el triple. Se registran los casos en que
no se encontró reparto por subdivisión en unos y doses. Se comprueba
por separado el ideal del caso especial.
"""
from itertools import permutations, product

def opciones(t,n):
    cap=n-3
    for a in range(cap+1):
      for b in range((cap if t!=0 else a)+1):
        if t==0:
          for e in range(b+1):
            if a+b+e>n:break
            for c in range(cap+1):
              for d in range(c+1):
                for f in range(d+1):
                  yield a,b,d,e,f,c
        elif t==1:
          for d in range(a+1):
            for f in range(d+1):
              yield a,b,d,0,f,0
        else:
          for d in range(cap+1):
            for f in range(d+1):
              yield a,b,d,0,f,0


# Capacidades de las tres filas de unitarios, cota de coste,
# diferencias impares y suma de tamaños compartidos por el triple.
def proyectar(t,n,v):
    a,b,d,e,f,c=v
    Z=[a+b+e,a+d,a+b][t]
    if t==1:Z+=f
    X=[c+d+f,0,d+f][t]
    i,j,k=[(n-a-d-f,n-b-c-d,n-e-c-f),(n-b-a,n-b-d,n-b-f),(n-a-d-f,n-b-d,n-b-f)][t]
    C=n+2-Z-2*X+[2*((c>0)+(d>0)+(f>0)),(b>0)-2*b,2*((d>0)+(f>0))-1][t]
    w=(d-f)%2+(0 if t else (b-e)%2)
    return i,j,k,C,w,Z

def partes(C,h):
    yield ()
    for r in range(3,min((C+3)//2,h)+1):
        for a in partes(C-(2*r-3),r):
            yield (r,)+a

def factible(i,j,k,T,lista):
    G={(i,j,k)}
    for c in lista:
        G={v[:r]+(a-c,)+v[r+1:] for v in G for r,a in enumerate(v) if a>=c}
    return any(sum(l%2 for l in v)<=T for v in G)
def rangos(t,v):
    a,b,d,e,f,c=v
    if t==0:
      for aa,bb,ee in sorted(set(permutations((a,b,e)))):
        for dd,ff,cc in sorted(set(permutations((d,f,c)))):
          yield aa,bb,dd,ee,ff,cc
    else:yield v
def prueba(i,j,k,w,lista,T):
    if min(i,j,k)<0:return False
    H=sum(lista)
    grupos={(0,0)}
    for l in lista:
        grupos|={(a+l,o+l%2) for a,o in grupos}
    return any(a<=j and H-a<=i and T>=(i-H+a)%2+2*((j-a)%2)+o+w for a,o in grupos)


def ensayos():
    especiales=[]
    total=0
    for n in range(7,15):
        ensayos=0
        for t in range(3):
            for v in opciones(t,n):
                i,j,k,C,w,Z=proyectar(t,n,v)
                if min(i,j,k,C,n-Z)<0 or max(v)>n-4:continue
                if t>0 and v[1]>n-5:continue
                for lista in partes(C,n-3):
                    H=sum(lista)
                    limite=min(C-2*H+3*len(lista),(i+j+k-H)//2)
                    for P in range(limite,-1,-1):
                        ensayos+=1
                        T=i+j+k-H-2*P
                        if prueba(i,j,k,w,lista,T):continue
                        rec=False
                        for z in rangos(t,v):
                            ii,jj,kk,_,ww,_=proyectar(t,n,z)
                            if min(ii,jj,kk)<0:continue
                            if factible(ii,jj,kk,T,lista):rec=True
                            if z[1]<z[3] or z[2]<z[4]:continue
                            if t==0 and v[0]>=3 and max(z[0],z[1])<3:continue
                            if prueba(ii,jj,kk,ww,lista,T):break
                        else:
                            if rec:especiales.append((n,t,v,lista,T))
        print(n,'perfiles',ensayos)
        total+=ensayos
    print('Total',total)
    assert especiales==[
        (7,0,(0,0,1,0,1,1),(3,3,3),6),
        (7,0,(1,1,1,0,1,2),(),1),
        (7,0,(3,0,1,0,1,1),(3,3),6)]
    print('Para reserva de dos treses o escalera especial',len(especiales))

def caso_especial():
    def escalera(partes):
        suma=sum(partes)
        j=0
        r=set()
        for k in partes[:-1]:
            j+=k
            r.update((a,b) for a in range(j) for b in range(suma-j))
        return r
    # En ejes 1,3 el uno de la segunda cara va al final.
    caras=[escalera(tuple(2*j for j in fila)) for fila in (
        (1,)*7, (2,2,2,1), (1,1,2,2,1))]
    umbrales=(3,1,1)
    aristas=(12,12,14)
    def en_cubo(v):
        r=[i for i in range(3) if v[i]<umbrales[i]]
        z=tuple(v[i]-umbrales[i] for i in range(3) if i not in r)
        if not r:
            return sum(i//2 for i in z)<=4
        if len(r)==1:
            return z in caras[r[0]]
        if len(r)==2:
            return z[0]<aristas[3-sum(r)]
        return True
    cubo={v for v in product(range(18),repeat=3) if en_cubo(v)}
    cara={(i,j) for i,j,k in cubo if k==0}
    assert cara==escalera((5,2,4,4,3))
    cuarta=escalera((5,2,4,5,3))
    assert cara<=cuarta
    ideal={(i,j,0) for i,j in cuarta}|{(i,j,k+1) for i,j,k in cubo}
    h=[0]*18
    for v in ideal:
        for i in range(3):
            if v[i]:
                assert v[:i]+(v[i]-1,)+v[i+1:] in ideal
        if sum(v)!=17:
            assert any(v[:i]+(v[i]+1,)+v[i+1:] in ideal for i in range(3))
        h[sum(v)]+=1
    # Masas de las seis compartidas, las privadas y las rectas de dos dobles.
    masas=[4,6,4,6,6,4]+[5]*5+[5]*5+[3]+[4]*15
    # Por peso contamos incidencias menos puntos. Los dobles en las
    # compartidas suman 6 y en las privadas 16.
    F1=(3+2)*3-3
    F2=6+16+30-7
    F3=3+5-1
    coef=h+[0]*3
    for _ in range(3):
        coef=[c-(coef[i-1] if i else 0) for i,c in enumerate(coef)]
    esperado=[1]+[0]*20
    for m in masas:esperado[20-m]-=1
    esperado[17]+=F3
    esperado[18]+=F2
    esperado[19]+=F1
    esperado[20]-=1+F1+F2+F3-len(masas)
    assert esperado==coef
    print('Caso especial, vector',h)

if __name__=='__main__':
    ensayos()
    caso_especial()
