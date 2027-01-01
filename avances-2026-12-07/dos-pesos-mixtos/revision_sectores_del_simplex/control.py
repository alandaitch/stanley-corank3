"""Control por firmas libres en capas sucesivas y por frecuencias de los ejes."""
from collections import Counter
from functools import cache
from itertools import combinations, product

E = range(3)


@cache
def nivel(n):
    return tuple((a,b,n-a-b) for a in range(n+1) for b in range(n+1-a))


@cache
def dominio(n):
    return tuple(v for l in range(n+1) for v in nivel(l))


@cache
def paso(v,i,a=1):
    return tuple(x+int(j==i)*a for j,x in enumerate(v))


@cache
def abajo(v):
    return tuple((i,paso(v,i,-1)) for i in E if v[i])


def firmas(n):
    """Solo se usan las reglas de conservación entre dos vecinos."""
    if n<0:
        yield {}
        return
    for S in firmas(n-1):
        listas = [[i for i in E if all(j==i or S[t]==i for j,t in abajo(v))]
                  for v in nivel(n)]
        for colores in product(*listas):
            yield dict(S|dict(zip(nivel(n),colores)))


def estructuras(n):
    L=n+1
    resultado = {}
    visitas = 0
    for w in product(E,repeat=L):
        b = tuple(w.count(i) for i in E)
        posiciones = [[l for l,j in enumerate(w) if j==i] for i in E]
        # Tabular las alternativas de color en cada punto.
        instrucciones = []
        for t in dominio(n):
            activos = [i for i in E if t[i]>=b[i]]
            if not activos:
                ganador = max(E,key=lambda i:posiciones[i][t[i]])
                instrucciones.append((ganador,ganador,0,0,0))
            elif len(activos)==1:
                i = activos[0]
                instrucciones.append((i,i,0,0,0))
            else:
                i,j = activos
                k = 3-i-j
                x,y = t[i]-b[i],t[j]-b[j]
                instrucciones.append((i,j,k,x+y+1,x))
        for bits in product(range(2),repeat=L):
            visitas += 1
            caminos = []
            pos = 0
            for k in E:
                a = [0]
                for h in bits[pos:pos+b[k]]:
                    a.append(a[-1]+h)
                caminos.append(a)
                pos += b[k]
            clave = tuple(i if caminos[k][l]<=x else j for i,j,k,l,x in instrucciones)
            resultado.setdefault(clave,(w,b,caminos))
    return resultado,visitas


def arbol(n,S,datos,completo):
    L=n+1
    w,b,P = datos
    Y = set(dominio(L))-{paso(v,i) for v,i in S.items()}
    indice = {}
    brazos = []
    for k in E:
        i,j = [x for x in E if x!=k]
        B = []
        for q in range(1,b[k]+1):
            a = P[k][q]
            v = paso(paso(paso(b,i,a),j,q-a),k,-q)
            B.append(v)
        brazos.append(B)
    vertices = {b}.union(*brazos)
    assert vertices==Y.intersection(nivel(L)) and len(vertices)==L+1
    assert all(u in Y for j,u in abajo(b))
    indice = {v:1<<j for j,v in enumerate(sorted(vertices))}
    aristas = {indice[u]|indice[v] for B in brazos for u,v in zip([b]+B,B)}
    I = [[] for _ in range(L+1)]
    for t in Y:
        sup = sum(x for u,x in indice.items() if all(a<=c for a,c in zip(t,u)))
        assert sup.bit_count()==L+1-sum(t)
        assert sum(a&sup==a for a in aristas)==L-sum(t)
        I[sum(t)].append(sup)
    assert set(I[L-1])==aristas
    elegibles = {t for t in vertices if all(u in Y for j,u in abajo(t))}
    assert sum(m&sum(indice[t] for t in elegibles)==m for m in aristas)==len(elegibles)-1
    assert all(sum(t[j]>0 for j in E)==sum(bool(indice[t]&m) for m in aristas)
               for t in elegibles)
    # Recuperar la firma por eliminación en la capa superior.
    libres = set(nivel(n))
    vacantes = set(nivel(L))-vertices
    while libres:
        fijas = {}
        for v in vacantes:
            opciones = [(j,u) for j,u in abajo(v) if u in libres]
            if len(opciones)==1:
                j,u = opciones[0]
                assert S[u]==j and u not in fijas
                fijas[u] = v
        assert fijas
        libres.difference_update(fijas)
        vacantes.difference_update(fijas.values())
    assert not vacantes
    if not completo:
        return Y,0,0
    correcciones = 0
    for V in range(1,1<<(L+1)):
        masas = Counter()
        iniciales = []
        for k,B in enumerate(brazos):
            cortes = [j for j,t in enumerate(B) if indice[t]&V]+[len(B)]
            iniciales.append(cortes[0])
            if indice[b]&V:
                cortes.insert(0,-1)
            for i,j in zip(cortes,cortes[1:]):
                if j-i>1:
                    masas[j-i]+=1
        if not indice[b]&V:
            alpha = tuple(x-y for x,y in zip(b,iniciales))
            R = L+2-sum(alpha)
            if alpha in Y:
                masas[R]+=1
            else:
                correcciones+=1
                i, = (i for i,u in abajo(alpha) if S[u]==i)
                cut = [z for z,a in enumerate(w) if a==i][alpha[i]-1]
                c,d = [w[:cut].count(j)-alpha[j] for j in E if i!=j]
                assert min(c,d)>=1 and R-c-d>=2
                masas[R-c]+=1
                masas[R-d]+=1
                masas[R-c-d]-=1
        for l,U in enumerate(I):
            assert sum(not v&V for v in U)==sum(
                cnt*max(0,l-L-1+r) for r,cnt in masas.items())
    return Y,(1<<(L+1))-1,correcciones


def verifica_centros(n,familia):
    D = dominio(n+1)
    obstrucciones=set()
    for ids in combinations(range(len(D)),3):
        puntos = [D[i] for i in ids]
        ganadores = []
        q = []
        for j in E:
            valores = [u[j] for u in puntos]
            a,b,c=sorted(valores)
            if b==c:
                break
            q.append(b)
            ganadores.append(valores.index(c))
        if len(set(ganadores))==3 and sum(q)<=n:
            obstrucciones.add(sum(1<<i for i in ids))
    if n<=2:
        limite = 1<<len(D)
        libres = bytearray(limite)
        for Y in familia:
            M=sum(1<<i for i,u in enumerate(D) if u in Y)
            A=M
            while A:
                libres[A]=1
                A=(A-1)&M
        libres[0]=1
        malas=bytearray(limite)
        for m in obstrucciones:
            malas[m]=1
        for i in range(len(D)):
            h = 1<<i
            for a in range(h,limite):
                if a&h and malas[a-h]:
                    malas[a]=1
        assert all(a+b==1 for a,b in zip(libres,malas))
        return limite,len(obstrucciones)
    # Todas las ternas para n=3,4.
    mascaras = [sum(1<<i for i,u in enumerate(D) if u in Y) for Y in familia]
    cuenta = 0
    for ids in combinations(range(len(D)),3):
        m = sum(1<<i for i in ids)
        assert (m not in obstrucciones)==any(a&m==m for a in mascaras)
        cuenta+=1
    return cuenta,len(obstrucciones)


@cache
def caja(t):
    return frozenset(product(*(range(x+1) for x in t)))


def inflar(n,S):
    vistos=exitos=0
    for m in range(1,1<<len(nivel(n))):
        T = [v for p,v in enumerate(nivel(n)) if m>>p&1]
        J = frozenset().union(*(caja(v) for v in T))
        G = {u for u in J if paso(u,S[u]) in J}
        if not G or G!=frozenset().union(*(caja(v) for v in G if sum(v)==n-1)):
            continue
        vistos += 1
        ok = all(any(paso(u,j) in J and S[paso(u,j)]==S[u] for j in E)
                 for u in J-G if sum(u)<n)
        exitos += ok
        for k in (1,3):
            extendidos=[paso(t,S[t],k) for t in T]
            real=frozenset().union(*(caja(t) for t in extendidos))
            extra={paso(t,S[t],a) for t in J-G for a in range(1,k+1)}
            assert len(extra)==k*len(J-G) and not J&extra
            assert J<=real<=J|extra and (real==J|extra)==ok
    return vistos,exitos


def recuento():
    # Estado determinado por los colores de la última capa leída.
    previas = {():1}
    for n in range(8):
        total = {}
        pre = [[(j,nivel(n-1).index(t)) for j,t in abajo(v)] for v in nivel(n)]
        for s,c in previas.items():
            opciones = [[i for i in E if all(j==i or s[h]==i for j,h in P)] for P in pre]
            for v in product(*opciones):
                total[v] = total.get(v,0)+c
        cuantas = sum(total.values())
        assert len(total)==2**n*(2+(n+1)*(n+2)//2)
        assert 2*cuantas==3*(6**n+2**n)
        print("Recuento",n,len(total),cuantas)
        previas = total


if __name__=="__main__":
    assert __debug__
    print("n elecciones firmas conjuntos_Y marcas correcciones centros ternas_malas inflados aciertos")
    for n in range(5):
        firmas_regla,v = estructuras(n)
        total = len(firmas_regla)
        Ys = set()
        m=c=a=b=0
        for S in firmas(n):
            dato = firmas_regla.pop(tuple(S.values()))
            Y,x,y = arbol(n,S,dato,n<=3)
            m += x
            c += y
            Ys.add(frozenset(Y))
            if 1<=n<=2:
                u,t = inflar(n,S)
                a+=u
                b+=t
        assert len(Ys)==total and not firmas_regla
        print(n,v,total,len(Ys),m,c,*verifica_centros(n,Ys),a,b,flush=True)
    recuento()
