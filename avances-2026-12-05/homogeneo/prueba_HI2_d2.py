# Procedimiento recursivo del Teorema D2-parcial (prueba_HI2_INFORME.md §4.3): borra el sitio 1 una y otra vez.
# En cada paso: a lo sumo un productor (Lema de levantamiento), o extiende productores que no contienen al 3
# (Lema de extension), o aplica el paso de dos productores gemelos (Lema G). Si no puede, responde "no se".
# Control: "si" implica que la busqueda completa reducido() halla disparo. Cobertura en patrones de grado fusionado <= 2.
# Uso: python3 prueba_HI2_d2.py SEGUNDOS SEMILLA
import sys, random, time
from prueba_HI2_lib import *

def correr(Ss):
    return [sorted(s - 1 for s in S if s != 1) for S in Ss if [s for s in S if s != 1]]

def bueno(n, Ss):
    """True: el procedimiento prueba que se dispara. None: no se."""
    Ss = [sorted(S) for S in Ss if S]
    if n == 0 or not Ss: return True
    P = [i for i, S in enumerate(Ss) if 1 in S and 2 not in S]
    if len(P) <= 1: return bueno(n - 1, correr(Ss))
    Pb = [i for i in P if 3 in Ss[i]]; Pa = [i for i in P if 3 not in Ss[i]]
    if n < 2: return None
    if len(Pb) <= 1:
        opciones = [Pa] if Pb else [[j for j in Pa if j != keep] for keep in Pa]
        for ext in opciones:   # se puede elegir que productor queda sin extender: cualquier rama exitosa sirve
            Ss2 = [sorted(set(S) | {2}) if i in ext else S for i, S in enumerate(Ss)]
            if bueno(n - 1, correr(Ss2)): return True
        return None
    c1 = sum(1 for S in Ss if 1 in S); c2 = sum(1 for S in Ss if 2 in S); c3 = sum(1 for S in Ss if 3 in S)
    if len(Pb) == 2 and not Pa and c1 == 2:   # Lema G: no hace falta acotar c2 ni c3
        for i2 in Pb:
            Ss2 = [sorted(set(S) | {2}) if i == i2 else S for i, S in enumerate(Ss)]
            if bueno(n - 1, correr(Ss2)): return True
    return None

if __name__ == "__main__":
    seg, sem = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(sem); t0 = time.time()
    # control en familias puras con multiplicidad <= min(2, k - s) y en familias libres
    from prueba_HI2_p2 import fam_azar
    from prueba_HI2_u1 import familia, cumple_U1mas
    n = si = falla = 0
    while time.time() - t0 < seg / 2:
        k = rng.choice([3, 4, 5, 6, 7, 8, 9, 10]); Ss = fam_azar(k, rng, 1) if rng.random() < 0.6 else familia(k, rng)
        f = [0] * (k + 1)
        for S in Ss:
            for s in S: f[s] += 1
        if any(f[s] > k - s for s in range(1, k)): continue
        n += 1
        if bueno(k - 1, Ss):
            si += 1
            if reducido(k, Ss) is None: falla += 1; print("FALLA DEL PROCEDIMIENTO", k, Ss, flush=True)
    print("control: %d familias; el procedimiento dice si en %d; falsos si %d" % (n, si, falla), flush=True)
    tot = cb = cu = cboth = 0; t1 = time.time(); resto = []
    while time.time() - t1 < seg / 2:
        k = rng.choice([6, 7, 8, 9, 10, 12, 14]); bl = patron_grado(k, 2, rng); sigma = rng.sample(range(k), k)
        Ss = fusionados(k, bl, sigma); tot += 1
        b = bool(bueno(k - 1, Ss)); u = cumple_U1mas(k, Ss)
        cb += b; cu += u; cboth += (b or u)
        if not (b or u) and len(resto) < 3: resto.append((k, sorted(Ss)))
    print("patrones de grado fusionado <= 2, sigma al azar: %d casos; procedimiento %d; U1+ %d; alguno de los dos %d" % (tot, cb, cu, cboth))
    for r in resto: print("  sin cubrir:", r)
    print("(%.0f s)" % (time.time() - t0))
