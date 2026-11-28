#!/bin/sh
cd "$(dirname "$0")"
python3 pruebas.py algoD algoD contra
python3 pruebas.py algoD algoD planos 30
python3 pruebas.py algoD algoD disenos 200
python3 corre_familias.py algoD algoD 1 5000
python3 pruebas.py algoD algoD adm 4 21
