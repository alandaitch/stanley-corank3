# Reglas codiciosas dinamicas para la forma reducida, en familias puras de conjuntos con multiplicidad <= min(M, k - s).
# Uso: python3 prueba_HI2_codicia.py M SEGUNDOS SEMILLA
import sys, random, time
from prueba_HI2_lib import minima, reducido

def familia(k, M, rng, maxlen=4):
    cap = [0] + [min(M, k - s) for s in range(1, k)]; Ss = []
    for _ in range(rng.randint(1, 2 * k)):
        avail = [s for s in range(1, k) if cap[s] > 0]
        if len(avail) < 2: break
        S = sorted(rng.sample(avail, rng.randint(2, min(len(avail), maxlen))))
        for s in S: cap[s] -= 1
        Ss.append(S)
    return Ss

def codicia(k, Ss, clave):
    h = [0] * (k + 2); quedan = set(range(len(Ss)))
    while quedan:
        mejor = None
        for i in quedan:
            hh = minima(h, Ss[i], k)
            if hh is None: continue
            for s in Ss[i]: hh[s] += 1
            c = clave(hh, Ss[i], k)
            if mejor is None or c < mejor[0]: mejor = (c, i, hh)
        if mejor is None: return False
        _, i, h = mejor; quedan.discard(i)
    return True

CLAVES = {
    "derecha_lex": lambda hh, S, k: tuple(hh[s] for s in range(k, 0, -1)),
    "suma": lambda hh, S, k: sum(hh[1:k + 1]),
    "suma_luego_derecha": lambda hh, S, k: (sum(hh[1:k + 1]), tuple(hh[s] for s in range(k, 0, -1))),
}

if __name__ == "__main__":
    M, seg, sem = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); rng = random.Random(sem); t0 = time.time()
    n = sinsol = 0; fallas = {c: 0 for c in CLAVES}; ej = {c: [] for c in CLAVES}
    while time.time() - t0 < seg:
        k = rng.choice([5, 6, 7, 8, 9, 10, 12]); Ss = familia(k, M, rng)
        if not Ss: continue
        n += 1
        if reducido(k, Ss) is None: sinsol += 1; continue
        for c, f in CLAVES.items():
            if not codicia(k, Ss, f):
                fallas[c] += 1
                if len(ej[c]) < 3: ej[c].append((k, Ss))
    print("M=%d familias %d sin solucion %d fallas %s" % (M, n, sinsol, fallas))
    for c in ej:
        for e in ej[c]: print(" ", c, e)
