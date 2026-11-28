"""Chequeo entero de todos los cortes de cola posibles tras una unidad de contaminación."""

from itertools import accumulate


def main():
    transitions = endpoints = top_removed = 0
    # Fuera de los extremos, cualquier intervalo de dos posiciones encuentra
    # una frontera. Verificamos todos los posibles agujeros aislados cada vez.
    for n in range(72):
        for old in (0,1):
            for new in (0,1):
                if max(old,new)>n:
                    continue
                for eta in range(n-old+1):
                    for nxt in range(n-new+1):
                        if max(eta,nxt)<=n-old:
                            transitions += 1
                        for m in range(max(eta,nxt),n-old+1):
                            lo, hi = nxt, n-new
                            # Los cortes de las dos alternancias tienen brechas dos.
                            for phase in (0,1):
                                yes = lambda x: lo<=x<=hi and (x==lo or x==hi or x%2==phase)
                                assert yes(m) or yes(m-1)
                            if m>hi:top_removed += 1
                            endpoints += 1
    print('pares de extremos',transitions,'posiciones auditadas',endpoints,'cortes máximos recortados',top_removed)


if __name__ == '__main__':
    main()
