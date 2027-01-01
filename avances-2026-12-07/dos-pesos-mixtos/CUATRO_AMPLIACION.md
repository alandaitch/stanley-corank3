# Ampliación cuadrática con rectas de hasta cuatro puntos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Proposición

Sea $S$ un espacio lineal de rango tres sobre $n$ puntos, con rectas de hasta cuatro puntos y orden prescrito. Vale la conclusión sobre orden, pesos y pila de [Ampliación real](AMPLIACION_REAL.md), permitiendo cruces entre rectas largas de copias, con a lo sumo $17n^2/12$ puntos nuevos. En particular, las nuevas rectas tampoco exceden la longitud de la mayor recta original. Los puntos nuevos son copias de índices originales, con pesos iguales a los respectivos originales. La geometría ampliada, el orden, los bloques y los testigos de las ventanas se fijan antes de conocer cualquier peso positivo. La pila es real, en un eje, con los originales al final en el orden prescrito.

La propiedad adicional de disjunción de rectas largas en la restricción a las copias no se exige aquí. La conclusión de Stanley para pesos enteros se refiere a la ampliación.

## 2. Incidencia

Numeramos los originales $1,\ldots,n$ en el orden dado. Reservamos $n$ tandas, numeradas por $j\in\mathbb Z/n\mathbb Z$, cada una con un punto $x^j$ de cada índice $x$. Todas las copias son puntos distintos de sus originales.

Para una recta original $L$ de tamaño $k\ge3$ sean $x<y$ sus dos primeros índices, y $z$ el tercero si $k=4$. Como en AMPLIACION_REAL, por cada centro original $i\notin L$ con $i<\max L$ y $t=|L_{<i}|\ge2$ pedimos una recta por $i$ y copias de esos $t$ índices previos. Asignamos a la petición la tanda
$$
 j=i+x+y\pmod n.
$$

- Si $t=2$ la recta es $\{i,x^j,y^j\}$.
- Si $t=3$ la recta es $\{i,x^j,y^j,c_L\}$. Aquí $c_L$ es **una sola copia privada de $z$ para todas las peticiones de longitud tres de $L$**. Solo la creamos si hay alguna de esas peticiones.

Conservamos las rectas originales y completamos todos los pares no cubiertos. No se repite ningún par. En efecto, las peticiones de una misma recta tienen tandas distintas, pues sus centros son índices distintos entre 1 y $n$. Los dos primeros índices determinan una única recta original. Si dos peticiones de rectas distintas tienen el mismo centro y emplean un primer o segundo índice común, sus otros índices entre los dos primeros son distintos módulo $n$. Por eso las tandas difieren. Las copias privadas de rectas distintas son diferentes y nunca son de una tanda. Repetir $c_L$ a lo largo de varias peticiones de $L$ es admisible porque cambian a la vez el centro y la tanda. La independencia de una terna original garantiza el rango tres.

Agregaremos además puntos libres, que no pertenecen a rectas de tres o más puntos. Todos se insertan antes de los originales.

## 3. Una operación sobre todas las tandas

En una fila abierta escribimos las $n$ tandas en el mismo orden de índices, seguidas de una cola. Sean $x,y$ dos índices distintos con $x$ antes de $y$. Entre ellos puede haber una lista $B$ de otros índices. Si el centro anterior pesa lo mismo que $y$, podemos pasar en todas las tandas de
$$
 x\ B\ y\qquad\text{a}\qquad y\ x\ B
$$
y agrupar el primer par $y,x$ en las tandas que queramos. La letra nueva va al final global.

En efecto, cada corte interior después de $x$ o de un prefijo de $B$ encuentra el corte posterior a esas mismas letras con una $y$ de más. Aun si se agrupó el par, el corte después de $y,x$ está presente. El resto de los cortes de cada tanda y de la cola no cambia. Las diferencias se verifican en los vectores de multiplicidades. Se pueden abrir todos los bloques en la transición siguiente y añadir al final global la letra del centro correspondiente.

## 4. Arranque de todas las copias

Insertamos primero todas las tandas en el mismo orden de índices dentro de cada una. Sus palabras solo contienen sueltas porque las únicas ternas en la restricción a las copias requieren una privada. Basta ir añadiendo al final.

Para cada $L$ que requiere $c_L$, insertamos dos puntos seguidos. Primero un punto libre de índice igual al que va **más tarde** entre $x,y$ en el orden actual de las tandas. Luego $c_L$. En la palabra del libre abrimos los bloques que hubiera y añadimos al final la última letra pendiente. En la palabra de $c_L$ usamos la operación del §3, llamando allí $y$ al índice elegido como libre, aunque sea el menor según el orden original. La cola gana el libre. Los únicos bloques exigidos por $c_L$ son las parejas de las dos copias de tanda para las peticiones de longitud tres de $L$. Se agrupan en las tandas correspondientes y solo en ellas. Esto realiza la operación con contracciones reales. Al siguiente punto libre abrimos todas las parejas y añadimos $c_L$ a la cola. En toda palabra la cola anterior está suelta porque ninguna recta de tres o más puntos contiene a dos privadas.

Tras terminar esta etapa insertamos copias libres para escribir una lista completa por cada recta original $L$ de tamaño al menos tres. Son $k-1$ copias de sus primeros índices en orden. Se concatenan al final sin intercalar otras letras. La primera de ellas permite abrir las parejas de la última privada y agregar esa privada a la cola. Si no hay rectas de tamaño tres o más, se pueden omitir todas las copias y usar directamente las palabras abiertas de los originales.

## 5. Centros originales

El centro original 1 tiene todas las copias sueltas y añade la última libre a la lista. Luego seguimos AMPLIACION_REAL, §3. Las posiciones de tandas y de la cola previa a las listas permanecen sueltas. A cada palabra de centro $i$ agregamos al final las posiciones $1,\ldots,i-1$. En la lista de cada $L$ con $i\le\max L$ agrupamos sus primeras $|L_{<i}|$ posiciones. Los grupos de longitud al menos dos se llenan con los propios originales anteriores de $L$ si $i\in L$, y con las copias asignadas a la petición en otro caso. Ningún punto es exigido en dos grupos del mismo centro por la verificación de pares del §2 y por la unicidad de la recta entre dos originales.

Las demás posiciones se rellenan por índice con todas las sueltas restantes. Se permite cambiar la identidad física de una copia entre filas. La cantidad de posiciones de cada índice coincide con la de letras, y todos los bloques obligatorios están realizados. Al pasar de $i$ a $i+1$ solo se pierden cortes al crecer algún prefijo agrupado en una posición de índice $i$. El nuevo final del grupo sirve al corte perdido con una aparición más de $i$. Todas las demás fronteras se conservan y la cola se prolonga al final. Se detiene el borrado en cuanto el resto es colineal.

## 6. Cuenta

Sean $N_3,N_4$ las cantidades de rectas originales de tres y cuatro puntos. Las tandas cuestan $n^2$. Las listas libres cuestan $2N_3+3N_4$. Las privadas y sus libres previos cuestan a lo sumo $2N_4$. En total basta
$$
 n^2+2N_3+5N_4\le n^2+\tfrac{5}{6}\binom n2 < \tfrac{17}{12}n^2,
$$
pues $3N_3+6N_4\le\binom n2$. Esto da la cota $17n^2/12$. $\square$

Para una recta de cinco puntos, la petición de longitud cuatro deja cuatro copias en una recta al quitar el centro. Dos privadas compartidas repetirían un par. Si se toman tres copias de tanda y una sola privada, las tres de tanda ya no están todas sueltas en el arranque. Ese es el límite de esta prueba.

[Revisión independiente por IA](REVISION_NUEVE_CUARTOS.md). Las ventanas se verifican a mano.
