"""Control independiente del cuarto inserto, sin módulos externos."""

from itertools import combinations, combinations_with_replacement, product, accumulate
from collections import Counter
from math import comb
from platform import python_version


def impares(t,n):
    a,b,e,d,f,c=t
    grados=[a+b+e,a+d+f,b+d+c,e+f+c]
    return tuple((n-g)%2 for g in grados)


def revisar_paridades():
    """Usa el mínimo de unos buscando todas las paridades admisibles."""
    total=Counter()
    for n in (32,33):
        for m in range(7):
            valores=[1]*(m if n%2==0 else 6-m)+[2]*(6-m if n%2==0 else m)
            configuraciones={tuple(1 if i in I else 2 for i in range(6))
                             for I in combinations(range(6),valores.count(1))}
            cota_original=min(sum(impares(t,n)) for t in configuraciones)
            for T in range(14):
                for q in range(9):
                    for no_tres in range(q+1):
                        # Reducción numérica. Cada impar mayor que tres cuesta al menos nueve.
                        if T%2!=q%2 or T+q<cota_original:
                            continue
                        if 3*q+6*no_tres > T+2*valores.count(1):
                            continue
                        usar_tres=(m==2 and T==0) or (m==6 and T<=1)
                        assert not usar_tres or q-no_tres>=2
                        exito=False
                        for t in configuraciones:
                            a,b,e,d,f,c=t
                            if b<e or d<f:
                                continue
                            p1,p2,p3,p4=impares(t,n)
                            if usar_tres and not (p3==p4==1 and b%2==e%2 and d%2==f%2):
                                continue
                            q12=q-2*usar_tres
                            gastos=[]
                            for j in range(q12+1):
                                costo=(p1-j)%2+(p2-q12+j)%2
                                costo+=2*((p3-usar_tres)%2)+(b-e)%2+(d-f)%2
                                gastos.append(costo)
                            if min(gastos)<=T:
                                exito=True
                                assert (T-min(gastos))%2==0
                        assert exito,(n,m,T,q,no_tres)
                        total[m]+=1
    print("Clases de paridad por número de tamaños malos",dict(sorted(total.items())))


def capacidades(n,t):
    a,b,e,d,f,c=t
    return [n-a-b-e,n-a-d-f,n-b-d-c,n-e-f-c]


def comprobar_chicas():
    num=0
    for n in (32,33,47,120):
        for cinco in combinations_with_replacement((0,1,2,3,7,11,12,19,25,29,30,35),5):
            e,f,d,b,c=cinco
            if c>=30:
                continue
            for s in (0,1,2):
                a=n-s+1-sum(max(0,x-1)for x in cinco)
                if a<c or a>=n:
                    continue
                # Fuerza una partición posible de las otras cuatro aristas incidentes.
                if not any(max(sum(cinco[i] for i in I),sum(cinco[i] for i in J))<=n-a
                           for I in combinations(range(5),2)
                           for J in combinations([i for i in range(5)if i not in I],2)):
                    continue
                cap=capacidades(n,(a,b,e,d,f,c))
                assert min(cap)>=0 and min(cap[2:])>=2*s
                num+=1
    print("Perfiles de capacidad con s pequeño",num)


def cotas():
    total = 0
    for g in range(7):
        for X in range(g,20):
            for H in range(31):
                for T in range(H//3+6):
                    if T< H+2*X-4*g:
                        continue
                    assert H+X<=31 and T+X<=19
                    total += 1
    print("Perfiles de margen con T escaso",total)
    for s in range(3,9):
        assert 32-6+s>=4*s
    for s in range(9,300):
        assert s+3<=2*(s-3)
        for k in range(3,s+1):
            assert 32-12+2*s-3*(k-1)+k+4*(k-3)>2*s


def esquinas(partes):
    m=sum(partes)
    return [(c-1,m-c-1) for c in list(accumulate(partes))[:-1]]


def prueba_cubo(n,t):
    """Pesos de aristas cero o uno. Una clase doble distinta por arista positiva."""
    a,b,e,d,f,c=t
    A,B,C,D=capacidades(n,t)
    grupos=[[a]+[1]*A+[e]+[b],[a]+[1]*B+[f]+[d],[b]+[1]*C+[c]+[d]]
    capas=[esquinas([2*z for z in G if z])for G in grupos]
    E=esquinas([2*e+1]+[2]*(b-e+C)+[2*c+1]+[2]*(d-f)+[2*f+1])
    proy=esquinas([2*b+1]+[2]*(C+c)+[2*d+1])
    assert D==b-e+C+d-f
    assert all(any(p>=x and q>=y for p,q in E)for x,y in proy)
    # Esquinas desplazadas de las caras y del núcleo.
    J={(2*i+2,2*j+2,2*(n-3-i-j)+2)
       for i in range(n-2) for j in range(n-2-i)}
    for i,capa in enumerate(capas):
        for x,y in capa:
            gen=[x+1,y+1]
            gen.insert(i,0)
            J.add(tuple(gen))
    for j,k in enumerate([d,b,a]):
        if not k:
            J.add(tuple(2*n*(i==j)for i in range(3)))
    XY={(x,y)for x,y,z in J}
    assert all(any(a>=x and b>=y for a,b in proy)for x,y in XY)
    assert set(proy)<=XY
    M={(x,y,z+1)for x,y,z in J}|{(x,y,0) for x,y in E}
    masses=[2+2*k for k in t]+[3]*(A+B+C+D)+[4]*comb(n,2)
    N=2*n+4
    h=[]
    for grado in range(2*n+2):
        h.append(comb(grado+2,2)-sum(comb(max(0,grado+2-N+w),2) for w in masses))
    for i in range(2*n+1,-1,-1):
        assert len(M)==h[i],(n,t,i,len(M),h[i])
        sig=set()
        for p in M:
            assert min(p)>=0 and sum(p)==i
            for j,v in enumerate(p):
                if v:
                    sig.add(p[:j]+(v-1,)+p[j+1:])
        M=sig
    return len(h)


def margenes():
    # Parámetros de CC en el caso de dos activas y un vértice grande.
    num=0
    for n in (32,33,48,120,137):
        for r1,r2 in product((1,2,7,12,25,46,59,62,80,104), repeat=2):
            for t1 in (3,4,6,7,17,39,52,93):
                for t2,t3 in product((0,1),repeat=2):
                    Z1,Z2=r1+2,r2+2
                    F1=n-Z1-t2-t3
                    F2=n-Z2-t1-t3
                    S=t1-1
                    cota=n-S-r1-r2-1
                    if min(F1,F2)<0 or r1+r2+4>n+1 or cota<=0:
                        continue
                    for P1 in {0,1,F1//2}:
                        for P2 in {0,1,F2//2}:
                            if P1*2>F1 or P2*2>F2:
                                continue
                            R=cota-(P1+P2+1)//2
                            if R<=0:
                                continue
                            assert R+2+max(t1-2,r2)+max(t2-2,r1)<=n
                            def acepta(F,P,otro):
                                z=max(0,otro-t3)
                                return F>=z+int(F==2*P and P>0 and z>0)
                            assert acepta(F1,P1,r2)or acepta(F2,P2,r1)
                            num+=1
    print("Elecciones de dos activas con vértice grande",num)


if __name__=='__main__':
    assert __debug__
    print("Python",python_version())
    cotas()
    revisar_paridades()
    comprobar_chicas()
    margenes()
    casos=coef=0
    for n in (6,9,12,15):
        for t in product((0,1),repeat=6):
            if t[1]>=t[2] and t[3]>=t[4]:
                coef+=prueba_cubo(n,t)
                casos+=1
    print("Cubos y cuarto inserto",casos,"coeficientes comparados",coef)
