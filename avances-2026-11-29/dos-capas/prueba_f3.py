# Testigo (F3) de `MA`: AG(2,7) menos una recta; la dirección quitada es unidad y las otras siete son dobles.
# Perfil: n=99, K=15, seis rectas de masa 15 y 49 de masa 14. Mide (V-a), (V-b) y corre el Algoritmo V.
# Verifica la pila contra h. Escribe prueba_f3.log.
import sys, os, json
AQUI = os.path.dirname(os.path.abspath(__file__))
from base import *
from nucleo import target_from_hist
from criterio_v import criterio
from alg_v import resolver_v, cadenas_finas

if __name__ == "__main__":
    n, K, sec = 99, 15, [15] * 6 + [14] * 49
    r = {"n": n, "K": K, "criterio_f0": criterio(n, K, sec, 0)}
    g = (n - K) // 2; p = [w // 2 for w in sec]
    try:
        ch = cadenas_finas(K // 2, g, p); r["dprima_a_medias"] = "termina"; r["cadenas"] = len(ch)
    except Exception as e: r["dprima_a_medias"] = repr(e)[:80]
    try: pisos, info = resolver_v(n, K, sec, fmax=0, con_recorte=False)
    except Exception as e: pisos, info = None, [repr(e)[:80]]
    if pisos is None: r["algoritmo_v"] = info
    else: r["algoritmo_v"] = "ok" if check_ideal(stack_ideal(pisos), target_from_hist(n, list(sec) + [K]))[0] else "MAL"
    print(json.dumps(r)); print(json.dumps(r), file=open(os.path.join(AQUI, "prueba_f3.log"), "w"))
