# Indice de la revision de regla_INFORME.md (5 de diciembre de 2026). Corre todos los controles en orden.
# Cada paso pesado va por la cola de la Mac. Los registros quedan en revision_regla_*.log y se juntan en revision_regla.log.
# Programas:
#   revision_regla_lib.py       motor propio: composiciones, Lema 4 (cortes y nucleos), (F), TP, bordes
#   revision_regla_tp.py        Teorema TP y Lema de bordes
#   revision_regla_ae.py        Lema AE y Corolario AE1
#   revision_regla_prev.py      afirmacion PREV
#   revision_regla_r2.py        regla R2 desde el texto (modos sistematico, azar, negativo, denso)
#   revision_regla_conteo.py    conteos de camaras y relacion TP / tmin / diag_tmin
#   revision_regla_lecturas.py  formula de fusiones y tasas por regimen
#   revision_regla_solo.py      cada regla sola
#   revision_regla_paquete.py   recuento sobre el paquete de certificados
#   revision_regla_ejemplos.py  ejemplos concretos
import glob
import subprocess
import sys

COLA = ['python3', 'cola.py']   # ajustar a la ruta de la cola del equipo: ~/skills-compartidos/compartido/cola.py


def correr(args, log):
    with open(log, 'w') as fh:
        subprocess.run(['python3'] + args, stdout=fh, stderr=subprocess.STDOUT, check=False)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'juntar':
        with open('revision_regla.log', 'w') as out:
            for f in sorted(glob.glob('revision_regla_*.log')):
                out.write('===== %s\n' % f)
                out.write(open(f).read())
                out.write('\n')
        sys.exit(0)
    print('Ver revision_regla_correr_r2.sh y revision_regla_correr_resto.sh (usan la cola). Luego: python3 revision_regla.py juntar')
