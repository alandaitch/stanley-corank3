# Ordenar hacia atrás dentro de las componentes

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado para pesos arbitrarios

Todas las rectas tienen hasta tres puntos en un matroide simple de rango tres. Los pesos son enteros positivos arbitrarios. Elegimos el primer pivote libremente y los demás por peso máximo hasta quedar una recta. Usamos los emparejamientos $F_i$ de cada contracción y los grafos $G_i=\bigcup_{j\ge i}F_j$ sobre los puntos restantes como en [COMPONENTES_FUTURAS](COMPONENTES_FUTURAS.md), abreviada CF. Incluimos los vértices aislados. El piso siguiente borra a $q=p_{i+1}$ de peso $b$. Una pareja actual de masa al menos $b+2$ es pesada.

**Teorema.** Basta que en cada componente de $G_i$, para cada piso $i$ que tenga sucesor, se dé uno de estos casos.

1. No hay parejas pesadas actuales.
2. Hay una sola pareja actual, contando también las no pesadas.

Entonces hay una pila real anidada en el orden dado y el vector $h$ del dual de la expansión es una O-sucesión pura.

No se pide la segunda condición de CF. Se incluye el ejemplo de CF, §5, donde los dos miembros de la pareja anterior pasan a parejas pesadas distintas. La concesión es que en una componente con pareja pesada tampoco permitimos aquí otra ligera. En §3 admitimos dos parejas en una clase de grafos con centros. Las pruebas son a mano.

## 2. Construcción con una pareja

Durante toda la construcción mantenemos los puntos de cada componente en un intervalo. En cada paso, tras borrar a $q$, las componentes se refinan. Fijamos de antemano el orden de las componentes iniciales y el de las hijas de cada componente. El orden de las hijas solo rige desde el piso en que se separan. En cada piso fijamos las posiciones relativas de las componentes, dejando libre el orden de partes dentro de ellas.

Empezamos con cualquier orden compatible en el último piso. Supongamos construido el piso siguiente. Para cada componente actual $U$ conocemos la palabra de las partes nuevas en $U$, posiblemente repartida en varias hijas. Si $q$ está en $U$ o después, leemos desde la izquierda. En otro caso desde la derecha. Desde ese extremo el comienzo de $U$ tiene la misma distancia al borde en ambas filas. Las masas de los tramos son iguales si $q$ es exterior y el tramo nuevo pierde $b$ si es interior. La lectura reflejada conserva el test de ventana.

Si no hay parejas pesadas, cualquier orden actual en $U$ sirve. En efecto cada parte de masa $h$ con inicio $s$ solo impide cortes enteros en $(s,s+h-b)$.

Supongamos que la única pareja es $xy$ y es pesada. Expandimos las partes nuevas escribiendo sus letras en cualquier orden interno. Sea $x$ el primer miembro de la pareja que aparece en la lista, intercambiando nombres si hace falta. Al menos uno aparece. En el piso actual copiamos el prefijo de letras anterior a $x$ como partes individuales. Ponemos después la pareja $xy$ fusionada. Completamos con las demás letras individuales, incluida $q$ si corresponde y no era miembro de la pareja.

Si $s$ es la masa del prefijo, el único intervalo prohibido en coordenadas locales es
$$
 (s,s+a_x+a_y-b)\subseteq (s,s+a_x).
$$
Aquí la inclusión admite igualdad. No hay ningún corte nuevo en el segundo intervalo, ni siquiera en la lista expandida. Los testigos propios quedan garantizados porque para todo corte propio global $l$ el intervalo $[l,l+b]$ excluye ambos extremos exteriores.

Las partes de cada componente se eligieron con independencia de las demás. Se puede continuar hacia atrás porque en el paso anterior solo se usa el orden ya construido, sin exigirle extremos predeterminados. La serie y la pureza se siguen por las contracciones reales como en CF. $\square$

## 3. Dos parejas al separar una componente en tres

Tomemos una lista inicial de pivotes llamados centros. Supongamos que ninguna terna contiene dos centros, que cada terna contiene un centro y que se pueden borrar primero los centros en el orden de pesos indicado. Por ejemplo, basta que pesen al menos tanto como cada punto restante y se ordenen por masa no creciente. Los demás puntos se llaman exteriores y pueden tener pesos distintos. Los pares $F_i$ de exteriores van coloreados por su centro. Si se detiene antes la pila se usan únicamente los pisos presentes.

**Corolario.** Permitimos además este caso en el teorema.

3. Hay dos parejas en la componente actual. Tras suprimir ambas, quedan tres componentes y las dos parejas forman un camino entre esas tres componentes al contraer cada una a un vértice.

En particular basta que el grafo de parejas exteriores sea un bosque y que cada componente futura tenga a lo sumo dos parejas del color que se procesa. No se acota el grado ni la cantidad total de parejas de un color.

**Prueba.** Ponemos los centros restantes al final de cada fila. En el tramo de pisos posteriores a los centros no hay ternas, así que elegimos el orden de los exteriores del primer piso de ese tramo y seguimos el orden maestro. En el paso que borra el último centro se puede usar cualquier lista nueva de exteriores. Si no existe piso siguiente, no hay test que verificar.

En todo paso de un centro a otro el pivote nuevo está después de todas las componentes de exteriores. Por tanto todas se leen desde la izquierda y podemos decidir el orden de las hijas **después** de construirlas. En efecto cambiar el orden de las hermanas en todos los pisos desde su aparición conserva los tests interiores anteriores ya hechos hacia atrás. En cada uno de esos pasos se conservan las masas de las hermanas, porque solo se borran centros. Si se cambia además el orden de los exteriores al llegar al primer piso sin centros, se rehace desde allí la cola del orden maestro.

Consideremos el camino de tres hijas. Fijamos la palabra de la hija central ya construida. Si sus dos letras de enlace pertenecen a la misma parte, elegimos un orden interno. Colocamos primero la hija extrema unida a la primera de las dos letras de enlace y última la otra. En la lista nueva expandida los cuatro extremos aparecen así en el orden
$$
 x,y,u,v,\qquad xy,uv\in F_i .
$$
Puede haber otras letras entre ellos. Para crear la fila actual ponemos cada pareja al encontrar su primer miembro y omitimos el segundo. Antes del primer miembro de cada pareja no hay ninguna pareja a medio recorrer. Por tanto coinciden las masas de los dos prefijos anteriores a ese miembro. Sirve el argumento de §2 para cada pareja por separado. Las otras componentes se construyen igual o por §2. Esto prueba el corolario. $\square$

## 4. Límite de copiar los prefijos

Si en la lista nueva los extremos se alternan, al copiar una pareja se altera el prefijo de la segunda. Tomemos $x,y$ de peso nueve y $u,v$ de peso diez. En la fila anterior se fusionan $xy$ y $uv$. A su derecha va el nuevo pivote de peso diez. Se realiza con las dos ternas de un primer centro y ningún otro triple.

Con el orden nuevo $x,u,y,v$ hay cortes 9 y 19. Si ponemos primero 18 en la fila anterior, el segundo corte nuevo pide $[19,29]$, que no contiene ni 18 ni 38. Si ponemos primero 20, el primer corte nuevo pide $[9,19]$, también vacío de cortes anteriores. En cambio el orden nuevo $x,y,u,v$ sirve con las masas anteriores $18,20,10$. El ejemplo impide prescribir arbitrariamente la fila nueva con el pivote fijado a la derecha. No es un contraejemplo al corolario.

[Revisión independiente](REVISION_COMPONENTES_HACIA_ATRAS.md).
