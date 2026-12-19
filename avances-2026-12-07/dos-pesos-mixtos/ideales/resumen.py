"""Escribe el registro legible: una línea por configuración.

Uso: python3 -B resumen.py REGISTRO.jsonl [REGISTRO.jsonl ...] > registro.txt
"""
import json
import sys

print('# idx | nombre | (n, m) | zona | vector (n, m, H3, C, H, V) | carga/nm | L3 | rectas de T >= 3 | '
      'pares (w, a) | resultado | t_z3 | inductiva | tiempo (s) | pico (MB)')
for path in sys.argv[1:]:
    for linea in open(path):
        d = json.loads(linea)
        zona = 'cono' if d.get('cono') else ('arriba' if 'cono' in d else '?')
        pares = ' '.join(f'({w},{a})' for w, a in d.get('pares', [])) or '-'
        ind = '-'
        if d.get('pasos') is not None:
            ind = f"{'+'.join(d['pasos'])} -> base {tuple(d['base'])} z3 {d.get('z3_base')}"
            if d.get('ideales_inductiva'):
                ind += f", {len(d['ideales_inductiva'])} pares"
        carga = f"{d.get('carga')}/{d.get('nm')}"
        print(f"{d.get('indice')} | {d.get('nombre', '')} | ({d.get('n')}, {d.get('m')}) | {zona} | "
              f"{tuple(d['vector']) if 'vector' in d else '-'} | {carga} | {d.get('L3', '-')} | "
              f"{d.get('largos_T', '-')} | {pares} | {d['resultado']} | {d.get('t_z3', '-')} | {ind} | "
              f"{d.get('tiempo_total', d.get('tiempo'))} | {d.get('pico_mb', '-')}")
