# Control negativo del verificador: alterar una parte de una pila correcta (fina) debe dar rechazo.
import pickle, random
from rv_core import dprima, pisos
from rv_geo import completar, perfil, h_vector, ideal_de_pila, verificar_ideal
rng = random.Random(5)
cat = pickle.load(open("../../../catalog3_10.pkl", "rb"))
tot = rech = 0
for m in (8, 9):
    for largas in cat[m][:200]:
        if any(len(y) == m for y in largas): continue
        L = completar(m, largas); big = max(len(y) for y in L)
        L0 = [y for y in L if len(y) == big][0]
        K, x, ms = perfil(m, L, L0)
        run = dprima(K, x, ms); fl = pisos(K, x, run["cadenas"])
        pila = [(1, [t[2] for t in c]) for c in fl]
        h = h_vector({p: 1 for p in range(m)}, L)
        assert verificar_ideal(ideal_de_pila(pila), h, m - 3)[0]
        # alteración: en un piso al azar, juntar dos partes vecinas o partir una parte
        s = rng.randrange(len(pila)); comp = list(pila[s][1])
        if len(comp) >= 3 and rng.random() < 0.5:
            i = rng.randrange(len(comp) - 1); comp[i:i + 2] = [comp[i] + comp[i + 1]]
        else:
            i = max(range(len(comp)), key=lambda k: comp[k])
            if comp[i] < 2: continue
            comp[i:i + 1] = [1, comp[i] - 1]
        pila2 = pila[:s] + [(1, comp)] + pila[s + 1:]
        tot += 1
        rech += not verificar_ideal(ideal_de_pila(pila2), h, m - 3)[0]
print("alteraciones", tot, "rechazadas", rech)
