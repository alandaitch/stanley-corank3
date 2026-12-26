#!/bin/sh
# Corre cubre_pg.py en restricciones de PG(2,q) y planos completos. Salida: cubre_pg_q<q>.log
# Argumentos de cubre_pg.py: q M NT semilla NMAX MR MPLE MR2 LIM_R
cd "$(dirname "$0")"
: > cubre_pg_q3.log; : > cubre_pg_q5.log; : > cubre_pg_q7.log; : > cubre_pg_q11.log; : > cubre_pg_q13.log
python3 cubre_pg.py 3 13 1 1 120 40 60 15 200000 >> cubre_pg_q3.log 2>&1
python3 cubre_pg.py 3 10 30 2 120 40 60 15 200000 >> cubre_pg_q3.log 2>&1
python3 cubre_pg.py 5 12 30 5 120 40 60 15 200000 >> cubre_pg_q5.log 2>&1
python3 cubre_pg.py 5 18 30 5 120 40 60 15 200000 >> cubre_pg_q5.log 2>&1
python3 cubre_pg.py 5 24 15 5 120 40 60 15 50000 >> cubre_pg_q5.log 2>&1
python3 cubre_pg.py 5 31 1 5 150 40 60 15 300000 >> cubre_pg_q5.log 2>&1
for M in 15 25 35; do python3 cubre_pg.py 7 $M 10 7 120 30 60 15 50000 >> cubre_pg_q7.log 2>&1; done
python3 cubre_pg.py 7 45 6 7 120 0 60 0 0 >> cubre_pg_q7.log 2>&1
python3 cubre_pg.py 7 57 1 7 120 0 0 0 0 >> cubre_pg_q7.log 2>&1
for M in 20 40 60; do python3 cubre_pg.py 11 $M 4 11 120 0 60 0 0 >> cubre_pg_q11.log 2>&1; done
python3 cubre_pg.py 11 133 1 11 0 0 0 0 0 >> cubre_pg_q11.log 2>&1
for M in 25 50 80; do python3 cubre_pg.py 13 $M 3 13 120 0 60 0 0 >> cubre_pg_q13.log 2>&1; done
python3 cubre_pg.py 13 183 1 13 0 0 0 0 0 >> cubre_pg_q13.log 2>&1
