"""revision_s6b_nucleos: control exhaustivo del Lema de núcleos (§6.11).

Autor: Claude Opus 5.5 (IA). 5 de diciembre de 2026. Ningún humano lo revisó.
Para toda masa M <= MMAX, todo delta en 0..M-1, toda composición pi de M y
toda composición pi' de M - delta: compara el Lema 4 (verificador de otra IA)
con "ningún corte propio de pi' cae en un núcleo de pi". También compara el
Lema 4 propio. Uso: python3 revision_s6b_nucleos.py [MMAX]
"""
import sys
from revision_s6b_lib import ag, composiciones, lema4_propio

MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10


def nucleos(pi, d):
    out, izq = [], 0
    for w in pi:
        if w >= d + 2:
            out.append((izq + 1, izq + w - d - 1))
        izq += w
    return out


def criterio(pi, pp, d):
    N = nucleos(pi, d)
    s = 0
    for w in pp[:-1]:
        s += w
        if any(lo <= s <= hi for lo, hi in N):
            return False
    return True


comp = {M: list(composiciones(M)) for M in range(0, MMAX + 1)}
pares = desac = desac2 = verdad = 0
for M in range(1, MMAX + 1):
    for d in range(0, M):
        for pi in comp[M]:
            for pp in comp[M - d]:
                x = ag.lema4(pi, pp, d)[0]
                y = criterio(pi, pp, d)
                z = lema4_propio(pi, pp, d)
                pares += 1
                verdad += x
                if x != y:
                    desac += 1
                    if desac <= 5:
                        print("DESACUERDO", M, d, pi, pp, x, y)
                if x != z:
                    desac2 += 1
print("MMAX=%d pares=%d lema4_vale=%d desacuerdos_nucleos=%d desacuerdos_lema4_propio=%d"
      % (MMAX, pares, verdad, desac, desac2))
