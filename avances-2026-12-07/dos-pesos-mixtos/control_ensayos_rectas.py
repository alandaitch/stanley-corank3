"""Control independiente de los ensayos de un punto y una recta."""
from collections import Counter
from itertools import product
from control_rectas_sin_asignar import geometrias


def local():
    h=Counter()
    # Tres colores en una incidencia se representan por los bits 0,1,2.
    for u,v in product(range(1,7),repeat=2):
        for salidas in range(8):
            # Todo color sin salida debe figurar en ambas incidencias.
            faltan=7^salidas
            if (u&v&faltan)!=faltan:continue
            h['listas']+=1
            if salidas.bit_count()==1:
                a,b=[j for j in range(3) if faltan>>j&1]
                c=salidas.bit_length()-1
                assert (b-a)%3+(a-b)%3==3
                assert len({a,b,c})==3
                assert all((u>>i & v>>i & 1) for i in [a,b])
                h['dos sentidos']+=1
                continue
            assert salidas.bit_count()>=2
            h['con cambio']+=1
    print('grado dos', sorted(h.items()))


def prueba(m,L,cuenta):
    h=1-len(L)+sum(r.bit_count() for r in L)-m
    v=2*h+1
    T=(m-1)*v+1
    assert h>=m-2 and v>=len(L)
    for j in range(m):
        masas=[r.bit_count()+(T-1)*((r>>j)&1) for r in L]
        f=sum((r>>j)&1 for r in L)
        grandes=[a for a in masas if a>=T]
        assert len(grandes)==f
        assert sum(grandes)-(f-1)*T==T+m-1<2*T
        assert max(a for a in masas if a<T)<=m-1
        assert (v-f)*(m-1)<T+m-1
        for q in range(2*h+1):
            assert q*(m-1)<T
        cuenta['puntos']+=1
    for r in L:
        k=r.bit_count()
        z=k*(m-k)+1
        masas=sorted([(r&s).bit_count()*z+(s&~r).bit_count() for s in L],reverse=True)
        assert masas[0]==k*z
        b=sum(bool(r&s) for s in L)-1
        assert b==sum(sum(bool(s>>i&1) for s in L)-1 for i in range(m) if r>>i&1)
        assert sum(a-z for a in masas[1:b+1])==k*(m-k)
        assert sum(masas[1:b])<b*z<=sum(masas[1:b+1])
        cuenta['rectas']+=1
    return h,T


if __name__=='__main__':
    assert __debug__
    local()
    for m in range(3,8):
        c=Counter()
        for L in geometrias(m):
            if len(L)==1:continue
            h,t=prueba(m,L,c)
            if m==7 and all(r.bit_count()==3 for r in L):
                assert (h,t)==(8,103)
                c['planos']+=1
        print(m,sorted(c.items()))

    # Promediar dos asignaciones para las mismas aristas prescritas.
    from itertools import permutations
    c=Counter()
    for m in (3,4):
        for L in geometrias(m):
            if len(L)==1:continue
            for a in product((1,2,5), repeat=m):
                masas=[sum(a[i] for i in range(m) if r>>i&1) for r in L]
                base=sum(ai**2*(sum(r>>i&1 for r in L)-1) for i,ai in enumerate(a))
                assert sum(x*x for x in masas)==base+sum(a)**2
                for t in permutations(masas):
                    delta=sum((x-y)**2 for x,y in zip(masas,t))
                    aporte=sum((x+y)**2 for x,y in zip(masas,t))-4*base
                    assert 4*sum(a)**2-aporte==delta
                    assert (aporte>=4*sum(a)**2)==(list(t)==masas)
                    c['promedios']+=1
                    if not delta:c['igualdades']+=1
    print('polarización',sorted(c.items()))
