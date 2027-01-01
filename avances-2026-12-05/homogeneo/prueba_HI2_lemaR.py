# Control del Lema R: la decision completa (particulas.secuenciable, con privados) coincide con la forma reducida
# (solo lugares fusionados, proceso libre). Tambien arma omega desde la forma reducida y lo controla con control_F.
# Uso: python3 prueba_HI2_lemaR.py K CANT SEMILLA [exhaustivo]
import sys, random, itertools, time
from prueba_HI2_lib import *
from particulas import patrones

def omega_desde_reducido(k, bloques, sigma, orden):
    """Construye omega explicito siguiendo la prueba del Lema R. Devuelve lista de indices de bloques."""
    E = etapas(k, bloques, sigma)
    fus = [i for i, b in enumerate(bloques) if len(b) >= 2]
    priv = {}
    for i, b in enumerate(bloques):
        if len(b) == 1: priv.setdefault(E[i][0], []).append(i)
    Ss = [E[i] for i in fus]
    # cadena hacia atras: alturas h^j (orden inverso de omega), luego se lee al derecho
    hs = []; h = [0] * (k + 2)
    for j in orden:
        hh = minima(h, Ss[j], k); hs.append(list(hh))
        for s in Ss[j]: hh[s] += 1
        h = hh
    # orden de omega: fusionados en orden inverso; alturas "a" = F - h (complemento) en la direccion de omega
    m = len(orden); F = [0] + [k - s for s in range(1, k + 1)] + [0]
    # estados de omega: antes de disparar el fusionado orden[j] (en omega va en la posicion m-1-j), altura a = F - (h^j + 1_S)
    pasos = []
    for j in reversed(range(m)):
        hj = hs[j]; S = Ss[orden[j]]
        antes = [F[s] - hj[s] - (1 if s in S else 0) for s in range(k + 2)]
        pasos.append((antes, fus[orden[j]]))
    a = [0] * (k + 2); om = []; usados = {s: 0 for s in priv}
    def subir_a(meta):
        # incrementos de a hasta meta por privados, eligiendo siempre un incremento legal (Lema de la red)
        while True:
            D = [s for s in range(1, k) if a[s] < meta[s]]
            if not D: return
            mn = min(a[s] for s in D); s = min(x for x in D if a[x] == mn)
            a[s] += 1
            om.append(priv[s][usados[s]]); usados[s] += 1
    for antes, ib in pasos:
        subir_a(antes)
        om.append(ib)
        for s in E[ib]: a[s] += 1
    subir_a(F)
    return om

if __name__ == "__main__":
    k, cant, sem = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(sem); t0 = time.time()
    exh = len(sys.argv) > 4
    casos = desacuerdos = validos = omegas_ok = 0
    fuente = patrones(k) if exh else (patron_libre(k, rng, rng.choice([0.5, 0.8, 0.95]), rng.choice([2, 3, 4])) for _ in range(cant))
    perms = list(itertools.permutations(range(k)))
    for bloques in fuente:
        sigmas = perms if k <= 6 else [rng.sample(range(k), k) for _ in range(30)]
        for sigma in sigmas:
            casos += 1
            a = completo(k, bloques, sigma)
            r = reducido(k, fusionados(k, bloques, sigma))
            if a != (r is not None):
                desacuerdos += 1; print("DESACUERDO", bloques, sigma, a, r, flush=True)
            if r is not None:
                validos += 1
                om = omega_desde_reducido(k, bloques, sigma, r)
                if sorted(om) == list(range(len(bloques))) and control_F(k, bloques, sigma, om): omegas_ok += 1
                else: print("OMEGA MAL", bloques, sigma, om, flush=True)
    print("k = %d%s: %d casos (patron, sigma); desacuerdos %d; validos %d; omega construido y controlado con control_F %d (%.0f s)"
          % (k, " exhaustivo" if exh else "", casos, desacuerdos, validos, omegas_ok, time.time() - t0), flush=True)
