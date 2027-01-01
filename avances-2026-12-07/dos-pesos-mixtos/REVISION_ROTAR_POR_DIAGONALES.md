# Revisión de Rotar por diagonales sin divisibilidad en el cambio de orden

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[Rotar por diagonales](ROTAR_POR_DIAGONALES.md), RPDG1–3.
Las alturas de los movimientos admiten valores positivos arbitrarios.
La excepción a la divisibilidad del teorema se deja al comienzo
del orden de cómputo de las listas.

## 1. Geometría y cuenta de la banda

En la fila superior de cada bloque la suma de coordenadas de la
marca de índice $i$ en la región derecha es, en coordenadas locales,
$H+s_i$. El índice elegido es no decreciente al avanzar o subir,
interpretando el destino extra como último índice.
La abscisa nula omitida en el primer bloque nunca sería elegible.
El paso desde el prefijo es válido porque allí la suma de destino
es a lo sumo el ancho del prefijo más $H$. Las asignaciones son
alcanzables, también si $X=0$, y cada marca se elige en su celda.

La última fila de entrada usa $L_m<Y$, luego cuando el destino
tiene índice $i$ el extremo inicial correspondiente a la celda
es a lo sumo $Y+s_i\le H+s_i$. La salida usa $L_1=0$ y da los
extremos finales exactos. En cada fila a profundidad $d$ en el
bloque, los intervalos de los extremos aportan tamaños $L_j$ e
$Y-L_j$ y edades consecutivas desde $d$ hasta $d+Y-1$ entre ambos.
El tramo central aporta los intervalos de la lista $X_1,\ldots,X_q$.
Esto da (4) incluso si la última altura excede ampliamente el faltante
para completar $Y$.

Al pasar al final sucesivamente los elementos del orden buscado,
salvo el primero, se necesitan a lo sumo tantos centros como la suma
de los anchos movidos. La altura se mide desde cero en cada banda
y todos los sumandos son positivos.

## 2. Aplicación

Cada pareja contribuye a un solo $t_{\ell i}$, mediante el
peso del índice mayor dividido por $g$, así que todos los
sumandos son enteros y de valor a lo sumo $\lfloor b_*/g\rfloor$.
Las alturas de la primera capa de una lista son no decrecientes
al avanzar en el orden local. Las fases dadas por $W$ a la derecha
incluyen todas las de la izquierda y tienen igual punto de partida
en el remate o de llegada en las listas.
Desde un rectángulo de altura $u$, las esquinas en una misma fila
tienen ordenadas congruentes módulo $g$, de modo que cualquier
pérdida vertical a la derecha es a lo sumo $u-g$ y se compensa
por el ancho siguiente. La posible primera altura nula ocurre
solo para $d_\ell=0$ y no altera la congruencia.

Se conservan así las cuentas por índice de PPDV.
Las bandas de cambio añaden las contribuciones de sus propios
centros y son independientes de la reserva para las listas.
El total (7) incluye los $P+1$ cambios posibles y cubre el
descarte de centros no simples y la elección de $p$.
Con un solo peso $c$ la elección de $W$ vacía da (2).

## 3. Control independiente

Antes de consultar el programa de la nota escribí y ejecuté el
[control](revision_rotar_por_diagonales/prueba.py).
Se verificaron los bordes y las edades por recurrencia en
14 085 movimientos, con 771 129 celdas. También se controlaron
las comparaciones entre columnas sobre 3 760 bandas de pilas
de listas o remate, variando el máximo común divisor.

El [registro](revision_rotar_por_diagonales/prueba.log)
se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_rotar_por_diagonales/prueba.py | diff - revision_rotar_por_diagonales/prueba.log
~~~

En la segunda lectura consulté también el programa de la nota
y reproduje su registro.
