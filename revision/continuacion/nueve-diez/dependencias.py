"""Grafo de enlaces .md desde los documentos de las tres afirmaciones. Busca ciclos.

Un enlace no siempre es una dependencia lógica. Los ciclos se revisan a mano.
Uso: python3 dependencias.py
"""
import re
from pathlib import Path

AQUI = Path(__file__).parent
CP = (AQUI.parents[2] / "continuacion-ponderada").resolve()
RAICES = ["local/NUEVE_CON_CUATRO_COLINEALES.md", "local/CINCO_ANCLAS_EFECTIVAS.md", "raiz/DIEZ_PESOS_UNO_Y_DOS.md"]
ENL = re.compile(r"\]\(([^)#]+\.md)")


def enlaces(p):
    out = []
    for m in ENL.finditer(p.read_text(errors="ignore")):
        q = (p.parent / m.group(1)).resolve()
        if q.exists():
            out.append(q)
    return out


def nombre(p):
    try:
        return str(p.relative_to(CP))
    except ValueError:
        return str(p)


def main():
    grafo = {}
    pila = [(CP / r).resolve() for r in RAICES]
    while pila:
        p = pila.pop()
        if p in grafo:
            continue
        grafo[p] = enlaces(p)
        pila += grafo[p]
    print("documentos alcanzables:", len(grafo))
    for r in RAICES:
        alc = set()
        st = [(CP / r).resolve()]
        while st:
            p = st.pop()
            for q in grafo.get(p, []):
                if q not in alc:
                    alc.add(q)
                    st.append(q)
        raiz = (CP / r).resolve()
        print(r, "alcanza", len(alc), "documentos; se alcanza a sí mismo:", raiz in alc)
        # ¿alcanza RESULTADO.md?
        print("   alcanza RESULTADO.md:", any(q.name == "RESULTADO.md" for q in alc))
    # ciclos cortos entre documentos (longitud 2 y 3)
    ciclos = set()
    for p, qs in grafo.items():
        for q in qs:
            if p in grafo.get(q, []) and p != q:
                ciclos.add(tuple(sorted((nombre(p), nombre(q)))))
    print("ciclos de longitud 2:", len(ciclos))
    for c in sorted(ciclos):
        print("   ", c)
    # ciclos que pasan por las raíces
    for r in RAICES:
        raiz = (CP / r).resolve()
        camino = {raiz: None}
        st = [raiz]
        hallado = None
        while st and not hallado:
            p = st.pop(0)
            for q in grafo.get(p, []):
                if q == raiz:
                    hallado = p
                    break
                if q not in camino:
                    camino[q] = p
                    st.append(q)
        if hallado:
            c = [hallado]
            while camino[c[-1]] is not None:
                c.append(camino[c[-1]])
            print("CICLO por", r, ":", " <- ".join(nombre(x) for x in c))


if __name__ == "__main__":
    main()
