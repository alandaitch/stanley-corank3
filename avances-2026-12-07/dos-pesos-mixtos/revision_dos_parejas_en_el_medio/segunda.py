# segunda.py
# Segunda escritura de seis cuentas del revisor (informe, 3.1 y 4.1 a 4.4).
# Usa solo nucleo.py, en Python. No usa el motor de C++.
# Uso: python3 -B segunda.py [parte] [mmax]
#   parte 1: base de la Proposicion L' (13 casos), con la definicion literal y con la poda
#   parte 2: pareja liviana sin reduccion, hasta mmax letras (por defecto 6)
#   parte 3: exactamente dos parejas, y <= c-2, hasta mmax letras (por defecto 6)
#   parte 4: nucleos con tres parejas e y = c-1, hasta mmax letras (por defecto 7)
#   parte 5: rodeadas con una pareja liviana, sin reduccion, hasta mmax letras (por defecto 7)
#   parte 6: el Lema P con toda palabra abstracta, hasta mmax letras (por defecto 6)
# Sin argumentos corre las seis partes con sus limites por defecto.
# Las letras de la tabla son las de W_{c-1}: m = c-1.

import sys
from itertools import combinations

from nucleo import disposiciones, emparejamientos, texto, viva, viva_literal


def cimas(tope):
    """Cimas {u,v},{x,y} con u < v < x < y <= tope."""
    for u, v, x, y in combinations(range(tope + 1), 4):
        yield u, v, x, y


def parte1():
    print("== Parte 1: base de la Proposicion L' (una pareja liviana y una sola letra pesada) ==")
    print("letras | casos | disposiciones | muertas (literal) | muertas (poda)")
    tot = [0, 0, 0, 0]
    for m in (5, 6, 7):
        # Letras: las livianas, x = m-3, y = m-2 y una letra pesada, m-1.
        x, y = m - 3, m - 2
        livianas = list(range(m - 3))
        casos = disp = m_lit = m_poda = 0
        for u, v in combinations(livianas, 2):
            for a, b in combinations(livianas, 2):
                if set((u, v)) | set((a, b)) != set(livianas):
                    continue
                casos += 1
                arriba = [(u, v), (x, y)]
                for B in disposiciones(m, [(a, b)]):
                    disp += 1
                    if not viva_literal(B, m + 1, arriba):
                        m_lit += 1
                    if not viva(B, m + 1, arriba):
                        m_poda += 1
        print("%d | %d | %d | %d | %d" % (m, casos, disp, m_lit, m_poda))
        for i, t in enumerate((casos, disp, m_lit, m_poda)):
            tot[i] += t
    print("total | %d | %d | %d | %d" % tuple(tot))


def parte2(mmax):
    print("== Parte 2: disposiciones con una pareja liviana, sin reduccion ==")
    print("letras | pares (B, cima) con y <= c-3 | muertas | pares con y = c-2 | muertas | pares con y = c-1 | muertas")
    for m in range(4, mmax + 1):
        cnt = {"a": [0, 0], "b": [0, 0], "c": [0, 0]}
        ejemplo = None
        palabras = [p for p in emparejamientos(range(m), 1)]
        for par in palabras:
            ds = list(disposiciones(m, par))
            for u, v, x, y in cimas(m):
                if not any(a < x and b < x for a, b in par):
                    continue
                clase = "a" if y <= m - 2 else ("b" if y == m - 1 else "c")
                arriba = [(u, v), (x, y)]
                for B in ds:
                    cnt[clase][0] += 1
                    if not viva(B, m + 1, arriba):
                        cnt[clase][1] += 1
                        if clase == "b" and ejemplo is None:
                            ejemplo = "cima {%d,%d},{%d,%d}, B = %s" % (u, v, x, y, texto(B))
        print("%d | %d | %d | %d | %d | %d | %d" % (m, cnt["a"][0], cnt["a"][1], cnt["b"][0], cnt["b"][1], cnt["c"][0], cnt["c"][1]))
        if ejemplo:
            print("  ejemplo con y = c-2: %s" % ejemplo)


def parte3(mmax):
    print("== Parte 3: exactamente dos parejas en W_{c-1}, y <= c-2 ==")
    print("letras | disposiciones | muertas | muertas con las dos parejas con letra pesada y sin letras de I | otras muertas")
    for m in range(4, mmax + 1):
        total = muertas = buenas = 0
        palabras = [p for p in emparejamientos(range(m), 2, 2)]
        for par in palabras:
            ds = list(disposiciones(m, par))
            for u, v, x, y in cimas(m - 1):
                arriba = [(u, v), (x, y)]
                pesadas = all(a > y or b > y for a, b in par)
                sin_i = all(not (x <= a <= y) and not (x <= b <= y) for a, b in par)
                for B in ds:
                    total += 1
                    if not viva(B, m + 1, arriba):
                        muertas += 1
                        if pesadas and sin_i:
                            buenas += 1
        print("%d | %d | %d | %d | %d" % (m, total, muertas, buenas, muertas - buenas))


def parte4(mmax):
    print("== Parte 4: nucleos con tres parejas e y = c-1 ==")
    print("letras | nucleos | disposiciones | muertas | muertas con las tres parejas livianas")
    for m in range(6, mmax + 1):
        nucleos = disp = muertas = livianas = 0
        y = m
        for par in emparejamientos(range(m), 3, 3):
            sueltas = [z for z in range(m) if all(z not in p for p in par)]
            for u, v, x in combinations(range(m), 3):
                if any(z not in (u, v, x) for z in sueltas):
                    continue
                nucleos += 1
                arriba = [(u, v), (x, y)]
                for B in disposiciones(m, par):
                    disp += 1
                    if not viva(B, m + 1, arriba):
                        muertas += 1
                        if all(a < x and b < x for a, b in par):
                            livianas += 1
        print("%d | %d | %d | %d | %d" % (m, nucleos, disp, muertas, livianas))


def rodeada(B, x, y):
    """Un bloque con una letra pesada esta antes de todo bloque con una letra de I, y otro despues."""
    pes = [i for i, b in enumerate(B) if any(z > y for z in b)]
    inter = [i for i, b in enumerate(B) if any(x <= z <= y for z in b)]
    return bool(pes) and min(pes) < min(inter) and max(pes) > max(inter)


def parte5(mmax):
    print("== Parte 5: disposiciones rodeadas con una pareja liviana, sin reduccion ==")
    print("letras | rodeadas con una pareja liviana | con a lo sumo dos parejas en W_{c-1} | con tres o mas | muertas")
    for m in range(6, mmax + 1):
        total = pocas = muertas = 0
        for par in emparejamientos(range(m), 1):
            ds = list(disposiciones(m, par))
            # Una disposicion rodeada tiene dos letras pesadas: y <= m-3.
            for u, v, x, y in cimas(m - 3):
                if not any(a < x and b < x for a, b in par):
                    continue
                arriba = [(u, v), (x, y)]
                for B in ds:
                    if not rodeada(B, x, y):
                        continue
                    total += 1
                    if len(par) <= 2:
                        pocas += 1
                    if not viva(B, m + 1, arriba):
                        muertas += 1
        print("%d | %d | %d | %d | %d" % (m, total, pocas, total - pocas, muertas))


def parte6(mmax):
    print("== Parte 6: el Lema P con palabras abstractas ==")
    print("letras | pares (B, W_c) con parejas no separadas | muertos | pares con parejas separadas | muertos | muertos fuera del caso del punto 2")
    for m in range(3, mmax + 1):
        nosep = nosep_m = sep = sep_m = fuera = 0
        palabras = [(par, list(disposiciones(m, par))) for par in emparejamientos(range(m))]
        # W_c tiene dos parejas disjuntas entre las letras 0..m. La letra nueva es m.
        for p1, p2 in combinations(list(combinations(range(m + 1), 2)), 2):
            if set(p1) & set(p2):
                continue
            lo, hi = sorted((p1, p2), key=max)
            separadas = max(lo) < min(hi)
            arriba = [p1, p2]
            for par, ds in palabras:
                for B in ds:
                    v = viva(B, m + 1, arriba)
                    if not separadas:
                        nosep += 1
                        if not v:
                            nosep_m += 1
                        continue
                    sep += 1
                    if v:
                        continue
                    sep_m += 1
                    # Punto 2: toda letra de x a y tiene su bloque entre el de u y el de v.
                    (u, w), (x, y) = lo, hi
                    donde = {z: i for i, b in enumerate(B) for z in b}
                    i1, i2 = sorted((donde[u], donde[w]))
                    if not all(i1 < donde[z] < i2 for z in donde if x <= z <= y):
                        fuera += 1
        print("%d | %d | %d | %d | %d | %d" % (m, nosep, nosep_m, sep, sep_m, fuera))


def main():
    parte = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    if parte in (0, 1):
        parte1()
    if parte in (0, 2):
        parte2(mmax or 6)
    if parte in (0, 3):
        parte3(mmax or 6)
    if parte in (0, 4):
        parte4(mmax or 7)
    if parte in (0, 5):
        parte5(mmax or 7)
    if parte in (0, 6):
        parte6(mmax or 6)
    print("fin")


if __name__ == "__main__":
    main()
