"""Largo de las frases de un texto en markdown. Cuenta cada fórmula $...$ como una palabra.
Omite bloques de código, tablas, títulos y la línea de la fecha.

Uso: python3 estilo.py ARCHIVO [tope]
"""
import re
import sys


def frases(texto):
    dentro = False
    for k, linea in enumerate(texto.splitlines(), 1):
        if linea.startswith('```'):
            dentro = not dentro
            continue
        if dentro or linea.startswith('|') or linea.startswith('#') or not linea.strip():
            continue
        s = re.sub(r'\$\$.*?\$\$', ' F ', linea)
        s = re.sub(r'\$[^$]*\$', ' F ', s)
        s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
        s = re.sub(r'`[^`]*`', ' F ', s)
        s = s.replace('**', '').replace('*', '')
        s = re.sub(r'^\s*[-0-9.()a-z]{0,4}\s', ' ', s)
        for f in re.split(r'(?<=[.:;?!])\s+', s):
            palabras = [p for p in re.split(r'\s+', f.strip()) if re.search(r'\w', p)]
            if palabras:
                yield k, len(palabras), f.strip()


def main(archivo, tope=15):
    largas = [(k, n, f) for k, n, f in frases(open(archivo, encoding='utf-8').read()) if n > tope]
    for k, n, f in largas:
        print(f'línea {k}: {n} palabras: {f}')
    print(f'{len(largas)} frases de más de {tope} palabras')


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 15)
