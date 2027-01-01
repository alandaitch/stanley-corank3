#!/usr/bin/env python3
"""Control de estilo: frases de más de 15 palabras en un archivo Markdown.

  python3 estilo.py ARCHIVO [TOPE]

Cuenta cada fórmula $...$ como una palabra. Omite bloques de código, tablas,
fórmulas en bloque ($$...$$) y líneas de encabezado. Corta frases en '. ', '? ', '! ' y ': '
cuando lo que sigue empieza con mayúscula. Imprime número de línea, palabras y frase.
"""
import re
import sys
from pathlib import Path


def frases(texto):
    lineas = texto.split("\n")
    en_codigo = en_bloque = False
    for i, ln in enumerate(lineas, start=1):
        s = ln.strip()
        if s.startswith("```"):
            en_codigo = not en_codigo
            continue
        if en_codigo:
            continue
        if s.startswith("$$"):
            if s.count("$$") == 1:
                en_bloque = not en_bloque
            continue
        if en_bloque or s.startswith("|") or s.startswith("#") or not s:
            continue
        s = re.sub(r"\$[^$]*\$", " F ", s)
        s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
        s = re.sub(r"^[-*] ", "", s)
        s = s.replace("**", "").replace("*", "")
        partes = re.split(r"(?<=[.?!:])\s+(?=[A-ZÁÉÍÓÚÑ¿(])", s)
        for f in partes:
            pal = [w for w in re.split(r"\s+", f) if re.search(r"[\wÁÉÍÓÚÑáéíóúñ]", w)]
            yield i, len(pal), f


def main():
    ruta = Path(sys.argv[1])
    tope = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    largas = [(i, k, f) for (i, k, f) in frases(ruta.read_text()) if k > tope]
    print("%s: %d frases de más de %d palabras" % (ruta.name, len(largas), tope))
    for i, k, f in largas:
        print("  línea %d (%d): %s" % (i, k, f[:150]))


if __name__ == "__main__":
    main()
