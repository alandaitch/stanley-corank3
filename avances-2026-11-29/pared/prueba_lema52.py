"""Control del lema 5.2 (fusion, particion y caida) por enumeracion directa de dos filas."""
import itertools

import base as B

T = B.T


def ends(comp, c=0):
    out, acc = set(), c
    for w in comp:
        acc += w
        out.add(acc)
    return out


def comps(n):
    if n == 0:
        yield ()
        return
    for k in range(1, n + 1):
        for r in comps(n - k):
            yield (k,) + r


def main():
    casos = malos = 0
    for a in range(2, 9):
        # fusion: abajo cualquiera, arriba U o S_{a-1}
        for abajo in comps(a):
            for arriba in ((a,), (a - 1, 1)):
                casos += 1
                if not T.apoyo_ok([ends(abajo), ends(arriba)]):
                    malos += 1
                    print("fusion", abajo, arriba)
        for i in range(1, a):
            abajo = (i, a - i)
            # particion
            for a1 in (i - 1, i):
                if a1 < 1 or a1 >= a:
                    continue
                a2 = a - a1
                izq = [(a1,)] + ([(a1 - 1, 1)] if (a1 == i and a1 >= 2) else [])
                der = [(a2,)] + ([(a2 - 1, 1)] if a2 >= 2 else [])
                for u in izq:
                    for v in der:
                        casos += 1
                        if not T.apoyo_ok([ends(abajo), ends(u + v)]):
                            malos += 1
                            print("particion", abajo, u, v)
            # caida: la fila de arriba termina en a1, con i en {a1, a1+1}
            for a1 in (i - 1, i):
                if a1 < 1 or a1 >= a:
                    continue
                arr = [(a1,)] + ([(a1 - 1, 1)] if (a1 == i and a1 >= 2) else [])
                for u in arr:
                    casos += 1
                    if not T.apoyo_ok([ends(abajo), ends(u)]):
                        malos += 1
                        print("caida", abajo, u)
    print("lema 5.2: casos", casos, "fallas", malos)


if __name__ == "__main__":
    main()
