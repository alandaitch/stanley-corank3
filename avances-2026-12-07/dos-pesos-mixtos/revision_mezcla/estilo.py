# Largo de las frases de una nota en markdown.
# Cuenta cada fórmula $...$ como una palabra. Omite bloques de código, tablas,
# títulos y fórmulas en línea aparte.
# Uso: python3 estilo.py ARCHIVO [TOPE]
import re
import sys


def frases(ruta):
    en_codigo = False
    for k, linea in enumerate(open(ruta, encoding='utf-8'), 1):
        s = linea.rstrip('\n')
        if s.strip().startswith('```'):
            en_codigo = not en_codigo
            continue
        if en_codigo or not s.strip() or s.lstrip().startswith('|') or s.lstrip().startswith('#') \
                or s.strip().startswith('$$'):
            continue
        s = re.sub(r'\$[^$]*\$', ' F ', s)
        s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
        s = re.sub(r'^\s*[-*]\s+', '', s)
        s = re.sub(r'^\s*\d+\.\s+', '', s)
        s = s.replace('.**', '**.').replace('.*', '*.')
        # separa en frases: punto, dos puntos no; signo de interrogación
        partes = re.split(r'(?<=[.?!])\s+(?=[A-ZÁÉÍÓÚÑ¿(*F`])', s)
        for p in partes:
            palabras = [w for w in p.split() if re.search(r'\w', w)]
            yield k, len(palabras), p.strip()


if __name__ == '__main__':
    ruta = sys.argv[1]
    tope = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    largas = [(k, n, p) for k, n, p in frases(ruta) if n > tope]
    for k, n, p in largas:
        print('línea %3d, %2d palabras: %s' % (k, n, p))
    print('frases con más de %d palabras: %d' % (tope, len(largas)))
