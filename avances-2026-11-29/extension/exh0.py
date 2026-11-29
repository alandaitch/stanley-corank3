"""E(0) y E(1) sobre TODOS los certificados (no solo los alcanzables) de casos chicos.

Para cada geometria de m puntos y cada vector de pesos con masa acotada:
  enumera todos los certificados (pelar.todos_T de la carpeta general);
  prueba E(0) con el criterio de eje de la Proposicion A' y, si falla, con la busqueda completa;
  prueba E(1) con la busqueda completa para cada recta previa.
Uso: python3 exh0.py <m> <tope_pesos> <masa_max> <segundos>
"""
import itertools
import os
import random
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import ext  # noqa: E402
import geom  # noqa: E402
from pelar import todos_T  # noqa: E402


def eje_intervalos(m, a, T):
    """Criterio de la Proposicion A': algun eje y algun orden con g_k fuera de Gamma."""
    n = sum(a)
    S = ext.hilb_propio(T, n - 3)[1]
    for ix, iy, iz in itertools.permutations(range(3)):
        for pi in itertools.permutations(range(m)):
            A = 0
            ok = True
            for p in pi:
                if a[p] >= 3:
                    g = [0, 0, 0]
                    g[ix] = A
                    g[iy] = n - A - a[p]
                    if tuple(g) in S:
                        ok = False
                        break
                A += a[p]
            if ok:
                return True
    return False


if __name__ == "__main__":
    m = int(sys.argv[1])
    tope_pesos = int(sys.argv[2])
    masa_max = int(sys.argv[3])
    segundos = float(sys.argv[4])
    t0 = time.time()
    rng = random.Random(5)
    c = {"cert": 0, "E0_eje": 0, "E0_solo_libre": 0, "E0_no": 0, "E0_tope": 0,
         "E1_si": 0, "E1_no": 0, "E1_tope": 0}
    fallas = open(os.path.join(ext.REG, "fallas_exh_%d.txt" % m), "w")
    vecs = sorted(itertools.product(range(1, tope_pesos + 1), repeat=m), key=sum)
    completo = True
    for a in vecs:
        if sum(a) > masa_max or sum(a) < 4:
            continue
        for big in geom.catalogo(m):
            big = tuple(sorted(tuple(sorted(L)) for L in big))
            h = ext.h_propio(m, big, a)
            for T in todos_T(h):
                T = tuple(sorted(T))
                c["cert"] += 1
                est = (m, big, tuple(a), T)
                if eje_intervalos(m, a, T):
                    c["E0_eje"] += 1
                else:
                    r = ext.probar(est, "nuevo", (), rng, 20000)
                    if r == "si":
                        c["E0_solo_libre"] += 1
                    elif r == "no":
                        c["E0_no"] += 1
                        fallas.write("FALLA d0 %r\n" % (est,))
                    else:
                        c["E0_tope"] += 1
                for C in ext.extensiones(m, big, 1):
                    r = ext.probar(est, "nuevo", C, rng, 20000)
                    c["E1_" + r] += 1
                    if r == "no":
                        fallas.write("FALLA d1 %r rectas %r\n" % (est, C))
                if time.time() - t0 > segundos:
                    completo = False
                    break
            if not completo:
                break
        if not completo:
            break
    fallas.close()
    print("m", m, "tope_pesos", tope_pesos, "masa_max", masa_max, "completo", completo, "ultimo a", a)
    print(c)
    print("segundos", round(time.time() - t0, 1))
