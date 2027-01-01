#!/bin/sh
# Lista de las corridas de la revisión que no están en otro guion, con su registro.
# Corré antes compila.sh. Cada renglón repite una corrida.
# No lances todo junto: son unos 40 minutos de procesador.
# Elegí un bloque con el primer argumento: p2, p2bis, p3, nofinal, datos, c14, tres.
cd "$(dirname "$0")"
mkdir -p reg
case "$1" in
p2)
  # Parte 2: casos finales con dos parejas, con filtro, dos lados.
  for c in 9 10 11 12 13; do ./tipo_l $c 2 2 0 F 2 > reg/final_2par_c${c}_F.log 2>&1; done
  for r in 0 1 2 3; do ./tipo_l 14 2 2 0 F 2 4 $r > reg/final_2par_c14_F_$r.log 2>&1; done
  ;;
p2bis)
  # Parte 2 bis: lo mismo sin filtro.
  for c in 9 10 11; do ./tipo_l $c 2 2 0 R 2 > reg/final_2par_c${c}_R.log 2>&1; done
  for r in 0 1 2 3; do ./tipo_l 12 2 2 0 R 2 4 $r > reg/final_2par_c12_R_$r.log 2>&1; done
  # Muestras sin filtro con c=13 y 14.
  ./tipo_l 13 2 2 0 R 2 64 9 > reg/final_2par_c13_R_9de64.log 2>&1
  ./tipo_l 14 2 2 0 R 2 256 77 > reg/final_2par_c14_R_77de256.log 2>&1
  ;;
p3)
  # Casos finales con tres parejas. Sin filtro hasta c=12. Con filtro: c=13 (está en corre_datos_chicos.sh).
  for c in 9 10 11 12; do ./tipo_l $c 3 3 0 R 2 > reg/final_3par_c${c}_R.log 2>&1; done
  ;;
nofinal)
  # Toda W_{c-2}, con letras genéricas. Sin la reducción.
  ./tipo_l 9 0 3 -1 T 2 > reg/nofinal_c9_T.log 2>&1
  ./tipo_l 10 0 4 -1 T 2 > reg/nofinal_c10_T.log 2>&1
  for r in 0 1; do ./tipo_l 11 1 3 -1 R 2 2 $r > reg/nofinal_c11_R_$r.log 2>&1; done
  ;;
datos)
  # Datos del §5 que no están en corre_datos_chicos.sh.
  ./tipo_l 12 1 1 1 N 2 > reg/gen_1par_c12_g1_N.log 2>&1
  ./tipo_l 13 2 2 1 N 2 > reg/gen_2par_c13_g1_N.log 2>&1
  ./tipo_l 13 2 2 2 N 2 > reg/gen_2par_c13_g2_N.log 2>&1
  ;;
c14)
  # Más allá de la nota: ventanas de c=14 con letras genéricas.
  # Antes: corre_pruebas.sh (cerradas de c=11 y 12) y corre_lote_b.sh (cerradas de c=13 y una genérica).
  ./tipo_l 14 2 2 1 N 2 400 17 > reg/muestra_c14_g1_N_17de400.log 2>&1
  ./tipo_l 14 2 2 2 N 2 400 17 > reg/muestra_c14_g2_N_17de400.log 2>&1
  for r in 0 1 2; do ./inserta reg/cerradas_c12.txt 2 4 $r > reg/inserta_c12_g2_$r.log 2>&1; done
  # Falta la parte 3 de 4: ./inserta reg/cerradas_c12.txt 2 4 3
  ./inserta reg/cerradas_c11.txt 3 64 21 > reg/inserta_c11_g3_21de64.log 2>&1
  ./inserta reg/cerradas_c11.txt 3 16 5 > reg/inserta_c11_g3_5de16.log 2>&1
  ;;
tres)
  # Dato de tres pasos del §5 y enunciado de un solo paso del §7.
  ./tres_pasos 11 > reg/tres_pasos_c11.log 2>&1
  ./tres_pasos 11 16 3 > reg/tres_pasos_c11_muestra_directo.log 2>&1
  ./tres_pasos 11 16 3 e > reg/tres_pasos_c11_muestra_lista.log 2>&1
  ./tres_pasos 12 125 7 > reg/tres_pasos_c12_7de125.log 2>&1
  ./tres_pasos 11 f > reg/un_paso_forma_c11.log 2>&1
  ./tres_pasos 12 125 7 f > reg/un_paso_forma_c12_7de125.log 2>&1
  ;;
*)
  echo "uso: sh corridas.sh p2|p2bis|p3|nofinal|datos|c14|tres"
  ;;
esac
