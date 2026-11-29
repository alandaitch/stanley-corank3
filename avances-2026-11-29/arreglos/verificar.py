"""Verificacion del Teorema A (todo arreglo) y del Teorema B (arreglos matroidales).

Uso: python3 verificar.py semilla repeticiones modo
modo = gen (apices genericos de a pares), deg (apices al azar, con coincidencias de coordenadas),
       haz (apices forzados sobre rectas comunes).
Para cada arreglo y pesos al azar controla:
  A1  I_A es artiniano y todo monomio de grado n - 2 esta en I_A;
  A2  Gamma_A es la clausura de las cajas t_F (puro) y las cajas son distintas;
  A3  la funcion de Hilbert de Gamma_A es el numerador de celdas dividido (1 - y)^3;
  B   si Phi_A es matroidal: la funcion de Hilbert es h(N_A, a) por borrado-contraccion
      (y por subconjuntos generadores si n <= 14).
"""
import random
import sys
from arreglo import analizar, generico, geom


def azar(m, B, rng, modo):
    while True:
        if modo == "gen":
            ap = [(rng.randrange(B), rng.randrange(B)) for _ in range(m)]
            if generico(ap):
                return ap
        elif modo == "deg":
            ap = [(rng.randrange(B), rng.randrange(B)) for _ in range(m)]
            if len(set(ap)) == m:
                return ap
        else:  # haz: varios apices sobre una misma recta de direccion e_i
            ap = []
            k = rng.randint(2, m - 1)
            dire = rng.choice([(1, 0), (0, 1), (1, 1)])
            base = (rng.randrange(B), rng.randrange(B))
            ts = rng.sample(range(-B, B), k)
            for t in ts:
                ap.append((base[0] + t * dire[0], base[1] + t * dire[1]))
            while len(ap) < m:
                ap.append((rng.randrange(-B, 2 * B), rng.randrange(-B, 2 * B)))
            if len(set(ap)) == m:
                return ap


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]))
    reps = int(sys.argv[2])
    modo = sys.argv[3]
    mmax = int(sys.argv[4]) if len(sys.argv) > 4 else 7
    pmax = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    cuenta = {"arreglos": 0, "A_ok": 0, "A_falla": 0, "matroidales": 0, "B_ok": 0, "B_falla": 0,
              "con_recta_grande": 0, "vacios": 0}
    for _ in range(reps):
        m = rng.randint(3, mmax)
        B = rng.randint(m, m + 4)
        ap = azar(m, B, rng, modo)
        for _w in range(3):
            a = [rng.randint(1, pmax) for _ in range(m)]
            r = analizar(ap, a)
            cuenta["arreglos"] += 1
            okA = r["artiniano"] and r["puro"] and r["grado_caras"] and r["hilb"] == r["hilb_celdas"] \
                and all(x == 0 for x in r["cola_celdas"][:-1])
            # la cola del cociente: los coeficientes de grado n-2 y n-1 deben anularse
            if okA:
                cuenta["A_ok"] += 1
            else:
                cuenta["A_falla"] += 1
                print("FALLA A", ap, a, r["artiniano"], r["puro"], r["grado_caras"],
                      r["hilb"], r["hilb_celdas"], r["cola_celdas"], flush=True)
            if not r["gamma"]:
                cuenta["vacios"] += 1
            if r["big"] is not None:
                cuenta["matroidales"] += 1
                if r["big"]:
                    cuenta["con_recta_grande"] += 1
                ok = r["ok_h"] and r["ncaras"] == r["h"][-1]
                if ok and r["n"] <= 14:
                    ok = geom.hvec_subsets(geom.Geo(m, r["big"], a)) == r["h"]
                if ok:
                    cuenta["B_ok"] += 1
                else:
                    cuenta["B_falla"] += 1
                    print("FALLA B", ap, a, r["big"], r["hilb"], r["h"], flush=True)
    print(modo, cuenta, flush=True)
