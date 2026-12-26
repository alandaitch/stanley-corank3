"""Enumeración ascendente sin palabras y comprobación de las interfaces."""
from revisar_eleccion import e,capa,prepara,directo

I = range(3)


def simplex(L):
    s = {}
    V = [v for l in range(L+1) for v in capa(3,l)]
    def crece(j):
        if j==len(V):
            yield dict(s)
            return
        v = V[j]
        for i in I:
            if all(not v[k] or i==k or s[e(v,k,-1)]==i for k in I):
                s[v] = i
                yield from crece(j+1)
                del s[v]
    yield from crece(0)


def activos(L,s,Y,b):
    R = {v:tuple(i for i in I if v[i]>=b[i]) for v in s}
    for t,P in R.items():
        if P:
            assert s[t] in P
        if len(P)==1 and t[P[0]]>b[P[0]]:
            assert t not in Y
    nivel = {v:sum(v[i]-b[i] for i in R[v]) for v in s}
    for k in I:
        i,j = (k+1)%3,(k+2)%3
        p = 0
        for l in range(b[k]):
            T = [v for v in s if set(R[v])=={i,j} and nivel[v]==l]
            assert {t[i]-b[i] for t in T if t in Y}=={p}
            for t in T:
                assert (t in Y)==(t[i]-b[i]==p)
            q = min((t[i]-b[i] for t in T if s[t]==i),default=l+1)
            assert q-p in (0,1)
            assert all((s[t]==i)==(t[i]>=b[i]+q) for t in T)
            p = q
    def depende(v):
        P = R[v]
        if len(P)==1:
            if v in Y and all(v[j]!=b[j]-1 for j in I if j!=P[0]):
                return P
        if len(P)==2:
            if nivel[v]>0 or sum(v)<L:
                return P
        return ()
    # Se toma el caso de máximo número de bits opcionales.
    for v,i in s.items():
        if sum(v)==L:
            continue
        sucesores = [e(v,j) for j in I if j!=i]
        pruebas = [[v,t] for t in sucesores+[e(v,i)]]+[[v]+sucesores]
        for prueba in pruebas:
            pendientes = [u for u in prueba if depende(u)]
            lugares = {depende(u) for u in pendientes}
            assert len(lugares)<=1
            if lugares and len(next(iter(lugares)))==2:
                a = [nivel[u] for u in pendientes]
                assert max(a)-min(a)<=1


def local(L,s,G,J):
    debil = fuerte = G[0,0,0]
    for v,i in s.items():
        if sum(v)==L:
            continue
        debil &= ~G[v]|J[v]
        debil &= ~(G[v]^J[e(v,i)])
        existe = mismo = 0
        for j in I:
            t = e(v,j)
            debil &= ~J[t]|J[v]
            if j!=i:
                existe |= J[t]
                if s[t]==i:
                    mismo |= J[t]
        debil &= ~J[v]|G[v]|existe
        fuerte &= ~J[v]|G[v]|mismo
    return debil,debil&fuerte


def control(L):
    firmas = casos = centros = 0
    for s in simplex(L):
        firmas += 1
        visto = centros
        Y = set(s)|set(capa(3,L+1))
        Y -= {e(t,i) for t,i in s.items()}
        for b in Y & set(capa(3,L+1)):
            if all(not b[j] or e(b,j,-1) in Y for j in I):
                activos(L,s,Y,b)
                centros += 1
        assert centros>visto
        if L<=3:
            for M in range(1,L+2):
                G,J,_,todo = prepara(3,L,M,s)
                assert local(L,s,G,J)==directo(3,L,s,G,J,todo)
                casos += G[0,0,0].bit_count()
    assert firmas==3*(6**L+2**L)//2
    print("L",L,"firmas",firmas,"centros",centros,"asignaciones",casos)


if __name__=='__main__':
    assert __debug__
    for L in range(1,5):
        control(L)
