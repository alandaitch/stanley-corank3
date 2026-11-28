"""Enumeracion exhaustiva de datos con (F1) y (F3) (b >= beta_1), parametros chicos.
Chequea: lemas incondicionales, Teoremas A y A' (hipotesis => termina bien, y pasos 1/1'),
coincidencia con algoD.py del autor, Proposicion 1."""
import sys, time
from math import comb
sys.path.insert(0, (__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", "..")) + "/revision/algoritmo_D"))
sys.path.insert(0, (__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", "..")) + "/agente_prueba"))
from miD import corre, hip, chequea_E, big_de_beta, LemaFalso
from algoD import algoD
from teoremaA import ruta_alfa, ruta_beta


def betas(J, tope, presupuesto):
    """vectores beta_1 >= ... >= beta_J >= 1 con suma (j+1) beta_j + beta_1 <= presupuesto."""
    out = []
    def rec(j, prev, left, acc):
        if j > J:
            out.append(tuple(acc)); return
        # costo minimo del resto: niveles j..J con beta=1
        for x in range(1, prev + 1):
            cost = (j + 1) * x + (x if j == 1 else 0)
            rest = sum(i + 1 for i in range(j + 1, J + 1))
            if cost + rest > left: break
            acc.append(x); rec(j + 1, x, left - cost, acc); acc.pop()
    rec(1, presupuesto, presupuesto, [])
    return out


if __name__ == "__main__":
    Amax = int(sys.argv[1])
    t0 = time.time()
    tot = hA = hAp = fallas = 0
    dif_hip = 0
    for K in range(3, 30):
        for k in range(2, 60):
            area = k * K + comb(k, 2)
            if area > Amax: break
            for J in range(1, min(K - 2, k - 1) + 1):
                for beta in betas(J, area, area):
                    beta = list(beta)
                    b = area - sum((j + 1) * beta[j - 1] for j in range(1, J + 1))
                    assert b >= beta[0]
                    tot += 1
                    a = hip(K, k, beta, b, False); ap = hip(K, k, beta, b, True)
                    big = big_de_beta(beta)
                    # hipotesis del autor vs las mias
                    if a != ruta_beta(K, k, big) or ap != ruta_alfa(K, k, big):
                        dif_hip += 1; print("DIF HIP", K, k, beta)
                    r = corre(K, k, beta)
                    ch, info = algoD(K, k, big)
                    if (ch is not None) != r["ok"] or (r["ok"] and ch != r["cadenas"]):
                        print("DIF ALGO", K, k, beta, r, ch, info)
                    hA += a; hAp += ap
                    if not r["ok"]:
                        fallas += 1
                        if a or ap: print("TEOREMA FALSO", K, k, beta, b, r)
                    else:
                        chequea_E(K, k, beta, r["cadenas"])
                    if a and not r["paso1A"]: print("PASO 1 de A FALSO", K, k, beta)
                    if ap and not r["paso1Ap"]: print("PASO 1' de A' FALSO", K, k, beta)
                    if ap and r["ok"] and not r["alfa"]: print("alfa FALSO bajo A'", K, k, beta)
    print("area <= %d | datos: %d | hip A: %d | hip A': %d | D falla: %d | dif hip: %d | %.0fs" % (Amax, tot, hA, hAp, fallas, dif_hip, time.time() - t0))
