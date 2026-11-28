# Revisión del Corolario H.2: unidades exteriores con pisos finos reales abajo.
# N0 sale del modo "arco" de rev_H.py y cumple (H1), (H2), (H3).
# Las unidades exteriores se agregan como extensiones abstractas (espacio lineal, no necesariamente representable).
# Se agregan de atrás para adelante: primero z_r, después z_{r-1}, ..., z_1.
# Cada z se pone en algunas rectas de dos puntos disjuntas y forma rectas de dos puntos con el resto.
# Modo "cumple": z_r sólo extiende rectas {doble, unidad de L0} (masa 4);
#   z_i con i < r sólo extiende rectas de masa 2 (por ejemplo {unidad, z_j}).
# Modo "viola": z_r extiende una recta {doble, doble} (masa 5), o z_1 extiende una recta de masa 3.
import sys, json, random
from collections import Counter
from geo import vector_h, verificar_pve, control_espacio
from pistas_rev import datos, hipotesis, algoritmo_H, pila_P, Falla
from rev_H import instancia

def extender(pts, lines, w, z, tope_ext, rng, forzar=None):
    """Agrega z. Extiende rectas de dos puntos disjuntas con masa <= tope_ext (o una de masa forzar)."""
    dos = [L for L in lines if len(L) == 2]
    rng.shuffle(dos)
    usados = set(); ext = []
    if forzar is not None:
        c = [L for L in dos if sum(w[p] for p in L) == forzar]
        if not c:
            return None
        ext.append(c[0]); usados |= c[0]
    k = rng.randint(0, 3)
    for L in dos:
        if len(ext) >= k + (forzar is not None):
            break
        if L & usados or L in ext:
            continue
        if sum(w[p] for p in L) <= tope_ext:
            ext.append(L); usados |= L
    nuevas = [L for L in lines if L not in ext] + [L | {z} for L in ext]
    nuevas += [frozenset((z, p)) for p in pts if p not in usados]
    return pts + [z], nuevas

def main():
    modo, seed, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed); st = Counter(); ej = []
    c0 = 0
    while c0 < N:
        r = instancia("arco", rng)
        if r is None:
            continue
        q, pts0, Ls0, w0, L00 = r
        D0 = datos(pts0, Ls0, w0, L00)
        H = hipotesis(D0)
        if not (H["H1"] and H["H2"] and H["H3"]):
            continue
        try:
            pistas, normales = algoritmo_H(D0)
        except Falla:
            st["base sin pila"] += 1
            continue
        rr = rng.randint(1, 3)
        pts, lines, w = list(pts0), list(Ls0), dict(w0)
        geos = []  # geometría N_i para cada z, de z_r a z_1
        fallo = False
        for j in range(rr):
            z = 10 ** 6 + j
            w[z] = 1
            ultimo = (j == 0)  # z_r
            if modo == "viola" and j == rr - 1:
                # z_1: si r = 1 extiende {doble, doble} (masa 5); si no, {doble, unidad} (masa 4)
                res = extender(pts, lines, w, z, 3 if ultimo else 2, rng, forzar=4 if ultimo else 3)
            else:
                res = extender(pts, lines, w, z, 3 if ultimo else 2, rng)
            if res is None:
                fallo = True; break
            pts, lines = res
            geos.append((z, list(pts), list(lines)))
        if fallo:
            continue
        if not control_espacio(pts, lines):
            st["no es espacio lineal"] += 1
            continue
        # condiciones del corolario en el orden z_1..z_r
        orden = list(reversed(geos))
        cumple = True
        for i, (z, P_i, L_i) in enumerate(orden):
            tope = 4 if i == len(orden) - 1 else 3
            if max(sum(w[p] for p in L) for L in L_i if z in L) > tope:
                cumple = False
        if (modo == "cumple") != cumple:
            continue
        c0 += 1
        pisos = []
        for z, P_i, L_i in orden:
            comp = [sum(w[p] for p in L) - 1 for L in L_i if z in L]
            rng.shuffle(comp)
            pisos.append((1, comp))
        pisos += pila_P(D0, pistas, normales, rng)
        ok, msg = verificar_pve(pisos, vector_h(pts, lines, w), sum(w[p] for p in pts))
        st["r=%d %s" % (rr, "ok" if ok else "falla: " + msg)] += 1
        if modo == "cumple" and not ok and len(ej) < 10:
            ej.append(dict(q=q, r=rr, motivo=msg))
    print(json.dumps(dict(modo=modo, semilla=seed, **st), sort_keys=True))
    for e in ej:
        print(json.dumps(e))

if __name__ == "__main__":
    main()
