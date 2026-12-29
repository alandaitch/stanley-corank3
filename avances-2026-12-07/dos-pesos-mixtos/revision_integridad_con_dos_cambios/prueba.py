"""Pruebas locales con palabras completas sobre i, j y una etiqueta k."""
from collections import Counter
from itertools import permutations, product

# En el caso 2, ambas formas tienen orientación contraria.
intercambios = admisibles = 0
for sig, a, b in product((-1, 1), (0, 1), (0, 1)):
    intercambios += 1
    pasos = ((a+sig, a-sig), (b-sig, b+sig))
    if min(min(t) for t in pasos) >= 0:
        admisibles += 1
        assert a == b == 1 and max(t[0] for t in pasos) == 2

# Se calculan los U desde los recorridos, sin multiplicar las coordenadas.
def palabras(fuente, destino, rho, signo):
    f = [s-d-signo*r for s,d,r in zip(fuente, destino, rho)]
    if min(f) < 0:
        return
    for orden in sorted(set(permutations(''.join(indice*n for indice,n in zip("ijk",f))))):
        u = Counter()
        disponibles = dict(zip("ijk", destino))
        for paso in orden[::-1]:
            for k in disponibles:
                u[paso, k] += disponibles[k]
            disponibles[paso] += 1
        yield u

casos = anteriores = entre = posteriores = 0
# Indicador de k en cada fuente y en el destino del positivo.
for r, p, q, d in product((-1,0,1), (0,1), (0,1), (0,1)):
    A = list(palabras((1,1,p), (0,0,d), (1,-1,r), 1))
    B = list(palabras((0,1,q), (0,0,0), (1,-1,r), -1))
    for pos, neg in product(A, B):
        casos += 1
        u = pos + neg
        assert u['j','j'] == 1
        assert u['i','k']+u['k','i'] == p + (-p+q+r)
        if p-q-r == 0 and q == 0:  # k anterior a i
            anteriores += 1
            assert d == 0
        # k intermedia. El total indicado tiene que alcanzar K-1.
        if p-q-r >= 0:
            entre += 1
            assert p-q-r <= 1 < 4
        # k posterior a j y destino del positivo
        if d:
            posteriores += 1
            assert u['j','k'] > -r

# Para un camino neutro el producto recupera cada pareja en la fuente,
# salvo la que ya figura en el destino.
neutros = 0
for S, T in product(product((0,1), repeat=3), repeat=2):
    for u in palabras(S,T,(0,0,0),0):
        assert u['i','k']+u['k','i'] == S[0]*S[2]-T[0]*T[2]
        neutros += 1
assert min(admisibles, anteriores, entre, posteriores, neutros)>0
print("Intercambios", intercambios, "con pasos no negativos", admisibles)
print("Pares de palabras", casos, "palabras neutras", neutros)
print("Etiquetas anteriores, intermedias y destinos posteriores", anteriores, entre, posteriores)
