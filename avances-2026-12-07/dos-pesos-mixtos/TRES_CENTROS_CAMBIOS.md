# Tres centros con vecinos anteriores que pueden volver como pivotes

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Criterio sin bipartición

Sean $m\ge3$ centros de peso entero común $A>0$, con cualquier geometría interna en un matroide simple de rango tres. Los demás puntos son $q_1,\ldots,q_n$ en orden de pesos enteros positivos $b_1\le\cdots\le b_n$. Cada recta de al menos tres puntos que toca algún $q_i$ es una terna de un centro y dos puntos de esa lista. Sea $N_i$ el conjunto de vecinos anteriores de $q_i$ en esas ternas.

Suponemos que cada $N_i$ tiene a lo sumo tres elementos. Esto es automático con tres centros. Se permite que un punto tenga más de tres vecinos posteriores cuando hay más centros.

En cada fila $i$ distinguimos un elemento $h_i$ de $N_i$ o ninguno, de modo que queden a lo sumo dos vecinos sin distinguir. Usamos dos colores. Las variables y las ecuaciones se forman como sigue.

- Cada punto $q_j$ tiene una variable de color en las filas $i>j$ en que $q_j\ne h_i$. Se usa la misma variable en toda sucesión consecutiva de esas filas, aunque en alguna el punto no pertenezca a $N_i$.
- Si hay dos vecinos sin distinguir en la fila $i$, sus variables deben ser diferentes.
- Si $h_i$ existe, no es $q_{i-1}$ y tampoco era el distinguido en la fila anterior, imponemos
$$
 \operatorname{color}_{i-1}(h_i)=\operatorname{color}_{i}(q_{i-1}).
 \tag{1}
$$
Esta condición solo ocurre con $i\ge3$. Las dos variables están definidas.

**Teorema.** Si se pueden elegir los distinguidos de modo que este sistema tenga solución, el vector $h$ del dual de la expansión es una O-sucesión pura.

Para una elección dada, se puede comprobar el sistema identificando las variables que deben ser iguales. El grafo que une las que deben ser distintas ha de ser bipartito, contando un lazo como obstrucción. En §3 damos una condición directa sin buscar los distinguidos. La prueba es a mano.

## 2. Prueba

Usamos las filas de [TRES_CENTROS_BIPARTITO, §§3 y 4](TRES_CENTROS_BIPARTITO.md). Si hay más de tres centros, ponemos $m-3$ letras adicionales de masa $A$ al principio en todas las filas. Las otras tres se usan como los dos extremos y el centro medio. Los puntos anteriores no distinguidos se ponen en la lista izquierda o derecha según su variable de color. Los vecinos sin distinguir se fusionan con el extremo correspondiente y el distinguido con el centro medio. Los grupos de cada contracción tienen las masas reales porque los vecinos solicitan centros distintos y todos los centros pesan igual.

De una fila a la siguiente, el único punto que puede dejar una lista lateral es el distinguido nuevo. Si ya estaba en esa lista, (1) obliga a que la letra entrante de peso $b_{i-1}$ quede del mismo lado. Pesa al menos lo que se retira de allí. En los demás casos ambas masas laterales se conservan o aumentan. Al salir de la parte central se permite un color nuevo y no se le resta masa a ninguna lista lateral.

Por tanto la ventana de la nota citada vale a ambos lados desde los extremos de estas tres letras. El prefijo adicional conserva sus cortes. En la base, si los centros tienen rango tres usamos el ideal dilatado de [D′](../../continuacion-2026-11-27/informe.md) como en [CENTROS_SEPARADORES, §3](CENTROS_SEPARADORES.md). En rango dos se usa la pieza vacía. Las inclusiones permiten la pila de contracciones reales y prueban el teorema.

## 3. Una condición suficiente por el orden de los puntos

Llamamos filas múltiples a aquellas con $|N_i|\ge2$. Supongamos que cada punto aparece en a lo sumo tres de los $N_i$ de tamaño tres. Con tres centros esto siempre ocurre. Pedimos que en cada fila múltiple $i$ se cumpla alguna de las condiciones siguientes.

1. $q_{i-1}$ no aparece en **ningún** conjunto de vecinos de una fila múltiple, incluida la actual.
2. Ningún elemento de $N_i$ apareció antes en el conjunto de vecinos de una fila múltiple.

**Corolario.** Bajo estas hipótesis vale la conclusión del teorema.

*Prueba.* Usamos el lema de [TRES_CENTROS_BIPARTITO, §2](TRES_CENTROS_BIPARTITO.md) en las filas de tamaño tres. Elegimos allí los distinguidos y sus colores de acuerdo con el lema. En cada fila de tamaño dos distinguimos cualquiera de los dos. En las demás no distinguimos a nadie. Por ahora se satisfacen todas las desigualdades de colores. Las distinciones adicionales pueden mantener el color al salir de la parte central.

Consideremos una igualdad (1) de una fila que cumple la condición 2. La variable del lado izquierdo no intervino en ninguna desigualdad de colores. Además termina al entrar su punto en el centro, de modo que tampoco intervendrá en una posterior. Podemos elegirla igual a la de la derecha, salvo que haya que respetar otras igualdades anteriores. Para atenderlas, observemos que cada variable es lado izquierdo de a lo sumo una igualdad, al final de su intervalo. Es lado derecho de a lo sumo una, al entrar por primera vez su punto en las filas. Si dirigimos las igualdades de izquierda a derecha, el índice del punto aumenta estrictamente.

En una igualdad de una fila que cumple la condición 1, la variable del lado derecho no interviene en ninguna desigualdad de colores. Tampoco puede volver a ser lado izquierdo de una igualdad, pues su punto no pertenece a ninguna fila múltiple y solo allí distinguimos elementos.

Así, en cada camino de igualdades hay a lo sumo una variable que interviene en desigualdades de colores. En efecto, todos los pasos salvo quizá el último deben salir de una variable sin desigualdades. En el último paso sucede eso mismo o se llega a otra variable sin desigualdades. Damos a todo el camino el color de la única variable prescrita si la hay, y uno libre en otro caso. Se obtiene el sistema de §1. $\square$

**Ejemplo conectado con tres centros.** En el grafo de vecinos ponemos primero un ciclo de longitud impar $d\ge9$, múltiplo de tres, con puntos $x_1,\ldots,x_d$ en ese orden. En la arista $x_jx_{j+1}$ usamos el centro de índice $j$ módulo tres, con índices cíclicos para los puntos y centros numerados desde cero. Cada punto tiene libre un centro y esos índices libres se repiten con período tres.

Dividimos el ciclo en bloques de tres puntos desde $x_2$, empezando por $x_2,x_3,x_4$ y terminando por $x_{d-1},x_d,x_1$. Después de los $x$ agregamos un punto por bloque, en ese orden, unido a sus tres puntos mediante los respectivos centros libres. No se repite ningún par en las ternas. Completamos las rectas restantes por pares, permitiendo antes reunir los tres centros en una recta. Usamos pesos estrictamente crecientes en el orden dado.

La primera fila múltiple es la de $x_d$ con vecinos $x_1,x_{d-1}$. La siguiente tiene vecinos $x_2,x_3,x_4$. Ambas cumplen la condición 2. En las restantes se cumple la condición 1. El grafo es conexo y contiene el ciclo impar, así que no admite bipartición.

## 4. Límites

Colocar la letra recién llegada en el lado opuesto al del nuevo distinguido puede hacer disminuir la masa de una lista lateral. Si los centros pesan más que toda la masa exterior y disminuye la lista izquierda, el último corte anterior antes de la parte central no alcanza el nuevo comienzo de esa parte, que quedó atrás, ni su final cuando la ventana es demasiado corta. La igualdad (1) evita ese problema, aunque podría bastar otra compensación por masas.

La condición del corolario puede fallar si una fila múltiple comparte un vecino con una anterior y el pivote precedente tiene algún compromiso en otra fila múltiple. En tal caso queda el criterio del teorema. No se prueba que siempre se puedan elegir los distinguidos.

[Revisión independiente](REVISION_TRES_CENTROS_CAMBIOS.md).
