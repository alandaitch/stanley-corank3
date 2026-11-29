"""Experimento 15: orden prescrito con el buscador en C++ (instancias duras y muestras)."""
import random
import sys
import time
import geom_local  # noqa: F401
import geom
from trop_run import correr, verificar
from construir import h_de

def por_clases(orden, a):
    w = list(orden[:3])
    for p in orden[:3]:
        w += [p] * (a[p] - 1)
    for p in orden[3:]:
        w += [p] * a[p]
    return w

def arreglar_base(m, big, o):
    o = list(o)
    k = 2
    while h_de(m, big, [1 if i in o[:2] + [o[k]] else 0 for i in range(m)]) is None:
        k += 1
    o[2], o[k] = o[k], o[2]
    return o

def palabra_azar(m, big, a, rng):
    elems = [p for p in range(m) for _ in range(a[p])]
    while True:
        rng.shuffle(elems)
        pes = [0] * m
        for p in elems[:3]:
            pes[p] += 1
        if len(set(elems[:3])) == 3 and h_de(m, big, pes) is not None:
            return elems[:]

def informe(nombre, m, big, w, limite=300000, modo_eje=True, tiempo=300):
    t0 = time.time()
    est, nod, T = correr(m, big, w, limite=limite, tiempo=tiempo)
    if est == "si":
        assert verificar(m, big, w, T), "verificacion"
    e2 = "-"
    if modo_eje:
        e2, n2, _ = correr(m, big, w, limite=limite, modo=1, tiempo=tiempo)
    print(nombre, "tropical:", est, "nodos", nod, "| ejes:", e2, "| seg", round(time.time() - t0, 1), flush=True)
    return est

if __name__ == "__main__":
    modo = sys.argv[1]
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    if modo == "palomar":
        for mm in (2, 3, 4):
            # puntos: z = 0, x_i = i, a_i = mm + i. Rectas {z, x_i, a_i}.
            big = [(0, i, mm + i) for i in range(1, mm + 1)]
            m = 2 * mm + 1
            a = [mm] + [1] * mm + [2 * mm * 2 ** (i - 1) for i in range(1, mm + 1)]
            # borrado x_1..x_mm, z; insercion inversa: a_1.., z, x_mm..x_1
            anc = list(range(mm + 1, 2 * mm + 1))
            xs = list(range(1, mm + 1))
            ordenes = [anc[:2] + [0] + anc[2:] + xs[::-1], anc[:2] + [0] + anc[2:] + xs,
                       xs[:2] + [anc[0]] + xs[2:] + anc[1:] + [0], [0, 1, anc[1]] + xs[1:] + [anc[0]] + anc[2:]]
            for o in ordenes:
                o = arreglar_base(m, big, o)
                informe("PALOMAR m=%d masa %d orden %s" % (mm, sum(a), o), m, big, por_clases(o, a))
            for r in range(3):
                informe("PALOMAR m=%d palabra al azar" % mm, m, big, palabra_azar(m, big, a, rng))
    elif modo == "fano":
        fano = [(0, 1, 6), (0, 2, 5), (0, 3, 4), (1, 2, 4), (1, 3, 5), (2, 3, 6), (4, 5, 6)]
        for a in ([5, 10, 20, 1, 2, 3, 4], [16, 14, 11, 9, 10, 6, 5], [11, 22, 44, 1, 2, 3, 4], [4, 4, 4, 4, 4, 4, 4]):
            pts = sorted(range(7), key=lambda i: a[i])
            for nombre, o in (("livianos primero", pts), ("pesados primero", pts[::-1])):
                o = arreglar_base(7, fano, o)
                informe("Fano %s %s" % (a, nombre), 7, fano, por_clases(o, a), modo_eje=False)
            for r in range(2):
                o = arreglar_base(7, fano, rng.sample(range(7), 7))
                informe("Fano %s clases al azar %s" % (a, o), 7, fano, por_clases(o, a), modo_eje=False)
            if sum(a) <= 50:
                informe("Fano %s palabra al azar" % a, 7, fano, palabra_azar(7, fano, a, rng), modo_eje=False)
    elif modo == "cat":
        m, tope, reps = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
        cat = geom.catalogo(m)
        cuenta = {"si": 0, "no": 0, "?": 0}
        eje = {"si": 0, "no": 0, "?": 0}
        t0 = time.time()
        for _ in range(reps):
            big = rng.choice(cat)
            a = [rng.randint(1, tope) for _ in range(m)]
            w = palabra_azar(m, big, a, rng)
            est, nod, T = correr(m, big, w, limite=200000, tiempo=120)
            if est == "si":
                assert verificar(m, big, w, T)
            if est == "no":
                print("FALLA", big, a, w, flush=True)
            cuenta[est] += 1
            e2, _, _ = correr(m, big, w, limite=200000, modo=1, tiempo=60)
            eje[e2] += 1
        print("m", m, "tope", tope, "palabras", reps, "tropical", cuenta, "ejes", eje,
              "seg", round(time.time() - t0, 1), flush=True)
