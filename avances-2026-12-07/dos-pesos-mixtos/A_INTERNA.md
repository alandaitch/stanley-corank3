# Rectas internas entre los puntos exteriores de dos colores

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Sea $N$ simple de rango tres sobre la unión disjunta de $Q=B\cup C$ y un conjunto $A$ de centros. Las clases $B,C$ son no vacías y tienen pesos respectivos $\beta\ge\gamma$. Todos los pesos son enteros positivos.

- En $Q$ las rectas de cuatro o más puntos están contenidas en $C$.
- Toda recta de tres o más puntos que toque $A$ y $Q$ es una terna con un solo centro.
- Hay una partición de $A$ en grupos no vacíos. Toda recta de tres o más puntos contenida en $A$ está en un grupo.

Para $a\in A$ escribimos $w_a$ para su peso y $s_a$ para la cantidad de ternas $aBC$.

**Teorema.** Supongamos $w_a\ge\beta$ en todos los centros. En cada grupo basta una de estas dos condiciones.

1. El grupo tiene rango a lo sumo dos, con pesos propios arbitrarios dentro de la cota.
2. Los puntos del grupo tienen peso común, con geometría interna arbitraria.

Entonces el vector $h$ del dual de la expansión de $N$ es una O-sucesión pura.

En particular basta que las rectas de tres o más puntos interiores a $A$ sean disjuntas dos a dos. Se agrupa por cada recta de tres o más puntos y se dejan aparte los centros restantes.

**Una recta y un peso libre.** Si todos los centros están en una recta se puede exceptuar de la cota a un centro $f$ cuando $s_f$ sea el mínimo o el máximo entre los $s_a$. Se admiten empates. También vale si los centros distintos de $f$ están en una recta y $f$ está fuera de ella, con la misma condición sobre $s_f$.

[Centros alternados, §3](CENTROS_ALTERNADOS.md) usa dos listas de centros a los lados de un núcleo. [Exteriores con pesos propios](EXTERIORES_PESOS.md) construye sobre dos colores una familia de palabras $P_s$ y una entrada simultánea. Aquí reemplazamos una parte de una lista por una composición para la geometría interna del grupo activo. La separación de las series de composiciones está en [Pila arcoíris, §2](PILA_ARCOIRIS.md) y [Cuatro colores con geometrías internas, §4](CUATRO_COLORES_INTERNAS.md). La comparación por soportes al cambiar rectas internas se usa en [Extensión de centros, §2](EXTENSION_CENTROS.md). Para un solo grupo de peso común ya vale [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md).

Si $A$ está vacío basta la construcción de la base de Exteriores con pesos propios. En adelante suponemos $A$ no vacío.

## 2. Criterio con orden prescrito

Para una composición $V$ de masa $d$, sus cortes son las sumas parciales incluidos $0,d$. Su escalera es la unión de los rectángulos enteros $[0,l)\times[0,d-l)$ para sus cortes $l$. Escribimos $J(V)$ para la serie por grado de la escalera en la variable $t$. Admitimos la composición vacía de masa cero. Escribimos $[m]=1+t+\cdots+t^{m-1}$ para $m>0$ y $[0]=0$.

Sea $H_G$ la serie del vector $h$ del dual de la expansión de la restricción a un grupo $G$ si tiene rango tres. Para rango menor ponemos $H_G=0$, pues no hay soportes de rango tres.

Ordenemos los grupos y, dentro de cada uno, sus centros. La concatenación da el orden de inserción después de $Q$. Pedimos $w_a\ge\beta$ salvo para el último centro global, de peso libre. A cada grupo le asignamos uno de dos lados.

- En un grupo izquierdo, después de cada centro $a$ que tenga sucesor global $a'$ pedimos $s_{a'}\ge s_a$.
- En un grupo derecho pedimos $s_{a'}\le s_a$.

Esto incluye el paso de un grupo al siguiente. La igualdad permite cualquiera de los dos lados.

Para un grupo $G$ de masa $D_G$ y $a\in G$ sea $d_a$ la masa de sus predecesores dentro del grupo. Pedimos una composición $V_a$ de masa $d_a$ por centro, con las propiedades siguientes.

1. Si $a'$ sigue a $a$ en su grupo, cada corte $l$ de $V_a$ tiene en $V_{a'}$ un corte en $[l,l+w_a]$.
2. Si $a$ termina su grupo y sigue otro grupo, se pide la misma ventana desde $V_a$ hasta una lista $U_G$ de los pesos individuales de todo $G$, en algún orden. En el último grupo no se pide esta salida.
3. Se cumple la identidad
$$
 \sum_{a\in G}t^{D_G-d_a-w_a}[w_a]J(V_a)=H_G. \tag{1}
$$

**Proposición.** Con los supuestos geométricos de §1, todo orden y composiciones que satisfagan este criterio dan la conclusión del teorema.

## 3. Las ventanas y la pureza

Partimos de las filas de $B$ que reciben la base de $C$ en [Exteriores con pesos propios, §§4 y 5](EXTERIORES_PESOS.md). En la fila de $a$ tomamos en el núcleo $P_{s_a}$ sobre $B,C$, abriendo las parejas puras sobrantes según las ternas de $a$ con dos puntos de $Q$. Esas ternas dan un emparejamiento por la hipótesis sobre rectas mixtas. La entrada a la primera de estas filas está garantizada por el lema de aquella nota. La primera composición interna tiene masa cero.

A ambos lados del núcleo se mantienen listas de los grupos terminados, cada uno con sus pesos individuales en el orden de $U_G$. En la fila de $a$ se intercala $V_a$ inmediatamente junto al núcleo del lado asignado al grupo activo. Al cambiar de grupo se deja $U_G$ en el lugar de la composición saliente. La composición del grupo entrante todavía es vacía.

Sea $a'$ el sucesor global de $a$. Si el grupo activo es izquierdo, la porción izquierda crece en $w_a$ y el núcleo se desplaza en esa cantidad. Por $s_{a'}\ge s_a$ los cortes del núcleo tienen testigos de diferencia local entre $-\beta$ y cero. Si el grupo es derecho, el núcleo no se desplaza y por $s_{a'}\le s_a$ se usan diferencias locales entre cero y $\beta$. Para $s_{a'}=s_a$ valen ambos signos, incluso con distintas aperturas de puras, por [Exteriores con pesos propios, §3](EXTERIORES_PESOS.md). En los dos casos se obtiene la ventana global $[0,w_a]$ de diferencias.

El comienzo de $V_a$ queda fijo en la comparación, ya que el núcleo tiene masa constante. Dentro de la composición se aplica la condición 1 o 2 de §2. Los grupos ya terminados a la izquierda conservan sus cortes. Los de la derecha los aumentan en $w_a$. Esto cubre también las fronteras entre partes y el paso en que los grupos saliente y entrante tienen lados distintos. Ningún tamaño de parte interna está limitado por el ancho de la ventana.

Recordamos el pegado de [Pares saturados por dobles, §2](PARES_SATURADOS_POR_DOBLES.md). Si la masa previa es $d$ y el centro pesa $w$, se traslada en $w$ por el eje $x$ el ideal acumulado y se agrega en $0\le x<w$ la losa con la escalera de la fila. Las ventanas dan la inclusión de la proyección anterior en la escalera, pues un corte $l$ con testigo $l'\in[l,l+w]$ da $d-l\le d+w-l'$. La unión es un ideal. Todo maximal en la parte trasladada viene de un maximal previo y gana $w$ en grado. En la losa, en coordenadas $(x,z,y)$, solo puede ser maximal una esquina $(w-1,l-1,d-l-1)$ para un corte propio $l$, de grado $d+w-3$. Esto incluye la última fila, sin pedir otra ventana.

Una composición de una parte tiene escalera vacía. Al concatenarla con el núcleo sus fronteras siguen siendo cortes y pueden dar esquinas de la losa. Conservamos por tanto todas las filas internas hasta la última de cada grupo, incluso en rango inferior a tres. Si la restricción a $Q$ tiene rango menor que tres se inicia esta etapa con ideal vacío, como en [Extremos](EXTREMOS_TIPOS.md).

## 4. La serie

Sea $D$ la masa de todos los puntos. Deshagamos en cada grupo todas sus rectas de tres o más puntos, sustituyéndolas por pares. El espacio resultante $N_0$ sigue siendo simple de rango tres. Cada par pertenece a una sola recta y toda base anterior sigue siendo base. El único cambio en los soportes de rango tres se da en los contenidos por entero en un grupo. En efecto, toda recta modificada estaba dentro de un grupo y las demás se conservan.

Sea $H_G^0$ la serie análoga a $H_G$ para $N_0$. Por la [fórmula por soportes](SERIE.md), al comparar las series de rango tres de ambas expansiones se obtiene
$$
 H_N-H_{N_0}=\sum_G t^{D-D_G}(H_G-H_G^0). \tag{2}
$$
En cada sumando los puntos omitidos fuera de $G$ aportan exactamente el desplazamiento $D-D_G$. Con menos de tres puntos en $G$ ambas series locales son cero.

Comparamos con la construcción para $N_0$ que deja todos los centros anteriores sueltos. Dentro del grupo activo usamos la sublista $V_a^0$ de los pesos anteriores a $a$, en el orden inducido por $U_G$. Si no se pide $U_G$ elegimos un orden cualquiera. En cada paso basta insertar una suelta de peso $w_a$ en esa lista. Sus cortes se desplazan en cero o $w_a$. La inserción puede hacerse dentro de la lista en vez de junto al núcleo porque este sigue recibiendo el mismo desplazamiento. El recuento de [Exteriores con pesos propios](EXTERIORES_PESOS.md) da $H_{N_0}$, independientemente del orden de las sueltas. Además (1) vale para $V_a^0,H_G^0$ por la pila con todos los puntos de $G$ en posición genérica. Equivale a contar cada soporte de al menos tres puntos de $G$ por su último centro, pues en los anteriores debe tocar por lo menos dos puntos distintos.

Para dos composiciones $U,V$ de masas $u,v$ vale
$$
 J(UV)=[u][v]+t^vJ(U)+t^uJ(V).
$$
La parte de abscisa menor que $u$ contiene un rectángulo de altura $v$ y la escalera de $U$ desplazada en esa altura. El resto es la escalera de $V$ desplazada en $u$. Así, sustituir una sublista por otra de igual masa cambia la serie de la escalera total en la diferencia de las series locales multiplicada por $t$ elevado a la masa exterior a la sublista.

En una fila de $a\in G$, sea $e_a$ la masa de los puntos anteriores ajenos a $G$. Al sustituir $V_a^0$ por $V_a$ se gana, con signo, la contribución final
$$
 t^{D-e_a-d_a-w_a}[w_a]\,t^{e_a}
 \big(J(V_a)-J(V_a^0)\big).
$$
El primer exponente suma los espesores de todas las losas posteriores. Sumando por grupo, la identidad (1) da precisamente (2). Esto demuestra la proposición.

## 5. Grupos colineales o de peso común

Si $G$ tiene rango a lo sumo dos, en la primera fila interna usamos la composición vacía y después una sola parte de masa $d_a$. Las escaleras son vacías y (1) vale. Los dos cortes extremos pasan a los dos extremos siguientes, con desplazamientos cero y $w_a$. Al terminar el grupo sirven también los extremos de cualquier $U_G$. Esto vale para todo orden y todos los pesos del grupo.

Para un grupo de peso común $w$ y rango tres usamos las composiciones de [D′, §§4 y 6.1](../../continuacion-2026-11-27/informe.md), en sentido de inserción y dilatadas por $w$. En el orden de borrado sus masas son $|G|-1,\ldots,0$ antes de dilatar, completando con una sola parte cada masa positiva posterior a la caída de rango y con la composición vacía en masa cero. Estas filas adicionales tienen serie cero y en el sentido de inserción solo piden pasar los extremos. La regla de cortes de D′ da la ventana de ancho $w$ al invertir el recorrido y dilatar. La dilatación multiplica la serie unitaria evaluada en $t^w$ por $[w]^3$, lo que da (1). El orden de los nombres no importa porque el peso es común. La salida a $U_G$ es posible, ya que sus cortes son todos los múltiplos de $w$ de cero a $D_G$.

Resta ordenar los grupos. Alternamos dos elecciones mientras haya grupos sin usar.

1. Elegimos entre los disponibles un grupo con el menor valor de $\max_{a\in G}s_a$. Lo ponemos a la izquierda, ordenado por $s_a$ no decreciente.
2. Si queda alguno, elegimos entre los disponibles uno con el mayor valor de $\min_{a\in G}s_a$. Lo ponemos a la derecha, ordenado por $s_a$ no creciente.

Al salir de un grupo izquierdo alcanzamos su máximo y el siguiente grupo empieza por un máximo al menos igual. Al salir de uno derecho alcanzamos su mínimo y el siguiente empieza por un mínimo a lo sumo igual. Las comparaciones siguen siendo válidas porque el grupo siguiente estaba disponible al elegir el actual. Se satisfacen las condiciones de §2 y queda probado el teorema.

Por último, si todos los centros están en una recta y $s_f$ es máximo, usamos un solo grupo izquierdo, con $f$ último entre los empates. Si es mínimo se usa un solo grupo derecho. Si $f$ es exterior a la recta de los demás, se lo toma como grupo unitario final. Los demás forman un único grupo izquierdo cuando $s_f$ es máximo y derecho si es mínimo. La salida en pesos individuales se verificó para todo grupo colineal. En ninguna de las variantes se usa $w_f$ para una transición. $\square$

[Revisión independiente](REVISION_A_INTERNA.md).
