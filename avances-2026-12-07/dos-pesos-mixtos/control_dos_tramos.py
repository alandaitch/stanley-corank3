"""Control numérico de calendarios, sin geometrías. Ningún humano revisó este texto."""
from functools import lru_cache

def pares(a,*xs):
    return {v for x in xs for v in (x,a-x)}

def tramos(a,D,m,n):
    h=a//2
    e=m+n
    w=pares(a,*range(1,D//2+1))|({h} if D%2 else set())
    primero=pares(a,1)
    aux=0
    if n==0:
        if D==7:
            w=pares(a,1,2,h-1)|{h}
        primero=w
    elif n==a-1:
        k=D-4
        bloque=set(range((a-k+1)//2,(a+k+1)//2))
        w=pares(a,1,2)|bloque
        primero={a-1}|bloque
        aux=1
    elif D==6:
        if n<=h and 4*m<=3*a+2*n+3:
            primero={a-1,a-2,h}
            w=pares(a,1,2,h)
        else:
            x=1 if n<=h or a==7 else (a-1)//3
            w=pares(a,1,2,2+x)
    elif D==7 and e<h:
        primero={a-1,h,1}
    elif D==8 and e<=a-3:
        primero=pares(a,1,2)
    elif D==9 and e<=3*h-1:
        primero=pares(a,1,2)|{h}
    assert len(w)==D and all(a-z in w and 0<z<a for z in w)
    assert primero<=w
    return tuple(sorted(primero)),tuple(sorted(w-primero-{aux})),aux

@lru_cache(None)
def perdidas(a,turnos,z):
    cantidades=[sum(t>=j for t in turnos) for j in range(1,a+1)]
    disponibles=[i for i,q in enumerate(cantidades) if q>0]
    assert len(disponibles)>=z
    # Pagar sobre una fila impar no cuesta AA. Sobre una par cuesta uno.
    # Las demandas máximas en las últimas d filas dominan todas las menores.
    tope=sum(t//2 for t in cantidades)
    resultado=[]
    for d in range(a+1):
        g=min(z,d//2)
        finales=[i for i in disponibles if i<d]
        assert len(finales)>=g
        elegidas=set(sorted(finales,key=lambda i: -cantidades[i]%2,reverse=True)[:g])
        resto=sorted((i for i in disponibles if i not in elegidas),key=lambda i:cantidades[i]%2,reverse=True)
        elegidas.update(resto[:z-g])
        oferta=tope-sum(cantidades[i]%2==0 for i in elegidas)
        resultado.append(sum(turnos)-z-2*oferta)
    return resultado

print('Ningún humano revisó este texto.')
print('a  calendarios  mínimo de oferta menos objetivo')
for a in range(7,26):
    casos=0
    margen=a*a
    for D in range(a-1,5,-2):
        for m in range(a):
            for n in range(m+1):
                p,q,aux=tramos(a,D,m,n)
                S=D*a//2-m-n
                for d,(l1,l2) in enumerate(zip(perdidas(a,p,m),perdidas(a,q,n-aux))):
                    casos+=1
                    assert S-l1-l2>=0 and (S-l1-l2)%2==0
                    if not aux:
                        assert 3*(l1+l2)<=S+2, (a,D,m,n,d,p,q,l1,l2,S)
                    sobrante=(S-l1-l2)//2-S//3
                    assert sobrante>=0, (a,D,m,n,d,p,q,l1,l2,S)
                    margen=min(margen,sobrante)
    print(a,casos,margen)
