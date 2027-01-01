# Separar los saltos por intervalos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Criterio

Usamos las [columnas](COLUMNAS_RAYOS.md) para una recta con pesos arbitrarios y $n$ exteriores de un peso común. Las rectas enteramente exteriores se pueden reagrupar como en [TABLA_GENERAL](TABLA_GENERAL.md). Para una columna de entradas $k_r$ sus saltos son las longitudes positivas $x_j=\#\{r:k_r\ge j\}$ para $j\ge1$. En una columna no binaria hay al menos dos. Las columnas binarias tienen una sola carga o son nulas. La suma de todas las longitudes es $\binom n2$.

Tomemos intervalos enteros disjuntos en $[1,n-1]$ que contengan todos los saltos no binarios. Una misma columna no debe tener dos saltos en el mismo intervalo. Para cada intervalo $I$ sea $A_I$ el multiconjunto de saltos que recibe. Pedimos un subconjunto de longitudes distintas $S_I\subset I$ con suma igual a la de $A_I$, que lo mayorice. Esto significa que para cada $t$ la suma de las $t$ mayores longitudes de $S_I$ es al menos la suma de las $t$ mayores de $A_I$. Completamos con ceros. Pedimos $|S_I|=|A_I|$ salvo en el intervalo más bajo. Finalmente, el complemento de $\bigcup S_I$ en $[1,n-1]$ debe mayorizar las cargas binarias.

**Teorema.** Con esos datos se cumple (P) para cualquier orden de las columnas no binarias, seguido de las binarias. En particular vale Stanley. No hay cota sobre cuántas veces se puede repetir una longitud.

*Prueba.* En las coordenadas $i=n-r$ de TABLA_GENERAL un estado $S$ produce las sumas de fila $\#\{s\in S:s\ge i\}$. En cada intervalo hacemos una tabla binaria independiente, con una columna por cada columna no binaria original. Su carga es el salto de esa columna en el intervalo, o cero si no lo hay. Pedimos ir del vacío a $S_I$. La condición de mayoración es exactamente la de [COLUMNAS_RAYOS, §3](COLUMNAS_RAYOS.md), porque
$$
 \sum_{i=1}^n\min(t,\#\{s\in S_I:s\ge i\})
$$
es la suma de las $t$ mayores longitudes de $S_I$. Por eso existe la tabla en el orden elegido.

Por encima de $\max I$ en la coordenada $i$ toda la tabla es nula. En $i\le\min I$ todas sus columnas de carga positiva valen uno, salvo posiblemente en el intervalo más bajo. En efecto, la demanda de esa fila es exactamente el número de columnas de carga positiva. Por tanto, en cada columna original, los soportes de las columnas binarias auxiliares están anidados. Al sumarlas se recupera el multiconjunto exacto de entradas de la columna original. En cada prefijo el salto entre las filas $i+1$ e $i$ solo puede ser no nulo en la tabla cuyo intervalo contiene a $i$. En el intervalo más bajo, si $|S_I|<|A_I|$, pedimos además $\min I=1$ para que esta última afirmación siga siendo inmediata. Siempre se lo puede prolongar hasta uno. Así la suma satisface (P).

El estado obtenido es $\bigcup S_I$. Para el tramo binario final las demandas cuentan las longitudes del complemento. La última mayoración permite aplicar el mismo lema y terminar. $\square$

## 2. Cómo buscar los intervalos

En las columnas originales, sin reagrupar, los saltos tomados en conjunto están mayorizados por $1,\ldots,n-1$. En efecto, en cualquier orden real de los exteriores, cada fila de la tabla real suma $r$. Dividir sus entradas en capas binarias de umbrales $1,2,\ldots$ produce exactamente las cargas de los saltos. Cualesquiera $t$ capas usan a lo sumo $\sum_{r=0}^{n-1}\min(t,r)$ unos. Después de reagrupar se puede pedir directamente esta mayoración.

Colocamos una ficha por salto no binario en su longitud. Mientras haya dos en la misma longitud $j$, cambiamos esas dos por una en $j-1$ y otra en $j+1$. Omitimos las de valor cero. No tocamos las cargas binarias.

Para un multiconjunto $A$ sea $U_A(k)=\sum_{a\in A}(a-k)^+$. Para multiconjuntos de igual suma, la mayoración de $A$ por $B$ equivale a $U_A(k)\le U_B(k)$ para cada entero $k\ge0$. En efecto $U_A(k)$ es el máximo, sobre $t$, de la suma de las $t$ mayores entradas menos $tk$. Recíprocamente la suma de las $t$ mayores es el mínimo de $U_A(k)+tk$, alcanzado en la entrada de índice $t$ al ordenar de mayor a menor.

Sea $A$ la unión con multiplicidades de las fichas actuales y las cargas binarias intactas. Tenemos $U_A(k)\le\binom{n-k}2$ para $0\le k\le n-1$. Un cambio en $j$ solo aumenta $U_A(j)$ en uno. Allí la cota anterior era estricta, pues la segunda diferencia de $U_A$ en $j$ es la multiplicidad de $j$, al menos dos, y la de la cota es uno. Para $j=n-1$ se usa también el valor cero en $n$. Por tanto nunca se produce una ficha en $n$. La suma de los $U_A(k)$ está acotada y aumenta a cada paso. Terminamos con longitudes distintas. El complemento de estas longitudes mayoriza las cargas binarias porque se pueden cancelar las fichas comunes en la desigualdad de $U$.

Si entre cada par de saltos de una misma columna hay un sitio $j$ donde nunca se hizo un cambio, admitiendo los extremos, se obtiene el criterio de §1. En efecto, ese sitio divide las longitudes en dos partes. Nunca se lo cruza. Si recibió una ficha desde un lado se lo asigna a ese lado. No pudo recibir otra ni haber tenido una al principio en ese caso. Si ya tenía una al principio, se lo puede dejar solo. Un sitio vacío se puede asignar a cualquiera de los lados. Así se forman intervalos disjuntos. Cada uno conserva su suma y mayoriza sus fichas iniciales por la regla de cambios. Solo el intervalo más bajo puede perder fichas por el cero.

## 3. Una familia con tres perfiles incomparables y muchas columnas altas

Tomemos $n=3k$ potencia de tres, $k\ge9$, y $c=k-2$ centros sobre la recta. Sean $t=(k-1)/2$ y $s=k-1$. En la notación de [RECTA_PERFILES](RECTA_PERFILES.md) usamos una copia de cada uno de $(t-1,s+1)$ y $(t+1,s-1)$, y $c-2$ copias de $(t,s)$. El perfil indica cantidad de ternas y cantidad total de rayos no unitarios.

Se realizan en el espacio vectorial sobre el cuerpo de tres elementos de cardinalidad $n$. Elegimos $c$ direcciones distintas de las $(n-1)/2$ direcciones. A cada centro le toca una dirección con $k$ ternas paralelas disjuntas. Para un perfil $(a,b)$ conservamos $a$ ternas y un par en cada una de otras $b-a$. Formamos las rectas de esos grupos con el centro. Agregamos la recta de centros y completamos todos los pares restantes como rectas ordinarias. Dos direcciones distintas no repiten pares. La geometría es simple de rango tres.

Todos los saltos mayores coinciden en $x=t+s$. Los menores son $t-1,t+1$ y $c-2$ copias de $t$. Tomamos como conjuntos de salida los intervalos de $c$ enteros consecutivos centrados en $t$ y en $x$. Son $[1,k-2]$ y $[k,2k-3]$. Tienen la suma correcta y mayorizan las cargas respectivas. En el primero, la suma de las $j$ mayores supera $jt$ en $j(c-j)/2$, que es al menos uno para $1\le j<c$. En el segundo basta la media. Las cargas binarias restantes son todas uno, así que la última mayoración es inmediata.

Aquí $H=2(k-2)$, los tres perfiles son incomparables, y las dos listas de saltos distintos no admiten $c$ copias de $x$. El criterio cubre esta familia sin exigir un orden de los pesos. Si dos saltos de la misma columna quedan en un intervalo común, la prueba de §1 no asegura el anidamiento. Esto no invalida otras construcciones.

[Revisión independiente del criterio](REVISION_BANDAS_SALTOS.md).
