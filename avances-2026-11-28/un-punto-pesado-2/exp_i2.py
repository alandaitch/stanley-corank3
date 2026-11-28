"""I2 y lema de estabilidad en el catalogo.

Uso: python3 exp_i2.py MMAX
Para cada perfil y cada a en 1..W+2: busca una pila fina de N(a) (masa final libre),
verifica el ideal. Para a >= W estira la pila a a+1 y verifica el resultado.
"""
import sys
import time

import nucleo as K
from i2 import estirar, i2, verificar_i2


def main():
    mmax = int(sys.argv[1])
    for m in range(4, mmax + 1):
        t0 = time.time()
        fall, nver, nest, malos = {}, 0, 0, 0
        vistos = set()
        for big in K.catalogo(m):
            R = K.rectas_completas(m, big)
            for p in range(m):
                pf = K.perfil(m, R, p)
                if pf in vistos:
                    continue
                vistos.add(pf)
                W = sum(pf[0])
                for a in range(1, W + 3):
                    try:
                        s = i2(*pf, a, limite=500000)
                    except TimeoutError:
                        fall.setdefault(("agotado", a), []).append(pf)
                        continue
                    if s is None:
                        fall.setdefault(("sin", a), []).append(pf)
                        continue
                    ok, msg = verificar_i2(m, R, p, a, list(s))
                    nver += 1
                    if not ok:
                        malos += 1
                        print("VERIF MAL", m, big, p, a, msg, flush=True)
                    if a >= W and sum(s[-1]) >= a + 1:
                        e = estirar(s, a)
                        if e is None:
                            malos += 1
                            print("NO ESTIRABLE", pf, a, s, flush=True)
                        else:
                            ok, msg = verificar_i2(m, R, p, a + 1, e)
                            nest += 1
                            if not ok:
                                malos += 1
                                print("ESTIRADO MAL", pf, a, msg, flush=True)
        print(m, "perfiles", len(vistos), "ideales verificados", nver, "estirados", nest,
              "malos", malos, "sin pila", {str(k): v for k, v in fall.items()},
              round(time.time() - t0, 1), "s", flush=True)


if __name__ == "__main__":
    main()
