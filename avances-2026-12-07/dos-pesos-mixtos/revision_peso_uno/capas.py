"""Control de una firma común por búsqueda de conos en dos capas."""
from collections import Counter
from revision import capa,partes,caja,ideal,paso,proy


def selector(puntos,dominios,elegidos):
    if len(elegidos)==len(puntos):
        return elegidos
    p = min((x for x in puntos if x not in elegidos),key=lambda x:len(dominios[x]))
    for i in dominios[p]:
        if any(j!=i and p[i]<=q[i] and q[j]<=p[j] for q,j in elegidos.items()):
            continue
        f = selector(puntos,dominios,{**elegidos,p:i})
        if f is not None:
            return f
    return None


def verificar():
    datos = Counter()
    anterior = [(A,ideal(A)) for A in partes(capa(3,2))]
    for B in partes(capa(3,3)):
        J = ideal(B)
        for A,G in anterior:
            if not G<=J:
                continue
            datos["pares"] += 1
            D = J-G
            rayos = [Counter(proy(p,i) for p in D) for i in range(3)]
            opciones = {p:[i for i in range(3) if all(rayos[i][b]==1 for b in caja(proy(p,i)))]
                        for p in A+B}
            if any(not opciones[p] for p in B):
                continue
            f = selector(A+B,opciones,{})
            assert f is not None
            movidos = {paso(u,f[u],1) for u in A}
            assert len(movidos)==len(A) and movidos<=set(B)
            for u in A:
                i = f[u]
                assert f[paso(u,i,1)]==i
                for q in set(B)-movidos:
                    assert q[i]<=u[i] or any(q[j]>u[j] for j in range(3) if i!=j)
            datos["pasos"] += 1
            datos["adicionales"] += len(B)-len(A)
            for k in range(1,4):
                Q = {paso(a,f[a],k) for a in B}
                assert len(Q)==len(B)
                H = Counter(map(sum,G))
                for p in D:
                    for j in range(k+1):
                        H[sum(p)+j] += 1
                assert H==Counter(map(sum,ideal(Q)))
                datos["series"] += 1
    print("Variables 3, grado 2",sorted(datos.items()))


if __name__=="__main__":
    verificar()
