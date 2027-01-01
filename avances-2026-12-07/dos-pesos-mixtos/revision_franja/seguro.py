"""Ejecuta una función y muestra los errores sin rutas absolutas."""
import os
import sys
import traceback


def principal(funcion):
    try:
        funcion()
    except Exception as e:  # noqa: BLE001
        for fr in traceback.extract_tb(e.__traceback__):
            print('  en', os.path.basename(fr.filename), fr.lineno, fr.name)
        print('ERROR', type(e).__name__, e)
        sys.exit(1)
