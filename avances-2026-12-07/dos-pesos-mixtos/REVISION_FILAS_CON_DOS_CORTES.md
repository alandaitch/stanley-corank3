# Revisión de Bloques de filas con dos cortes mayores

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

Revisé dos veces [Filas con dos cortes](FILAS_CON_DOS_CORTES.md),
incluida la reutilización de [Bandas de triples](BANDAS_DE_TRIPLES.md),
abreviada BT. No encontré un caso omitido ni un fallo en las desigualdades.

## 1. Incidencias

Al separar los tres valores o rangos de $p$ se recupera exactamente
$c_L$ con los términos de (1). Si un doble es exterior a la recta de
los $m$ triples, esos triples determinan $m$ direcciones. Otro triple
da una dirección adicional o provoca el segundo cobro en alguna de
aquellas. Así se dispone de un exceso de $m-2$ sobre el mínimo de tres
por cada doble exterior. El saldo $S-G$ lo limita porque $G$ se descuenta
de $X$ y el término $m-2$ de la recta se descuenta de la suma de
$(p-2)_+$. Los cobros son compatibles. La exigencia sobre $b_*$ si $A$
es distinta de la recta de $m$ triples utiliza una sola intersección.

Para las dos desigualdades de (2) comprobé las masas pequeñas, y en masa
al menos cuatro sin triples usé $i(i-1+2l)=i(c_L+3)$. Si hay triples
y dobles se tiene $s_L\ge i$. En la primera cuenta, sustituir
$2\tau+I\le u+2b+t-2-X$ cambia el coeficiente negativo de $X$ a
$(a-3+2b)/6$, que se puede mayorar por el empleado. Con $I\le bt$
se obtiene la otra cota. En la segunda cuenta el coste adicional
es $4R$. Solo se usa tras resolver $\sigma\le-M$, cuando se permite
$R\le\tau+M-1$. Entonces queda el coeficiente $(a+1)/2$ de (4).

## 2. Dos cortes y piezas

Si dos o tres rectas contienen triples, las repeticiones entre ellas
suman a lo sumo uno o tres. Al omitir una recta sin triples no se
debilitan las cotas del §3. Para $V$ se excluyen precisamente $A$ y
otras dos rectas, usando la cota de dos para estas últimas. Cuando $A$
es primera o segunda esto acota el tercer corte. Cuando no lo es,
la cota se aplica al propio corte de $A$. Los empates permiten escoger
en ese orden sin restricciones adicionales.

La cota de anchura después de las dos partes constantes se deduce de
restar el máximo corte restante a la anchura triangular. En la versión
para un intervalo, tras $W-k'$ filas aún pueden quedar filas de anchura
real $K$. En ellas la cola calculada tampoco excede $k$. Solo se emplea
el borde real en el prefijo garantizado.

Verifiqué la esquina de tres por tres. Su celda de edad dos superior
queda protegida porque $x\ge3$ y la del extremo derecho por el borde.
La central tiene ambas sucesoras de edad uno. En las demás piezas la
protección se conserva al trasponer las interiores y al poner piezas
adyacentes. Para las franjas de tres columnas comunes, $w\ge5$ da
$3(j+1)-1\le wj$ desde $j=1$. Así los intervalos cubren los enteros
indicados. Las sumas de intervalos, las uniones por adyacencia y los
descartes del procedimiento finito producen únicamente opciones
realizables.

## 3. Reproducción

Preparé [prueba.cpp](revision_filas_con_dos_cortes/prueba.cpp) antes
de consultar el programa de esta nota. Reutilicé mi control previo de
BT para los primeros filtros. Para los restantes combiné prefijos de
filas en orden de altura añadida decreciente y comprobé todos los
intervalos finales necesarios. Los 207 038 perfiles y 3 724 452
refinamientos dejan 215 200 refinamientos tras BT. En los 330 062
valores de $\tau$ ensayados se obtuvieron exactamente las ocho cuentas
del §5 con 6 153 formas. No quedó ningún caso.

Para reproducir [prueba.log](revision_filas_con_dos_cortes/prueba.log)
en su carpeta, con aserciones activas

~~~sh
c++ -std=c++17 -O3 prueba.cpp -o prueba
./prueba | diff -u prueba.log -
~~~

Después leí y ejecuté el programa de la nota. También reproduje su
registro sin diferencias. El resultado es asistido por cómputo y depende
de los resultados previos que cita.
