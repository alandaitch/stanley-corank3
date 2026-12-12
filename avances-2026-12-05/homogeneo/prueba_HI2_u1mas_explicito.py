# Control explicito de la prueba de U1+: familia extendida E (finales corridos), secuencia de U1 para E,
# y reemplazo de cada disparo de un conjunto extendido S' por el disparo de S mas saltos libres en las compuertas de S' - S.
# Busca el orden de esos pasos (el Lema de extension garantiza que existe) y valida toda la secuencia paso a paso.
# Uso: python3 prueba_HI2_u1mas_explicito.py SEGUNDOS SEMILLA
import sys, random, time, itertools
from prueba_HI2_lib import es_escalera, reducido
from prueba_HI2_u1 import cumple_U1, cumple_U1mas, extender, secuencia_U1, familia

def realizar(k, Ss, E, evs):
    h = [0] * (k + 2); out = []
    for ev in evs:
        if ev[0] == "libre":
            h[ev[1]] += 1; assert es_escalera(h, k); out.append(ev); continue
        i = ev[1]; S = Ss[i]; extra = sorted(set(E[i]) - set(S))
        pasos = [("fuego", i)] + [("libre", g) for g in extra]
        hallado = None
        for perm in itertools.permutations(pasos):
            hh = list(h); ok = True
            for p in perm:
                if p[0] == "libre": hh[p[1]] += 1
                else:
                    for s in S: hh[s] += 1
                if not es_escalera(hh, k): ok = False; break
            if ok: hallado = (perm, hh); break
        if hallado is None: return None
        out.extend(hallado[0]); h = hallado[1]
    return out

if __name__ == "__main__":
    seg, sem = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(sem); t0 = time.time()
    n = ok = conext = 0
    while time.time() - t0 < seg:
        k = rng.choice([4, 5, 6, 7, 8, 9]); Ss = familia(k, rng)
        f = [0] * (k + 1)
        for S in Ss:
            for s in S: f[s] += 1
        if any(f[s] > k - s for s in range(1, k)) or not cumple_U1mas(k, Ss) or cumple_U1(k, Ss): continue
        n += 1; E = extender(k, Ss); evs = secuencia_U1(k - 1, E)
        r = realizar(k, Ss, E, evs)
        if r is None: print("SIN REALIZACION", k, Ss, E); continue
        # validacion final: cada conjunto original disparado una vez, todo paso legal
        h = [0] * (k + 2); hechos = []
        for p in r:
            if p[0] == "libre": h[p[1]] += 1
            else:
                hechos.append(p[1])
                for s in Ss[p[1]]: h[s] += 1
            assert es_escalera(h, k)
        if sorted(hechos) == list(range(len(Ss))): ok += 1
    print("U1+ explicito: %d familias que cumplen U1+ y no U1; secuencia realizada y validada en %d (%.0f s)" % (n, ok, time.time() - t0))
