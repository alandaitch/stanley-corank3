# Revisión independiente de Prefijos impares

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [PIMC1](PREFIJOS_IMPARES.md) y preparé un
[control](revision_prefijos_impares/prueba.cpp) sin leer el programa
ni el registro de la prueba. No encontré objeciones matemáticas.

* Las permutaciones del §1 conservan el multiconjunto, el área y las
  paridades por parejas. La cota con $s$ en CMSX, (6), viene de los
  pares exteriores y sigue sirviendo aunque aumente la altura inicial.
  Los argumentos de área grande de CFCT usan su orden original.
  La cota para unitarios no colineales de CMSX, §4, vale también
  con cuatro o seis unitarios por el mismo cálculo.
* En el §2 cada recta entre un doble de dentro y un unitario
  exterior utiliza solo un doble de dentro. Al pasar de las
  incidencias a las paridades se pierden a lo sumo $z(z-1)$.
  Si no hay colinealidad, para $z=3,5$ resulta respectivamente
  $l\ge5,6$ y $K\ge2D_0+14-z$. Con $z=1$ los $t$ pares con
  el unitario exterior elevan $S-h$ al menos hasta $t-1$ y
  $K\ge1+4l$. Esto justifica (1).
* Comprobé el orden del §3 y las alturas mínimas para las piezas.
  En el §4, si se necesita la opción II, las copias restantes de
  altura cuatro representan a lo sumo 72 de área. La holgura de
  (2) garantiza dos cuadrados. Si solo se usa I y se agota la
  cantidad de copias de altura cuatro, también alcanzan.
* En el §5 la posición excepcional de base cero solo necesita los
  casos 2 o 3. Preserva así la dependencia de las posiciones del
  caso 4. Los cuadrados de la regla 2 comparten la progresión de
  bases y caben sin superposición. El pie mixto ocupa altura impar
  en las parejas de altura común impar y altura par en las siguientes.
  La paridad de las alturas restantes da la capacidad del §5.
* En el §6 las diferencias de pies módulo cuatro son uno o dos
  en los cuatro tipos de transición. Solo puede ocurrir uno de los
  cambios a once. El cobro de descartes a la pareja siguiente es
  inyectivo. Las pérdidas adicionales suman a lo sumo $3+2+2+5=12$.
  Sustituyendo en (3) las dos cotas de $\alpha'$ resulta (4)
  como condición suficiente. Verifiqué (5) y las estimaciones
  a partir de 400. En el §7 la cola empieza con parejas de altura
  común par, sin desnivel, y cuesta a lo sumo $2R$ en el redondeo
  de área. Permite todas las posiciones del último par del tramo
  conocido.

El programa recorre las particiones empezando por el ancho.
Para el §1 ensaya las permutaciones desde el orden lexicográfico
creciente, recalcula las capacidades de cada tablero y comprueba
187 837 valores de $\alpha$. En 33 necesitó otro orden.
Para las cuatro marcaciones de los dos tipos de pieza calcula
la edad de cada celda por todas las marcas alcanzables.
Comprueba 5 043 003 ternas en el §6. En el §7 genera 2 815 153
particiones con ancho antes de los filtros de (1). Verifica
20 673 309 casos con $D,\beta$, de los cuales 1 417 327 usan
la pieza mixta. Para la regla 4 prueba todas las bases con
desplazamiento entre cero y dos.

## Segunda vuelta

Leí el programa de la prueba y cotejé sus parámetros con la
nota. El número de particiones registrado allí se toma después
de las cotas iniciales de (1). Coinciden los conteos de valores
de $\alpha$, de ternas y de ensayos con $D,\beta$.
Reproduje los dos registros, sin diferencias.
No encontré objeciones en esta vuelta. La verificación depende
de los resultados candidatos previos invocados por PIMC1.

El [registro independiente](revision_prefijos_impares/prueba.log)
se reproduce dentro de la subcarpeta del control.

~~~sh
c++ -O3 -std=c++17 prueba.cpp -o prueba
./prueba | diff - prueba.log
~~~
