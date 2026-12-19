"""Líneas B y C: reducciones del cono por filas, por columnas y por eje partido (CONO.md, §3 y §4).

Para cada vector v del cono de m (4 <= n <= 2m + 3) prueba estas reducciones, en orden:
  nula     una fila nula arriba: (n, m - 1, H3, C, H, V).
  franja   h filas arriba, con a en filas alternas: (n, m - h, H3, C, H, V - t),
           2 <= h, t <= n * floor(h / 2).
  columna  un bloque genérico de ancho k <= 4 a la izquierda (bloques.Familia).
  eje1     eje partido con una cuadrícula 2 de una fila: (n, m - 1, H3 - k, C, H - l, V),
           con 2k + l <= n - 1 (Lema C1 de CONO.md).
  eje2     eje partido con una cuadrícula 2 de dos filas: v - p, con p un contenido
           de cuadrícula relajada de dos filas (programación dinámica exacta).
El vector reducido debe tener cuadrícula relajada única conocida (función G).
Las reducciones nula, franja y columna sirven para toda cuadrícula (CONO.md, Lema B1).
eje1 y eje2 piden el Lema C2 (dos caras relajado) y la condición (iii) de la esquina.
Este programa controla solo la aritmética. C2 para todo (S, K) es falso con n en {6, 7, 9};
eje1 con una fila 2 no llena cumple C2 y (iii) (CONO.md, §4.3).

Uso:
  python3 eje_filas.py m
"""
import os as _os, sys as _sys  # los módulos de la mezcla están en ../segmentos
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'segmentos'))
import sys
import time

import bloques as bq
import induccion as ind
import no_realizables as nr

EXC = {
    9: {(10, 9, 7, 17, 0, 0)},
    10: {(19, 10, 54, 5, 4, 0), (19, 10, 54, 6, 2, 0)},
    11: {(10, 11, 7, 21, 2, 0), (10, 11, 8, 21, 0, 0), (10, 11, 8, 21, 0, 1), (10, 11, 7, 21, 0, 2),
         (10, 11, 7, 22, 0, 0), (12, 11, 12, 24, 0, 0), (12, 11, 10, 25, 0, 1)}
        | {(22, 11, 70, C, 16 - 2 * C, 0) for C in range(1, 8)},
    12: {(25, 12, 88, C, 18 - 2 * C, 0) for C in range(1, 9)},
}


def G(v):
    """True si INDUCCION.md da a v una cuadrícula relajada única (Teorema 4, m <= 12)."""
    n, m = v[0], v[1]
    if m < 2 or m > 12 or n < 4 or min(v[2:]) < 0:
        return False
    if not ind.en_region(v) or v in EXC.get(m, ()):
        return False
    if n > 2 * m + 3 and nr.lema6(v):
        return False
    return True


def contenidos_filas(n, m2):
    """Contenidos (#2w, #(w+a), #a, #w) de toda cuadrícula relajada de m2 filas y n columnas."""
    K = n * m2
    capas = ind.dp_capas(n, m2, K, K, K)
    out = set()
    for (c, nD, nW, na), bits in capas[-1].items():
        if not all(ind.pura(n, m2, n - 1, i, c, None) for i in range(m2)):
            continue
        nw = 0
        while bits >> nw:
            if (bits >> nw) & 1 and na >= nW and nw >= nD + nW:
                out.add((nD, nW, na, nw))
            nw += 1
    return out


def modo(m):
    t0 = time.time()
    gen = [(k, c) for k in range(1, 5) for c in bq.Familia(bq.GEN, m, 0, k, False).conteos]
    print(f'm={m}: {len(gen)} contenidos de bloques genéricos ({time.time() - t0:.0f} s)', flush=True)
    filas2 = {}
    tot = 0
    quedan = {x: 0 for x in ('nula', 'franja', 'columna', 'eje1', 'eje2')}
    solo_eje = 0
    resto = []
    for n in range(4, 2 * m + 4):
        if n not in filas2:
            filas2[n] = [(D, W, a - W, w - D - W) for (D, W, a, w) in contenidos_filas(n, 2)]
        cnt = {x: 0 for x in quedan}
        R = ind.region(n, m)
        for v in R:
            _, _, H3, C, H, V = v
            tot += 1
            if G((n, m - 1, H3, C, H, V)):
                continue
            cnt['nula'] += 1
            if any(G((n, m - h, H3, C, H, V - t))
                   for h in range(2, m - 1) for t in range(0, min(V, n * (h // 2)) + 1)):
                continue
            cnt['franja'] += 1
            if any(n - k >= 4 and G((n - k, m, H3 - D, C - W, H - (w - D - W), V - (a - W)))
                   for k, (D, W, a, w) in gen):
                continue
            cnt['columna'] += 1
            if any(G((n, m - 1, H3 - k, C, H - l, V))
                   for k in range(0, (n - 1) // 2 + 1) for l in range(0, n - 2 * k)):
                solo_eje += 1
                continue
            cnt['eje1'] += 1
            if m >= 4 and any(G((n, m - 2, H3 - a, C - b, H - d, V - c)) for (a, b, c, d) in filas2[n]):
                solo_eje += 1
                continue
            cnt['eje2'] += 1
            resto.append(v)
        for x in quedan:
            quedan[x] += cnt[x]
        print(f'm={m} n={n}: {len(R)} vectores; sin nula {cnt["nula"]}; sin franja {cnt["franja"]}; '
              f'sin columna {cnt["columna"]}; sin eje1 {cnt["eje1"]}; sin eje2 {cnt["eje2"]} '
              f'({time.time() - t0:.0f} s)', flush=True)
    print(f'm={m}: {tot} vectores del cono. Quedan sin reducir: tras nula {quedan["nula"]}, '
          f'tras franja {quedan["franja"]}, tras columna {quedan["columna"]}, tras eje1 {quedan["eje1"]}, '
          f'tras eje2 {quedan["eje2"]}. {solo_eje} vectores piden el eje partido.', flush=True)
    print(f'm={m}: sin ninguna reducción: {resto[:40]}', flush=True)


if __name__ == '__main__':
    modo(int(sys.argv[1]))
