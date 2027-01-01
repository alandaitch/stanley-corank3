"""Prueba del verificador y busqueda de contraejemplos al Lema DES.

1. Control del verificador con el nucleo de G1 (valores de D de RESULTADO.md, sec. 3).
2. DES: configuraciones chicas al azar. Con (D1) y (D2), comparo (F) por transicion
   y (NA) por hueco entre (sigma, omega*) en N* y (sigma, omega) en N.
3. Controles negativos: sin (D1) o sin (D2).
Revision hecha por una IA.
"""
import random
import sys
import time
from revision_disj_verif import chequear


def control_g1():
    # sigma = (p, q, r, s), omega = (u_ps, u_qs, A, u_qr, u_pr)
    p, q, r, s = 0, 1, 2, 3

    def pos(x, y):
        e = frozenset((x, y))
        if e in (frozenset((p, q)), frozenset((r, s))):
            return "A"
        return ("u", min(x, y), max(x, y))

    omega = [pos(p, s), pos(q, s), "A", pos(q, r), pos(p, r)]
    malos = 0
    rnd = random.Random(1)
    for _ in range(2000):
        w = sorted(rnd.randint(0, 9) for _ in range(3))[::-1]
        a = {p: rnd.randint(0, 9), q: w[0], r: w[1], s: w[2]}
        fF, fNA = chequear([p, q, r, s], omega, pos, a)
        if fF or fNA:
            malos += 1
    # orden malo: q mas liviano que r -> debe fallar a veces
    malos_neg = 0
    for _ in range(2000):
        a = {p: rnd.randint(0, 9), q: 1, r: 5, s: rnd.randint(0, 4)}
        fF, fNA = chequear([p, q, r, s], omega, pos, a)
        if fF or fNA:
            malos_neg += 1
    return malos, malos_neg


def config_azar(rnd):
    n = rnd.randint(5, 7)
    pts = list(range(n))
    rnd.shuffle(pts)
    pi1 = (pts[0], pts[1])
    pi2 = (pts[2], pts[3])
    fus = {frozenset(pi1): "A1", frozenset(pi2): "A2"}
    # otra fusion ajena, a veces, con puntos distintos de la primera fusion
    if n >= 7 and rnd.random() < 0.5:
        fus[frozenset((pts[4], pts[5]))] = "B"
        fus[frozenset((pts[6], pts[0]))] = "B"  # comparte punto con pi1 pero otra recta
    return n, pi1, pi2, fus


def hace_pos(fus, junta):
    def pos(x, y):
        e = frozenset((x, y))
        if e in fus:
            v = fus[e]
            if junta and v in ("A1", "A2"):
                return "A"
            return v
        return ("u", min(x, y), max(x, y))
    return pos


def prueba_des(rnd, modo):
    n, pi1, pi2, fus = config_azar(rnd)
    sigma = list(range(n))
    rnd.shuffle(sigma)
    idx = {x: i for i, x in enumerate(sigma)}
    pos_s = hace_pos(fus, False)
    pos_n = hace_pos(fus, True)
    posiciones = []
    for i in range(n):
        for j in range(i + 1, n):
            v = pos_s(i, j)
            if v not in posiciones:
                posiciones.append(v)
    omega_s = posiciones[:]
    rnd.shuffle(omega_s)
    k1 = min(pi1, key=lambda x: idx[x])
    k2 = min(pi2, key=lambda x: idx[x])
    T = lambda k: {i for i in (idx[k] - 1, idx[k]) if 0 <= i < n - 1}
    T1, T2 = T(k1), T(k2)
    d1 = not (T1 & T2)
    # posiciones relevantes para transiciones de T2 (en N*)
    etapas = set()
    for s in T2:
        etapas.add(sigma[s])
        etapas.add(sigma[s + 1])
    rel = set()
    for x in etapas:
        for y in range(n):
            if y != x and idx[y] > idx[x]:
                rel.add(pos_s(x, y))
    i1, i2 = omega_s.index("A1"), omega_s.index("A2")
    lo, hi = min(i1, i2), max(i1, i2)
    d2 = not any(omega_s[k] in rel for k in range(lo + 1, hi))
    if modo == "hip" and not (d1 and d2):
        return None
    if modo == "sinD1" and not ((not d1) and d2):
        return None
    if modo == "sinD2" and not (d1 and not d2):
        return None
    omega_n = ["A" if v == "A1" else v for v in omega_s if v != "A2"]
    a = {x: rnd.randint(0, 6) for x in range(n)}
    fF1, fNA1 = chequear(sigma, omega_s, pos_s, a, detalle=True)
    fF2, fNA2 = chequear(sigma, omega_n, pos_n, a, detalle=True)
    trF1 = {f[0] for f in fF1}
    trF2 = {f[0] for f in fF2}
    hNA1 = {f[0] for f in fNA1}
    hNA2 = {f[0] for f in fNA2}
    igual = (trF1 == trF2) and (hNA1 == hNA2)
    return igual, (sigma, omega_s, a, pi1, pi2, trF1, trF2, hNA1, hNA2)


def main():
    t0 = time.time()
    m, mn = control_g1()
    print(f"Control G1: 2000 pesos en la camara, fallas = {m} (esperado 0)")
    print(f"Control G1 negativo (a(q) < a(r)): fallas = {mn} de 2000 (esperado > 0)")
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
    for modo, objetivo in (("hip", 20000), ("sinD1", 3000), ("sinD2", 3000)):
        hechos = dif = 0
        ej = None
        intentos = 0
        while hechos < objetivo and intentos < 2_000_000:
            intentos += 1
            r = prueba_des(rnd, modo)
            if r is None:
                continue
            hechos += 1
            if not r[0]:
                dif += 1
                ej = ej or r[1]
        print(f"DES modo {modo}: casos = {hechos}, distintos = {dif}")
        if ej and modo == "hip":
            print("  CONTRAEJEMPLO:", ej)
    print(f"Tiempo: {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
