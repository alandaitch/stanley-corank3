"""Verifique pilas en orden creciente, con hasta una esquina heredada. Python 3.10+."""
from math import factorial
from functools import cache
from itertools import permutations, product
from collections import Counter


def particiones(S):
    if not S:
        yield ()
        return
    a = S[0]
    for p in particiones(S[1:]):
        yield ((a,),)+p
    for b in S[1:]:
        for p in particiones(tuple(i for i in S if i not in (a,b))):
            yield ((a,b),)+p


def cortes(lista):
    out = []
    m = 0
    for trozo in lista[:-1]:
        m |= sum(1<<i for i in trozo)
        out.append(m)
    return tuple(out)


def arista(i,j):
    return 1 << (j*(j-1)//2+i)


def indices(mask):
    while mask:
        h = mask & -mask
        yield h.bit_length()-1
        mask ^= h


def domina(t,A,B):
    # Compare los coeficientes al pasar a diferencias sucesivas de los pesos.
    for i in range(t):
        a,b = A>>i,B>>i
        delta = b.bit_count()-a.bit_count()
        if not 0<=delta<=1:
            return False
    return True



def finales(viejas):
    # Reúna al final los posibles órdenes de cada partición en un solo bit.
    t=8
    A=[]
    grupos=[]
    todos=list(particiones(tuple(range(t))))
    for L in sorted(todos,key=len):
        if not grupos or len(grupos[-1][0])!=len(L):
            grupos.append([])
        grupos[-1].append(L)
    F=[0]*len(viejas)
    for X in grupos:
        tam=factorial(len(X[0]))
        paso=tam//8+1
        U=[bytearray(paso*len(X)) for _ in range(1<<t)]
        for r,L in enumerate(X):
            A.append(L)
            for i,s in enumerate(permutations(L)):
                h=cortes(s)
                byte,bit=r*paso+i//8,1<<(i%8)
                for x in h:
                    U[x][byte]|=bit
        U=[int.from_bytes(z,'little') for z in U]
        C=[]
        for a in range(1<<(t-1)):
            allow=0
            for b in range(1,(1<<t)-1):
                if domina(t,a,b):
                    allow|=U[b]
            C.append(allow)
        # Cada partición ocupa un bloque con un byte final vacío.
        # Al sumar P, ese byte recibe el acarreo si hay algún orden compatible.
        P=int.from_bytes((b'\xff'*(paso-1)+b'\0')*len(X),'little')
        for i,old in enumerate(viejas):
            h=C[old[0]]
            for p in old[1:]:
                h &= C[p]
                if not h: break
            if h:
                bits=(h+P).to_bytes(len(X)*paso,'little')[paso-1::paso]
                F[i]|=int(bytes(48+z for z in reversed(bits)),2) << (len(A)-len(X))
    return F,A


def puras():
    tablas={}
    estados={}
    trans={}
    for t in range(2,8):
        tabla=[]
        words=[]
        U=[0]*(1<<t)
        for L in particiones(tuple(range(t))):
            A=0
            D=0
            for par in L:
                if len(par)==2:
                    i,j=par
                    A |= arista(i,j)
                    D |= arista(i,t)|arista(j,t)
            lo=len(words)
            for lista in permutations(L):
                c=cortes(lista)
                bit=1<<len(words)
                for x in c:
                    U[x]|=bit
                words.append(c)
            tabla.append((L,A,A|D,lo,(1<<len(words))-(1<<lo)))
        tablas[t]=tabla
        estados[t]=words
        if t>2:
            C=[]
            for a in range(1<<(t-1)):
                allow=0
                for b in range(1,(1<<t)-1):
                    if domina(t,a,b):
                        allow |= U[b]
                C.append(allow)
            filas=[]
            for old in estados[t-1]:
                h=(1<<len(words))-1
                for p in old:
                    h &= C[p]
                filas.append(h)
            trans[t-1]=filas
    trans[7], finales8=finales(estados[7])
    prohibido=[0]*28
    for k,L in enumerate(finales8):
        for par in L:
            if len(par)==2:
                prohibido[arista(*par).bit_length()-1]|=1<<k
    todo=(1<<len(finales8))-1
    assert len(finales8)==764

    @cache
    def habilite(t,lo,mask):
        y=0
        for i in indices(mask):
            y|=trans[t][i+lo]
        return y

    @cache
    def aceptados(ocupado):
        y=0
        for h in indices(ocupado):
            y |= prohibido[h]
        return todo ^ y

    total=Counter()
    malas={i:[] for i in range(4,10)}
    def visite(t,ocupado,mask,pref):
        for i,(_,A,D,lo,m) in enumerate(tablas[t]):
            if A&ocupado:continue
            nuevos=(mask&m)>>lo
            if t>=3:
                total[t+1,bool(nuevos)]+=1
                if not nuevos:
                    malas[t+1].append(tuple(tablas[j][k][0] for j,k in enumerate(pref+(i,),2)))
            if t==7:
                adm=aceptados(ocupado|D)
                pur=habilite(t,lo,nuevos)&adm
                total[9,True]+=pur.bit_count()
                fallan=adm^pur
                total[9,False]+=fallan.bit_count()
                if fallan:
                    P=tuple(tablas[j][k][0] for j,k in enumerate(pref+(i,),2))
                    malas[9].extend(P+(finales8[k],) for k in indices(fallan))
            else:
                visite(t+1,ocupado|D,habilite(t,lo,nuevos),pref+(i,))
    visite(2,0,(1<<len(estados[2]))-1,())
    habilite.cache_clear()
    aceptados.cache_clear()
    return total,malas


@cache
def filas(t,L,puede):
    b=1<<(t-1)
    full=2*b-1
    ans=[]
    for orden in permutations(L):
        w=[sum(1<<i for i in X) for X in orden]
        # Los grupos que flanquean una herencia son parejas.
        sitios=[j for j in range(1,len(w)) if w[j].bit_count()==w[j-1].bit_count()==2] if puede else []
        for sep in [[0,len(w)]]+[[0,h,len(w)] for h in sitios]:
            # Cada bloque entre dos separaciones necesita una sola copia de la letra b.
            trozos=[]
            for l,h in zip(sep,sep[1:]):
                estado=w[l:h]
                if any(m&b for m in estado):
                    trozos.append([estado])
                else:
                    trozos.append([estado[:j]+[b]+estado[j:] for j in range(int(l>0),len(estado)+int(h==len(w)))])
            for listas in product(*trozos):
                P=I=x=0
                for i,lista in enumerate(listas):
                    for j,m in enumerate(lista):
                        assert not x&m
                        x|=m
                        if i+1<len(listas) and j+1==len(lista):
                            assert x&b
                            x^=b
                            I|=1<<x
                        elif i+1<len(listas) or j+1<len(lista):
                            P|=1<<x
                assert x==full
                ans.append((P,I))
    return ans


def prueba(n,plano):
    i,j,k,lado=plano
    @cache
    def ge(pos,neg):
        # Sobre el semicono, pruebe rayos simples y pares de rayos opuestos.
        P=10
        N=10
        Z=10
        for v in range(n-1,-1,-1):
            f=(pos>>v).bit_count()-(neg>>v).bit_count()
            if v<=i:
                P=min(P,f)
            elif j<v<=k:
                N=min(N,f)
            else:
                Z=min(Z,f)
        return Z>=0 and (P if lado else N)>=0 and P+N>=0

    @cache
    def cobertura(t,X,Y):
        b=1<<(t-1)
        # Guarde las esquinas puras y heredadas anteriores dominadas por [X,Y].
        VP=VI=0
        for a in range(1,b-1):
            if not ge(X,a):continue
            if ge(a|b,Y):
                VP|=1<<a
            if a<b//2-1 and ge(a|b|(b//2),Y):
                VI|=1<<a
        return VP,VI

    @cache
    def estado(t,L):
        puede=lado and j<t-1<=k
        b=1<<(t-1)
        out=[]
        for P,I in filas(t,L,puede):
            lista=[(x,x) for x in indices(P)]+[(x,x|b) for x in indices(I)]
            if I:
                # Las cardinalidades crecientes determinan el orden de las esquinas.
                lista.sort(key=lambda xy:xy[0].bit_count())
                if any(not ge(y[0],x[0]) or not ge(y[1],x[1]) for x,y in zip(lista,lista[1:])):
                    continue
            A=B=0
            for x,y in lista:
                p,q=cobertura(t,x,y)
                A|=p
                B|=q
            out.append((P,I,A,B))
        return out

    @cache
    def llegue(pref):
        # Recuerde por fila el menor número de herencias del prefijo.
        if not pref:return ((0,0,0),)
        antes=llegue(pref[:-1])
        if not antes:return ()
        t=len(pref)+1
        r=[]
        hereda = t>=3 and len(pref[-2]) < t-1
        for P,I,A,B in estado(t,pref[-1]):
            if I and not hereda:continue
            for costo,V,W in antes:
                if costo+I.bit_count()>1:break
                if I&~V or V&~A or W&~B:continue
                r.append((costo+I.bit_count(),P,I))
                break
        r.sort()
        return tuple(r)

    def vale(pref):
        antes=llegue(pref[:-1])
        if not antes:return False
        t=len(pref)+1
        hereda = t>=3 and len(pref[-2]) < t-1
        for P,I,A,B in estado(t,pref[-1]):
            if I and not hereda:continue
            for costo,V,W in antes:
                if costo+I.bit_count()>1:break
                if I&~V or V&~A or W&~B:continue
                return True
        return False
    def liberar():
        estado.cache_clear()
        llegue.cache_clear()
        cobertura.cache_clear()
        ge.cache_clear()
    vale.liberar=liberar
    return vale


def separa(n,malas,planes):
    for i,j,k in planes:
        if k>=n-1 or not malas:continue
        antes=len(malas)
        menor=prueba(n,(i,j,k,False))
        mayor=prueba(n,(i,j,k,True))
        malas=[c for c in malas if not (menor(c) and mayor(c))]
        menor.liberar()
        mayor.liberar()
        if antes!=len(malas):print(i,j,k,antes-len(malas),len(malas),flush=True)
        if not malas:break
    return malas


if __name__=="__main__":
    total,malas=puras()
    for n in range(4,10):
        print("Puntos", n, "puras", total[n,True], "pendientes", total[n,False], flush=True)
        assert len(malas[n])==total[n,False]
        # Pruebe estos planos en el orden indicado.
        planos = ('125','136','237','247','246','457','013','024','023','014','036')
        Z=separa(n,malas[n],[tuple(map(int,s)) for s in planos])
        print("Pendientes tras permitir una herencia",len(Z),flush=True)
        assert not Z
