"""Reejecuta los controles entregados dentro de una copia temporal."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def normalizado(salida):
    return [linea.rstrip() for linea in salida.strip().splitlines()]


def probar(directorio, registro, orden):
    ejecucion = subprocess.run(orden, cwd=directorio, capture_output=True, text=True)
    if ejecucion.returncode:
        raise RuntimeError(ejecucion.stderr or ejecucion.stdout or str(orden))
    esperado = (directorio / registro).read_text()
    if normalizado(ejecucion.stdout) != normalizado(esperado):
        raise RuntimeError(f'Salida distinta: {directorio.name}/{registro}\n{ejecucion.stdout}')
    return f'Coincide {directorio.name}/{registro}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('modo', choices=['certificado', 'todo'])
    args = parser.parse_args()
    fuente = Path(__file__).resolve().parent / 'controles'
    with tempfile.TemporaryDirectory() as temporal:
        archivos = Path(temporal) / 'controles'
        shutil.copytree(fuente, archivos)
        cpp = archivos / 'geometria'
        binario = Path(temporal) / 'verificador_global'
        subprocess.run(['g++', '-std=c++17', '-O2', str(cpp/'verificador_global.cpp'),
                        '-o', str(binario)], check=True)
        trabajos = [(cpp, 'verificador_global.log', [str(binario)])]
        for registro in sorted(archivos.glob('*/*.log')):
            programa = registro.with_suffix('.py')
            if not programa.exists():
                continue
            if args.modo == 'certificado' and programa.name != 'decidir_d.py':
                continue
            trabajos.append((registro.parent, registro.name, [sys.executable, programa.name]))
        if args.modo == 'todo':
            trabajos.append((archivos/'hall', 'ejemplo_reglas.json',
                             [sys.executable, 'separa_reglas.py']))
        with ThreadPoolExecutor(max_workers=3) as grupo:
            for resultado in grupo.map(lambda t: probar(*t), trabajos):
                print(resultado, flush=True)
        print('Registros reproducidos:', len(trabajos))


if __name__ == '__main__':
    main()
