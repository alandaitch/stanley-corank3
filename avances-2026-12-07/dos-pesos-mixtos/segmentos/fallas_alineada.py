"""Los 14 vectores sin solución en DS (ternas alineadas) y su solución en DS'.
Uso: python3 fallas_alineada.py"""
import signal
from ds_prima import resolver2, construir2
from ds_alineada import verificar

FALLAS = [(4, 6, 0, 5, 0, 1), (4, 7, 0, 3, 0, 5), (4, 10, 0, 3, 0, 9), (5, 10, 1, 1, 4, 12),
          (6, 8, 0, 8, 0, 5), (6, 8, 0, 11, 0, 1), (6, 10, 0, 5, 0, 13), (6, 10, 0, 8, 0, 9),
          (6, 10, 0, 11, 0, 5), (6, 10, 0, 14, 0, 1), (8, 8, 0, 12, 0, 5), (8, 8, 0, 15, 0, 1),
          (8, 10, 0, 16, 0, 5), (8, 10, 0, 19, 0, 1)]

if __name__ == '__main__':
    signal.alarm(1800)
    for v in FALLAS:
        sol = resolver2(*v)
        assert isinstance(sol, dict), (v, sol)
        P = construir2(sol)
        verificar(P, *v, sol)
        print(v, 'OK', {k: sol[k] for k in ('s', 'h', 't', 'g', 'ct', 'ga', 'v', 'z', 'es', 'ew')}, flush=True)
