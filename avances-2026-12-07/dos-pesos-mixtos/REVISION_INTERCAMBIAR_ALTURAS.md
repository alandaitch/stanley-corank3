# Revisión de Intercambiar alturas cuando el peso exterior es común

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[Intercambiar alturas](INTERCAMBIAR_ALTURAS.md), IAL1.
La demostración nueva sirve para $1<c<b$. Las referencias a QDU1
cuando $c\ge b$ y a SCE1 con lista vacía cuando $c\mid b$ cubren
los demás casos.

## 1. La diagonal

Antes de la operación la diferencia de alturas es
$b+\alpha-\beta$ módulo $c$. La elección de las dos bases respeta
esa diferencia. Después los residuos de las alturas son los de
las bases en orden inverso. Se deduce (1), incluida la identidad
cuando $u=0$.

Toda la parte nueva de la izquierda alcanza $(u,U)$ y esa marca
tiene suma $V$. A la derecha los destinos de la diagonal tienen
esa misma suma y domina la esquina $(b,V)$ cuando ya no hay
marca diagonal alcanzable. Para el contacto anterior bastan
$V-c\le V$ y $b\le V$. Al salir, la primera marca ordinaria en
la izquierda queda en $U+c>V$ y la derecha en $V+c$.
Una celda ordinaria en la izquierda por encima de $U$ puede
llegar a la esquina de la derecha si su fila lo permite, pero el
coste horizontal de $b$ desde su borde excede los $c-1$ pasos
verticales propios. Las primeras columnas de fuera de la pieza
están aún más lejos. Las otras operaciones tienen separación de
al menos $3b$, que también basta.

El intervalo que acaba en $p_j$ aporta el factor
$[V-p_j]+z^{b-p_j}[p_j]=[b]+z^{b-p_j}[s]$
multiplicado por su ancho entre corchetes. El extremo de ancho
$w$ agrega el factor $[b]+z^b[s]$. Sumando, la contribución
de la derecha es $[b]([u]+k[c])$. La parte izquierda añade
$z^u[b][c-u]$. Se obtiene el número de productos previsto.

## 2. Redistribución y cierre

Las dos operaciones en el último par permiten cambiar en $-b,b$
las etiquetas. Para trasladar este cambio a la primera posición
de un sufijo basta ajustar la segunda por inducción, compensando
en la tercera. El intercambio local de IFC se hace con
$s=b\bmod c$, por lo que $v=0$ y no se necesita ninguna
compatibilidad adicional. La repetición a lo sumo $c/g-1$ veces
y el último ajuste del sufijo dan una cota en los tres parámetros.
El invariante de suma de las etiquetas se verifica también en
presencia de listas sin centro. En efecto sus incrementos cuentan
exactamente las parejas de esas rectas y sus bases son cero.

Los incrementos se disponen por magnitud sin asociar los puntos
a columnas fijas. El peso común lo permite. Los contactos entre
columnas de una lista siguen siendo válidos por la diferencia de
bases menor que $c$ y el orden no decreciente de los incrementos.
El número de listas no excede el de parejas y su exceso de altura
sobre la suma de las bases está acotado por los datos fijos.
Las operaciones adicionales tienen asimismo alturas acotadas.
En el remate ordinario las congruencias ya son las requeridas
y las áreas garantizan la cuenta de productos de la reserva.

## 3. Control propio

Antes de consultar el programa de la nota escribí y ejecuté el
[control](revision_intercambiar_alturas/prueba.py).
Se verificaron 96 tableros, incluidos centros de pesos 400 y 500,
listas con dos grupos y listas de base cero. Se efectuaron
814 intercambios de etiquetas y 422 de alturas. El histograma
de 4 397 703 celdas se contrastó tras multiplicar por $(1-z)^2$
con el numerador de las listas y las capas ordinarias.

El [registro](revision_intercambiar_alturas/prueba.log) se reproduce
con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_intercambiar_alturas/prueba.py | diff - revision_intercambiar_alturas/prueba.log
~~~

En la segunda vuelta leí el programa de la nota y reproduje su
registro sin diferencias.
