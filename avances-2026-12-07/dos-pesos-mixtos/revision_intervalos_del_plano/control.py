"""Control inverso de Intervalos del plano, con palabras comprimidas."""
from collections import Counter
from itertools import combinations, permutations


def plano(q):
    # F_4 = F_2[z] / (z²+z+1), elementos en orden 0,1,z,z+1.
    prod = ((0,0,0,0), (0,1,2,3), (0,2,3,1), (0,3,1,2))
    def ordenada(x, m, u):
        return (m*x+u)%3 if q==3 else prod[m][x]^u
    a = q*q
    infinito = sum(1 << i for i in range(a,a+q+1))
    rectas=[infinito]
    for u in range(q):
        rectas.append((1<<(a+q))+sum(1<<(q*u+y) for y in range(q)))
        for m in range(q):
            rectas.append((1<<(a+m))+sum(1<<(q*x+ordenada(x,m,u)) for x in range(q)))
    assert len(rectas)==a+q+1 and all(L.bit_count()==q+1 for L in rectas)
    for i,j in combinations(range(a+q+1),2):
        assert sum(bool(L&(1<<i)) and bool(L&(1<<j)) for L in rectas)==1
    return rectas


def picos(W):
    # V positivas, H negativas. Cada intervalo vive una sola vez.
    vivos, hechos = 0,0
    assert len(W)%2 == 0
    activos = []
    for i in range(0,len(W),2):
        a,b = W[i],-W[i+1]
        assert a>0 and b>0 and (a&hechos)==0
        vivos |= a
        hechos |= a
        activos.append(vivos)
        assert (vivos&b)==b
        vivos ^= b
    assert vivos==0
    return activos


def comprimir(W):
    out = []
    for x in W:
        if not x: continue
        if out and x*out[-1]>0:
            assert (abs(x)&abs(out[-1]))==0
            out[-1] += x
        else:
            out.append(x)
    return tuple(out)


def cortes(W, rectas):
    vivos = picos(W)
    for L in rectas:
        sobre_L = [A&L for A in vivos]
        # Recuperamos los bloques de L como cliques maximales.
        bloques = {B for B in sobre_L if B and not any(B!=C and (B&C)==B for C in sobre_L)}
        assert sum(bloques)==L and all(not(B&C) for B,C in combinations(bloques,2))
        for j, B in enumerate(sobre_L):
            if B not in bloques or B.bit_count()<2: continue
            i = 2*j
            v,h = W[i],-W[i+1]
            t = vivos[j] ^ B
            P = (B-1)&B
            while P:
                Q = B^P
                if P&h==P and Q&v==Q:
                    nuevo = comprimir(W[:i]+(v^Q,-P,Q,-(h^P))+W[i+2:])
                    yield L, P,Q,t,nuevo
                P = (P-1)&B


def enumerar(q, ra, ri, uniforme):
    assert ra+ri<=q-2
    todos = plano(q)
    E = (1<<(q*q+q+1))-1
    E ^= (1<<ra)-1
    E ^= ((1<<ri)-1)<<(q*q)
    rectas=[L&E for L in todos]
    inf = rectas[0]
    afin = E^inf
    m = afin.bit_count()
    ini=(E,-E)
    # La primera recta es la elegida como infinito.
    cola = []
    g = q-1-ra-ri
    def obstruye(T, U):
        dt = U.bit_count()-T.bit_count()
        return (dt>0 if uniforme else dt>=g and (q-1)*dt>=g*(T&~U).bit_count())

    for L,P,Q,t,W in cortes(ini,rectas):
        if L==inf:
            assert t==afin
            cola.append((W,(t,),1))
    assert len(cola)==(1<<inf.bit_count())-2
    seen=set()
    intentos=0
    while cola:
        W,antes,d = cola.pop()
        if (W,antes) in seen: continue
        seen.add((W,antes))
        assert any((A&afin)==afin for A in picos(W))
        for L,P,Q,t,nueva in cortes(W,rectas):
            veto = any(obstruye(T,t) for T in antes)
            if P&afin and Q&afin:
                assert t.bit_count()>=m-q
                intentos += 1
                assert veto
            elif not uniforme or not veto:
                # El corte futuro contiene al menos m-q afines. Puede omitir
                # a lo sumo q afines presentes ahora y todos los infinitos.
                dt = m-q-t.bit_count()
                if (dt>0 if uniforme else dt>=g and (q-1)*dt>=g*(q+(t&inf).bit_count())):
                    continue
                if uniforme:
                    # Codificación canónica, en modo uniforme solo importa el cardinal.
                    nuevos = ((1<<t.bit_count())-1,)
                elif any(T&t==T for T in antes):
                    nuevos = antes
                else:
                    nuevos = tuple(sorted([t]+[T for T in antes if t&T!=t]))
                cola.append((nueva,nuevos,d+1))
    print(q,ra,ri,"uniforme" if uniforme else "afirmación (2)",len(seen),intentos)


def traslaciones():
    a = [2**16-2**i for i in range(12)]
    n = sum(a)
    assert 11*max(a) < n < 13*min(a) and 2*(max(a)-min(a))<min(a)
    def peso(B):
        return sum(a[i] for i in B)
    plano = [{(i+x)%13 for x in (0,1,3,9)} for i in range(13)]
    L = [B-{12} for B in plano]
    assert all(sum({i,j} <= B for B in L)==1 for i,j in combinations(range(12),2))
    grupos = [B-{0} for B in plano if 0 in B]
    ideal = Counter()
    for B in L:
        ideal[peso(B)] += 1
        for i in B:
            ideal[a[i]] -= 1
    resultados = Counter()
    for orden in permutations(grupos):
        balance = Counter()
        contactos = 0
        prev = []
        for i in range(12):
            col = []
            h = 0
            for J in orden:
                puntos = {i+j for j in J if i+j<12}
                if not puntos: continue
                assert puntos in [{j for j in B if j>i} for B in L if i in B]
                alto = peso(puntos)
                balance[a[i]+alto] += 1
                balance[a[i]] -= 1
                balance[alto] -= 1
                col.append((h,h+alto))
                h += alto
            assert h==sum(a[i+1:])
            for y,t in prev:
                for z,u in col:
                    if max(y,z)<min(t,u):
                        contactos += 1
                        assert t<=u+a[i]
            prev=col
        assert all(balance[k]==ideal[k] for k in set(balance)|set(ideal))
        resultados[contactos]+=1
    print("Órdenes por número de contactos horizontales",sorted(resultados.items()))


if __name__ == '__main__':
    assert __debug__
    for q in (3,4):
        for r in range(q-1):
            for ra in range(r+1):
                for uniforme in ([True,False] if q==3 else [False]):
                    enumerar(q,ra,r-ra,uniforme)
    traslaciones()
