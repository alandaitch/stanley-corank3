"""Ejecuta los controles numéricos desde cualquier directorio."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
CONTROLES = """
local/prohibicion local/estirar local/peso_cuatro geometry/rev_peso4
local/pegado_cuatro local/centro_tres geometry/rev_adhiere4
geometry/presburger hall/semilineal local/revision_presburger
hall/pesos_firmados hall/revisar_firmados geometry/revision_firmado
raiz/estabilidad geometry/revision_estabiliza raiz/columnas raiz/revisar_marcas
raiz/marcas_gruesas geometry/relajacion geometry/nbc_fingerprint hall/revision_nbc
""".split()
EXTENSOS = "geometry/nbc local/ejes_apices hall/marcas hall/azar_marcas".split()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extenso", action="store_true")
    args = parser.parse_args()
    env = {**os.environ, "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1"}
    for name in CONTROLES + (EXTENSOS if args.extenso else []):
        print(name, flush=True)
        subprocess.run([sys.executable, str(ROOT / (name + ".py"))], env=env, check=True)
    with TemporaryDirectory() as temp:
        binary = Path(temp) / "ejes"
        subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / "local/ejes_exactos.cpp"),
                        "-o", str(binary)], check=True)
        subprocess.run([str(binary)], check=True)

if __name__ == "__main__":
    main()
