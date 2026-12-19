#!/usr/bin/env python3
"""Búsqueda adversaria sobre espacios lineales realizados.

  python3 adversario.py PASOS SEMILLA NMIN NMAX OBJETIVO
  python3 adversario.py ejemplo

OBJETIVO es un margen a minimizar:
  m_b  = ⌊κ/2⌋ + C(J + 1, 2) - W                 (Lema 4 (b))
  m_c  = min_s (ℓ_s - #{f en Λ : |f| >= s})      (Lema 4 (c))
  m_r  = min_ℓ (J + 1 - ℓ - cargos posibles de r_ℓ)  (reparto de (b))
  m_6  = min(máx Λ, t*) - u₂, con u₂ = min(⌊Σλ₂/n⌋, n - 2, κ - 1) >= 2  (Teorema 6)
  l1   = ℓ_1 - u₂ en el caso 2                   (§10 de la nota, no es un teorema)
Un margen negativo en m_b, m_c, m_r o m_6 refuta una afirmación.
Cada paso valida el espacio con nucleo.Espacio y corre los controles del verificador.
"""
import random
import sys
import time
from math import comb
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

import nucleo as N          # noqa: E402
import espacios as S        # noqa: E402
import verificador as V     # noqa: E402

GRANDE = 10 ** 6


def evalua(esp, rng):
    """Márgenes del espacio. Lanza Falla si una afirmación no vale."""
    out = {}
    if esp.J < 1:
        return out
    d = V.controla_lema4(esp, rng)
    out["m_b"] = d["m_b"]
    out["m_c"] = d["m_c"]
    out["m_r"] = d["rep"]["margen_reserva"]
    n = esp.n
    u2 = min(sum(esp.lam2) // n, n - 2, esp.kappa - 1)
    if u2 >= 2:
        V.controla_teorema6(esp, d, u2)
        G2 = V.ideal_caso2(esp, d["comps"])
        if not N.unidades_hasta(G2, n, u2):
            raise N.Falla("Teorema 6: faltan unidades")
        out["m_6"] = min(d["maxL"], d["tstar"]) - u2
        lad = N.ladrillos(d["labs"], 1)
        out["l1"] = (n - 1) - sum(lad.values()) - u2
    return out


def mueve(n, grandes, rng):
    gr = [set(L) for L in grandes]
    r = rng.random()
    if r < 0.3 or not gr:
        cub = S.cubiertos_de(gr)
        g2 = [frozenset(L) for L in gr]
        S.agrega_recta(n, g2, cub, rng.choice([3, 3, 4, 5, rng.randint(3, max(3, n // 2))]), rng)
        return g2
    if r < 0.5:
        gr.pop(rng.randrange(len(gr)))
        return gr
    if r < 0.75:
        i = rng.randrange(len(gr))
        L = gr[i]
        cub = S.cubiertos_de([M for j, M in enumerate(gr) if j != i])
        cand = [x for x in range(n) if x not in L and all(S._par(x, y) not in cub for y in L)]
        if cand and len(L) + 1 < n:
            L.add(rng.choice(cand))
        return gr
    i = rng.randrange(len(gr))
    L = gr[i]
    if len(L) > 3:
        L.discard(rng.choice(sorted(L)))
    else:
        gr.pop(i)
    return gr


def busca(pasos, semilla, nmin, nmax, objetivo):
    rng = random.Random(semilla)
    t0 = time.time()
    mejor = None
    evaluados = 0
    reinicios = 0
    while evaluados < pasos:
        reinicios += 1
        fam = rng.choice(S.FAMILIAS)
        n, gr, et = S.genera(fam, rng, nmin, nmax)
        if n > nmax + 20:
            continue
        try:
            esp = N.Espacio(n, gr, et)
        except ValueError:
            continue
        val = evalua(esp, rng).get(objetivo, GRANDE)
        val = GRANDE if val is None else val
        T = 2.0
        for it in range(300):
            gr2 = mueve(n, esp.grandes, rng)
            try:
                esp2 = N.Espacio(n, gr2, et)
            except ValueError:
                continue
            evaluados += 1
            v2 = evalua(esp2, rng).get(objetivo, GRANDE)
            v2 = GRANDE if v2 is None else v2
            if v2 <= val or rng.random() < pow(2.718, -(v2 - val) / T):
                esp, val = esp2, v2
                if mejor is None or val < mejor[0]:
                    mejor = (val, n, sorted(sorted(L) for L in esp.grandes))
            T = max(0.05, T * 0.99)
    print("adversario objetivo=%s pasos=%d semilla=%d n en [%d, %d], reinicios=%d"
          % (objetivo, evaluados, semilla, nmin, nmax, reinicios))
    print("fallas: 0")
    if mejor:
        print("  mínimo %s = %d con n = %d" % (objetivo, mejor[0], mejor[1]))
        print("  rectas grandes:", mejor[2])
    print("tiempo %.0f s" % (time.time() - t0))


def ejemplo():
    """Dos espacios del caso 2 contra la §10 de la nota: ℓ_1 < u, y ℓ_1 - u = 1."""
    L0 = list(range(8))
    L1 = [7] + list(range(8, 15))
    muestra(17, [L0, L1, [0, 8, 15, 16], [1, 9, 15], [2, 10, 16]])
    print()
    muestra(6, [[0, 1, 2], [2, 3, 4]], u=2)


def muestra(n, grandes, u=None):
    esp = N.Espacio(n, grandes, "ejemplo")
    n = esp.n
    s2 = sum(esp.lam2)
    if u is None:
        u = min(s2 // n, n - 2)
    assert 2 <= u <= n - 2 and s2 >= n * u
    print("n = %d, K = %d, κ = %d, J = %d, b = %d, Σλ₂ = %d, u = %d"
          % (n, esp.K, esp.kappa, esp.J, esp.b, s2, u))
    print("caso 2:", esp.K <= n - u - 1)
    rng = random.Random(3)
    d = V.controla_lema4(esp, rng)
    lad = N.ladrillos(d["labs"], 1)
    l1 = (n - 1) - sum(lad.values())
    print("etiquetas de D′:", d["labs"])
    print("Λ =", sorted(d["Lam"], reverse=True), "W =", d["W"])
    print("ℓ_1 = %d, u = %d, ℓ_1 - u = %d" % (l1, u, l1 - u))
    print("t* = %d, máx Λ = %d" % (d["tstar"], d["maxL"]))
    serie = N.serie_formula(n, esp.tamanos)
    G2 = V.ideal_caso2(esp, d["comps"])
    N.controla_ideal(G2, n, serie)
    print("Γ' es ideal puro con la serie y contiene las %d unidades:" % u, N.unidades_hasta(G2, n, u))
    G = N.gamma([N.tamanos_partes(pp) for pp in d["comps"]])
    print("Γ sin intercambio contiene las %d unidades:" % u, N.unidades_hasta(G, n, u))
    print("puntos con λ₂ >= u:", [e for e in range(n) if esp.lam2[e] >= u])
    print("B(e) y K'(e) en ellos:",
          [(e, esp.B(e), esp.Kprima(e)) for e in range(n) if esp.lam2[e] >= u])


if __name__ == "__main__":
    if sys.argv[1] == "ejemplo":
        ejemplo()
    else:
        busca(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
