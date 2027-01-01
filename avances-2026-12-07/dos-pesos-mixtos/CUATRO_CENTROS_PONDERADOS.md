# Cuatro centros en dos ejes con un núcleo uniforme ponderado

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $Q$ un núcleo uniforme de rango tres, de masa $D$. Todos los pesos son enteros positivos arbitrarios. Fuera de $Q$ hay cuatro centros $X,X',Y,Y'$. Las únicas rectas de al menos tres puntos son ternas con un centro y dos puntos de $Q$. Por cada centro tenemos un emparejamiento sobre $Q$, posiblemente parcial. Denotamos por $M,M',N,N'$ los de $X,X',Y,Y'$, respectivamente. Una lista de un emparejamiento reúne cada pareja en una parte con la suma de los pesos y conserva las letras sueltas. Para una lista de masa $L$ usamos la escalera $E$ de sus rectángulos de anchuras $(t,L-t)$, donde $t$ recorre los cortes. También contamos los extremos cero y $L$.

Sea $p$ un punto de peso máximo $B$ en $Q$. Escribimos $w_j$ para el peso del punto $j$ y
$$
 \lambda=\max_{\{i,j\}\in M}\min(w_i,w_j),
$$
con valor cero para el emparejamiento vacío.

**Criterio.** Supongamos que se pueden ordenar las cuatro listas con estas condiciones.

- La lista de $M$ termina con la parte de $p$. La de $N$ también. La primera parte de $N$ contiene algún punto $q$ de peso al menos $\lambda$.
- Cada corte $l$ de $M$ tiene un corte de $M'$ en $[l,l+w_X]$. Cada corte $l$ de $N$ tiene un corte de $N'$ en $[l,l+w_Y]$.

Entonces la serie del dual de la expansión se realiza por un ideal puro en tres variables. No se imponen cotas sobre $w_{X'},w_{Y'}$.

**Teorema.** En particular, basta que $w_X,w_Y\ge B$ y que haya un punto $q$ de peso al menos $\lambda$ suelto en $N$ y en distinta componente de $p$ en la unión de $N,N'$. Por ejemplo, sirve un segundo punto de mayor peso en esa situación. En §4 se dan otras condiciones y se puede rebajar el requisito de pesos. El teorema de §4.1 cubre en particular cuatro emparejamientos perfectos con cotas de pesos y sin condición de componentes. Los cuatro centros se pueden asignar libremente a los cuatro papeles.

El [teorema de tres emparejamientos](TRES_EMPAREJAMIENTOS.md) admite tres centros sin restricción de pesos. Aquí usamos dos caras y cada una debe seguir admitiendo un nuevo emparejamiento.

## 2. Dos órdenes prescritos

Tomamos las listas $M,N$ del criterio. Como $|Q|\ge3$ hay al menos dos partes en cada una. En particular $p\ne q$. Vamos a realizar el núcleo con las proyecciones
$$
 \operatorname{pr}_{zy}G_Q\subseteq E(M),\qquad
 \operatorname{pr}_{xz}G_Q\subseteq E(N).
 \tag{1}
$$

En el eje $x$ borramos los puntos de $Q$ en el orden de las partes de $N$, abriendo las parejas. Se empieza en $q$ y se termina en $p$. Se detiene el borrado cuando solo quedan dos puntos. El espesor de un piso es el peso del punto borrado. Las escaleras en $(z,y)$ se forman con los pesos individuales de los puntos que quedan al terminar cada borrado.

Elegimos su orden como sigue. Abrimos las parejas de $M$ y suprimimos $q$. Antes de la parte de $q$ ponemos la letra menor de cada pareja al final. Después de la parte de $q$ la ponemos al comienzo. La letra $p$ queda al final de toda la palabra, eligiendo los empates en ese sentido. Si la pareja es $p,q$, queda allí solo $p$. Esta es la lista del primer piso. Para los pisos posteriores se elimina de la palabra el punto que se borra, donde esté.

Cada corte del primer piso tiene un corte de $M$ a distancia entre cero y $w_q$ hacia adelante. En una frontera de grupos el aumento es cero o $w_q$, según si ya se suprimió $q$. En una pareja anterior basta su extremo final porque se adelanta el peso menor, a lo sumo $\lambda$. En una pareja posterior basta su comienzo original. El aumento es $w_q$ menos el peso menor. La parte de $q$ no tiene corte interno después de la supresión. Así se obtiene la primera inclusión de (1).

La pila es una pila real del uniforme. En efecto, cada borrado deja como contracción todas las letras individuales. En cada paso un corte de la palabra nueva se encontraba en la anterior sin cambio o aumentado en el peso borrado. Esto prueba el anidamiento. La serie resulta por borrado y contracción. Las esquinas de los pisos en el extremo de su espesor tienen grado $D-3$.

Sea $s$ la masa borrada hasta un piso inclusive. Se tiene $x<s$ y $z<D-s-B$ porque la última letra sigue siendo $p$. El orden de borrado da un corte de $N$ en $[s,s+B]$, completando la pareja en curso si hace falta. Así ese piso cabe en $E(N)$ en $(x,z)$. Se obtiene la segunda inclusión de (1).

## 3. Las cuatro inserciones

Usamos la regla de una inserción. Si un punto de peso $a$ tiene al contraerlo la lista de grupos $P$ sobre los puntos anteriores, tomamos la losa de espesor $a$ con escalera $E(P)$ y trasladamos el ideal anterior en $a$ por el eje de la losa. Basta que su proyección esté contenida en $E(P)$. La fórmula por soportes es $[a]H_{E(P)}+t^a H_{\rm anterior}$ y las esquinas al final del espesor tienen el grado correcto. Véase la [pila de contracciones](../../RESULTADO.md).

Insertamos $X$ y después $X'$ en $x$. Sus listas en $(z,y)$ son
$$
 M,\qquad (M',w_X).
$$
En efecto, el centro anterior es un punto suelto al contraer el nuevo. Para la primera inserción sirve (1) y para la segunda la ventana del criterio.

Ahora insertamos $Y$ y después $Y'$ en $y$. Sus listas en $(x,z)$ son
$$
 (w_{X'},w_X,N),\qquad (w_{X'},w_X,N',w_Y).
$$
En la región $x<w_{X'}$ del ideal ya construido se tiene $z<D+w_X$, por la masa total de la lista de $X'$. En $w_{X'}\le x<w_{X'}+w_X$ se tiene $z<D$ por la lista de $X$. Las dos regiones caben bajo los dos primeros cortes de la lista de $Y$. En lo restante se usa (1) con el traslado de $Q$ en $x$. Esto autoriza la inserción de $Y$. Para la de $Y'$ el prefijo común de dos letras conserva los cortes. A continuación basta la segunda ventana del criterio. Terminan las cuatro inserciones.

## 4. Órdenes por componentes

Damos una regla suficiente para las dos ventanas del criterio. Trabajamos con el par $M,M'$ o $N,N'$ y le decimos primer color al primero del par. Completamos cada componente de su unión hasta un ciclo par alternante. En un camino con una cantidad impar de vértices agregamos una letra de peso cero para unir los extremos. Si la cantidad es par, se agregan dos letras de peso cero, una en cada extremo, y se las une por la arista del color que les falta. Un vértice aislado se completa con una letra nula y una arista por color. Todos los agregados se eliminan al final. No se fusionan dos letras reales que no estuvieran emparejadas en su color.

En la componente que contiene a $p$ elegimos el recorrido $v_1,\ldots,v_{2h}=p$ con las parejas del primer color
$$
 (v_1,v_2), (v_3,v_4),\ldots,(v_{2h-1},v_{2h}).
$$
Para el segundo color usamos
$$
 (v_{2h},v_1), (v_2,v_3),\ldots,(v_{2h-2},v_{2h-1}).
$$
Tras $j$ parejas, la segunda suma menos la primera es $w_p-w_{v_{2j}}$, entre cero y $B$. En otras componentes vale la misma regla terminando en un máximo local.

También podemos iniciar un ciclo en una letra $v_1$ de peso mínimo y recorrer primero una arista del primer color. Conservamos el orden de las parejas del primer color y en el segundo usamos
$$
 (v_2,v_3),\ldots,(v_{2h-2},v_{2h-1}), (v_{2h},v_1).
$$
El adelanto tras $j<h$ parejas es $w_{v_{2j+1}}-w_{v_1}$ y al final es cero. Esto da otra vez la ventana. En particular, si $q$ es suelto en el primer color, la letra nula que se le agregó en ese color permite poner $q$ primero. Si su componente no contiene a $p$, ponemos esa componente al principio y la de $p$ al final. Para el par $M,M'$ solo necesitamos la de $p$ al final.

En cada componente las dos sumas totales coinciden. Al concatenar y suprimir las letras nulas se conservan todos los valores de cortes distintos. Con $w_X,w_Y\ge B$ queda probado el teorema.

**Variantes.** Alcanza que las primeras parejas obtenidas para el par $N,N'$ por alguna de estas reglas dejen, tras la supresión de letras nulas, una primera parte de $N$ con una letra de peso al menos $\lambda$. Puede ocurrir incluso con una sola componente. Si $M$ es vacío o cada pareja de $M$ toca un punto de peso mínimo del núcleo, el requisito se cumple automáticamente. En ambas ventanas basta que el peso del centro correspondiente alcance la mayor diferencia de pesos dentro de una misma componente completada. En particular, para emparejamientos perfectos no se agregan letras nulas y basta la diferencia entre el peso mayor y el menor del núcleo. En estas variantes sigue siendo necesario terminar ambos primeros colores en la parte de $p$.

### 4.1. Igual número de parejas

**Teorema.** Supongamos que $N$ y $N'$ tienen la misma cantidad de parejas. Elegimos sus nombres para que la mayor parte de $N$ no supere la mayor de $N'$. Sea $H$ el máximo de todos los pesos de partes en ambas listas menos el mínimo de todos esos pesos. Entonces basta que
$$
 w_X\ge B,\qquad w_Y\ge H .
$$
No hay condición sobre las componentes. Si $l$ es el menor peso del núcleo, siempre $H\le 2B-l$. Cuando $N,N'$ son perfectos basta $H\le2(B-l)$ como cota superior. En particular, si los cuatro emparejamientos son perfectos y los cuatro centros pesan al menos $2(B-l)$, el resultado vale para **cualesquiera** de esos emparejamientos. En ese caso para $M,M'$ se usa la variante de la diferencia de pesos de §4.

La lista $M$ y la ventana hacia $M'$ se preparan por §4. Reservamos como última parte de $N$ la de $p$. Se puede escoger como primera otra parte que contenga un punto de peso al menos $\lambda$. Para verlo, si $M$ es no vacío tomamos una pareja que da $\lambda$. Sus dos puntos no están juntos en la parte reservada de $N$, porque una pareja no puede corresponder a dos centros distintos. Si $M$ es vacío sirve cualquier parte distinta de la última.

Ponemos en $N'$ la parte mayor primero y la menor al final. Así el adelanto de la primera parte de $N'$ sobre la primera de $N$ está en $[0,H]$. También la última de $N$ menos la última de $N'$ está en ese intervalo. En efecto, si $p$ está suelto en $N$, también $N'$ contiene alguna parte suelta por la igualdad del número de parejas. Si $p$ tiene compañero $v$ en $N$, la parte de $v$ en $N'$ pesa a lo sumo $B+w_v$.

Quedan igual cantidad de partes interiores en las dos listas. Las ordenamos provisoriamente de menor a mayor por separado. Emparejamos las de la misma posición. Para cada una de estas posiciones sea $d_j$ el peso en $N'$ menos el peso en $N$. Entonces
$$
 \max_j d_j-\min_j d_j\le H
$$
si hay posiciones interiores. En efecto, la diferencia de dos $d_j$ es la diferencia de dos incrementos, ambos entre cero y $H$.

Podemos permutar conjuntamente las posiciones interiores para mantener el adelanto entre cero y $H$. Empezamos en el adelanto de la primera parte. Si quedan diferencias positivas y negativas, tomamos una positiva que quepa. Si no cabe, podemos tomar una negativa. En efecto, una positiva $d$ que desborde desde el adelanto $a$ cumple $d>H-a$. Así toda negativa es al menos $d-H>-a$. Cuando queda un solo signo basta cualquier orden porque se termina en la última parte de $N$ menos la última de $N'$, que está en el intervalo. Los ceros no afectan el adelanto. La última pareja de posiciones deja el adelanto en cero por igualdad de masas. Esto prueba la ventana y el teorema.

## 5. Límite del método

El intento de fijar ambas partes extremas de $N$ sin mirar las componentes falla. Sean los pesos del núcleo $55,52,51,50,49,26$ y $w_Y=55$. Tomemos como parejas de $N$ las de masas $52+51$, $49+26$, $55+50$, y para $N'$ las de masas $50+51$, $49+52$, $26+55$. Son emparejamientos sin aristas comunes. Si en $N$ queremos empezar en la parte de 52 y terminar en la de 55, sus cortes propios son 103 y 178. En $N'$ los primeros cortes posibles son 81 y 101. Los segundos empiezan en 182. La ventana $[103,158]$ está vacía de cortes. Ni siquiera añadir al final la letra de peso 55 da un corte en ella.

El ejemplo excluye esa elección de listas. El criterio no pretende cubrir cuatro centros en todos los casos. Tampoco se tratan aquí ternas con dos centros.

[Revisión independiente](REVISION_CUATRO_CENTROS_PONDERADOS.md).
