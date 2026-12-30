"""Siete cajas. Verificación independiente con formas en doce variables."""
from collections import Counter
from functools import lru_cache, total_ordering
from itertools import combinations, combinations_with_replacement, permutations, product

VAL = (80,240,50,100,30,40,20,10,10,20,20,33)


@total_ordering
class L(tuple):
    def __add__(self,other):
        return L(x+y for x,y in zip(self,other))
    def __sub__(self,other):
        return L(x-y for x,y in zip(self,other))
    def __le__(self,other):
        return not other<self
    def __gt__(self,other):
        return other<self
    def __ge__(self,other):
        return not self<other
    @lru_cache(maxsize=None)
    def __lt__(self,other):
        f=self-other
        if not any(f):
            return False
        # El coeficiente de B^12 es la parte de referencia.
        # Los demás son los coeficientes de la forma lineal.
        assert sum(map(abs,f)) < 1000
        alto=sum(a*b for a,b in zip(f,VAL))
        return alto<0 if alto else next(z for z in reversed(f) if z)<0


O=L([0]*12)
Z=(O,)*3
c0,c1,c2,g0,g1,g2,k0,k1,k2,d0,d1,d2=[
    L(int(i==j) for i in range(12)) for j in range(12)]
c=(c0,c1,c2)
g=(g0,g1,g2)
k=(k0,k1,k2)
d=(d0,d1,d2)
n=sum(c,O)
P=[]
R=[]
cajas=[(Z,c)]
lados=[c]
for i in range(3):
    a=g[i]+k[i]
    l=c[(i+1)%3]-a
    w=c[(i+2)%3]+k[i]
    s=c[(i+2)%3]-d[i]
    P.extend([l+w,l+g[i],a+d[i],a+s])
    R.extend([g[i],l,w,d[i],a,s])
    for b,t in [((c[i],O,O),(g[i],l,w)),((c[i],l,O),(d[i],a,s))]:
        lados.append(t)
        p=tuple(x+y for x,y in zip(b,t))
        cajas.append((b[-i:]+b[:-i],p[-i:]+p[:-i]))


def disjuntas():
    for b,p in cajas:
        assert sum(p,O)==n
        assert all(O<=x<y for x,y in zip(b,p))
    for (a,p),(b,q) in combinations(cajas,2):
        assert any(x<=y or z<=u for u,x,y,z in zip(a,p,b,q))
    # Discretizar por los planos de todas las fronteras de las cajas.
    coord=[sorted(set(t[i] for caja in cajas for t in caja)) for i in range(3)]
    llenas=set()
    for b,p in cajas:
        todo=product(*(range(v.index(x),v.index(y)) for v,x,y in zip(coord,b,p)))
        for a in todo:
            assert a not in llenas
            llenas.add(a)
    for x in llenas:
        for j in range(3):
            if x[j]:
                y=list(x);y[j]-=1
                assert tuple(y) in llenas
    # Numerador invertido directamente por inclusión y exclusión de esquinas.
    signo=Counter()
    for b,p in cajas:
        for bits in product((0,1),repeat=3):
            total=sum((p[i] if bits[i] else b[i] for i in range(3)),O)
            signo[n-total]+=(-1)**(1+sum(bits))
    assert +signo==Counter(P+[O]*7)
    assert -signo==Counter(R+[n])
    print('Celdas tras comprimir',len(llenas),'formas distintas',len(set(P+R)))


def aditivas():
    assert len(set(P+R))==30
    grado=(2,2,2,1,1,1,0,0,0,1,1,1)
    assert max(sum(a*b for a,b in zip(f,grado)) for f in P+R)==3
    assert min(sum(a*b for a,b in zip(f,grado)) for f in R)==1
    # Toda combinación numérica con menos de 34 términos tiene que ser formal.
    assert min(sum(a*b for a,b in zip(f,VAL)) for f in R)>=10
    assert max(sum(a*b for a,b in zip(f,VAL)) for f in P+R)<300
    assert max(sum(map(abs,z)) for z in R+P)*35<1000
    for f in P+R:
        piezas=[u for l in (1,2,3) for u in combinations_with_replacement(R,l) if sum(u,O)==f]
        assert len(piezas)==1
        if f in R:
            assert piezas[0]==(f,)
        else:
            u,v=piezas[0]
            assert any(u in t and v in t for t in lados[1:])
    print('Formas con descomposición controlada',len(P+R))


def esquinas(prev):
    # Todos los ausentes mínimos por producto de coordenadas ya presentes y cero.
    for b in product(*(set([O]+[a[i] for a in prev]) for i in range(3))):
        if any(all(x<y for x,y in zip(b,p)) for p in prev):
            continue
        if all(u==O or any(u==a[i] and all(b[j]<a[j] for j in range(3) if i!=j)
             for a in prev) for i,u in enumerate(b)):
            yield b


def prefijos():
    estados=[0]*8
    unicos=[set() for _ in range(8)]
    alternativas=[0]*8
    def rec(prev,rest):
        t=len(prev)
        estados[t]+=1
        unicos[t].add((frozenset(prev),frozenset(rest)))
        for b in esquinas(prev):
            for v in rest:
                if sum(b,O)+sum(v,O)!=n:
                    continue
                for a in permutations(v):
                    z=tuple(x+y for x,y in zip(b,a))
                    alternativas[t+1]+=1
                    if all(u==O or any(u==p[i] and all(z[j]<=p[j] for j in range(3) if j!=i)
                         for p in prev) for i,u in enumerate(b)):
                        rec(prev+[z],[x for x in rest if x!=v])
    # Aquí la identificación de los tres ejes se hace una vez en la central.
    rec([c],lados[1:])
    print('Estados por longitud desde uno',*estados[1:])
    print('Asignaciones intentadas en pasos 2 a 7',*alternativas[2:])
    print('Sin orden de prefijos',*(len(s) for s in unicos[1:]))
    assert not estados[7]


if __name__=='__main__':
    disjuntas();aditivas();prefijos()
