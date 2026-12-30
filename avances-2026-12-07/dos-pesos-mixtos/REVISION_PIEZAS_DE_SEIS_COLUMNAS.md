# Revisión independiente de Piezas de seis columnas para tres caídas

29 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Dos lecturas sin objeciones** a [Piezas de seis columnas](PIEZAS_DE_SEIS_COLUMNAS.md).
Realicé el recorrido con un programa propio, adaptando mi verificación de
[Franjas para tres caídas](REVISION_FRANJAS_PARA_TRES_CAIDAS.md), antes de
abrir el programa de la nota. En la segunda lectura contrasté ambos
recorridos y reproduje los dos registros.

## 1. Nuevos criterios

La condición $W\ge17$ basta en los ensayos heredados del §3 de
[Franjas](FRANJAS_PARA_TRES_CAIDAS.md). Cuando $K\le8$, la primera
franja tiene seis filas disponibles aun con $W=17$. Si $F<D$, la
prueba del §2 de Franjas parte de $u\ge16$ y deduce $K\ge11$ y
$l>3K/2+4$ sin usar un mínimo para $W$.

Comprobé las ocho palabras propagando las sombras de los ceros hacia
abajo y a la izquierda. Las dimensiones pares y la protección en los
bordes permiten formar pilas y reordenarlas. Al ordenar por alturas
no crecientes, cada pila entra en la franja que le corresponde, ya
que de otro modo habría más pilas altas que franjas disponibles.
La ganancia total en $C$ es entera, por tanto al menos $\lceil k/4\rceil$.
Las desigualdades sobre $M,C,F$ permiten completar el ideal con
cuadrados ordinarios y luego colores según
[Tres caídas con unitarios y dobles](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md), §2.
El cambio al redondeo inferior en $r_0$ es válido porque la diferencia
entre $C$ y el número de cuadrados completos es entera. En el ensayo de
piezas de seis columnas se conserva la cota original de $F$, sin el
aumento condicionado a $C<19p$.

Para (2) la telescopía en las alturas usa $h_K=B$ y $K$ par.
Si $b_0=K/2$, no hay dos posiciones libres al principio y la segunda
columna pertenece a un corte. Su final $y$ es par porque $W$ y $h_2$
son impares. La columna $y+2$ está a lo sumo en $t+3$ y su corte termina
en un índice par $z\le2t+2<K$. En $y$ y $z$ caen las alturas, con lo que
se aportan las dos unidades adicionales. Para $t=0$ todas las posiciones
anteriores al máximo son libres y esta última rama no se presenta.

En el nivel más fino se descuenta una segunda recta únicamente para
$t>0$. Las restricciones de intersección y de parejas permiten que se
comparta un punto con la primera. El conteo de $R$ también incluye
las rectas de masa cinco, sin corte. Así $e\le Rt$ es válido. El
descuento de $Z'$ en la cota final de $F$ corresponde a las parejas
de dobles de las rectas no descontadas. La diferencia local si $w\ge5$
es $(J-1)(J-2)$ y para $w<5$ queda $I+2Q(J)$. Los dos límites del
área siguen de la convexidad y de que cada corte usa al menos una
celda por unidad de longitud. El caso $t=0$ fija $\delta=K$ y no
requiere ninguna división por cero.

## 2. Barrido

El [programa independiente](revision_piezas_de_seis_columnas/prueba.cpp)
precalcula las pilas de una sola franja para cada altura hasta 69 por
mochila ilimitada. Luego combina las franjas sumando costos y reteniendo
el mínimo para cada valor de $k$. Para los parámetros geométricos se
recorre primero $W$ y después $K$. En el desglose se elige $u$ antes
de los dobles exteriores, obteniendo por diferencia el número de dobles
en la recta principal. En el último nivel se recorre $e$ y se recupera
$\delta=K-t-e$.

Las cuentas coinciden en las 227 441 ternas del primer nivel, los
137 878 casos del segundo y los 387 833 del tercero. El segundo orden
resuelve 6 458 y 1 039 casos en estos últimos niveles. Las piezas
nuevas resuelven 28 445 ensayos. No queda ninguna opción pendiente.
El [registro](revision_piezas_de_seis_columnas/prueba.log) se reproduce
con C++17 y las aserciones activas.

~~~sh
cd revision_piezas_de_seis_columnas
c++ -O3 -std=c++17 prueba.cpp -o prueba
./prueba | diff - prueba.log
~~~
