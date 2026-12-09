"""Hipótesis R de TEOREMA_R.md §1, implementada desde el texto, y la §7 de FRANJA.md.

Modos:
  controles     compara con la Proposición R2 y con C = p*mu + 1 (TEOREMA_R §5 y §6)
  vectores      los vectores de FRANJA §7: modelo, R, Delta, delta_R, C, franja
  resto nmax    cuenta la franja alta con m >= 7 y cuántos vectores cumplen R (FRANJA §6)
"""
import os
import sys
from functools import lru_cache

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'busquedas_cuadrados'))

INF = float('inf')


@lru_cache(maxsize=None)
def O(N, m, tau):
    """Menor cantidad de cajas con resto impar: tau treses en N cajas de capacidad m."""
    M = m // 3
    if tau > N * M:
        return INF
    # dp[s]: menor cantidad de restos impares con suma s
    dp = [0] + [INF] * tau
    for _ in range(N):
        nuevo = [INF] * (tau + 1)
        for s in range(tau + 1):
            if dp[s] == INF:
                continue
            for t in range(0, min(M, tau - s) + 1):
                impar = 1 if (m - 3 * t) % 2 == 1 else 0
                if dp[s] + impar < nuevo[s + t]:
                    nuevo[s + t] = dp[s] + impar
        dp = nuevo
    return dp[tau]


def acceso(c, v, z):
    if v == 0 and z >= 1:
        return c
    if (v == 1 and z >= 2) or v >= 2:
        return c + 1
    return INF


def admitidas(n, m, H, C, V, V3):
    """Lista de F = (c, v, z) admitidas."""
    D = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
    N = n - 1
    res = []
    for c in range(0, min(V3, m // 3) + 1):
        for v in range(0, min(V, (m - 3 * c) // 2) + 1):
            z = m - 3 * c - 2 * v
            tau = V3 - c
            if acceso(c, v, z) < min(m // 3, tau):
                continue
            if D - z < max(0, O(N, m, tau) - 2 * H):
                continue
            res.append((c, v, z))
    return res


def cumple_R(n, m, H, C, V, V3):
    return len(admitidas(n, m, H, C, V, V3)) > 0


def controles():
    """Proposición R2 (delta_R = 0, Delta >= 2) y C = p*mu + 1 sin vectores del modelo."""
    malos = tot = 0
    for n in (5, 7, 9, 11):
        for m in range(5, 16, 2):
            p, mu = (n - 1) // 2, (m - 1) // 2
            for C in range(1, p * mu + 2):
                for H in range(0, 4):
                    for V3 in range(1, 3 * n):
                        V = n * mu - 2 * C - V3          # delta_R = 0
                        if V < 0:
                            continue
                        D = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
                        if D < 2:
                            continue
                        tot += 1
                        r2 = (V >= mu - 1) and (m < 9 or V3 <= 3)
                        if cumple_R(n, m, H, C, V, V3) != r2:
                            malos += 1
                            if malos <= 10:
                                print('R2 difiere', (n, m, H, C, V, V3))
    print(f"Proposición R2: {tot} vectores con delta_R = 0 y Delta >= 2, diferencias = {malos}")
    malos = tot = 0
    for n in (5, 7, 9):
        for m in range(5, 16, 2):
            p, mu = (n - 1) // 2, (m - 1) // 2
            C = p * mu + 1
            for H in range(0, p + 1):
                for V3 in range(0, 8):
                    for V in range(0, 8):
                        if n * m - 4 * C - 2 * H - 2 * V - 3 * V3 < 0:
                            continue
                        tot += 1
                        if cumple_R(n, m, H, C, V, V3):
                            malos += 1
    print(f"C = p*mu + 1: {tot} vectores con Delta >= 0, cumplen R = {malos} (TEOREMA_R §5: nunca)")
    # Los cuatro vectores sin DS′ de TEOREMA_R §6 están en el residuo.
    for vec in [(5, 11, 0, 10, 0, 5), (7, 11, 0, 14, 0, 7), (7, 11, 1, 15, 0, 5), (7, 11, 0, 16, 0, 3)]:
        print('residuo de TEOREMA_R §6', vec, 'cumple R:', cumple_R(*vec))


def vectores():
    from barrido import factible
    from franja_eleccion import eleccion, control_bandas, cuadricula
    from alta import cuadricula_alta
    from verificador import verificar
    lista = [(9, 17, 0, 32, 0, 6), (11, 17, 0, 40, 0, 6),
             (11, 21, 0, 45, 6, 12), (13, 21, 1, 55, 6, 12)]
    for vec in lista:
        n, m, H, C, V, V3 = vec
        p, mu = (n - 1) // 2, (m - 1) // 2
        D = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
        dR = 2 * (n * mu - 2 * C - V - V3)
        de = p * mu + 1 - C
        R = cumple_R(*vec)
        print(vec, f"Delta={D} delta_R={dR} C-p*mu={C - p * mu} delta={de} p={p} "
              f"cumple_R={R}", flush=True)
        fac = factible(*vec)
        print('   modelo por punto (barrido.factible):', fac, flush=True)
        if de > p:
            print('   fuera de la franja: delta > p')
        elif H <= p - de:
            caso, k, bl = eleccion(*vec)
            f, cF, vF = control_bandas(*vec, k, bl)
            cols, U, orden = cuadricula(n, m, H, k, bl, cF, vF)
            fv, usadas = verificar(cols, n, m, U, cuenta=(H, C, V, V3))
            print(f"   franja, §2: caso {caso}, k={k}, bloques {orden}, cF={cF}, vF={vF}, "
                  f"(B1)-(B6) fallas={f}, cuadricula fallas={len(fv)}, unidades={sorted(usadas)}")
        else:
            cols, r, seq = cuadricula_alta(n, m, H, C, V, V3)
            fv, usadas = verificar(cols, n, m, {n - 3}, cuenta=(H, C, V, V3))
            print(f"   franja alta, §4: opcion {(r['x2'], r['g'])}, orden {seq}, "
                  f"cF={r['cF']}, vF={r['vF']}, cuadricula fallas={len(fv)}, unidades={sorted(usadas)}")


def resto(nmax):
    """Franja alta con (N1)-(N3), mu <= n, m >= 7: total y cuántos cumplen R."""
    from alta import vectores_alta
    tot = conR = 0
    for n in range(5, nmax + 1, 2):
        tn = rn = 0
        for m in range(7, 2 * n + 2, 2):
            for (H, C, V, V3) in vectores_alta(n, m):
                tn += 1
                if cumple_R(n, m, H, C, V, V3):
                    rn += 1
        tot += tn
        conR += rn
        print(f"n={n} franja alta (m=7..{2 * n + 1}) vectores={tn} cumplen R={rn}", flush=True)
    print(f"total {tot}, cumplen R {conR}, no cumplen R {tot - conR}")


def main():
    modo = sys.argv[1]
    if modo == 'controles':
        controles()
    elif modo == 'vectores':
        vectores()
    elif modo == 'resto':
        resto(int(sys.argv[2]))


if __name__ == '__main__':
    from seguro import principal
    principal(main)
