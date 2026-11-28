"""Variante D prima. Verifica sus cadenas y las cuentas de la demostración."""
from collections import Counter
from math import comb
from control_incidencias import espacios, perfil


def construir(datos, stats, literal=True):
    K, k, J, beta, R = datos
    b=beta[0]
    assert b >= k//2+(J-1)*(J+2)//2
    assert k*K+k*(k-1)//2 == sum((i+1)*x for i,x in enumerate(beta))
    filas=[k]*K+list(range(k-1,0,-1))
    p=J
    v=R[:]
    reservas=[]
    cargos=[]
    usados=[0]*(J+1)
    W=0
    T=0
    while p and any(v[1:p+1]):
        area=sum(filas)
        assert area == sum(v[1:p+1])+v[1]+b-W
        if literal:
            for l,h in enumerate(reservas):
                pendientes=sum(u>h for u in filas) if len(filas)<=p else 0
                assert cargos[l]+pendientes<=J-l-1
        assert len(filas)>p, ('agotamiento',datos,filas,p,v)
        cap=filas[p]+p
        oferta=[min(k,cap-i) for i in range(p+1)]
        q=0
        while q<p and v[q+1]>=oferta[q+1]:
            q+=1
        assert all(v[i]>v[i+1] or v[i+1]==0 for i in range(1,p))
        cadena=[]
        if q:
            for i in range(1,q+1):
                cadena.append(oferta[i])
                v[i]-=oferta[i]
                usados[i]+=oferta[i]
            for i in range(q+1):
                perdido=filas[i]-oferta[i]
                if perdido:
                    stats['filas_comprimidas']+=1
                    if literal:
                        anteriores=[l for l,h in enumerate(reservas) if filas[p]<h<filas[i]]
                        assert len(anteriores)>=perdido
                        for l in anteriores[:perdido]:
                            cargos[l]+=1
                W+=perdido
            T+=oferta[0]-oferta[1]
            W+=oferta[0]-oferta[1]
            del filas[:q+1]
        for i in range(q+1,p+1):
            if not v[i]:
                continue
            assert v[i]<oferta[i]
            cadena.append(v[i])
            usados[i]+=v[i]
            for _ in range(1+(i==1)):
                c=min(f for f in filas if f>=v[i])
                if literal:
                    anteriores=[l for l,h in enumerate(reservas) if v[i]<=h<c]
                    assert len(anteriores)>=c-v[i]
                    for l in anteriores[:c-v[i]]:
                        cargos[l]+=1
                W+=c-v[i]
                filas.remove(c)
                cargos.append(0)
                reservas.append(c)
        assert all(a>b_ or a==b_==k for a,b_ in zip(cadena,cadena[1:]))
        assert T<=k//2
        if literal:
            assert W==T+sum(cargos)
        stats['rondas']+=1
        p=q
    assert usados[1:]==R[1:]


def main():
    stats=Counter()
    for n,bl in espacios():
        data=perfil(n,bl)
        if data:
            construir(data,stats)
            stats['espacios']+=1
    # El generador anterior privilegia ejemplos geométricos pequeños.
    # Familias de diseños: parámetros certificados de planos proyectivos primos.
    for q in (17,19,23,29,31,37,41):
        K,k,J=q+1,q*q,q-1
        B=[q*q+q]*(J+1)
        construir((K,k,J,B,[sum(B[i:]) for i in range(J+1)]),stats)
        stats['parametros_planos']+=1
    print(dict(sorted(stats.items())))

if __name__=='__main__':
    main()
