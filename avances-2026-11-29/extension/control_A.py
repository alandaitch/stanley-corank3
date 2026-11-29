"""Control de la Proposicion A', la Proposicion B (misma construccion con clases) y la Proposicion C.

Para todos los certificados de casos chicos, todo eje y todo orden:
  arma T' = {t + e_z} mas el piso de intervalos; compara "criterio" con "T' certifica";
  si certifica, prueba que T' + k e_z certifica el peso 1 + k (k = 1, 2).
Uso: python3 control_A.py <m> <tope_pesos> <masa_max> <segundos>
"""
import itertools
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import ext  # noqa: E402
import geom  # noqa: E402
from pelar import todos_T  # noqa: E402

if __name__ == "__main__":
    m = int(sys.argv[1])
    tope_pesos = int(sys.argv[2])
    masa_max = int(sys.argv[3])
    segundos = float(sys.argv[4])
    t0 = time.time()
    c = {"casos": 0, "criterio_si": 0, "criterio_no": 0, "desacuerdos": 0, "prop_C_ok": 0, "prop_C_mal": 0}
    completo = True
    for a in sorted(itertools.product(range(1, tope_pesos + 1), repeat=m), key=sum):
        n = sum(a)
        if n > masa_max or n < 4:
            continue
        for big in geom.catalogo(m):
            big = tuple(sorted(tuple(sorted(L)) for L in big))
            h = ext.h_propio(m, big, a)
            for C in [()] + ext.extensiones(m, big, 1):
                # clases de la contraccion: la recta previa (si hay) y los puntos de afuera
                if C:
                    L = C[0]
                    clases = [sum(a[p] for p in L)] + [a[p] for p in range(m) if p not in L]
                else:
                    clases = list(a)
                m2, big2, a2 = ext.extender(m, big, a, C)
                for T in todos_T(h):
                    T = sorted(T)
                    S = ext.hilb_propio(T, n - 3)[1]
                    for ix, iy, iz in itertools.permutations(range(3)):
                        for pi in set(itertools.permutations(range(len(clases)))):
                            A = 0
                            crit = True
                            V = []
                            for pos, k in enumerate(pi):
                                if clases[k] >= 3:
                                    g = [0, 0, 0]
                                    g[ix] = A
                                    g[iy] = n - A - clases[k]
                                    if tuple(g) in S:
                                        crit = False
                                A += clases[k]
                                if pos < len(pi) - 1:
                                    v = [0, 0, 0]
                                    v[ix] = A - 1
                                    v[iy] = n - A - 1
                                    V.append(tuple(v))
                            vale = ext.verificar_paso(T, [iz] * len(T), V, m2, big2, a2)
                            c["casos"] += 1
                            c["criterio_si" if crit else "criterio_no"] += 1
                            if vale != crit:
                                c["desacuerdos"] += 1
                            if vale:
                                T2 = []
                                for t in T:
                                    q = list(t)
                                    q[iz] += 1
                                    T2.append(tuple(q))
                                T2 += V
                                for k in (1, 2):
                                    Tk = []
                                    for t in T2:
                                        q = list(t)
                                        q[iz] += k
                                        Tk.append(tuple(q))
                                    ak = tuple(a2[:-1]) + (1 + k,)
                                    if ext.es_certificado(Tk, m2, big2, ak):
                                        c["prop_C_ok"] += 1
                                    else:
                                        c["prop_C_mal"] += 1
                    if time.time() - t0 > segundos:
                        completo = False
                        break
                if not completo:
                    break
            if not completo:
                break
        if not completo:
            break
    print("m", m, "tope_pesos", tope_pesos, "masa_max", masa_max, "completo", completo)
    print(c)
    print("segundos", round(time.time() - t0, 1))
