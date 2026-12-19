# Ampliar una tabla por turnos entre copias

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Una familia de tablas con saltos muy repetidos

Usamos [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md), para una recta completa de centros de pesos arbitrarios y $n$ puntos exteriores de peso común. Las columnas llevan las entradas que aportan sus grupos y ceros hasta completar las $n$ filas. Las rectas enteramente exteriores también dan columnas, de base cero. Numeramos las filas $r=0,\ldots,n-1$, con suma $r$. La condición (P) pide que en cada prefijo de columnas el aumento de una fila a la siguiente sea cero o uno.

**Teorema.** Supongamos que hay una tabla (P) en la que la fila $n-1$ tiene solo ceros y unos. Sea $a\ge1$ entero. Hay tabla (P) para los datos siguientes con $an+1$ puntos exteriores.

- Por cada columna inicial se toman $a$ columnas. Cada una tiene la multiplicidad de cada entrada positiva multiplicada por $a$.
- Se agregan $n\binom{a+1}2$ columnas con un solo uno, de base cero.

Por tanto vale Stanley para toda geometría con esos datos. Las copias de cada centro pueden tener pesos distintos. Para la conclusión sobre Stanley se pueden reagrupar las entradas de base cero si se conserva el multiconjunto global de sus partes positivas, por el balance de [TABLA_GENERAL](TABLA_GENERAL.md). En tal caso usamos la tabla antes de reagrupar.

Si todos los grupos y rectas enteramente exteriores tienen tamaño a lo sumo tres, un perfil $(t,s)$ pasa a $a$ copias de $(at,as)$. Aquí $t$ cuenta las ternas y $s$ la suma de las ternas y los pares. La conclusión admite coincidencias de los dos saltos en todas las copias. La condición sobre la última fila de la tabla inicial se refiere a las entradas de todas las columnas, incluidas las de base cero.

## 2. Prueba a mano

En la última fila hay exactamente $n-1$ unos. Añadimos una fila $n$ donde todas esas columnas toman valor cero. Intercalamos $n$ columnas nuevas con un uno solo en la fila $n$. Va una antes del primer uno de la fila anterior, una entre cada dos unos consecutivos y una al final. Si $n=1$ basta la única columna nueva. Así las diferencias no nulas en el último paso alternan $+1,-1,\ldots,+1$. Los pasos anteriores no cambian. La tabla extendida cumple (P).

Concatenamos $a$ copias de la tabla extendida como bloques de columnas. Para la fila $r=0,\ldots,an$ usamos en la copia $j=1,\ldots,a$ el índice
$$
 f_j(r)=\left\lfloor\frac{r+a-j}{a}\right\rfloor .
$$
Todas las copias empiezan en la fila cero. En cada paso se adelanta una fila en una única copia, en orden cíclico. Por eso la suma de la nueva fila es $r$. Todo prefijo termina antes, dentro o después de la copia que avanzó. Su aumento es respectivamente cero, un aumento admisible en esa copia o uno. Se verifica (P).

Para cada copia y cada $1\le i<n$ hay exactamente $a$ filas con $f_j(r)=i$. Los valores en los extremos $i=0,n$ son cero en las columnas originales. Así se multiplican exactamente por $a$ las multiplicidades positivas. Cada columna intercalada de la copia $j$ tiene $a-j+1$ unos. La suma de todos ellos es $n\binom{a+1}2$.

Podemos sustituir cada columna intercalada por columnas con un único uno. En efecto, el tramo entre el estado anterior y el posterior a esa columna admite la matriz binaria con una columna por cada fila que tenía un uno, conservando las sumas de fila. El lema de COLUMNAS_RAYOS, §3, reordena las entradas sin perder (P). Con esto se obtienen los datos del teorema. $\square$

## 3. Realización geométrica

Si los datos iniciales vienen de una geometría, también los del teorema se realizan para infinitos $a$. Sea $h$ el mayor tamaño de grupo de exteriores o de recta enteramente exterior. Basta que todos los enteros desde uno hasta $h-1$ sean invertibles módulo $a$. Para $h\le3$ sirve cualquier $a$ impar. Tomamos $a>1$.

Reemplazamos cada punto exterior por un conjunto de $a$ puntos con índices en $\mathbb Z/a\mathbb Z$. Reemplazamos cada centro por $a$ centros en una única recta común. Por último agregamos un exterior nuevo.

Para cada grupo de tamaño $g$ enumeramos sus puntos con $i=0,\ldots,g-1$. Para el centro de índice $j$ tomamos $a$ grupos de $g$ puntos, uno por cada $x\in\mathbb Z/a\mathbb Z$. En el conjunto que reemplaza al punto número $i$ se usa el índice
$$
 x+ij .
$$
Fijado $j$ son grupos disjuntos y cubren todos los reemplazos de ese grupo. La misma regla con todos los $x,j$ da las rectas que reemplazan a una recta enteramente exterior.

Dados dos puntos que reemplazan a exteriores distintos, su recta original fija la lista donde aplicar la regla. La diferencia de sus posiciones $i$ es invertible. Por tanto los dos índices determinan un único $j$ y luego un único $x$. No se repiten pares. Los pares dentro de cada conjunto de reemplazo y los que unen un reemplazo al exterior nuevo forman rectas de dos puntos. Son $n\binom a2+an=n\binom{a+1}2$ y no contienen centro. El exterior nuevo forma un grupo unitario para cada centro. Esto cubre todos los pares y la recta de centros deja fuera al menos un punto. Se obtiene el matroide simple de rango tres requerido.

## 4. Cómo conseguir la fila binaria

Una tabla inicial puede tener entradas mayores que uno en su última fila. Hay una operación de preparación que cambia los datos y da una tabla aplicable al teorema.

**Lema.** Al agregar una fila se puede bajar en uno cada entrada positiva de la fila anterior y crear una columna de base cero con un único uno por cada espacio entre las entradas positivas, incluidos ambos extremos. El aumento neto es uno y las diferencias no nulas alternan. Por tanto se mantiene (P).

Si una columna original termina con valor $b$, al repetir la operación al menos $b-1$ veces esa columna añade las entradas positivas $b-1,b-2,\ldots,1$. Es lo que aportaría un nuevo grupo de tamaño $b$ para el centro. Para una columna de base cero se puede contar como una recta enteramente exterior aparte. Las columnas intercaladas solo aportan unos y cada uno desaparece en el paso siguiente.

En particular, si podemos realizar los grupos nuevos en $d$ puntos exteriores adicionales con $d\ge\max(0,\max b-1)$, sin repetir ningún par y sin alterar los grupos anteriores, el resto de los pares nuevos se toma como rectas ordinarias de tamaño dos. La cuenta de filas fija la cantidad exacta de unos adicionales. Para cada centro los puntos nuevos no usados por su grupo dan grupos unitarios. Siempre es posible tomando conjuntos disjuntos de puntos nuevos para los grupos de tamaño $b\ge2$ y, si hace falta, aumentando $d$. En ocasiones alcanza agregar un solo punto al emparejarlo con un punto anterior que era unitario en ese centro. Damos un ejemplo de este último caso.

## 5. Tres perfiles incomparables con muchas coincidencias

Partimos de 27 exteriores y tres centros de perfiles
$$
 (1,8),\qquad (2,6),\qquad (3,4).
$$
En el espacio de triples sobre el cuerpo de tres elementos usamos las tres direcciones coordenadas, una por centro. Cada una reparte los puntos en nueve ternas. Para el perfil $(t,s)$ conservamos $t$ ternas y un par en cada una de otras $s-t$. Los demás grupos son unitarios. Agregamos la recta de centros y completamos todos los pares que quedan como rectas ordinarias de tamaño dos. Dos direcciones diferentes no repiten pares.

Las seis longitudes de salto de las tres columnas son $1,9,2,8,3,7$. Son distintas. Por COLUMNAS_RAYOS, §§3 y 4, hay tabla con esas columnas en orden interno no decreciente seguidas de las binarias. La fila 26 contiene tres doses y solo ceros y unos en las otras columnas.

Añadimos un exterior nuevo. En cada centro lo emparejamos con un exterior que era unitario para ese centro. Elegimos tres puntos distintos, posible porque cada centro deja al menos diez unitarios. Las demás rectas nuevas son pares sin centro. Por el lema de §4 hay tabla con fila 27 binaria. Los perfiles quedaron en
$$
 (1,9),\qquad (2,7),\qquad (3,5).
$$
Aplicando el teorema y §3 para $a$ impar obtenemos $28a+1$ exteriores y $a$ copias de cada perfil
$$
 (a,9a),\qquad (2a,7a),\qquad (3a,5a).
$$
Los tres son incomparables y para $a\ge3$ ni siquiera se pueden dividir las columnas en dos listas con saltos disjuntos dentro de cada lista. El número máximo de rayos no unitarios por centro es $9a$, proporcional al número de exteriores. Esta prueba no usa un régimen de cociente creciente ni una búsqueda finita.

**Límite.** Repetir las filas de todas las copias a la vez haría que ciertos prefijos aumentaran en más de uno. Avanzar por turnos resuelve esa parte. Pero en una copia el número de visitas a los dos extremos depende de su índice. Sin preparar la última fila, una entrada positiva en el extremo añadido cambiaría sus multiplicidades en una cantidad dependiente de la copia. La hipótesis y la preparación eliminan ese error. No se demuestra que perfiles arbitrarios procedan de tablas más pequeñas de esta forma.

[Revisión independiente](REVISION_ESCALA_CICLICA.md).
