#!/bin/sh
# correr_resto.sh
# Revisión de TRES_PASOS_UNA_PAREJA.md. Guion del revisor.
# Repite todas las corridas del informe, salvo la base (correr_base.sh).
# Usa un proceso por vez. Los pasos 2 y 3 usan dos en sus tuberías.
# Los pasos 12 y 14 son los más largos: varias corridas seguidas.
#
# Uso: sh correr_resto.sh dir_temporal [paso ...]
# Sin pasos corre todos. Los pasos van de 1 a 14.
# Tiempos en la máquina del revisor: ver el §6.5 del informe.

set -e
AQUI=$(cd "$(dirname "$0")" && pwd)
TMP=${1:?falta el directorio temporal}
shift
PASOS=${*:-1 2 3 4 5 6 7 8 9 10 11 12 13 14}
mkdir -p "$TMP"
c++ -O2 -std=c++17 -o "$TMP/base" "$AQUI/base.cpp"
c++ -O2 -std=c++17 -o "$TMP/uprima" "$AQUI/uprima.cpp"
c++ -O2 -std=c++17 -o "$TMP/ventana" "$AQUI/ventana.cpp"
cd "$AQUI"

for paso in $PASOS; do
  case $paso in
  1) # Cuenta directa, sin reducción, hasta c = 10.
    : > directa.log
    for c in 4 5 6 7 8 9 10; do "$TMP/base" $c modo=todo >> directa.log; done
    ;;
  2) # La cuenta directa hasta c = 9, revisada otra vez en Python.
    : > verificar_directa.log
    for c in 4 5 6 7 8 9; do
      "$TMP/base" $c modo=todo volcar=1 2> /dev/null |
        python3 -B verificar.py $c modo=todo >> verificar_directa.log
    done
    ;;
  3) # Límite (a): casos excluidos. Todos hasta c = 10. Irreducibles hasta 14.
    : > excluidos.log
    for c in 4 5 6 7 8 9 10; do
      "$TMP/base" $c modo=todo excl=1 ejemplos=30 confmax=10 >> excluidos.log
    done
    : > excluidos_irr.log
    for c in 4 5 6 7 8 9 10 11 12 13 14; do
      "$TMP/base" $c modo=irr excl=1 ejemplos=30 >> excluidos_irr.log
    done
    : > verificar_excluidos.log
    for c in 4 5 6 7 8 9 10 11; do
      "$TMP/base" $c modo=irr excl=1 volcar=1 2> /dev/null |
        python3 -B verificar.py $c modo=irr excl=1 >> verificar_excluidos.log
    done
    ;;
  4) # Límite (b): S en todos los órdenes.
    : > desorden.log
    for c in 4 5 6 7 8; do
      "$TMP/base" $c modo=irr orden=todos ejemplos=4 >> desorden.log
    done
    for c in 5 6 7 8; do
      "$TMP/base" $c modo=todo orden=todos ejemplos=0 >> desorden.log
    done
    "$TMP/base" 8 modo=todo orden=todos compat=1 ejemplos=2 >> desorden.log
    ;;
  5) # La letra c-3 como letra genérica.
    : > base_ext.log
    for c in 4 5 6 7 8 9 10 11 12 13; do
      "$TMP/base" $c modo=irr ext=1 >> base_ext.log
    done
    ;;
  6) # Tres parejas en W_{c-1} o en W_c. Palabras abstractas y sistemas.
    : > tres_parejas.log
    for comp in 0 1; do
      for c in 6 7 8; do
        "$TMP/base" $c modo=todo k1=3 e1=1 k2=2 compat=$comp ejemplos=3 >> tres_parejas.log
      done
      for c in 6 7 8; do
        "$TMP/base" $c modo=todo k1=2 k2=3 e2=1 compat=$comp ejemplos=3 >> tres_parejas.log
      done
    done
    ;;
  7) # La base, solo con palabras compatibles.
    : > sistemas.log
    for c in 4 5 6 7 8 9 10 11 12 13; do
      "$TMP/base" $c modo=irr compat=1 >> sistemas.log
    done
    ;;
  8) # Proposición U' y límite (c).
    "$TMP/uprima" u 4 11 > uprima.log
    "$TMP/uprima" dos 5 9 2 > dos.log
    for k in 2 1 0 3; do "$TMP/uprima" quitar 6 9 $k >> dos.log; done
    ;;
  9) # Censo de fallas de dos pasos, búsqueda directa.
    : > censo.log
    "$TMP/ventana" censo 6 lento=1 >> censo.log
    for c in 7 8 9; do "$TMP/ventana" censo $c >> censo.log; done
    : > censo_k3.log
    for c in 6 7 8 9; do "$TMP/ventana" censo $c k2=3 >> censo_k3.log; done
    : > ternas_c11.log
    "$TMP/ventana" terna 11 "0.8" "1.5 6.7" "1.2 3.4" >> ternas_c11.log
    "$TMP/ventana" terna 11 "0.8" "2.5 6.7" "1.2 3.4" >> ternas_c11.log
    "$TMP/ventana" terna 11 "1.8" "1.5 6.7" "1.2 3.4" >> ternas_c11.log
    ;;
  10) # Tres pasos por búsqueda directa.
    : > tres.log
    "$TMP/ventana" tres 5 k0=1 lento=1 >> tres.log
    for k in 0 1 2; do "$TMP/ventana" tres 6 k0=$k lento=1 >> tres.log; done
    for c in 7 8 9; do
      for k in 0 1 2; do "$TMP/ventana" tres $c k0=$k >> tres.log; done
    done
    "$TMP/ventana" tres 8 k0=3 >> tres.log
    "$TMP/ventana" tres 9 k0=3 >> tres.log
    : > tres_k3.log
    for c in 6 7 8; do
      "$TMP/ventana" tres $c k0=1 k1=3 k2=2 >> tres_k3.log
      "$TMP/ventana" tres $c k0=1 k1=2 k2=3 >> tres_k3.log
    done
    ;;
  11) # Ejemplos y Proposición Q, en Python.
    python3 -B definiciones.py > ejemplos.log
    python3 -B ejemplos.py >> ejemplos.log
    python3 -B prop_q.py 8 > prop_q.log
    ;;
  12) # Censo directo con c = 10, en dos corridas. Las cuentas se suman.
    : > censo10.log
    for r in 0 1; do "$TMP/ventana" censo 10 mod=2 res=$r >> censo10.log; done
    ;;
  13) # El buscador rápido contra el buscador lento literal, hasta c = 7.
    : > lento.log
    for c in 4 5 6 7; do
      "$TMP/base" $c modo=todo excl=2 lento=1 ejemplos=0 >> lento.log
    done
    ;;
  14) # Cuenta directa con c = 11, en cuatro corridas. Las cuentas se suman.
    # Después compara toda la cuenta directa con la fórmula cerrada.
    : > directa11.log
    for r in 0 1 2 3; do
      "$TMP/base" 11 modo=todo mod=4 res=$r >> directa11.log
    done
    python3 -B formulas.py > formulas.log
    ;;
  esac
done
echo "fin de los pasos: $PASOS"
