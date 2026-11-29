"""Cobertura por teoremas de este informe, sin el teorema 10.1' y con el.

Uso: python3 cobertura_total.py catalogo MMAX | grandes [LIMITE [SEMILLA]]
Para cada perfil anota todos los teoremas que aplican:
  T3   : toda exterior con a lo sumo tres puntos.
  Q    : teorema Q (cuatro puntos con capacidad).
  L    : teorema L (rayos largos, cota cerrada).
  C    : cintas (programa entero chico).
  M    : separacion: A por D' (unitarios), 10.1' o trivial; B por ranuras escalonadas.
  D1,D2: tablero interior con hipotesis numericas del lema 1 de D' (variantes 1 y 2).
  101  : teorema 10.1' (condicion estrella), de otro trabajo.
"""
import sys
import time

import base as B
import cintas as C
import colgantes as H
import cuatro as Q
import exp_mixto_general as MG
import triangulo as T
sys.path.insert(0, B.UPP2)
import cobertura as COB  # noqa: E402
import grandes as G  # noqa: E402


def teoremas(m, R, p):
    rayos, ext = B.perfil_completo(m, R, p)
    orden = tuple(sorted(rayos))
    out = set()
    ext3 = tuple(l for l in ext if l >= 3)
    if COB.es_haz(rayos, ext3):
        return {"haz"}
    if ext[0] <= 3:
        out.add("T3")
    if ext[0] == 4 and orden[-1] >= 3 and sum(1 for l in ext if l == 4) <= Q.capacidad(orden):
        out.add("Q")
    cota, bajo = H.cota_rayos_largos(rayos, ext)
    if bajo <= 1:
        out.add("L")
    if ext[0] >= 3:
        for var in (1, 2):
            d = T.datos(orden, list(ext), var)
            if d is not None and T.hipotesis(d[0], d[1], d[2]):
                out.add("D%d" % var)
    if COB.cond_101p_general(tuple(sorted(rayos, reverse=True)), ext3):
        out.add("101")
    c = MG.clasificar(m, R, p, total=False)
    if c is not None and c.startswith("M:"):
        out.add("M")
    if not out or out == {"101"}:
        if ext[0] >= 4 and orden[-1] >= ext[0] - 1 and C.buscar(rayos, ext, tiempo=5) is not None:
            out.add("C")
    return out


def main():
    modo = sys.argv[1]
    if modo == "catalogo":
        mmax = int(sys.argv[2])
        esp = [("cat%d" % mm, mm, B.K.rectas_completas(mm, big)) for mm in range(5, mmax + 1) for big in B.K.catalogo(mm)]
    else:
        lim = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
        sem = int(sys.argv[3]) if len(sys.argv) > 3 else 1
        esp = [e for e in G.familia(semilla=sem) if e[1] <= lim]
        if sem != 1:
            esp = [e for e in esp if "[" in e[0]]  # solo los subconjuntos al azar cambian con la semilla
    vistos = set()
    por = {}
    propios = sin_101 = ninguno = 0
    lista = []
    t0 = time.time()
    for nom, m, R in esp:
        for p in range(m):
            pf = B.perfil_completo(m, R, p)
            if pf in vistos or len(pf[0]) < 2:
                continue
            vistos.add(pf)
            ts = teoremas(m, R, p)
            for x in ts:
                por[x] = por.get(x, 0) + 1
            if ts - {"101"}:
                propios += 1
            if "101" not in ts:
                sin_101 += 1
                if not ts:
                    ninguno += 1
                    if len(lista) < 30:
                        lista.append((nom, p, pf[0], sorted(set(pf[1]), reverse=True)))
    print("perfiles", len(vistos), "seg", round(time.time() - t0, 1))
    for kk in sorted(por):
        print("  %-5s %d" % (kk, por[kk]))
    print("cubiertos por teoremas de este informe:", propios)
    print("fuera del teorema 10.1':", sin_101, "de ellos sin ningun teorema:", ninguno)
    for r in lista:
        print("  sin cubrir:", r)


if __name__ == "__main__":
    main()
