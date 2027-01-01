"""Cargas para la Conjetura F con (HM): que rectas externas alcanzan para pagar W' + x_1'.
Para cada caso con (HM) y Fase II mide:
  - carga a pares A x B_2: W' + x_1' <= g_1 g_2;
  - carga a rectas que cortan L_0 (Conjetura FA): W' + x_1' <= e_A;
  - Conjetura F: W' + x_1' <= e;
  - casos con W' = 0 (ahi el Lema EK prueba la Conjetura F).
Fuentes: catalogo |N| <= 10, F2 al azar en PG(2,q), PG(2,q) al azar, espacios abstractos, F2(4) y F3(4) exhaustivas.
Uso: python3 cargas_f.py"""
import random
from collections import Counter
from comun import catalogo, tablero_MT_desde_rectas, en_subcaso, pg_rectas, restringir
from fase1 import fase1
from explora_f2 import base, genera_X
from abstracto import genera
from caza_abstracta import parametros
from exhaustivo import prepara
from control_resultado3 import e_A_min


def mide(L, p, cnt):
    T = tablero_MT_desde_rectas(L, p)
    if not en_subcaso(T) or T["k"] < 2:
        return
    k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
    F = fase1(k, r, holes, nu)
    if not F.get("fase2"):
        return
    W, x1 = F["W"], F["x1"]
    g1g2 = r * (len(holes) + 1)
    eA = e_A_min(L, p)
    cnt["casos con Fase II"] += 1
    cnt["W' = 0"] += (W == 0)
    cnt["falla carga A x B_2 (W' + x_1' > g_1 g_2)"] += (W + x1 > g1g2)
    cnt["falla FA (W' + x_1' > e_A)"] += (W + x1 > eA)
    cnt["falla Conjetura F"] += (W + x1 > e)
    cnt["rectas que no cortan L_0 (suma de e - e_A)"] += e - eA
    for nom, val in (("margen min FA", eA - W - x1), ("margen min F", e - W - x1)):
        cnt[nom] = min(cnt.get(nom, 10 ** 9), val)
    if e - W - x1 == 0 and cnt["ejemplos con margen F = 0"] < 3:
        cnt["ejemplos con margen F = 0"] += 1
        print(f"   margen F = 0: rayos={T['rays']} k={k} J={len(nu) - 1} e={e} e_A={eA} W'={W} x_1'={x1} "
              f"rectas externas={sorted(T['tam'], reverse=True)}", flush=True)


def imprime(nombre, cnt):
    print(nombre + ":", flush=True)
    for kk in sorted(cnt):
        print(f"   {kk}: {cnt[kk]}", flush=True)


def main():
    rng = random.Random(2026113004)
    cnt = Counter()
    for m, L in catalogo(10):
        for p in range(m):
            if sum(1 for x in L if p in x) >= 2:
                mide(L, p, cnt)
    imprime("Catalogo |N| <= 10", cnt)
    cnt = Counter()
    for q in (5, 7, 8, 9, 11, 13, 16):
        Bq = base(q)
        pts, R, p, L0, R2 = Bq[:5]
        for _ in range(200 if q <= 11 else 100):
            X = genera_X(q, rng.choice(["azar", "rectas", "rayos", "mixto"]), rng, Bq)
            sub = sorted(set(L0) | set(R2) | set(X))
            mide(restringir(R, sub), sub.index(p), cnt)
    imprime("F2 al azar, q <= 16", cnt)
    cnt = Counter()
    for q, M, NT in [(5, 18, 200), (7, 30, 150), (8, 40, 100), (9, 50, 80), (11, 70, 40)]:
        pts, R = pg_rectas(q)
        for _ in range(NT):
            sub = rng.sample(range(len(pts)), M)
            L = restringir(R, sub)
            if max(len(x) for x in L) == M:
                continue
            for p in rng.sample(range(M), 4):
                if sum(1 for x in L if p in x) >= 2:
                    mide(L, p, cnt)
    imprime("PG(2,q) al azar", cnt)
    cnt = Counter()
    for _ in range(3000):
        modo = rng.choice(["sq", "mixto", "denso"])
        g1, G, nl, tl, ntri, fm = parametros(rng, modo)
        tl = [s for s in tl if s <= g1 + 1] or [3]
        m, L = genera(rng, g1, G, nl, tl, ntri, forzar_max=fm)
        mide(L, 0, cnt)
    imprime("Abstractos", cnt)
    for familia, q in (("F2", 4), ("F3", 4)):
        cnt = Counter()
        Ex = prepara(familia, q)
        R, p, base_, libres = Ex["R"], Ex["p"], Ex["base"], Ex["libres"]
        for mask in range(1 << len(libres)):
            Y = [libres[i] for i in range(len(libres)) if mask >> i & 1]
            sub = sorted(base_ + Y)
            L = restringir(R, sub)
            if max(len(x) for x in L) == len(sub):
                continue
            mide(L, sub.index(p), cnt)
        imprime(f"{familia}({q}) exhaustiva", cnt)


if __name__ == "__main__":
    main()
