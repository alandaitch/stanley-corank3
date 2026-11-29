"""Control: rapido.py contra realizar/nucleo.py y arreglos/control_coordinador2.general_check."""
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'realizar'))
import nucleo  # noqa: E402
import rapido  # noqa: E402

ARR = os.path.join(AQUI, '..', 'arreglos')


def cargar_general_check():
    cwd = os.getcwd()
    os.chdir(ARR)
    try:
        src = open('control_coordinador2.py').read().split("random.seed(int(sys.argv[1]))")[0]
        ns = {'__name__': 'cc2'}
        exec(src, ns)
    finally:
        os.chdir(cwd)
    return ns['general_check']


gc = cargar_general_check()
