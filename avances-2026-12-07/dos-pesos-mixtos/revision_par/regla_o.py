"""Punto 1: la regla de O con m par (TEOREMA_PAR, §1).

Compara tres cálculos de O(K, m, tau):
- fuerza: todos los repartos de treses en K cajas (tuplas ordenadas si K <= 4, multiconjuntos si no);
- dp: programación dinámica caja por caja;
- regla: la fórmula cerrada de la §1.
Recorre K par de 2 a 10, m par de 2 a 30 y todo tau de 0 a K*M + 3.
También prueba K impar, fuera del enunciado, para ver si la regla depende de K par.
"""
from itertools import product
from lib_par import INF, O_fuerza, O, O_regla_par


def fuerza_tuplas(K, m):
    M = m // 3
    mejor = {}
    for ts in product(range(M + 1), repeat=K):
        tau = sum(ts)
        imp = sum((m - 3 * t) % 2 for t in ts)
        if imp < mejor.get(tau, INF):
            mejor[tau] = imp
    return mejor


def main():
    casos = difs = 0
    for K in (2, 4, 6, 8, 10):
        for m in range(2, 31, 2):
            M = m // 3
            if K == 10 and M > 8:
                continue
            fz = fuerza_tuplas(K, m) if K <= 4 and M <= 8 else O_fuerza(K, m)
            for tau in range(0, K * M + 4):
                a = fz.get(tau, INF)
                b = O(K, m, tau)
                c = O_regla_par(K, m, tau)
                casos += 1
                if not (a == b == c):
                    difs += 1
                    print('DIFERENCIA', K, m, tau, a, b, c)
    print('K par: casos', casos, 'diferencias', difs)

    casos = difs = 0
    ejemplos = []
    for K in (3, 5, 7):
        for m in range(4, 25, 2):
            fz = O_fuerza(K, m)
            M = m // 3
            for tau in range(0, K * M + 4):
                a = fz.get(tau, INF)
                c = O_regla_par(K, m, tau)
                casos += 1
                if a != c:
                    difs += 1
                    if len(ejemplos) < 5:
                        ejemplos.append((K, m, tau, a, c))
    print('K impar (fuera del enunciado): casos', casos, 'diferencias', difs, 'ejemplos', ejemplos)


if __name__ == '__main__':
    main()
