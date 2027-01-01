#!/usr/bin/env python3
"""Control de G2_CON_PESOS.md, §7: el juego de las parejas.

Ningún humano revisó este archivo. Comprueba casos. No prueba ningún enunciado general.

Orden por peso y transiciones de dominancia. El nivel c es la palabra del centro c.
Sus letras son 0, ..., c-1. La letra mayor es la más pesada.
El adversario elige a lo sumo K parejas disjuntas entre las letras del nivel siguiente.
No respeta ninguna geometría. El jugador elige una disposición con transición de dominancia.
Una disposición del nivel c es segura si el jugador sobrevive desde ella hasta el nivel H-1.
El programa cuenta las disposiciones seguras de cada nivel, de arriba hacia abajo.
Para si un nivel no tiene disposiciones seguras: el adversario gana con H puntos.

Dominancia: cada conjunto de letras tiene un vector. Su coordenada k cuenta sus letras
entre las k más pesadas. P precede a Q si el vector de P es menor o igual en cada coordenada.
Un corte P de la disposición vieja pide un corte P'' de la nueva entre P y P unión {g}.

Uso: python3 -B control_juego_parejas.py H K [modo]
modo: libre (por defecto) o norep. En norep el adversario no repite una pareja del nivel anterior.
"""
import sys, itertools, time

def prepara(n):
    vec = [sum(1 << (8 * (k - 1)) for k in range(1, n + 1) if x >= n - k) for x in range(n)]
    alto = sum(0x80 << (8 * (k - 1)) for k in range(1, n + 1))
    return vec, alto

def estructuras(c, K):
    """Conjuntos de a lo sumo K parejas disjuntas entre las letras 0..c-1."""
    letras = list(range(c))
    res = [()]
    pares = list(itertools.combinations(letras, 2))
    def rec(i, act):
        for j in range(i, len(pares)):
            p = pares[j]
            if any(p[0] in q or p[1] in q for q in act):
                continue
            nuevo = act + (p,)
            res.append(nuevo)
            if len(nuevo) < K:
                rec(j + 1, nuevo)
    if K >= 1:
        rec(0, ())
    return res

def bloques_de(c, est):
    usadas = set()
    bl = []
    for p in est:
        bl.append(p); usadas.update(p)
    for x in range(c):
        if x not in usadas:
            bl.append((x,))
    return bl

def main():
    H = int(sys.argv[1]); K = int(sys.argv[2])
    modo = sys.argv[3] if len(sys.argv) > 3 else "libre"
    vec, alto = prepara(H)
    def leq(a, b):
        return ((b | alto) - a) & alto == alto
    t0 = time.time()
    # nivel c: letras 0..c-1. Niveles 1..H-1.
    seguras = {}
    c = H - 1
    seguras[c] = None   # todas
    for c in range(H - 2, 0, -1):
        # B en nivel c; A en nivel c+1; ventana vec[c] (g = c)
        w = vec[c]
        ests_B = estructuras(c, K)
        ests_A = estructuras(c + 1, K)
        blA = [bloques_de(c + 1, e) for e in ests_A]
        masA = [[sum(vec[x] for x in b) for b in bl] for bl in blA]
        seg_sig = seguras[c + 1]
        seg = set()
        total = 0
        for eb in ests_B:
            blB = bloques_de(c, eb)
            paresB = set(eb)
            for perm in itertools.permutations(blB):
                total += 1
                # cortes de B
                cortes = []
                s = 0
                for b in perm[:-1]:
                    for x in b:
                        s += vec[x]
                    cortes.append(s)
                nv = len(cortes)
                ok_todas = True
                for ia, ea in enumerate(ests_A):
                    if modo == "norep" and any(p in paresB for p in ea):
                        continue
                    bl = blA[ia]; ms = masA[ia]; nb = len(bl)
                    libre = [True] * nb
                    orden = []
                    def arma(tot, i, puestos):
                        if puestos == nb:
                            return seg_sig is None or tuple(orden) in seg_sig
                        for b in range(nb):
                            if not libre[b]:
                                continue
                            e = tot + ms[b]; i2 = i; ok = True
                            while i2 < nv:
                                v = cortes[i2]
                                if not leq(v, e):
                                    break
                                if not leq(e, v + w):
                                    ok = False; break
                                i2 += 1
                            if not ok:
                                continue
                            libre[b] = False; orden.append(bl[b])
                            r = arma(e, i2, puestos + 1)
                            libre[b] = True; orden.pop()
                            if r:
                                return True
                        return False
                    if not arma(0, 0, 0):
                        ok_todas = False
                        break
                if ok_todas:
                    seg.add(perm)
        seguras[c] = seg
        print("H=%d K=%d modo=%s nivel %d: seguras %d de %d  (%.0f s)" % (H, K, modo, c, len(seg), total, time.time() - t0), flush=True)
        if not seg:
            break
    return seguras

if __name__ == "__main__":
    main()
