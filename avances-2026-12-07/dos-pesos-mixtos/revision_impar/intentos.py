"""Los dos vectores de TEOREMA_IMPAR, §6 ("La ventana de y de TEOREMA_PAR").

Para cada vector: cotas del conjunto relajado, primer candidato de la familia final,
si alguna (F, Z*) cumple R-es o R-ew, y barrido.factible.

Uso: python3 intentos.py
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'busquedas_cuadrados'))
from lib_impar import primer_candidato, alguna_Res, alguna_Rew, alguna_R, alguna_Rp, holgura


def main():
    from barrido import factible
    for vec in [(17, 25, 0, 84, 1, 29), (33, 59, 0, 444, 0, 57)]:
        n, m, H, C, V, V3 = vec
        p, mu, M = (n - 1) // 2, (m - 1) // 2, m // 3
        D = holgura(*vec)
        delta = p * mu + 1 - C
        print(vec, 'D =', D, 'delta =', delta, 'p =', p, 'r =', m % 3,
              'N2:', V + V3 <= n * mu - 2 * C, 'N3:', 2 * C + H <= p * m, 'V3 <= nM:', V3 <= n * M, flush=True)
        print('  primer candidato de la familia final:', primer_candidato(vec), flush=True)
        print('  R:', alguna_R(vec), " R':", alguna_Rp(vec), ' R-es:', alguna_Res(vec), ' R-ew:', alguna_Rew(vec), flush=True)
        print('  factible:', factible(*vec), flush=True)


if __name__ == '__main__':
    main()
