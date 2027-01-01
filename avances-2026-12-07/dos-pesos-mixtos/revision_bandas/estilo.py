# Punto 7 de la revisión: frases de más de 15 palabras en una nota.
# Cuenta cada fórmula ($...$ o $$...$$) como una palabra. Omite bloques de código, tablas
# y citas (líneas que empiezan con >).
# Uso: python3 estilo.py ../BANDAS.md [TOPE]
import sys, re

ruta = sys.argv[1]
TOPE = int(sys.argv[2]) if len(sys.argv) > 2 else 15
lineas = open(ruta, encoding='utf-8').read().split('\n')
en_codigo = False
en_display = False
largas = []
total = 0
for num, linea in enumerate(lineas, 1):
    s = linea.strip()
    if s.startswith('```'):
        en_codigo = not en_codigo
        continue
    if en_codigo or s.startswith('|') or s.startswith('#') or s.startswith('>') or not s:
        continue
    if s.startswith('$$') and s.endswith('$$') and len(s) > 2:
        continue
    if s == '$$':
        en_display = not en_display
        continue
    if en_display:
        continue
    s = re.sub(r'\$\$.*?\$\$', ' FORMULA ', s)
    s = re.sub(r'\$[^$]*\$', ' FORMULA ', s)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)      # enlaces: solo el texto
    s = re.sub(r'^[-*]\s+', '', s)                       # viñetas
    s = re.sub(r'^\d+\.\s+', '', s)                      # listas numeradas
    s = s.replace('**', '').replace('*', '')
    # cortar en fin de frase
    frases = re.split(r'(?<=[.!?"»])\s+(?=[A-ZÁÉÍÓÚÑ¿¡0-9F("`«]|z3 )', s)
    for f in frases:
        palabras = [p for p in f.split() if re.search(r'[\wÁÉÍÓÚÑáéíóúñ]', p)]
        if not palabras:
            continue
        total += 1
        if len(palabras) > TOPE:
            largas.append((num, len(palabras), f.strip()))
print('frases contadas:', total, ' con más de %d palabras:' % TOPE, len(largas))
for num, k, f in largas:
    print('  línea %d (%d palabras): %s' % (num, k, f[:160]))
