#!/bin/sh
# correr_todo.sh
# Compila y corre los programas del revisor. Escribe los registros en esta carpeta.
# Uso:
#   sh correr_todo.sh          corridas cortas: de 8 a 11 minutos de procesador en total
#   sh correr_todo.sh largas   las corridas largas, una por vez: unos 115 minutos en total
# Las corridas largas son diez: la base entera de M (4 minutos), c = 9 (5 minutos),
# las familias de c = 11 (de 7 a 10 minutos), los 45 pares de palabras de c = 11, en dos
# repartos (18 y 16 minutos), la cima {1,2},{3,4} de c = 11, en dos repartos
# (14 minutos cada uno), y tres partes de segunda.py (22, 9 y 5 minutos).
# Las corridas cortas leen fallas_c9.txt, que sale de una corrida larga.
# Los binarios y las listas grandes van a una carpeta temporal.
set -e
cd "$(dirname "$0")"
MODO="$1"
BIN="$(mktemp -d)"
CXX="c++ -O2 -std=c++17 -Wall -Wno-unused-function"
for p in validar bases directo fallas publicadas once romper descenso; do
    $CXX -o "$BIN/$p" "$p.cpp"
done
limpia() { sed 's/[[:space:]]*$//'; }

if [ "$MODO" = "largas" ]; then
    "$BIN/bases" M 6 10 | limpia > bases_M.log
    "$BIN/fallas" 9 2 1 0 fallas_c9.txt | limpia > fallas_c9.log
    "$BIN/once" familia 11 | limpia > once_familia11.log
    {
        for w in "08 19" "09 18"; do
            for x in 2 3 4 5 6 7; do for y in 3 4 5 6 7; do
                if [ "$y" -gt "$x" ]; then echo "$w | 01 $x$y"; fi
            done; done
        done
        for t in "04 56|01 23" "04 57|01 23" "04 67|01 23" "05 67|01 23" "05 67|01 24" "05 67|01 34" "05 67|02 34" \
                 "14 56|01 23" "14 57|01 23" "14 67|01 23" "15 67|01 23" "15 67|01 24" "15 67|01 34" "15 67|12 34" "25 67|12 34"; do
            echo "${t%%|*} | ${t#*|}"
        done
    } > "$BIN/pares45.txt"
    { "$BIN/once" pares 11 "$BIN/pares45.txt" 2 0; "$BIN/once" pares 11 "$BIN/pares45.txt" 2 1; } | limpia > once_pares.log
    { "$BIN/once" cima 11 1 2 3 4 2 0; "$BIN/once" cima 11 1 2 3 4 2 1; } | limpia > once_cima.log
    { python3 -B segunda.py 2 8; python3 -B segunda.py 3 8; python3 -B segunda.py 6 7; } | limpia > segunda_largas.log
    rm -rf "$BIN"
    echo "listo"
    exit 0
fi

# 1. Validacion del motor y de las definiciones.
{ "$BIN/validar" 5 6; python3 -B definiciones.py 4 5; } | limpia > validar.log

# 2. Bases de las Proposiciones L, M (hasta 8 letras) y N.
{ "$BIN/bases" L; "$BIN/bases" M 6 8; "$BIN/bases" N; } | limpia > bases.log

# 3. Hechos 1 y 2, proposiciones sin reduccion y limites.
{
    "$BIN/directo" hechos 7
    for m in 6 7 8; do "$BIN/directo" props $m; done
    "$BIN/directo" limites
} | limpia > directo.log

# 4. Fallas de dos pasos por busqueda directa, con dos y con tres parejas en W_c.
{
    for c in 6 7 8; do "$BIN/fallas" $c 2 1 0 "fallas_c$c.txt"; done
    for c in 5 6 7; do "$BIN/fallas" $c 3 1 0 "$BIN/k3_$c.txt" | grep -v "^  palabras:"; done
    echo "fallas compatibles con tres parejas en W_c y una sola en W_{c-1}:"
    for c in 6 7; do
        echo "c = $c: $(grep -v '#' "$BIN/k3_$c.txt" | grep -c 'm2: [0-9a-f][0-9a-f] |')"
    done
    echo "fallas compatibles con tres parejas en W_c y tres en W_{c-1}:"
    echo "c = 7: $(grep -v '#' "$BIN/k3_7.txt" | grep -c 'm2: [0-9a-f][0-9a-f] [0-9a-f][0-9a-f] [0-9a-f][0-9a-f] |')"
} | limpia > fallas.log
rm -f fallas_c6.txt

# 5. Teorema B en las fallas publicadas. Comparacion de listas.
{
    "$BIN/publicadas" ../dos_pasos_fallas.txt ../dos_pasos_fallas_c10.txt
    if [ -f fallas_c9.txt ]; then
        cat fallas_c7.txt fallas_c8.txt fallas_c9.txt | grep -v '#' | sort > "$BIN/mias.txt"
        sort ../dos_pasos_fallas.txt > "$BIN/publicadas.txt"
        if cmp -s "$BIN/mias.txt" "$BIN/publicadas.txt"; then
            echo "listas de c = 7, 8 y 9: las fallas compatibles del revisor son las $(wc -l < "$BIN/mias.txt" | tr -d ' ') publicadas, linea por linea"
        else
            echo "listas de c = 7, 8 y 9: DIFIEREN"
        fi
    fi
} | limpia > publicadas.log

# 6. Intentos de romper las hipotesis.
{
    "$BIN/romper" hecho2 6
    for m in 4 5 6 7 8; do "$BIN/romper" N $m; done
    for m in 5 6 7 8; do "$BIN/romper" L $m; done
    "$BIN/romper" Lprima
    "$BIN/romper" sinH 7
    "$BIN/romper" nucleos
    if [ -f fallas_c9.txt ]; then
        cat fallas_c7.txt fallas_c8.txt fallas_c9.txt > "$BIN/f789.txt"
    else
        cat fallas_c7.txt fallas_c8.txt > "$BIN/f789.txt"
    fi
    "$BIN/romper" insertar "$BIN/f789.txt"
    "$BIN/romper" partir "$BIN/f789.txt"
} | limpia > romper.log

# 7. Subida por insercion.
if [ -f fallas_c9.txt ]; then
{
    "$BIN/descenso" "$BIN/d8.txt" fallas_c7.txt
    if sort fallas_c8.txt | cmp -s - "$BIN/d8.txt"; then echo "la lista de c = 8 por insercion es la de la busqueda directa"; else echo "c = 8: DIFIEREN"; fi
    "$BIN/descenso" "$BIN/d9.txt" fallas_c8.txt
    if sort fallas_c9.txt | cmp -s - "$BIN/d9.txt"; then echo "la lista de c = 9 por insercion es la de la busqueda directa"; else echo "c = 9: DIFIEREN"; fi
    "$BIN/descenso" "$BIN/d10.txt" fallas_c9.txt
    sed 's/^FALLA //' ../dos_pasos_fallas_c10.txt | sort > "$BIN/pub10.txt"
    grep -v '#' "$BIN/d10.txt" | sort > "$BIN/d10_sis.txt"
    echo "c = 10: fallas compatibles por insercion que no estan en la lista publicada: $(comm -23 "$BIN/d10_sis.txt" "$BIN/pub10.txt" | wc -l | tr -d ' ')"
    echo "c = 10: fallas publicadas que no salen por insercion: $(comm -13 "$BIN/d10_sis.txt" "$BIN/pub10.txt" | wc -l | tr -d ' ')"
    comm -13 "$BIN/d10_sis.txt" "$BIN/pub10.txt" | cut -d'|' -f1-3 | sort | uniq -c
    "$BIN/descenso" "$BIN/d11.txt" "$BIN/d10.txt" "$BIN/pub10.txt"
} | limpia > descenso.log
fi

# 8. El dato de c = 11 y las ternas de palabras.
{
    "$BIN/once" ejemplo
    "$BIN/once" ternas
    "$BIN/once" vecinas
    "$BIN/once" terna 10 "" "04 56" "01 23"
    "$BIN/once" terna 10 "" "14 56" "01 23"
    for t in "|04 56|01 23" "|04 57|01 23" "|04 67|01 23" "|05 67|01 23" "|05 67|01 24" "|05 67|01 34" "|05 67|02 34" \
             "|14 56|01 23" "|14 57|01 23" "|14 67|01 23" "|15 67|01 23" "|15 67|01 24" "|15 67|01 34" "|15 67|12 34" \
             "|25 67|12 34" "08|15 67|12 34" "08|25 67|12 34" "18|15 67|12 34"; do
        a="${t%%|*}"; r="${t#*|}"; b="${r%%|*}"; d="${r#*|}"
        "$BIN/once" terna 11 "$a" "$b" "$d" tres
    done
    "$BIN/once" familia 9
    "$BIN/once" familia 10
} | limpia > once.log

# 9. Ejemplos del informe.
python3 -B ejemplos.py | limpia > ejemplos.log

# 10. Segunda escritura, en Python, de seis cuentas del informe. No usa el motor de C++.
{
    python3 -B segunda.py 1
    python3 -B segunda.py 2 7
    python3 -B segunda.py 3 7
    python3 -B segunda.py 4 9
    python3 -B segunda.py 5 8
    python3 -B segunda.py 6 6
} | limpia > segunda.log

rm -rf "$BIN"
echo "listo"
