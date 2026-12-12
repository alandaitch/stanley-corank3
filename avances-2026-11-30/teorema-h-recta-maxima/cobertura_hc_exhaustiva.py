"""Cobertura del Teorema HC y del regimen k en las familias exhaustivas F2(4) y F3(4).
Uso: python3 cobertura_hc_exhaustiva.py"""
from collections import Counter
from comun import pg_rectas, restringir, tablero_MT_desde_rectas, check_criterio_OD
from fase1 import fase1
from exhaustivo import prepara


def main():
    for familia, q in (("F2", 4), ("F3", 4)):
        E = prepara(familia, q)
        R, p, base, libres = E["R"], E["p"], E["base"], E["libres"]
        cnt = Counter()
        for mask in range(1 << len(libres)):
            Y = [libres[i] for i in range(len(libres)) if mask >> i & 1]
            sub = sorted(base + Y)
            L = restringir(R, sub)
            if max(len(x) for x in L) == len(sub):
                continue
            T = tablero_MT_desde_rectas(L, sub.index(p))
            k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
            J = len(nu) - 1
            if J < 2 or k < 2 or nu[2] < k:
                continue
            cnt["nu2>=k"] += 1
            F = fase1(k, r, holes, nu)
            if not F["todo_k"]:
                cnt["fuera de RK"] += 1
                continue
            cnt["RK"] += 1
            h = len(holes)
            q1 = sum(1 for i in range(1, J + 1) if nu[i] >= k)
            cota = h * (J - 1) + (q1 - 1) * (J - q1) + (q1 - 1) * (q1 - 2) // 2
            Ecota = max(r * (h + 1), -(-(r * k - nu[2]) // 2))
            hc = Ecota >= cota + k
            cnt["RK y HC"] += hc
            cnt["RK y (HC u OD)"] += hc or check_criterio_OD(k, r, holes, nu)["ok_od"]
        print(f"{familia}({q}): {dict(cnt)}")


if __name__ == "__main__":
    main()
