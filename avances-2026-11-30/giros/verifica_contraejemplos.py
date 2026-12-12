"""Verificacion exhaustiva de los contraejemplos de giro en Fano.

Para cada pared (A, v) y tipo T:
- A tiene una sola relacion c0.A = 0 con c0 en {-1,0,1}^7 (pared generica) y v = c0.
- V_A, V+ y V- se enumeran completos (todas): tipos anidados en A, A + eps v, A - eps v.
- T esta en V- y en V_A, y no esta en V+.
- Giros simples de las seis clases: ninguno cae en V+.
- Componente de T en V_A con giros gruesos (G1x, G2x, G3) y con ventanas de 2 etapas.
- Ventana minima desde T, comparada contra todo V+.
- Casos "total" y "cola": controles especificos.
Uso: python3 verifica_contraejemplos.py > verifica_contraejemplos.log
"""
from collections import deque

from pilas import (GIROS, anidada, es_pila, fano, pares_fallidos, peso_lex, relaciones, tabla,
                   todas, vecinos, vecinos_ventana, ventana_minima)
from control import distancia_ventana

GRUESOS = ["G1x", "G2x", "G3"]
CLASES = ["G1t", "G1e", "G1x", "G2", "G2x", "G3"]

CASOS = [
    # (nombre, A, v, T, control extra)
    ("C1 sin giro simple", [5, 15, 5, 4, 26, 52, 8], [1, 0, -1, 0, 0, 0, 0],
     "3:15,04,26 | 5:24,1,06 | 2:4,01,6 | 6:14,0 | 4:1,0", None),
    ("C2 callejon", [3, 32, 2, 64, 4, 15, 7], [-1, 0, 0, 0, -1, 0, 1],
     "2:01,45,36 | 0:1,56,34 | 1:46,35 | 3:6,4,5 | 6:4,5", None),
    ("C3 callejon total", [18, 48, 4, 8, 154, 58, 17], [-1, -1, 0, 1, 0, 1, 0],
     "2:01,45,36 | 1:35,46,0 | 3:5,04,6 | 4:5,0,6", "total"),
    ("C4 falla del lema de cola", [28, 12, 28, 11, 30, 66, 34], [1, 0, -1, 0, 0, 0, 0],
     "4:16,25,03 | 5:13,06,2 | 6:1,23,0 | 0:3,12 | 2:3,1", "cola"),
]


def leer(s):
    T = []
    for parte in s.split("|"):
        j, cl = parte.strip().split(":")
        T.append((int(j), tuple(sum(1 << int(ch) for ch in c) for c in cl.split(","))))
    return tuple(T)


def mostrar(T):
    return " | ".join("%d:%s" % (j, ",".join("".join(str(p) for p in range(7) if c >> p & 1) for c in pi))
                      for j, pi in T)


def componente(G, T, VA, generar):
    vistos = {T}
    cola = deque([T])
    while cola:
        U = cola.popleft()
        for U2 in generar(U):
            if U2 in VA and U2 not in vistos:
                vistos.add(U2)
                cola.append(U2)
    return vistos


def verificar(G, nombre, A, v, Ts, extra=None):
    T = leer(Ts)
    print("=" * 100)
    print("Caso", nombre)
    print("  A =", A, " v =", v, " T =", mostrar(T))
    assert es_pila(G, T)
    assert relaciones(A) == 1, "la pared no es generica"
    assert sum(x * y for x, y in zip(v, A)) == 0
    print("  relacion unica: c0.A = 0 con c0 = v; se cruza hacia c0.a > 0")
    wmas, wmen = peso_lex(A, v), peso_lex(A, [-x for x in v])
    VA, Vmas, Vmen = set(todas(G, A)), set(todas(G, wmas)), set(todas(G, wmen))
    print("  |V_A| = %d, |V+| = %d, |V-| = %d, |V+ y V-| = %d" % (len(VA), len(Vmas), len(Vmen), len(Vmas & Vmen)))
    assert T in VA and T in Vmen and T not in Vmas
    print("  T vale en A y en A - eps v; no vale en A + eps v. Pares rotos en A+:", pares_fallidos(T, wmas))
    for c in CLASES:
        L = [U for _, U in GIROS[c](G, T) if U != T]
        n = sum(1 for U in L if U in Vmas)
        print("  giros %-4s: %3d vecinos, %d en V+" % (c, len(L), n))
    comp = componente(G, T, VA, lambda U: (X for _, X in vecinos(G, U, GRUESOS)))
    print("  componente con giros gruesos dentro de V_A: %d tipos, %d en V+, %d en V-"
          % (len(comp), len(comp & Vmas), len(comp & Vmen)))
    # distancia minima con giros gruesos por tipos de V_A
    dist = {T: 0}
    cola = deque([T])
    dmin = None
    while cola and dmin is None:
        U = cola.popleft()
        for _, U2 in vecinos(G, U, GRUESOS):
            if U2 in VA and U2 not in dist:
                dist[U2] = dist[U] + 1
                if U2 in Vmas:
                    dmin = dist[U2]
                    break
                cola.append(U2)
    print("  distancia minima con giros gruesos dentro de V_A hasta V+:", dmin if dmin else "no hay (callejon)")
    comp2 = componente(G, T, VA, lambda U: vecinos_ventana(G, U, 2))
    print("  componente con ventanas de 2 etapas dentro de V_A: %d tipos, %d en V+"
          % (len(comp2), len(comp2 & Vmas)))
    r, s, U = ventana_minima(G, T, wmas)
    rmin = min(distancia_ventana(T, X) for X in Vmas)
    assert r == rmin
    print("  ventana minima desde T: %d (desde la etapa %s); control contra todo V+: %d" % (r, s, rmin))
    print("  ejemplo de tipo en V+ a esa distancia:", mostrar(U))
    if extra == "total":
        assert all(X[0] != T[0] for X in Vmas)
        print("  control total: ningun tipo de V+ comparte la primera etapa con T")
    if extra == "cola":
        s0 = min(pares_fallidos(T, wmas))
        assert not any(X[:s0] == T[:s0] for X in Vmas)
        print("  control cola: primer par roto = (%d, %d); ningun tipo de V+ conserva las etapas 0..%d de T"
              % (s0, s0 + 1, s0 - 1))
    # cuadro de la pared: todos los tipos que salen
    salen = Vmen - Vmas
    estado = {}
    callejones = []
    sin_giro = 0
    for X in salen:
        if not any(Y in Vmas for _, Y in vecinos(G, X, CLASES)):
            sin_giro += 1
        if X in estado:
            continue
        C = componente(G, X, VA, lambda U: (Z for _, Z in vecinos(G, U, GRUESOS)))
        buena = bool(C & Vmas)
        for Y in C:
            estado[Y] = buena
        if not buena:
            callejones.append(len(C))
    print("  en esta pared salen %d tipos; %d sin giro simple; componentes callejon: %s"
          % (len(salen), sin_giro, sorted(callejones)))
    return comp


def main():
    G = fano()
    for caso in CASOS:
        verificar(G, *caso)
    print("verificacion completa")


if __name__ == "__main__":
    main()
