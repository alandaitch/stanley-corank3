# Insertar los pivotes entre parejas que cambian de compañeros

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado para ternas cíclicas

Sea $N$ simple de rango tres con rectas de hasta tres puntos y pesos enteros positivos. Sean tres clases disjuntas de puntos
$$
 P=\{p_1,\ldots,p_t\},\qquad X=\{x_1,\ldots,x_t\},\qquad Y=\{y_1,\ldots,y_t\},\qquad t\ge2.
$$
Las únicas ternas son las del cuadrado latino cíclico
$$
 p_i\,x_j\,y_{i+j-1}\qquad(1\le i,j\le t),
$$
donde los índices de $Y$ se leen módulo $t$ entre 1 y $t$. Se permiten otros puntos sin ternas. Denotamos el peso por $a$ y escribimos $v_j=a_{y_j}$.

**Teorema.** Supongamos que los índices se pueden elegir de modo que
$$
 v_1\ge v_2\ge\ldots\ge v_t,\qquad
 a_{p_{i+1}}\ge\max(v_i-v_t,v_1-v_i)\quad(1\le i<t).
 \tag{1}
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

Basta imponer a los pivotes $p_2,\ldots,p_t$ la cota común $v_1-v_t$. Los pesos de $X$ y el de $p_1$ son libres. Los demás pivotes no tienen que ser máximos al borrarlos ni formar una lista decreciente.

La construcción sirve con $t^2$ ternas. Pueden estar cambiando todas las parejas en cada paso. Por ejemplo, si todos los pesos valen diez, hay $t$ parejas de peso veinte en cada piso de pivote en $P$. Aun en el grafo de dos pisos contiguos esas parejas forman un ciclo que recorre $X\cup Y$. Por tanto no hay cota sobre la cantidad de parejas pesadas de una misma componente. La prueba es a mano.

En §4 damos aplicaciones a cuadrados latinos arbitrarios y a sistemas parciales de ternas con una clase uniforme.

## 2. Comparar listas con una sola inversión de signo

En esta sección podemos tener un conjunto cualquiera $P=\{p_1,\ldots,p_s\}$, $s\ge1$. Ponemos $U=E(N)\setminus P$, con $|U|\ge3$. Suponemos que cada terna contiene exactamente un punto de $P$. En particular, $U$ tiene rango tres y al acabar con $P$ solo quedan rectas de dos puntos.

Borramos primero $p_1,\ldots,p_s$, en ese orden. El piso $i$ tiene espesor $a_{p_i}$. La contracción real da una parte por cada pareja de $U$ que forma una terna con $p_i$. Las demás letras de $U$ y los futuros pivotes de $P$ dan partes individuales. Dentro de $U$ esas parejas son disjuntas. Las partes del piso se ordenan y cada corte propio de la lista de masas da un rectángulo de la escalera usual. Por [DOS_RAYOS](DOS_RAYOS.md), §2, en el paso de $i$ a $i+1$ pedimos para cada corte nuevo $l$ un corte anterior en $[l,l+b]$, con $b=a_{p_{i+1}}$. Esta ventana es válida con cualquier orden de los pivotes.

**Lema.** Para cada $i$ ordenemos primero las partes de $U$ sin los pivotes futuros. Podemos insertar ceros hasta obtener una longitud común $h$. Sea $A_{i,j}$ la suma de los primeros $j$ términos, $0\le j\le h$. En cada paso $i<s$ pongamos
$$
 \delta_j=A_{i+1,j}-A_{i,j}.
$$
Supongamos que se puede elegir $c_i$ entre cero y $h$ con
$$
 \begin{aligned}
 -b\le\delta_j\le0 &&(0\le j<c_i),\\
 0\le\delta_j\le b &&(c_i\le j\le h).
 \end{aligned} \tag{2}
$$
Entonces se obtiene una pila real anidada. También se admite para cada fila la elección de ceros en posiciones distintas. Las listas elegidas para una misma fila se mantienen en sus dos comparaciones.

**Prueba.** Los espacios de inserción se numeran por la cantidad de términos de $U$ que los preceden, incluidos los ceros. Colocamos el pivote $p_{i+1}$ en el espacio $c_i$ de todas las filas en las que todavía aparece. Si varios pivotes tienen el mismo espacio, los ordenamos por índice creciente. Omitimos los ceros al trazar las escaleras.

En el paso $i$ desaparece el pivote de peso $b$. En cada espacio $j<c_i$ el cambio de la suma hasta ese lugar es $\delta_j$. En los espacios posteriores al suyo el cambio es $\delta_j-b$. En el propio espacio $c_i$ comparamos el comienzo de la lista de pivotes que siguen presentes con el lugar inmediatamente posterior al pivote eliminado. También allí el cambio es $\delta_{c_i}-b$. Es precisamente en esa posición donde se usa que el pivote borrado iba antes que los demás de su espacio. Dentro de cada lista de pivotes conservados el cambio sigue siendo el mismo.

Esto da un corte anterior para cada corte nuevo. En efecto los cortes se dan entre términos de $U$, a un lado de un grupo de pivotes o dentro de él. El inicio del espacio $c_i$ nuevo puede usar el corte posterior al pivote eliminado, aunque no queden más pivotes en ese espacio. Las posiciones auxiliares que coinciden por los ceros dan la misma coordenada de corte. Por (2) el cambio de todas las coordenadas comparadas pertenece a $[-b,0]$. Un corte propio nuevo no puede elegir un extremo exterior anterior, pues $0<l\le l+b$ y $l+b$ es menor que la masa total anterior.

En el último piso con pivote en $P$ quedan solo las partes de $U$. A continuación borramos una letra de peso máximo $b$ en $U$. Se abren las parejas en el orden previo y se omite esa letra. Hasta donde estaba, un corte dentro de una pareja alcanza el final de la pareja porque la otra letra pesa a lo sumo $b$. Tras omitir la letra se usa la verificación reflejada desde la derecha. En detalle, si un corte entre letras corresponde en la lista anterior a la coordenada $l+b$ y divide una pareja después de una letra de peso $u$, el inicio de la pareja está en $l+b-u\in[l,l+b]$. Si el corte corresponde a un extremo de parte ya sirve ese extremo. Para el corte donde se omitió la letra se puede usar la posición inmediatamente anterior a ella o la inmediatamente posterior, pues no pueden ser ambas interiores de parejas. Así se cubre el paso aunque los pesos de $X$ o de otras letras superen a todos los de $P$.

El resto de los pisos tiene solo partes individuales. Se conserva el orden omitiendo la letra borrada cada vez, hasta quedar en rango dos. Las ventanas dan el anidamiento. La serie resulta del borrado y contracción y las esquinas máximas alcanzan la masa original menos tres. Esto demuestra el lema. $\square$

## 3. Aplicación al cuadrado cíclico

En la fila $i$ tomamos las parejas en el orden de $x_1,\ldots,x_t$. Cualquier letra adicional de $U$ sin ternas va al final en un orden fijo. Para $0\le j\le t$ se tiene por cancelación
$$
 \delta_j=\sum_{k=1}^{j}(v_{i+k}-v_{i+k-1})=v_{i+j}-v_i .
$$
Los pesos de $X$ desaparecen al restar las sumas. Para $j\ge t$ el cambio es cero. Antes de que los índices vuelvan al comienzo de $Y$ se obtiene $\delta_j\le0$. Desde la vuelta se obtiene $\delta_j\ge0$. Así sirve
$$
 c_i=t-i+1 .
$$
Por (1), $|\delta_j|\le b$ para todos los prefijos. El lema da el teorema. $\square$

Por ejemplo, con $t=4$, pesos de $Y$ iguales a $11,10,8,6$ y el paso de la fila 2 a la 3, las masas acumuladas cambian en $0,-2,-4,1,0$ para los cinco espacios. Insertamos $p_3$ tras la tercera pareja. Basta $a_{p_3}\ge4$, aunque los pesos de $X$ sean mayores.

## 4. Otras geometrías

### 4.1. Todos los cuadrados latinos con una clase uniforme

En el marco de §2 supongamos que $U$ consta de dos conjuntos $X,Y$ del mismo tamaño $t\ge2$, y eventualmente letras sin ternas. Supongamos que en cada piso de pivote en $P$ las ternas dan un emparejamiento perfecto entre $X$ e $Y$. Basta que el peso sea constante en $Y$. No hay restricción sobre los pesos de $X$ ni sobre los de $P$.

En efecto, se mantiene el orden de $X$. Cada pareja tiene siempre el peso de su miembro de $X$ más el peso común, con cualquier compañero en las distintas filas. Los cambios de sumas acumuladas son cero. Sirve el lema de §2 con $c_i=h$ en cada paso. Esto incluye todo cuadrado latino, usando sus filas para $P$, sus columnas para $X$ y sus símbolos para $Y$. También sirve con un subconjunto de las filas.

### 4.2. Emparejamientos parciales

En el mismo marco permitimos que las parejas entre $X$ e $Y$ formen un emparejamiento parcial distinto para cada pivote. Supongamos $|Y|\ge|X|$ y que todos los miembros de $Y$ pesan $w$. Los pesos de $X$ son libres. Además de las cotas de cardinalidad de §2, pedimos que si $x\in X$ tiene pareja en la fila $i$ y queda individual en la siguiente, entonces
$$
 a_{p_{i+1}}\ge\min(a_x,w).
 \tag{3}
$$
Basta en particular que los pivotes posteriores al primero pesen al menos $w$.

Para cada $x\in X$ reservamos un intervalo de masa $a_x+w$, en orden fijo. Si $x$ tiene pareja se usa la parte fusionada. Si no, se reparte el intervalo en la parte de $x$ y una individual de $Y$, usando una letra distinta por intervalo. Alcanza la cantidad de individuales de $Y$ porque cada pareja usa una letra de cada conjunto. Colocamos después las demás letras de $Y$, las letras sin ternas y, al final, los pivotes futuros por índice creciente.

Los extremos de cada intervalo se conservan. Cuando se abre una parte ponemos la menor de las dos masas al final. Por (3) el nuevo corte interior alcanza el extremo anterior del intervalo dentro de la ventana. Si sigue abierta se mantiene el mismo orden. Cuando se cierra solo se quita un corte. En la parte final los cortes entre los pivotes futuros se verifican omitiendo el primero. Para el paso de salida hacia $U$ y el resto usamos la última parte de §2. Esto prueba también esta variante. $\square$

## 5. Límite

Fijar el mismo lugar de inserción para todos los pivotes puede perder la ventana. Con los pesos del ejemplo de §3, tomemos $a_{p_3}=4$ y $a_{p_4}=4$ y pongamos los pivotes al final. Supongamos que todos los pesos de $X$ son cien y no hay otras letras. La tercera suma de parejas de la fila 2 es $324$ y la de la fila 3 es $325$. La ventana $[325,329]$ no contiene corte anterior porque el siguiente tras $324$ está a distancia mayor que cien.

La regla tampoco afirma que (2) sea necesaria. En un emparejamiento arbitrario puede haber varios cambios de signo en los prefijos de una misma transición. La prueba cíclica aprovecha que hay una sola vuelta en la comparación.

[Revisión independiente](REVISION_ROTACION_CUADRADOS.md).
