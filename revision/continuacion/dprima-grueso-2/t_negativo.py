# Control negativo del verificador: pilas de 10.7 alteradas deben fallar.
import random, json
from collections import Counter
import t_teo
from geo import h_dual
from pve import ideal, verificar
st = Counter(); rng = random.Random(3)
orig = t_teo.pila_107
def alterada(fl, c, E, eps):
    pis = orig(fl, c, E, eps)
    if pis is None: return None
    j = rng.randrange(len(pis)); t, comp = pis[j]
    comp = comp[:]
    i = rng.randrange(len(comp) - 1)
    a, b = comp[i], comp[i + 1]
    if rng.random() < 0.5 and a + b >= 2 and (a, b) != (b, a):
        comp[i], comp[i + 1] = b, a          # intercambio de dos partes
    else:
        comp[i] += 1; comp[i + 1] -= 1        # mover una casilla
        if comp[i + 1] == 0: comp.pop(i + 1)
    pis[j] = (t, comp)
    return pis
t_teo.pila_107 = alterada
import t_teo as T
tes = []
T.modo_azar(9, 300, st, tes)
print(json.dumps({k: v for k, v in st.items() if "10.7 ideal" in k or "10.8 ideal" in k}))
