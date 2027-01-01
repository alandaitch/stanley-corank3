"""Corre control_ideales.py sobre cada configuración, una por proceso.

Tope por configuración: 600 s y 1,9 GB de memoria residente. Si pasa un tope, la mata y la anota.
Escribe una línea JSON por configuración en REGISTRO.jsonl.

Uso: nice -n 10 python3 -B correr.py CONFIGS.json REGISTRO.jsonl [INDICES]
INDICES: lista separada por comas (por defecto, todas).
"""
import json
import os
import subprocess
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
TOPE_S = 600
TOPE_KB = 1900 * 1024


def rss_kb(pid):
    r = subprocess.run(['ps', '-o', 'rss=', '-p', str(pid)], capture_output=True, text=True)
    try:
        return int(r.stdout.strip() or 0)
    except ValueError:
        return 0


def correr(confs_path, k):
    t0 = time.time()
    p = subprocess.Popen([sys.executable, '-B', os.path.join(AQUI, 'control_ideales.py'), confs_path, str(k)],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    pico, motivo = 0, None
    while p.poll() is None:
        time.sleep(1)
        pico = max(pico, rss_kb(p.pid))
        if time.time() - t0 > TOPE_S:
            motivo = f'saltada: más de {TOPE_S} s'
        elif pico > TOPE_KB:
            motivo = f'saltada: más de {TOPE_KB // 1024} MB'
        if motivo:
            p.kill()
            p.wait()
            break
    out, err = p.communicate()
    dt = round(time.time() - t0, 1)
    if motivo:
        return {'indice': k, 'resultado': motivo, 'tiempo': dt, 'pico_mb': pico // 1024}
    linea = next((l for l in out.splitlines() if l.startswith('RESULTADO ')), None)
    if linea is None:
        return {'indice': k, 'resultado': 'FALLA: sin salida', 'stderr': err[-2000:], 'tiempo': dt,
                'pico_mb': pico // 1024}
    res = json.loads(linea[len('RESULTADO '):])
    res['tiempo_total'] = dt
    res['pico_mb'] = pico // 1024
    if err.strip():
        res['stderr'] = err[-2000:]
    return res


if __name__ == '__main__':
    confs_path, registro = sys.argv[1], sys.argv[2]
    n_confs = len(json.load(open(confs_path)))
    indices = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(n_confs)
    with open(registro, 'a') as f:
        for k in indices:
            res = correr(confs_path, k)
            f.write(json.dumps(res, ensure_ascii=False) + '\n')
            f.flush()
            print(k, res.get('vector'), res['resultado'], res.get('tiempo_total', res.get('tiempo')),
                  'MB', res.get('pico_mb'), flush=True)
