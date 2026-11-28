"""Experimento 4: pila virtual con espesores (PVE) para CADA orden de borrado.

Para cada instancia, cada recta final L0 (de masa maxima, o todas con 'todas')
y cada orden de los puntos fuera de L0:
  real  = existe pila real anidada con ese orden (pilas.Buscador, rc=fijo).
  pve   = existe ideal puro cuya seccion z es constante en cada piso
          [c_{s-1}, c_s), con c_s = suma de los pesos borrados, y pura de grado
          n - c_s - 2 (milp.buscar con espesores). Solo se calcula si real falla.
Uso:
  python3 exp_pve.py exhaustivo m pesomax [todas]
  python3 exp_pve.py azar fuente cantidad semilla [todas]
"""
import itertools
import json
import random
import sys
import time

from geom import Geo, catalogo, hvec_subsets, pesos_azar
from milp import buscar
from pilas import Buscador, verificar_ideal

MAXORD = 120


def instancia(g, todas, rng, est):
    h = hvec_subsets(g)
    masas = [(g.w(msk), msk) for msk in g.lmask]
    K = max(w for w, _ in masas)
    finales = [msk for w, msk in masas if todas or w == K]
    peor = None
    for L0 in finales:
        fuera = [i for i in range(g.m) if not L0 >> i & 1]
        ords = list(itertools.permutations(fuera))
        if len(ords) > MAXORD:
            ords = [tuple(rng.sample(fuera, len(fuera))) for _ in range(MAXORD)]
        for o in ords:
            est["ordenes"] += 1
            if Buscador(g, rc="fijo", orden=list(o)).resolver() is not None:
                est["real_si"] += 1
                continue
            est["real_no"] += 1
            r, S = buscar(h, espesores=[g.a[j] for j in o], tiempo=60)
            if r == "si":
                est["pve_si_real_no"] += 1
                if est["verificados"] < 300:
                    assert verificar_ideal(S, h) == "ok"
                    est["verificados"] += 1
            elif r == "no":
                est["pve_no"] += 1
                if peor is None:
                    peor = dict(big=g.big, a=g.a, L0=sorted(i for i in range(g.m) if L0 >> i & 1),
                                orden=list(o), masa_L0=g.w(L0), K=K)
            else:
                est["pve_indeciso"] += 1
    return peor


def main():
    modo = sys.argv[1]
    est = dict(instancias=0, ordenes=0, real_si=0, real_no=0, pve_si_real_no=0, pve_no=0,
               pve_indeciso=0, verificados=0, instancias_con_orden_pve_no=0)
    ejemplos = []
    t0 = time.time()
    if modo == "exhaustivo":
        m, wmax = int(sys.argv[2]), int(sys.argv[3])
        todas = len(sys.argv) > 4
        rng = random.Random(0)
        gen = ((m, big, a) for big in catalogo(m)
               for a in itertools.product(range(1, wmax + 1), repeat=m))
    else:
        from exp_adversario import geometria
        fuente, cant, seed = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        todas = len(sys.argv) > 5
        rng = random.Random(seed)

        def gen_azar():
            for _ in range(cant):
                if fuente.startswith("cat"):
                    m = int(fuente[3:])
                    big = rng.choice(catalogo(m))
                else:
                    m, big = geometria(fuente, rng)
                yield m, big, pesos_azar(m, rng, rng.choice(["u3", "u5", "geo", "pocos"]))
        gen = gen_azar()
    for m, big, a in gen:
        g = Geo(m, big, a)
        est["instancias"] += 1
        p = instancia(g, todas, rng, est)
        if p is not None:
            est["instancias_con_orden_pve_no"] += 1
            if len(ejemplos) < 5:
                ejemplos.append(p)
    est["segundos"] = round(time.time() - t0, 1)
    est["ejemplos_pve_no"] = ejemplos
    est["argumentos"] = sys.argv[1:]
    print(json.dumps(est, ensure_ascii=False))


if __name__ == "__main__":
    main()
