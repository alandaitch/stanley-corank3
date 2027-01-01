"""Listas con las excepciones colineales. Python 3.12."""
from collections import Counter
from random import Random
from control_rotar_por_diagonales import move
from control_puentes_de_pesos_divisibles import lines

rng = Random(301226)

def ejemplo(e,c,k):
    L = list(lines(e))
    ultimo,grupo = rng.choice([(j,g) for j,(_,G) in enumerate(L) for g in G if len(g)>=2])
    d0,G0 = L.pop(ultimo)
    faltan = set(range(e)).difference(*map(set,G0))
    resto = [g for g in G0 if g != grupo]+[[u] for u in sorted(faltan)]
    rng.shuffle(resto)
    rng.shuffle(grupo)
    fin = grupo+[i for g in resto for i in g]
    assert sorted(fin) == list(range(e))
    muchos = rng.randint(2,len(grupo))
    b = [c*rng.randint(1,3) for _ in fin]
    for i in fin[:muchos]:
        b[i] = c*rng.randint(0,1)+rng.randrange(1,c)
    K = sum(b)
    P = e*(e-1)//2
    esperado = Counter()

    def sumar(pesos):
        esperado[0] += len(pesos)-1
        for t in pesos:
            esperado[t] -= 1
        esperado[sum(pesos)] += 1

    E = {i:sum(b[j] for j in fin[fin.index(i)+1:]) for i in fin}
    gastado = Counter()
    alto = pasos = Y = 0
    marcas = set()
    orden = rng.sample(fin,e)
    for pos,(d,G) in enumerate(L+[(d0,G0)]):
        u = [0]*e
        for g in G:
            sumar([b[i] for i in g]+([d] if d else []))
            for i in g:
                u[i] = sum(b[j] for j in g if fin.index(j)>fin.index(i))
        if pos < len(L):
            assert all(t%c == 0 for t in u)
            destino = sorted(fin,key=lambda i:u[i])
            h = max(u)//c
            alto += h
            n = [h-t//c for t in u]
            gastado.update(dict(enumerate(u)))
        else:
            destino = fin
            assert all(gastado[i]+u[i] == E[i] for i in fin)
            n = [gastado[i]//c for i in range(e)]
        for i in destino[1:]:
            j = orden.index(i)
            if j == e-1:
                continue
            alturas = [c]*((b[i]+c-1)//c)
            F = move([b[t] for t in orden],j,alturas)
            marcas.update((x,Y+y) for x,y in F)
            Y += sum(alturas)
            pasos += len(alturas)
            orden.append(orden.pop(j))
        assert orden == destino
        x = 0
        cima = []
        for i in orden:
            x += b[i]
            y = Y
            for h in [d+u[i]]+[c]*n[i]:
                y += h
                if h:
                    marcas.add((x,y))
            cima.extend([y]*b[i])
        if pos < len(L):
            assert len(set(cima)) == 1
            Y = cima[0]
    assert alto+pasos <= P*(K//c+K)
    for _ in range(alto+pasos):
        for w in b:
            sumar([w,c])
    assert cima == [sum(d for d,G in L)+d0+c*(alto+pasos)+E[i] for i in fin for _ in range(b[i])]
    obtenido = Counter()
    siguiente = [10**9]*(max(cima)+2)
    for x in range(K,0,-1):
        for y in range(cima[x-1],0,-1):
            a = 0 if (x,y) in marcas else 1+min(siguiente[y],siguiente[y+1])
            assert a < 10**9
            siguiente[y] = a
            obtenido[a] += 1
            obtenido[a+1] -= 2
            obtenido[a+2] += 1
    assert obtenido == esperado
    return muchos,d0,alto,pasos,sum(cima)

if __name__ == "__main__":
    R = [ejemplo(e,c,k) for e in range(2,9) for c in (2,3,4,5,7,9) for k in range(6)]
    print("Tableros, número máximo de excepciones, listas finales sin centro")
    print(len(R),max(x[0] for x in R),sum(x[1]==0 for x in R))
    print("Centros de nivelación, centros de giro, celdas")
    print(*(sum(x[i] for x in R) for i in (2,3,4)))
