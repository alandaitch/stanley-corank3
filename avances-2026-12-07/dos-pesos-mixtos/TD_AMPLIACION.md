# Ampliación por diseños transversales con menos de $n^{5/2}$ puntos nuevos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado a mano

**Teorema.** Sea $S$ un espacio lineal de rango tres sobre $n$ puntos con un orden prescrito. Hay una ampliación de rango tres que induce $S$ en esos puntos y agrega a lo sumo $n(n-1)\sqrt n$ puntos. Las nuevas rectas no exceden la longitud de la mayor recta original. A cada punto nuevo se le asigna un índice original. Con cualquier vector de pesos positivos en los originales, cada punto nuevo recibe el peso de su índice. Hay una pila real anidada en un eje que inserta primero los nuevos y luego los originales en el orden dado. La geometría, el orden, las disposiciones y los servidores de los cortes se fijan antes de elegir los pesos.

Con pesos enteros, el [Teorema 1 de la raíz](../../RESULTADO.md) se aplica al dual de la expansión de la geometría ampliada. Esto deja pendiente la geometría original.

Usamos las listas de [Ampliación real](AMPLIACION_REAL.md) y el mecanismo de separadores de [Replicar pilas](REPLICAR_PILAS.md), §2. En la primera construcción, las rectas de tres o más copias en la restricción a los puntos nuevos son disjuntas. Aquí pueden cortarse. En compensación, la cota para geometrías generales baja de orden cúbico a orden $n^{5/2}$. Para ternas la variante modular de Ampliación real ya da una cota cuadrática.

## 2. Listas y peticiones

Numeramos los originales de $1$ a $n$ en el orden de inserción. Cada recta original $L$ de tamaño $k\ge3$ tiene una lista $x_1,\ldots,x_{k-1}$, sus índices en orden creciente salvo el último. Hacemos una petición $(L,i)$ por cada centro original $i\notin L$ con $i<\max L$ y $t=|L_{<i}|\ge2$, donde $L_{<i}$ son los puntos de $L$ anteriores a $i$. La petición requiere una recta por $i$ y una copia de cada índice $x_1,\ldots,x_t$. Cada copia es un punto distinto de su original, del mismo peso.

Para cada $L$ separamos las peticiones según $t$. Sea $f_t$ su cantidad de longitud $t$. Tenemos $\sum_{t=2}^{k-1} f_t\le n-k$. Diferentes pares $(L,t)$ usan conjuntos disjuntos de copias. Si $f_t=0$, no hacemos nada. En otro caso elegimos entre dos construcciones.

- Si $f_t\le2t$, hacemos $f_t$ grupos disjuntos de $t$ copias, una de cada índice de la petición. Cada grupo se une a su centro $i$ en una recta. Dentro de las copias esto deja una recta de tamaño $t$ por grupo, contando también el caso $t=2$.
- Si $f_t>2t$, sea $m$ la menor potencia de dos que es al menos $\max(t,\sqrt{f_t})$. Tomamos $t$ clases de $m$ copias cada una. La clase $h$ tiene índice $x_h$. Sobre estas clases colocamos un diseño transversal de $m^2$ rectas. Cada una contiene una copia de cada clase. Dos puntos de clases distintas están en exactamente una de esas rectas. Elegimos $f_t$ rectas distintas y extendemos cada una con el centro original de una de las peticiones, una recta por petición. Las demás quedan como están, sin originales.

Para ver la existencia del diseño, en el cuerpo de $m$ elementos tomamos $t$ elementos distintos $v_1,\ldots,v_t$. Numeramos las copias de cada clase por los elementos del cuerpo. Para cada par $(a,b)$ del cuerpo usamos la recta de las copias $a+bv_h$ de las clases $h=1,\ldots,t$. Dos valores prescritos en dos clases distintas determinan un único par $(a,b)$. Para $t=2$ las rectas que no se extienden son simples pares. Un grupo disjunto del primer caso también se puede leer como un diseño con $m=1$ y una sola recta, sin usar un cuerpo.

**Incidencia.** Se preservan las rectas originales. Cada nueva recta contiene a lo sumo un original. Para un par $(L,t)$ fijo, un mismo centro no se pide dos veces. Por tanto dos rectas de una misma pieza no comparten dos copias ni una copia y un centro original. Entre piezas distintas solo puede compartirse un original. Completamos los pares aún sin cubrir con rectas de dos puntos. Las ternas independientes originales siguen independientes, lo que asegura el rango tres. El tamaño de las rectas de una pieza es a lo sumo $t+1\le k$.

## 3. Arranque de una pieza

Primero describimos la pila en las copias de una sola pieza. Cada diseño es una pieza. Cada grupo disjunto también es una pieza, con $m=1$. Las copias se insertan por clases $1,\ldots,t$ y en un orden cualquiera dentro de cada una. Cuando hablemos del índice $h$ en esta sección queremos decir el índice original $x_h$.

En la palabra del centro que ocupa el lugar $j$ de la clase $h$, hay $m$ bloques de índices $1,\ldots,h-1$ si $h\ge2$. En efecto, las $m$ rectas por el centro contienen cada una una copia de cada clase anterior y cubren todas esas copias. Con $h=2$ se trata de $m$ sueltas. Las $j-1$ copias anteriores de la propia clase $h$ también son sueltas.

Ponemos los $m$ bloques en cualquier orden fijo y después de cada uno de los primeros $j-1$ bloques ponemos una suelta $h$. En $h=1$ solo hay $j-1$ sueltas. Dentro de los bloques, cuando haya que abrirlos, leemos los índices en orden creciente.

- Dentro de una clase, al pasar a la copia siguiente se introduce una suelta de índice $h$. Los cortes viejos se mantienen o se trasladan en el peso de $x_h$.
- Para pasar de la última copia de $h$ a la primera de $h+1$, antes tenemos $m$ bloques intercalados con $m-1$ sueltas. Después tenemos $m$ bloques, cada uno con los índices $1,\ldots,h$. Los cortes que seguían a una suelta siguen al bloque correspondiente, con igual suma. Los cortes al final de un bloque viejo se sirven por el final del correspondiente nuevo, con una aparición más del índice $h$. Para $h=1$ los $m-1$ individuales pasan a $m$ individuales y basta mantener los cortes.
- Al salir de la última clase abrimos todos los bloques y añadimos al final la copia que aún no era letra, la última de la clase $t$. Quedan $m$ repeticiones de $x_1,\ldots,x_t$ como letras sueltas. Todos los cortes viejos están presentes.

Estas cuentas se hacen con multiplicidades de índices. No importa cuál de las copias de cada clase está en cada bloque. Todas las disposiciones se realizan con rectas reales.

## 4. Unión de las piezas y pasos originales

Cada pieza que se agrega deja todas las anteriores como sueltas. En efecto, entre copias de distintas piezas solo hay pares. En la palabra de cada centro anteponemos las salidas abiertas de las piezas ya completadas. Esto mantiene los cortes en las piezas anteriores y añade una suma fija a todos los cortes de la pieza en curso. En la primera palabra de la pieza siguiente, la salida de la pieza anterior es la del último paso de §3. En cada pieza la salida abierta tiene una repetición final de $x_1,\ldots,x_t$.

Para cada recta $L$ elegimos una pieza de longitud máxima $t_*$ entre las que tiene. Tras ella insertamos, como puntos libres, una copia de cada índice $x_{t_*+1},\ldots,x_{k-1}$ en ese orden. Si no hay piezas, ponemos $t_*=0$ e insertamos toda la lista con copias libres. Así, la **última** repetición de la pieza elegida, seguida por las copias libres, proporciona la lista íntegra de $L$. Insertamos las piezas de una misma recta juntas, con la elegida al final, y las copias libres inmediatamente después. Se obtiene una secuencia inicial de todas las copias con una lista consecutiva por cada recta original. Pueden quedar letras adicionales entre las listas. Permanecerán en posiciones fijas y sueltas en todas las palabras de centro original, aunque cambie la identidad física de una copia. En el primer centro original no hay ninguna petición y usamos la salida abierta de todas las piezas y copias libres.

Ahora aplicamos el argumento de Ampliación real, §3. Para claridad, en el centro original $i$ añadimos a la secuencia inicial las posiciones $1,\ldots,i-1$ al final. Si $i\le\max L$, agrupamos en la lista marcada de $L$ los primeros $|L_{<i}|$ índices. Un segmento de tamaño al menos dos se realiza con los originales si $i\in L$, y con las copias de la petición en otro caso. Cada original exigido lo es una sola vez por unicidad de la recta por ese punto e $i$. En un mismo centro se usa a lo sumo una petición de cada pieza. Así, aunque una copia se use en peticiones de centros distintos, no se exige dos veces en la misma palabra.

Las posiciones restantes se llenan por índice. Hay tantas posiciones de cada índice como letras de ese índice y todas las letras restantes son sueltas. Cuando $i>\max L$ la lista de $L$ queda abierta. Al pasar de $i$ a $i+1$ solo desaparecen cortes en las listas que alargan su segmento agrupado en la posición de $i$. El nuevo final del segmento sirve al corte perdido, con una copia más de $i$ en la suma formal. Todos los demás cortes persisten. Las letras adicionales entre listas nunca se agrupan. Esto prueba la pila descrita. Se detiene el borrado cuando queda una recta.

## 5. Número de puntos nuevos

Para $L$ y $t$ con $f_t>0$, sea $m_t$ la cantidad de copias por cada índice usado en las piezas de esa longitud. Si $f_t\le2t$, vale $m_t=f_t\le\sqrt{2t f_t}$. En el otro caso,

$$
 m_t^2\le4\max(t^2,f_t)\le 2t f_t,
$$

porque $f_t>2t$ y $t\ge2$. Tomamos $m_t=0$ cuando $f_t=0$. La cuenta total para $L$, incluidas las copias libres, es a lo sumo

$$
 \begin{aligned}
 k-1+\sum_{t=2}^{k-1} t m_t
 &\le k-1+\sqrt{2\left(\sum_{t=2}^{k-1}t^3\right)\left(\sum_{t=2}^{k-1} f_t\right)}\\
 &\le k-1+k(k-1)\sqrt{n/2}
 \le k(k-1)\sqrt n.
 \end{aligned}
$$

Usamos Cauchy–Schwarz y $\sum_{t=1}^{k-1}t^3=k^2(k-1)^2/4$. La última desigualdad se sigue de $1/(k\sqrt n)+1/\sqrt2\le1$ para $k,n\ge3$. Sumamos sobre $L$ y usamos $\sum_L k(k-1)\le n(n-1)$. Queda demostrado el teorema. $\square$

## 6. Revisión

La [revisión independiente por IA](REVISION_TD_AMPLIACION.md) comprobó incidencias, arranque por piezas, salida abierta, empalme con los originales y cota. La prueba no requiere enumeraciones.

**Continuación.** [Hasta cuatro puntos](CUATRO_AMPLIACION.md) da una cota explícita cuadrática para ese máximo. [Capas de rectas](AMPLIACION_NUEVE_CUARTOS.md) reduce la cota general a $O(n^{9/4}/\sqrt{\log n})$ y da orden cuadrático para toda longitud máxima fija.
