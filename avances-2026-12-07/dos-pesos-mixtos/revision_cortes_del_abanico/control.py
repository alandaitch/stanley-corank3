"""Control independiente del último pivote. Python 3.12."""
from functools import cache
from itertools import permutations, product


@cache
def formas(l,r):
    """Paréntesis binarios de un intervalo en preorden."""
    if r-l==1:
        return ((),)
    return tuple(((l,i,r),)+a+b for i in range(l+1,r)
                 for a in formas(l,i) for b in formas(i,r))


def abanico(P,s,forma,ejes):
    origen = {(0,len(s)-1):(0,0,0)}
    cajas = []
    for (l,i,r), eje in zip(forma,ejes):
        b = origen.get((l,r))
        if b is None or b[0]>=P:
            continue
        u,v = s[i]-s[l],s[r]-s[i]
        t = ((P,u,v),(u,P,v),(u,v,P))[eje]
        x,y,z = b
        p = (min(P,x+t[0]), y+t[1], z+t[2])
        cajas.append((b,p,eje))
        j,k = ((1,2),(0,2),(0,1))[eje]
        if i-l>1:
            d = list(b)
            d[k] += v
            origen[l,i] = tuple(d)
        if r-i>1:
            d = list(b)
            d[j] += u
            origen[i,r] = tuple(d)
    return cajas


def correcto(cajas):
    for t,(b,p,_) in enumerate(cajas):
        for a,q,_ in cajas[:t]:
            if all(b[i]<q[i] and a[i]<p[i] for i in range(3)):
                return False
    # Cada cara inferior interna debe estar cubierta en toda su área.
    for b,p,_ in cajas:
        for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
            if not b[i]:
                continue
            area = (p[j]-b[j])*(p[k]-b[k])
            for a,q,_ in cajas:
                if q[i]==b[i]:
                    area -= max(0,min(q[j],p[j])-max(a[j],b[j]))*max(0,min(q[k],p[k])-max(a[k],b[k]))
            if area:
                return False
    return True


def comprobar(k):
    pesos = [2**(k+1)-2**i for i in range(k+1)]
    total = buenos = giro = auxiliar = menores = 0
    orientaciones = [(0,)+o for o in product(range(3),repeat=k-2)]
    for P in pesos:
        rayos = [d for d in pesos if d!=P]
        area_objetivo = (sum(rayos)**2-sum(d*d for d in rayos))//2
        ordenes = [tuple(sum(w[:i]) for i in range(k+1)) for w in permutations(rayos)]
        @cache
        def compatibles(y,z):
            # Un bit por orden cuya escalera contiene el rectángulo.
            return sum(1<<i for i,s in enumerate(ordenes) if any(y<=v<=s[-1]-z for v in s[1:-1]))

        for s,forma,ejes in product(ordenes,formas(0,k),orientaciones):
            total += 1
            cajas = abanico(P,s,forma,ejes)
            if not correcto(cajas):
                continue
            buenos += 1
            posibles = (1<<len(ordenes))-1
            area = 0
            positivo = False
            for b,p,e in cajas:
                if p[0]==P:
                    posibles &= compatibles(p[1],p[2])
                    area += (p[1]-b[1])*(p[2]-b[2])
                    positivo |= b[0]>0
            assert posibles and area<=area_objetivo
            hubo = any(ejes)
            assert hubo==(area<area_objetivo)
            giro += int(any(e for b,p,e in cajas))
            menores += int(area<area_objetivo)
            auxiliar += int(positivo)
    print(k,total,buenos,giro,auxiliar,menores)


if __name__=='__main__':
    print('Rayos, casos, válidos, con giro visible, con masa auxiliar, inclusión estricta')
    for k in range(2,6):
        comprobar(k)
