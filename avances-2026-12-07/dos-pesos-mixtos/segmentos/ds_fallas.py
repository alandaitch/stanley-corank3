"""Los cuatro vectores del residuo sin solución de DS′ (TEOREMA_R.md, §6).

Uso: python3 ds_fallas.py [n,m,H,C,V,V3 ...]
Para cada vector corre DS′ con z3 en todos los modos y, si falla, DS″ (bandas).
Verifica la cuadrícula de DS″ celda por celda. Sin argumentos usa los cuatro
vectores de TEOREMA_R; con argumentos, los vectores dados (TEOREMA_R_SAT, §8).
"""
import sys
import reduccion_r as R

FALLAS = [(5, 11, 0, 10, 0, 5), (7, 11, 0, 14, 0, 7), (7, 11, 1, 15, 0, 5), (7, 11, 0, 16, 0, 3)]

if __name__ == '__main__':
    if len(sys.argv) > 1:
        FALLAS = [tuple(map(int, x.split(','))) for x in sys.argv[1:]]
    for v in FALLAS:
        print(v, R.resolver_ds(*v), flush=True)
