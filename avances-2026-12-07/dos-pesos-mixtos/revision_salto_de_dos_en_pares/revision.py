"""Verificación independiente de SCEX1. Usá Python 3.10 o posterior."""
from collections import Counter, defaultdict, deque
from itertools import product
from functools import lru_cache


@lru_cache(None)
def rect(w, h, k=0):
    return Counter(i+j+k for i in range(w) for j in range(h))


def cruz(c, numero):
    p = c+2
    if numero == 1:
        r, H, d, h = 3, c+6, c, 3
    elif numero == 2:
        r, H, d, h = 3, c+5, c-5, 5
    else:
        r, H, d, h = c-1, 3*c-3, c-3, c-1
    assert d < c+4 <= d+c
    assert p <= r+c and H <= c+4+h+d
    if numero < 3:
        # Partí del rectángulo completo. Reasigná dos subrectángulos.
        q = rect(p,H).copy()
        q.subtract(rect(r,c,p+H-r-c))
        q.subtract(rect(p-r,h,H-h))
        q.update(rect(r,c))
        q.update(rect(p-r,h,d))
    else:
        q = rect(c-1,c)+rect(c-1,c)+Counter([c-1])
        q.update(rect(3,c-1,c-3))
        q.update(rect(2,c,c-2))
        q.update(rect(p,c-2))
    assert sum(q.values()) == p*H and min(q.values()) >= 0
    v = q.copy()
    v.update(rect(p,d))
    v.subtract(rect(p,r))
    assert all(v[i] == (i+1)*v[0] for i in range(c))
    tabla = [(2,1,2,2),(2,-1,-2,-2),(3,-3,-5,-2)]
    paridad = sum((-1)**i*n for i,n in v.items())
    assert (v[0],v[c]-c*v[0],v[c+1]-c*v[0],paridad) == tabla[numero-1]
    return r,H,d,h,q


def bloque(c,numero):
    p = c+2
    D,a,y,H = [(c+4,p,c,2*c-2),(p,c,c+3,2*c+1),
               (p,c+1,c,2*c-1),(p,c,c,2*c-2),(p,p,p,p)][numero-1]
    q = rect(a,y)+rect(D,H-y)+rect(D-a,y,H-y)
    valor = (c*q[0]-H,q[c]-c*q[0],q[c+1]-c*q[0])
    assert valor == [(2,0,0),(-1,0,0),(1,0,-1),(2,-1,-2),(-2,1,2)][numero-1]
    assert sum((-1)**j*n for j,n in q.items()) == 0
    assert max(q) <= 2*c+2
    return D,a,y,H,q


def clase(c,s):
    return sum(s)%c, sum(n%2 for n in s)


def aristas(c,s,incremento=False):
    for i,Y in [(0,c+2),(1,c+4)]:
        for tau in (0,Y):
            r = (s[i]-s[i+1]-tau)%c
            if not r:
                continue
            if not i and c+4+c-(s[1]-s[2])%c < Y+(r-Y)%c:
                continue
            v = list(s)
            v[i],v[i+1] = (v[i]-r)%c,(v[i+1]+r)%c
            assert clase(c,s) == clase(c,v)
            yield tuple(v), (i,tau,r)
    if incremento and (s[1]-s[2])%c <= 1:
        yield (s[0],(s[1]+1)%c,s[2]), None

def revisar_grafo(c):
    clases = defaultdict(set)
    grafo = defaultdict(list)
    inverso = defaultdict(list)
    cambios = defaultdict(set)
    for s in product(range(c),repeat=3):
        k = clase(c,s)
        clases[k].add(s)
        for v,op in aristas(c,s,True):
            if op is None:
                cambios[k].add(clase(c,v))
            else:
                grafo[s].append(v)
                inverso[v].append(s)
    assert len(clases) == 2*c
    for k,grupo in clases.items():
        suma,impares = k
        permitidos = {((suma+1)%c,n) for n in (impares-1,impares+1) if 0<=n<=3}
        assert cambios[k] == permitidos
        for red in (grafo,inverso):
            pila = [min(grupo)]
            vistos = set(pila)
            while pila:
                for v in red[pila.pop()]:
                    if v not in vistos:
                        vistos.add(v)
                        pila.append(v)
            assert vistos == grupo
    for inicio in clases:
        visitados = {inicio}
        for largo in range(1,c+3):
            visitados = set().union(*(cambios[q] for q in visitados))
            if largo>=3:
                assert visitados == {k for k in clases if k[0]==(inicio[0]+largo)%c}
    return len(clases)


def camino(c,inicio,final):
    cola = deque([inicio])
    padre = {inicio:None}
    while cola:
        s = cola.popleft()
        if s==final:
            pasos = []
            while s!=inicio:
                s,op = padre[s]
                pasos.append(op)
            return pasos[::-1]
        for v,op in aristas(c,s,True):
            if v not in padre:
                padre[v] = s,op
                cola.append(v)
    raise AssertionError((c,inicio,final))


class Ciclo:
    def __init__(self,c,anchos,inicio):
        self.c = c
        self.B = c+max(anchos)-2
        self.w = sum(anchos)
        self.anchos = anchos
        self.x = [0,anchos[0],sum(anchos[:2]),self.w]
        self.inicio = inicio
        self.altura = list(inicio)
        self.marcas = [(self.x[i+1],inicio[i]-j*c) for i in range(3) for j in range(4)]
        self.tramos = [[],[],[]]

    def fase(self):
        return tuple(h%self.c for h in self.altura)

    def tramo(self,i,fin,q=None):
        a = self.altura[i]
        assert a<=fin
        if q is None:
            assert (fin-a)%self.c==0
            self.marcas.extend((self.x[i+1],y) for y in range(a+self.c,fin+1,self.c))
        if a<fin:
            self.tramos[i].append((a,fin,q))
        self.altura[i] = fin

    def insertar(self,bases,cimas,marcas,cuotas):
        i = min(bases)
        k = max(self.altura)+2*self.B+1-min(bases.values())
        k += (self.altura[i]-k-bases[i])%self.c
        for i in bases:
            self.tramo(i,k+bases[i])
            self.tramo(i,k+cimas[i],cuotas[i])
        self.marcas.extend((x,y+k) for x,y in marcas)

    def cruce(self,n):
        c = self.c
        A,p,L = self.anchos
        r,H,d,h,q = cruz(c,n)
        marcas = [(A+r,c),(A+p,H),(A+p+d,h),(A+p+L,h+d)]
        if n==3:
            marcas.append((A+c,2*c-1))
        self.insertar({0:r,1:0,2:h-c},{0:c,1:H,2:h+d},marcas,
                      [rect(A,c-r,r),q,rect(L,c)+rect(L,d)])

    def bloque(self,n,i):
        D,a,y,H,q = bloque(self.c,n)
        assert self.anchos[i]==D
        marcas = {(self.x[i]+a,y),(self.x[i]+D,H)}
        self.insertar({i:0},{i:H},marcas,{i:q})

    def operar(self,op):
        c = self.c
        if op is None:
            self.bloque(2,1)
            return
        i,tau,r = op
        X,Y = self.anchos[i:i+2]
        z = self.x[i+1]
        m = (Y-r+c-1)//c
        V = m*c+r
        bases = {i+1:0,i:Y+r-c if tau else V-c}
        cimas = {i+1:V,i:Y+c if tau else m*c}
        marcas = [(z+Y,V)]
        if tau:
            marcas.append((z,Y+c))
        marcas.extend((z+j,Y if tau else V-j) for j in range(r,V,c))
        q = rect(X,c-r,r).copy()
        if tau:
            q.update(rect(X,c))
        s = rect(Y,r).copy()
        s.update({k:v*m for k,v in rect(Y,c).items()})
        self.insertar(bases,cimas,marcas,{i:q,i+1:s})

    def verificar(self):
        c = self.c
        assert self.fase()==self.inicio
        H = max(self.altura)+3*self.B
        H += (-H)%c
        for i in range(3):
            y = self.inicio[i]+H
            self.tramo(i,y)
            self.marcas.extend((self.x[i+1],y+c*j) for j in range(1,5))
        cercanas = []
        for x,y in sorted(self.marcas,key=lambda t:t[1]):
            assert c<=x<=self.w
            cercanas = [(u,v) for u,v in cercanas if y-v<c]
            assert all(max(abs(x-u),abs(x+y-u-v))>=c for u,v in cercanas)
            cercanas.append((x,y))
        destinos = set(self.marcas)
        indices = [i for i,w in enumerate(self.anchos) for _ in range(w)]
        coef = [Counter(),Counter(),Counter()]
        edades = [10*self.w]*(self.w+1)
        cuenta = 0
        for y in range(max(self.inicio)+H+c,min(self.inicio),-1):
            for x in range(self.w,0,-1):
                d = 0 if (x,y) in destinos else 1+min(edades[x],edades[x-1])
                edades[x-1] = d
                i = indices[x-1]
                if not self.inicio[i]<y<=self.inicio[i]+H:
                    continue
                assert 0<=d<=self.B
                cuenta += 1
                a,z,q = self.tramos[i][-1]
                if q is None:
                    assert d == self.x[i+1]-x+(z-y)%c
                else:
                    coef[i][d] += 1
            for i,lista in enumerate(self.tramos):
                if lista and y==lista[-1][0]+1:
                    a,z,q = lista.pop()
                    if q is not None:
                        assert q==coef[i],(self.c,i,q-coef[i],coef[i]-q)
                        coef[i].clear()
        assert not any(self.tramos)
        assert cuenta==H*self.w
        return cuenta


def probar():
    suma = sum(revisar_grafo(c) for c in range(10,27,2))
    print('Clases de suma y cantidad de impares para c par de 10 a 26',suma)
    for c in range(10,102,2):
        for j in range(1,6):
            bloque(c,j)
        for j in range(1,4):
            cruz(c,j)
    print('Tablas para c par de 10 a 100 verificadas')
    bloques = cruces = aumentos = enlaces = celdas = 0
    for c in [10,12]:
        for j in range(1,6):
            anchos = (c+3,c+2,c+4) if j==1 else (c+3,c+4,c+2)
            ciclo = Ciclo(c,anchos,(0,0,0))
            for _ in range(c):
                ciclo.bloque(j,2)
                bloques += 1
            celdas += ciclo.verificar()
    for c,A in [(10,12),(10,23),(12,15),(14,18),(16,33)]:
        for j in range(1,4):
            r,H,d,h,q = cruz(c,j)
            inicio = r,0,(h-c)%c
            ciclo = Ciclo(c,(A,c+2,c+4),inicio)
            ciclo.cruce(j)
            cruces += 1
            for op in camino(c,ciclo.fase(),inicio):
                antes = ciclo.fase()
                ciclo.operar(op)
                assert (ciclo.fase(),op) in list(aristas(c,antes,True))
                aumentos += op is None
                enlaces += op is not None
            celdas += ciclo.verificar()
    print('Bloques terminales',bloques)
    print('Cruces en ciclos físicos',cruces)
    print('Intercambios',enlaces)
    print('Aumentos de la fase central',aumentos)
    print('Celdas en ciclos completos',celdas)


if __name__=='__main__':
    probar()
