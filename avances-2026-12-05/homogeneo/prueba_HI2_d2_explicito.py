# Control explicito del Teorema DP: arma la corrida que da la prueba (Lemas L, E y G) y la valida paso a paso.
# Lema L: levantamiento con delta (sitio 1 nuevo), rellenos pegados a los consumidores.
# Lema E: cada disparo extendido se reemplaza por S y saltos libres (orden hallado por busqueda corta).
# Lema G: el disparo de P2 ∪ {2} se reemplaza por P2 y pasos libres segun (delta, b); si hace falta una unidad de mas,
#         prueba "delta de mas" y "b de mas" y sigue la corrida con la regla "saltear pasos libres ya cubiertos".
# Uso: python3 prueba_HI2_d2_explicito.py SEGUNDOS SEMILLA
import sys, random, time, itertools
USO = {"L": 0, "E": 0, "G_exacto": 0, "G_delta_de_mas": 0, "G_b_de_mas": 0}
from prueba_HI2_lib import es_escalera, patron_grado, fusionados
from prueba_HI2_d2 import bueno, correr
from prueba_HI2_p2 import fam_azar
from prueba_HI2_u1 import familia

def simular(k, Ss, evs, h0=None):
    h = list(h0) if h0 else [0] * (k + 2); hs = [list(h)]
    for ev in evs:
        if ev[0] == "libre": h[ev[1]] += 1
        else:
            for s in Ss[ev[1]]: h[s] += 1
        if not es_escalera(h, k): return None
        hs.append(list(h))
    return hs

def levantar(Ss, sub):
    """Lema L. Ss: familia nueva (indices), sub: corrida de correr(Ss) con indices viejos."""
    mapa = [i for i, S in enumerate(Ss) if [s for s in S if s != 1]]
    prods = [i for i, S in enumerate(Ss) if 1 in S and 2 not in S]
    assert len(prods) <= 1
    delta = 0; out = []
    for i in prods:
        if Ss[i] == [1]: out.append(("fuego", i)); delta = 1
    def consumir():
        nonlocal delta
        if delta == 0: out.append(("libre", 1)); delta = 1
        delta = 0
    for ev in sub:
        if ev[0] == "libre":
            if ev[1] == 1: consumir()
            out.append(("libre", ev[1] + 1))
        else:
            i = mapa[ev[1]]; S = Ss[i]
            if 1 not in S:
                if 2 in S: consumir()
            elif 2 not in S:
                assert delta == 0; delta = 1
            out.append(("fuego", i))
    return out

def seguir(k, Ss, h, resto, metas):
    """Sigue la corrida 'resto' desde h >= meta, salteando pasos libres ya cubiertos."""
    out = []
    for ev, meta in zip(resto, metas):
        if ev[0] == "libre":
            if h[ev[1]] >= meta[ev[1]]: continue
            h[ev[1]] += 1
        else:
            for s in Ss[ev[1]]: h[s] += 1
        if not es_escalera(h, k): return None
        out.append(ev)
    return out

def reemplazar_extendidos(k, Ss, Sext, evs):
    h = [0] * (k + 2); out = []
    for ev in evs:
        if ev[0] == "libre" or Sext[ev[1]] == Ss[ev[1]]:
            if ev[0] == "libre": h[ev[1]] += 1
            else:
                for s in Ss[ev[1]]: h[s] += 1
            if not es_escalera(h, k): return None
            out.append(ev); continue
        i = ev[1]; extra = sorted(set(Sext[i]) - set(Ss[i])); pasos = [("fuego", i)] + [("libre", g) for g in extra]
        for perm in itertools.permutations(pasos):
            hh = simular(k, Ss, list(perm), h)
            if hh: out.extend(perm); h = hh[-1]; break
        else: return None
    return out

def construir(n, Ss):
    k = n + 1
    if not Ss: return []
    P = [i for i, S in enumerate(Ss) if 1 in S and 2 not in S]
    if len(P) <= 1:
        USO["L"] += 1
        return levantar(Ss, construir(n - 1, correr(Ss)))
    Pb = [i for i in P if 3 in Ss[i]]; Pa = [i for i in P if 3 not in Ss[i]]
    if len(Pb) <= 1:
        for ext in ([Pa] if Pb else [[j for j in Pa if j != keep] for keep in Pa]):
            S2 = [sorted(set(S) | {2}) if i in ext else S for i, S in enumerate(Ss)]
            if bueno(n - 1, correr(S2)):
                USO["E"] += 1
                ev2 = levantar(S2, construir(n - 1, correr(S2)))
                return reemplazar_extendidos(k, Ss, S2, ev2)
        raise RuntimeError("rama E")
    for i2 in Pb:
        S2 = [sorted(set(S) | {2}) if i == i2 else S for i, S in enumerate(Ss)]
        if not bueno(n - 1, correr(S2)): continue
        ev2 = levantar(S2, construir(n - 1, correr(S2)))
        hs = simular(k, S2, ev2); assert hs is not None
        t = ev2.index(("fuego", i2)); h = list(hs[t])
        d, b = h[1] - h[2], h[2] - h[3]
        opciones = []
        if (d, b) in ((0, 1), (1, 0)):
            opciones = [[("fuego", i2), ("libre", 2)], [("libre", 2), ("fuego", i2)]]
        elif (d, b) == (0, 0):
            opciones = [[("libre", 1), ("libre", 2), ("fuego", i2)], [("libre", 1), ("libre", 2), ("fuego", i2), ("libre", 2)]]
        for op in opciones:
            hh = simular(k, Ss, op, h)
            if not hh: continue
            resto = seguir(k, Ss, list(hh[-1]), ev2[t + 1:], hs[t + 2:])
            if resto is not None:
                USO["G_exacto" if len(op) == 2 else ("G_delta_de_mas" if len(op) == 3 else "G_b_de_mas")] += 1
                return ev2[:t] + op + resto
        raise RuntimeError("Lema G sin realizacion: estado %s" % ((d, b),))
    raise RuntimeError("rama G")

if __name__ == "__main__":
    seg, sem = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(sem); t0 = time.time()
    n = ok = conG = 0
    while time.time() - t0 < seg:
        r = rng.random()
        if r < 0.4: k = rng.choice([3, 4, 5, 6, 7, 8, 9]); Ss = fam_azar(k, rng, 1)
        elif r < 0.7: k = rng.choice([4, 5, 6, 7, 8]); Ss = familia(k, rng)
        else:
            k = rng.choice([6, 7, 8, 9, 10, 12]); bl = patron_grado(k, 2, rng); Ss = fusionados(k, bl, rng.sample(range(k), k))
        f = [0] * (k + 1)
        for S in Ss:
            for s in S: f[s] += 1
        if any(f[s] > k - s for s in range(1, k)) or not Ss or not bueno(k - 1, Ss): continue
        n += 1
        evs = construir(k - 1, [sorted(S) for S in Ss])
        hs = simular(k, Ss, evs) if evs is not None else None
        fuegos = sorted(e[1] for e in evs if e[0] == "fuego") if evs else None
        if hs is not None and fuegos == list(range(len(Ss))): ok += 1
        else: print("CONSTRUCCION MAL", k, Ss, flush=True)
    print("Teorema DP explicito: %d familias con 'si'; corrida armada por la prueba y validada en %d; pasos usados %s (%.0f s)" % (n, ok, USO, time.time() - t0))
