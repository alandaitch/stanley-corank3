"""Para instancias donde falla la regla (p, resto decreciente): sigmas buenas mas cercanas a decreciente."""
import json
import sys

from lider import Lider

d = json.load(open(sys.argv[1]))
k = int(sys.argv[2])
e = d["malos"][k]
m, R, a = e["m"], [tuple(l) for l in e["rectas"]], e["a"]
orden = sorted(range(m), key=lambda x: (-a[x], x))
rango = {x: i for i, x in enumerate(orden)}
L = Lider(m, R, a)
sols = L.buscar(todas=True)
print("pesos por rango", [a[x] for x in orden])
print("rectas en rangos", sorted(tuple(sorted(rango[x] for x in l)) for l in R))


def inv(s):
    r = [rango[x] for x in s[1:]]
    return sum(1 for i in range(len(r)) for j in range(i + 1, len(r)) if r[i] > r[j])


sols.sort(key=inv)
print("sigmas buenas:", len(sols))
for s in sols[:15]:
    print(inv(s), " ".join("r%d" % rango[x] for x in s))
