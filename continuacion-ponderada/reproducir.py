"""Ejecuta los controles numéricos desde cualquier directorio."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
CONTROLES = """
raiz/obstruccion_dominancia geometry/rev_conjetura_b geometry/cert_cono_orden hall/rev_cono_pg13
raiz/bloques hall/rev_bloques_uniformes geometry/tres_pendientes local/rev_rayo_base
local/minimo_binario local/pesos_dos_niveles geometry/rev_minimo
geometry/rev_pg_dos_pesos geometry/rev_pg4_dos_pesos
local/prohibicion local/estirar local/peso_cuatro geometry/rev_peso4
local/pegado_cuatro local/centro_tres geometry/rev_adhiere4
geometry/presburger hall/semilineal local/revision_presburger
hall/pesos_firmados hall/revisar_firmados geometry/revision_firmado
raiz/estabilidad geometry/revision_estabiliza raiz/columnas raiz/revisar_marcas
raiz/marcas_gruesas geometry/relajacion geometry/nbc_fingerprint hall/revision_nbc
raiz/cubo geometry/rev_cubo raiz/tres_diagramas geometry/rev_ancla geometry/revision_cilindros
local/primera_cadena local/conos_exteriores geometry/rev_pegado_lineas
hall/cuatro_exteriores local/rev_marcado4 geometry/rev_marcas_triples
geometry/caminos geometry/ciclos local/rev_caminos
geometry/colineales local/rev_especiales_colineales local/rev_especiales_tres
hall/testigo_bandas geometry/rev_bandas geometry/panal_matroidal hall/rev_descenso
geometry/residuos_reales geometry/corte_comun local/recta_dominante geometry/rev_diagonales
hall/disenos local/rev_bloques
raiz/cubo_triples geometry/rev_cubo_triples
local/diagonales_periodicas geometry/rev_periodica local/incidencia_excepcion4 local/familia_afuera
hall/rayos_portadores geometry/rev_portadores geometry/rev_intervalos hall/una_recta_exterior
hall/testigo_todos_centros geometry/rev_pg_bandas local/rev_pg13
""".split()
EXTENSOS = "geometry/nbc local/ejes_apices hall/marcas hall/azar_marcas local/diagonales geometry/rev_excepcion4".split()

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
        second = Path(temp) / "excepcion"
        subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / "local/excepcion_cuatro.cpp"),
                        "-o", str(second)], check=True)
        subprocess.run([str(second)], check=True)

if __name__ == "__main__":
    main()
