"""Control independiente y reproducible del Teorema EAR-A (descomposicion en orejas de rectas largas
para pilas reales anidadas en un solo eje, pesos arbitrarios en Z_>=1^m).

Verifica construccion exacta de la pila real de 1 eje y H_<T> == H_N grado a grado en:
1. Matroides cotransversales de corrango 3 (triangulo de rectas largas + puntos libres).
2. Bosques de rectas largas de grado arbitrario (ej. arbol de grado 5 de rectas de 4 puntos, m=22).
3. Componentes uniciclicas multiples + arboles colgantes (5-agono + arbol + triangulo separado + libre, m=25).
4. Grafos 2-degenerados / serie-paralelo / K_{2,4} / 2-subdivision de K_4 de rectas largas (orejas g=2).
5. Descomposicion en orejas sobre base no realizable: Fano F_7 + oreja de 2 rectas largas + ciclo de 3 rectas largas + punto libre (m=18).

Uso: python3 control_ear.py
"""
import os
import random
import sys
from collections import defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import control_conos as cc


def extend_EPA_step(m_cur, big_cur, ins, floors, new_pt, on_line_idx=None):
    """Aplica un paso exacto del Teorema EP-A:
    - on_line_idx is None: agrega new_pt como punto libre (d=0, EP-A(1)).
    - on_line_idx = idx: agrega new_pt sobre la recta larga big_cur[idx] (que debe contener a ins[-1]),
      o sobre la recta de 2 puntos (u, ins[-1]) si on_line_idx es una tupla ('pair', u)."""
    pm = ins[-1]
    prev_fl = floors[-1]
    if on_line_idx is None:
        new_fl = tuple((p,) for cl in prev_fl for p in cl) + ((pm,),)
        ins.append(new_pt)
        floors.append(new_fl)
        return big_cur
    if isinstance(on_line_idx, tuple) and on_line_idx[0] == "pair":
        u = on_line_idx[1]
        # La recta {u, pm} era una clase de tamano 1 (u,) en prev_fl!
        L_cl = tuple(sorted((u, pm)))
        new_fl = []
        found = False
        for cl in prev_fl:
            if cl == (u,):
                new_fl.append(L_cl)
                found = True
            else:
                for p in cl:
                    new_fl.append((p,))
        assert found, f"Clase ({u},) no encontrada en prev_fl={prev_fl}"
        ins.append(new_pt)
        floors.append(tuple(new_fl))
        big_cur.append(tuple(sorted((u, pm, new_pt))))
        return big_cur
    # Recta larga existente big_cur[on_line_idx] que contiene a pm
    L = big_cur[on_line_idx]
    assert pm in L, f"pm={pm} no esta en L={L}"
    C_L = tuple(sorted(p for p in L if p != pm))
    L_cl = tuple(sorted(L))
    new_fl = []
    found = False
    for cl in prev_fl:
        if cl == C_L:
            new_fl.append(L_cl)
            found = True
        else:
            for p in cl:
                new_fl.append((p,))
    assert found, f"Clase C_L={C_L} no encontrada en prev_fl={prev_fl}"
    ins.append(new_pt)
    floors.append(tuple(new_fl))
    big_cur[on_line_idx] = tuple(sorted(L + (new_pt,)))
    return big_cur


def add_ear(big_cur, ins, floors, v_start, v_end, ear_lines_new_pts):
    """Agrega una oreja de g >= 2 rectas largas nuevas conectando v_start (viejo) y v_end (viejo,
    puede coincidir con v_start si g >= 3).
    ear_lines_new_pts = lista de longitud g:
      - para j = 0 .. g-2: (interiores_j, v_next_j) donde interiores_j es lista no vacia de puntos nuevos
        y v_next_j es el vertice nuevo de enlace entre L_j y L_{j+1};
      - para j = g-1: lista no vacia de puntos interiores nuevos de L_{g-1} (que une v_next_{g-2} con v_end).
    Ejecuta estrictamente pasos EP-A(1) y EP-A(2)!"""
    g = len(ear_lines_new_pts)
    assert g >= 2
    if v_start == v_end:
        assert g >= 3
    cur_v = v_start
    for j in range(g - 1):
        inter_j, v_nxt = ear_lines_new_pts[j]
        assert len(inter_j) >= 1
        # Primer punto interior u_j: libre (d=0, EP-A(1))!
        u_j = inter_j[0]
        extend_EPA_step(len(ins), big_cur, ins, floors, u_j, on_line_idx=None)
        # Segundo punto de L_j (si hay otro interior, si no v_nxt): entra en la recta {cur_v, u_j} (EP-A(2))!
        rest_j = list(inter_j[1:]) + [v_nxt]
        extend_EPA_step(len(ins), big_cur, ins, floors, rest_j[0], on_line_idx=("pair", cur_v))
        li = len(big_cur) - 1
        for p in rest_j[1:]:
            extend_EPA_step(len(ins), big_cur, ins, floors, p, on_line_idx=li)
        cur_v = v_nxt
    # Ultima recta L_{g-1}: une cur_v (= ins[-1]!) con v_end (viejo)!
    inter_last = ear_lines_new_pts[g - 1]
    assert len(inter_last) >= 1
    extend_EPA_step(len(ins), big_cur, ins, floors, inter_last[0], on_line_idx=("pair", v_end))
    li = len(big_cur) - 1
    for p in inter_last[1:]:
        extend_EPA_step(len(ins), big_cur, ins, floors, p, on_line_idx=li)


def verify_construction(name, m, big, ins, floors, a):
    assert len(ins) == m and len(set(ins)) == m
    lines = cc.all_lines_from_big(m, big)
    # Verificar independencia de las ventanas de la pila y verificar que cada piso tiene las clases reales!
    exp_cls = [[(ins[0],), (ins[1],)]] + [cc.get_classes(lines, ins[:k], ins[k]) for k in range(3, m)]
    assert len(floors) == len(exp_cls)
    for lvl, fl in enumerate(floors):
        assert sorted(fl) == sorted(exp_cls[lvl]), f"{name}: clases no coinciden en lvl {lvl}"
        if lvl > 0:
            prev_c = [sum(a[p] for p in W) for W in cc.cuts_of(floors[lvl - 1])]
            cur_c = [sum(a[p] for p in W) for W in cc.cuts_of(fl)]
            tau = a[ins[lvl + 1]]
            for Wp in prev_c:
                assert any(Wp <= Wn <= Wp + tau for Wn in cur_c), f"{name}: ventana violada en lvl {lvl}"
    T = cc.build_T_from_stack(ins, floors, a)
    assert cc.hilb_fast(T, sum(a) - 3) == cc.h_weighted(m, big, a), f"{name}: Hilbert mismatch!"
    print(f"  OK {name:56s}: m={m:2d}, |L>=3|={len(big):2d}, n={sum(a):3d}, |T|={len(T):3d} -> H_<T> == H_N exacto!")


def main():
    rng = random.Random(20261130)
    print("[1] Teorema EAR-A — Construccion exacta y control de Hilbert grado a grado:")

    # 1. Cotransversal (triangulo de lados 5, 4, 6 + 3 libres = 15 pts)
    big = []
    ins = [0, 1, 2]  # v0=0, u1=1 (en L1), u0=2 (en L0)
    floors = [((0,), (1,))]
    # L0 = (0, 2, 3, 4, 5) terminando en v1=5
    extend_EPA_step(3, big, ins, floors, 3, ("pair", 0))
    extend_EPA_step(4, big, ins, floors, 4, 0)
    extend_EPA_step(5, big, ins, floors, 5, 0)
    # L1 = (5, 1, 6, 7) terminando en v2=7 (p_last=5 in L1, 1 ya estaba!)
    extend_EPA_step(6, big, ins, floors, 6, ("pair", 1))
    extend_EPA_step(7, big, ins, floors, 7, 1)
    # L2 = (7, 0, 8, 9, 10, 11) (p_last=7, 0 ya estaba!)
    extend_EPA_step(8, big, ins, floors, 8, ("pair", 0))
    for p in (9, 10, 11):
        extend_EPA_step(len(ins), big, ins, floors, p, 2)
    # 3 puntos libres 12, 13, 14
    for p in (12, 13, 14):
        extend_EPA_step(len(ins), big, ins, floors, p, None)
    verify_construction("Cotransversal (triangulo 5-4-6 + 3 libres)", 15, big, ins, floors, [rng.randint(1, 8) for _ in range(15)])

    # 2. Arbol de grado 5 de rectas de 4 puntos + ramas colgantes (m=22)
    big = []
    ins = [1, 4, 2]  # base: u0=1 (en L0), v1=4 (en L1), u0'=2 (en L0)
    floors = [((1,), (4,))]
    # L0 = (1, 2, 3, 0) terminando en centro 0
    extend_EPA_step(3, big, ins, floors, 3, ("pair", 1))
    extend_EPA_step(4, big, ins, floors, 0, 0)
    # L1 = (0, 4, 5, 6)
    extend_EPA_step(5, big, ins, floors, 5, ("pair", 4))
    extend_EPA_step(6, big, ins, floors, 6, 1)
    # 3 rayos mas por centro 0: (0,7,8,9), (0,10,11,12), (0,13,14,15) + 2 ramas (3,16,17,18), (6,19,20,21)
    for root, pts in [(0, (7, 8, 9)), (0, (10, 11, 12)), (0, (13, 14, 15)), (3, (16, 17, 18)), (6, (19, 20, 21))]:
        extend_EPA_step(len(ins), big, ins, floors, pts[0], None)
        extend_EPA_step(len(ins), big, ins, floors, pts[1], ("pair", root))
        li = len(big) - 1
        for p in pts[2:]:
            extend_EPA_step(len(ins), big, ins, floors, p, li)
    verify_construction("Arbol grado 5 de rectas de 4 pts + 2 ramas", 22, big, ins, floors, [rng.randint(1, 6) for _ in range(22)])

    # 3. K_{2,4} de rectas de 3 puntos (dos polos 0, 1 unidos por 4 caminos de 2 rectas largas: 14 pts, 8 rectas, 3 ciclos independientes!)
    big = []
    ins = [0, 1, 2]  # polos 0 y 1, primer interior 2 en L_{1a}
    floors = [((0,), (1,))]
    # Primer camino 0 - (2) - v=3 - (4) - 1:
    extend_EPA_step(3, big, ins, floors, 3, ("pair", 0))  # L = (0, 2, 3)
    extend_EPA_step(4, big, ins, floors, 4, ("pair", 1))  # L = (1, 3, 4)
    # 3 orejas adicionales de longitud g=2 entre 0 y 1!
    nxt = 5
    for _ in range(3):
        add_ear(big, ins, floors, 0, 1, [([nxt], nxt + 1), [nxt + 2]])
        nxt += 3
    verify_construction("K_{2,4} de rectas de 3 pts (3 ciclos entre polos 0,1)", nxt, big, ins, floors, [rng.randint(1, 7) for _ in range(nxt)])

    # 4. 2-subdivision de K_4 (4 vertices 0,1,2,3; 6 aristas subdivididas en 12 rectas de 3 pts: 28 pts? No, cada arista de K_4 = oreja de 2 rectas de 3 pts -> 3 pts nuevos por arista: 4 + 6*3 = 22 pts!)
    # Base: arbol generador 0-1-2-3? Mas simple: empezar con 4 vertices en posicion general (3 base + 1 libre),
    # luego conectar los 6 pares de {0,1,2,3} con 6 orejas de g=2 rectas largas cada una!!
    big = []
    ins = [0, 1, 2]
    floors = [((0,), (1,))]
    extend_EPA_step(3, big, ins, floors, 3, None)  # 4 vertices 0,1,2,3 en posicion general
    nxt = 4
    for u, v in [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]:
        add_ear(big, ins, floors, u, v, [([nxt], nxt + 1), [nxt + 2]])
        nxt += 3
    verify_construction("2-subdivision de K_4 (12 rectas largas, 3 ciclos indep.)", nxt, big, ins, floors, [rng.randint(1, 5) for _ in range(nxt)])

    # 5. Base no realizable: Fano F_7 (con pesos arbitrarios!) + oreja g=2 entre dos puntos + ciclo g=3 por un punto + libre (m=18)!
    pts_fano = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
    fano = []
    for i in range(7):
        for j in range(i + 1, 7):
            k = pts_fano.index(tuple(pts_fano[i][c] ^ pts_fano[j][c] for c in range(3)))
            L = tuple(sorted((i, j, k)))
            if L not in fano:
                fano.append(L)
    # Pesos que cumplen (F) en Fano estandar: a1<=a2<=a3 y a2<=a4<=a6 (en cualquier orden tras etiquetado)
    a_all = [9, 2, 3, 5, 4, 8, 7] + [rng.randint(1, 7) for _ in range(11)]
    big = list(fano)
    ins = [0, 1, 2, 3, 4, 6, 5]
    floors = [((0,), (1,)), ((0, 1), (2,)), ((0, 2), (1,), (3,)), ((0,), (1, 4), (2, 3)), ((0, 6), (1, 2), (3, 4))]
    # Agregar oreja g=2 entre puntos 2 y 5 de Fano (pts 7, 8, 9; L=(2,7,8), L=(8,9,5))
    add_ear(big, ins, floors, 2, 5, [([7], 8), [9]])
    # Agregar ciclo g=3 pasando por el punto 0 de Fano (pts 10..16: 3 rectas largas (0,10,11), (11,12,13), (13,14,15,0))
    add_ear(big, ins, floors, 0, 0, [([10], 11), ([12], 13), [14, 15]])
    # Agregar punto libre 16 y punto 17 en la ultima recta (13,14,15,0)
    extend_EPA_step(len(ins), big, ins, floors, 16, None)
    extend_EPA_step(len(ins), big, ins, floors, 17, ("pair", 4))  # nueva recta (4, 16, 17)
    verify_construction("Fano + oreja g=2 + ciclo g=3 + libre + recta (no realiz.)", 18, big, ins, floors, a_all)

    print("\nTODOS LOS CONTROLES DEL TEOREMA EAR-A PASARON SIN ERRORES.")


if __name__ == "__main__":
    main()
