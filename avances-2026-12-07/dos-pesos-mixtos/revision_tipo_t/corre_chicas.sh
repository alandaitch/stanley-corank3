#!/bin/sh
# corre_chicas.sh -- compila todo y repite las corridas chicas, en un proceso (unos 2 minutos).
# Uso: ./corre_chicas.sh [carpeta de las notas]
# Con la carpeta de las notas, lee tambien las fallas publicadas (dos_pasos_fallas.txt y dos_pasos_fallas_c10.txt).
for p in prueba_nucleo prueba_tipos tipo_t cuentas otros; do c++ -O2 -std=c++17 -o $p $p.cpp || exit 1; done

# 1. El nucleo contra la fuerza bruta literal.
{ ./prueba_nucleo; ./prueba_nucleo 777; ./prueba_nucleo 31337; } > prueba_nucleo.log 2>&1
{ ./prueba_tipos 7 4000 71 10; ./prueba_tipos 8 6000 72 20; ./prueba_tipos 9 4000 73 40; ./prueba_tipos 10 1500 74 45; } > prueba_tipos.log 2>&1
{ for c in 7 8 9 10; do ./tipo_t esq $c; done; } > esq.log 2>&1

# 2. Tipo T: ventanas no finales con c = 8 y 9, con toda continuacion.
./tipo_t nofinal 8 0 3 cont > nofinal_8.log 2>&1
./tipo_t nofinal 9 0 3 cont > nofinal_9.log 2>&1

# 3. Tipo T: la reciproca en los casos finales chicos; y solo las ventanas apretadas.
{ ./tipo_t rec 8 0; ./tipo_t rec 9 0; ./tipo_t rec 10 0; ./tipo_t rec 11 0; ./tipo_t rec 9 1; ./tipo_t rec 10 1; ./tipo_t rec 10 2; } > rec_chicas.log 2>&1
{ ./tipo_t rec 8 0 a; ./tipo_t rec 9 0 a; ./tipo_t rec 10 0 a; ./tipo_t rec 11 0 a; ./tipo_t rec 9 1 a; ./tipo_t rec 10 1 a; ./tipo_t rec 9 0 n; ./tipo_t rec 10 0 n; } > rec_apretadas.log 2>&1

# 4. Hipotesis quitadas y rasgos debilitados. El primero muestra violaciones: son el resultado.
{ ./tipo_t nofinal 8 1 3 rpar cont; ./tipo_t nofinal 9 1 3 rpar cont; } > hip_rpar.log 2>&1
./tipo_t nofinal 8 0 3 sink2 > hip_sink2_8.log 2>&1
./tipo_t nofinal 9 0 3 sink2 > hip_sink2_9.log 2>&1
{ ./tipo_t debil 8 0 3; ./tipo_t debil 9 0 3; } > debil.log 2>&1

# 5. El Lema de cuentas, sin ventanas.
{ ./cuentas exh 1 6; ./cuentas exh 2 7; ./cuentas exh 3 8; } > cuentas_exh_chicas.log 2>&1
./cuentas exh 4 8 > cuentas_exh_4_8.log 2>&1
./cuentas exh 5 8 > cuentas_exh_5_8.log 2>&1
./cuentas var 2 7 > cuentas_var_2_7.log 2>&1
./cuentas var 3 7 > cuentas_var_3_7.log 2>&1
./cuentas var 4 7 > cuentas_var_4_7.log 2>&1
{ ./cuentas azar 6 9 3000000 11; ./cuentas azar 7 10 3000000 12; ./cuentas azar 8 11 3000000 13; ./cuentas azar 5 9 3000000 14; } > cuentas_azar.log 2>&1

# 6. Tipo F, tipo L y ejemplos.
{ ./otros fp_final 7; ./otros fp_final 8; ./otros fp_final 9; ./otros fp_uv; ./otros fp_nofinal 7 0 2; ./otros fp_nofinal 8 0 3; ./otros fp_nofinal 9 0 3; } > tipo_f.log 2>&1
{ ./otros fp_nofinal 10 0 0; ./otros fp_nofinal 10 3 3; } > tipo_f_10_resto.log 2>&1
./otros ej > ejemplos.log 2>&1
{ ./otros l_final 8 1; ./otros l_final 9 1; ./otros l_final 10 1; ./otros l_final 9 2; ./otros l_final 10 2; } > tipo_l_chicas.log 2>&1

# 7. Las fallas publicadas.
if [ -n "$1" ]; then cat "$1/dos_pasos_fallas.txt" "$1/dos_pasos_fallas_c10.txt" | ./otros publicadas > publicadas.log 2>&1; fi
echo listo
