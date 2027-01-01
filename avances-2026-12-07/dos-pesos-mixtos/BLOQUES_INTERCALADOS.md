# Parejas intercaladas y descensos de cantidad

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Dos familias

Usamos las hipótesis de [BLOQUES_MOVILES, §1](BLOQUES_MOVILES.md), abreviada BM, salvo los criterios de los pasos. Cada recta tiene hasta tres puntos. Hay $n$ ordinarios de peso común $w$ y $r\ge2$ marcas de pesos enteros positivos. Al dividir los pesos por $w$, las marcas tienen masas $M=a_1\ge\ldots\ge a_r=B$. Escribimos $D=M-B$. Suponemos
$$
 B\ge D+5,\qquad n\ge\max(22,r(D+r+9)).
$$
En $F_i$ reunimos las parejas de índices posteriores que con $i$ forman una terna. Sea $k_i=|F_i|$. Solo cuentan ternas de tres marcas.

**Teorema.** En cualquiera de las dos familias siguientes el vector $h$ del dual de la expansión es una O-sucesión pura.

1. Se tiene $k_i\le2$ para todo $i$.
2. Cada vez que $k_i>k_{i+1}>0$, se tiene $k_{i+2}=0$ o $k_{i+2}\ge k_i$.

En la segunda familia no se acotan los valores de $k_i$. En ambas familias se admiten ternas arbitrarias con ordinarios y pesos próximos sin restricciones de residuos. La prueba es a mano.

## 2. Dos reglas para cualquier orden

Usamos la construcción de BM, §§3 y 4. En cada fila agrupamos las marcas en bloques de dos y uno final de una sola marca si es necesario. Cada bloque completo es una pareja fusionada o dos individuales marcadas, cada una con su posible unidad adherida. **Ya no exigimos que las parejas fusionadas vayan primero.** Cada fila tiene $\lceil m/2\rceil$ bloques si le quedan $m$ marcas.

Para pasar de $P$ a $R$ desaparece la marca de índice $i+1$, de masa $b$. Usamos los mismos $p_j,q_j$ de BM para las sumas de las marcas anteriores al bloque $j$ en las dos filas. En el retroceso de §3 de esa nota se reemplaza $\mathbf1_{j>k}$ por el indicador de que el bloque anterior de índice $j$ **no es una pareja fusionada**. El único requisito es entonces
$$
 H_j\ge h_j-b+\{p_j-q_j\} \tag{1}
$$
por cada pareja fusionada previa de masa $h_j$ en $j$. Aquí $H_j$ es la masa con su posible unidad de la primera parte nueva del bloque $j$. En efecto, esa pareja previa usaba dos marcas y las anteriores usaban dos por bloque. Sobreviven por lo menos $2j-1$ marcas. Luego el bloque nuevo existe. Las pruebas de presupuesto y ventana de BM no usan el orden de los tipos de bloques, salvo para calcular el indicador y exigir (1). En particular, si hay otra pareja fusionada en la misma posición la condición es automática por $2B\ge M+5$.

**Llegada a una fila sin parejas.** Para cualquier orden de $P$ con $k_{i+1}=0$ escribimos sus marcas una por una, abriendo las parejas sin alterar el orden de bloques. En $R$ usamos esa misma lista sin la marca borrada. La volvemos a agrupar de dos en dos. Ante una pareja anterior de masas $u,v$, si la marca borrada no estaba antes de ella, coinciden los prefijos de marcas y la posición $2j-1$ nueva contiene un miembro de esa pareja. Cualquiera alcanza $u+v-b$. Si estaba antes, el primer miembro $u$ de la pareja pasó al prefijo nuevo del bloque $j$. La posición $2j-1$ contiene ahora a $v$ y
$$
 p_j-q_j=b-u\ge0,\qquad u+v-b+\{b-u\}\le v.
$$
Así se cumple (1) incluso si la pareja estaba al final. Las unidades adheridas no intervienen en las congruencias.

**Apertura al final.** Supongamos que una pareja acaba la lista de $P$ y en $R$ la última posición es una individual de masa de marca $x$. La masa perdida es $b$ al contar solo las marcas. Así $p_j-q_j=x-(h_j-b)$. Basta $x\ge h_j-b$ para que (1) valga. En particular basta que esa individual sea uno de los miembros de la pareja anterior.

## 3. A lo sumo dos parejas por fila

Mantenemos las dos parejas en los dos primeros bloques cuando hay dos. Cuando hay una, la ponemos en el primero o el segundo. En una fila con dos parejas podemos elegir su orden mirando la fila siguiente. Las condiciones de entrada en sus dos posiciones son automáticas para cualquier orden de esas parejas. Las individuales posteriores no intervienen en esas condiciones.

- Al llegar a una fila sin parejas usamos §2. Desde una fila sin parejas podemos elegir cualquier orden.
- Al llegar a una fila con dos parejas cubrimos todas las posiciones fusionadas anteriores. En el paso de una pareja a otra mantenemos la posición si queda sitio para ella.
- Si hay una pareja en el segundo bloque y ya no cabe allí la siguiente, $P$ tiene cuatro marcas y $R$ tres. Ponemos la pareja nueva al principio. La individual nueva pertenece a la pareja anterior. En efecto si se borró un miembro de esa pareja, el otro no puede participar en la pareja nueva porque ya compartió una terna con la marca borrada. Si se borró una de las dos primeras marcas, la pareja anterior no se puede repetir. Sirve la apertura al final de §2.
- Falta pasar de dos parejas a una. Hay al menos cinco marcas en $P$. Con cuatro, la que se borra pertenecía a una pareja. Su compañero no puede volver a compartir terna con ella y los otros dos tampoco pueden volver a estar juntos. De las cuatro marcas de las parejas anteriores, por lo menos una aparece como individual en $R$, pues se borra una marca y la pareja nueva usa solo dos. Elegimos como primera pareja anterior la de esa individual. Ponemos la individual primera en $R$. Cumple (1) por los prefijos nulos. La pareja de $R$ ocupa el segundo bloque, posible porque quedan al menos cuatro marcas. La segunda posición individual del primer bloque se cubre con cualquiera de las otras individuales.

Esto incluye el ejemplo de BM, §5. Las reglas se pueden concatenar porque solo se usa libertad de orden en una fila de dos parejas para el paso que sale de ella.

## 4. Recuperación tras un descenso

Cuando los $k_i$ no decrecen, podemos usar las parejas al principio en cualquier orden. Una transición a cero se resuelve por §2. Para cada descenso de $k=k_i$ a $l=k_{i+1}$ con $k>l>0$ construiremos una fila $R$ que usa todas sus parejas entre los primeros $k$ bloques. En la fila posterior se vuelve al orden habitual si tiene al menos $k$ parejas. Si no tiene ninguna se usa §2. Por hipótesis no hay otro caso. Así podemos empezar cada descenso con las parejas de $P$ al principio, libres de orden.

En las $m$ marcas de $P$ dibujamos los dos emparejamientos $F_i$ y $F_{i+1}$, dejando la marca borrada fuera del segundo. Como en [DOS_FILAS](../rl/DOS_FILAS.md), la unión se descompone en caminos y ciclos alternantes, además de vértices aislados. Hay al menos $k-l$ caminos con una pareja más de $P$ que de $R$. En efecto cada uno da un exceso de uno, los otros componentes aportan cero o menos. Seleccionamos $k-l$ de esos caminos. Si uno contiene la marca borrada lo usamos último.

Para un camino elegido con $a$ parejas anteriores y $a-1$ nuevas, dedicamos $a$ bloques consecutivos al camino en ambas filas. En $P$ ponemos primero una pareja incidente a un extremo que sobreviva. En $R$ ponemos primero ese extremo, que es individual, y después el otro extremo como segunda individual. Las $a-1$ parejas nuevas ocupan los otros bloques del camino. Si el otro extremo era la marca borrada, usamos para la segunda individual cualquier otra individual sobrante. Si no existe tal individual dejamos el bloque incompleto **solo en el caso que se precisa abajo**. La marca que se borra no puede estar en el interior del camino por su grado a lo sumo uno.

Al empezar cada camino los prefijos tienen igual masa de marcas. Esto vale al principio y cada camino sin la marca borrada consume exactamente el mismo conjunto en las dos filas. Por tanto el extremo elegido da (1). Las parejas nuevas cubren automáticamente los demás bloques del camino. Tras los caminos elegidos quedan tantas parejas viejas como nuevas. Se ponen enfrentadas en cualquier orden. Todas las individuales que sobren van al final de sus filas.

**Si falta una segunda individual.** Esto solo ocurre si el camino que contiene la marca borrada fue elegido y no queda ninguna individual nueva fuera de los caminos. En ese caso colocamos las parejas de ambas filas que no pertenecen a los caminos elegidos **antes** de ese último camino, después de los demás caminos elegidos. Los vértices restantes fuera de los caminos elegidos están cubiertos por las parejas nuevas y también por las anteriores, pues esas parejas son igualmente numerosas. Sus masas totales son iguales. Por tanto se conserva la igualdad de prefijos. En el último camino ponemos las $a-1$ parejas nuevas al principio y dejamos al final su extremo sobreviviente, como bloque incompleto. En $P$ ponemos última la pareja de ese extremo. La regla de apertura al final de §2 cubre el bloque incompleto. Los otros bloques del camino son automáticos.

Esto verifica (1) para todos los descensos. Las ventanas de BM, el balance por rectas y la pureza de sus losas dan ambos resultados. $\square$

## 5. Alcance

Sin la hipótesis de recuperación puede quedar una pareja fusionada en una posición en la que la fila posterior ya no ofrece otra. La masa de marcas que la precede depende de los caminos que se abrieron al entrar. El ejemplo de BM, §5, impide simplemente exigir de nuevo que las parejas estén al principio. La segunda prueba no decide cómo mantener (1) en una cadena arbitraria de descensos.

[Revisión independiente](REVISION_BLOQUES_INTERCALADOS.md).
