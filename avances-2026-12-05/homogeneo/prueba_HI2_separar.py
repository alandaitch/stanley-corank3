# Hipotesis "Sep": para (patron, sigma) valido y dos lugares c1, c2 sin pares del primer punto,
# hay omega valido con un lugar del primer punto (de T_1) entre c1 y c2.
# Uso: python3 prueba_HI2_separar.py K G CANT NSIGMA SEMILLA
import sys, random, time
from prueba_HI2_lib import *

def separa(k, bloques, sigma, c1, c2):
    E = etapas(k, bloques, sigma)
    tipos_ = {}
    clase = []
    for i, S in enumerate(E):
        src, dst = saltos(S); t1 = (S[0] == 1)
        key = ("c", i) if i in (c1, c2) else (src, dst, t1)
        tipos_.setdefault(key, [src, dst, t1, 0])[3] += 1
    claves = list(tipos_); info = [tipos_[c] for c in claves]; cuentas = [x[3] for x in info]
    vistos = set()
    def rec(e, quedan, fase):
        # fase 0: ninguno de c1,c2 disparado; 1: uno disparado sin T_1 despues; 2: separado
        if quedan == 0: return fase == 2
        key = (tuple(cuentas), fase, e)
        if key in vistos: return False
        vistos.add(key)
        for i, c in enumerate(claves):
            if not cuentas[i]: continue
            src, dst, t1, _ = info[i]
            if (e & src) == src and not (e & dst):
                nf = fase
                if c[0] == "c":
                    if fase == 0: nf = 1
                    elif fase == 1: continue  # el segundo sin separar: callejon
                elif t1 and fase == 1: nf = 2
                cuentas[i] -= 1
                ok = rec((e & ~src) | dst, quedan - 1, nf)
                cuentas[i] += 1
                if ok: return True
        return False
    return rec(0, len(E), 0)

if __name__ == "__main__":
    k, G, cant, ns, sem = map(int, sys.argv[1:6]); rng = random.Random(sem); t0 = time.time()
    casos = fallas = 0
    for _ in range(cant):
        bl = patron_grado(k, G, rng) if G > 0 else patron_libre(k, rng)
        for _ in range(ns):
            sigma = rng.sample(range(k), k)
            if not completo(k, bl, sigma): continue
            E = etapas(k, bl, sigma)
            cand = [i for i, S in enumerate(E) if S[0] != 1]
            pares = [(a, b) for a in cand for b in cand if a < b]
            for c1, c2 in rng.sample(pares, min(6, len(pares))):
                casos += 1
                if not separa(k, bl, sigma, c1, c2):
                    fallas += 1
                    if fallas <= 3: print("NO SEPARA", bl, sigma, bl[c1], bl[c2], flush=True)
    print("k=%d G=%d casos %d sin separacion %d (%.0f s)" % (k, G, casos, fallas, time.time() - t0))
