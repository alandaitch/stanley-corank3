# Ternas con máximo único en las rectas mixtas, sin margen en los pares

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

**Teorema.** Para cada $r$ existe $M(r)$ con la siguiente propiedad. Sea $N$ un matroide simple de rango tres, con rectas de hasta tres puntos. Sus puntos se reparten en $r$ clases de tamaños $m_i\ge M(r)$, con pesos enteros positivos $b_1\le\cdots\le b_r$. Se admiten empates. Si toda terna que toca varias clases tiene un solo punto de la clase de mayor índice que toca, el vector $h$ del dual de la expansión es una O-sucesión pura.

Es decir, para $i\le j<A$ se admiten a la vez todos los tipos $Aij$ y $AAA$. Quedan fuera los tipos $AAi$ con $i<A$. No hay exigencia de pares libres, ni interna ni entre clases. Las saturaciones pueden mezclarse en cualquier orden. No se comparan los tamaños ni se pide una cota sobre los pesos.

El [teorema de reservas por tramos](RESERVAS_POR_TRAMOS.md) permitía $AAi$ con margen. La [variante para saturaciones por dobles](PARES_SATURADOS_POR_DOBLES.md) tenía condiciones de entrada y salida. [Arcoíris por inducción](ARCOIRIS_INDUCCION.md) permitía clases chicas e interiores más generales con otras exigencias de pesos o de caras. Aquí usamos los caminos y ciclos de [Último punto libre, §3](ULTIMO_PUNTO_LIBRE.md), con una construcción para muchas transiciones seguidas. No hace falta gastar una fila sin parejas al cambiar de clase o de emparejamiento.

## 2. Palabras virtuales

Insertamos las clases en orden. En la fila de cada centro ponemos todas las letras ya insertadas. Una disposición las ordena en bloques de una o dos letras. Los cortes son las masas de los prefijos de bloques, incluidos cero y el total. Del centro de peso $w$ a la fila siguiente hay que servir cada corte $c$ con un corte en $[c,c+w]$.

Basta que en el total de filas de cada clase $A$ las parejas por colores paguen los números de ternas de cada tipo cuyo mayor índice es $A$. Una pareja $ij$ paga $Aij$. Una pareja $AA$ paga $AAA$. Se pueden cambiar las parejas reales por otras y reutilizar letras en filas diferentes.

En efecto, al abrir todas las parejas cada fila tiene la serie de escalera de la contracción del uniforme ponderado. Por borrado y contracción da la serie del uniforme ponderado. Una fusión de letras de pesos $u,v$ en la fila de peso $b$ resta en $T(1,x)$ el producto $[u]_x[v]_x[b]_x$, con $[s]_x=1+\cdots+x^{s-1}$. Es la [corrección por pareja](../virtual-extension/APLICACION.md). Cada terna real resta ese mismo producto, por los conjuntos que tienen exactamente ese soporte y dejan de generar. La condición de las ventanas da un ideal de orden puro por la construcción de [pilas de palabras](PARES_SATURADOS_POR_DOBLES.md#2-pilas-de-palabras), también con las primeras escaleras vacías.

## 3. Un número acotado de perfiles y de letras por paquete

En la clase $A$ ignoremos por ahora las letras de $A$ que entran durante esa clase. Para cada centro tomamos su emparejamiento real de letras inferiores, incluyendo las sueltas. Su **perfil** es el vector de cantidades de parejas por par no ordenado de colores y de sueltas por color. Para cada color $i<A$ las cantidades suman $m_i$ contando extremos, dos por una pareja $ii$. Recíprocamente todo vector de enteros no negativos con esas sumas se realiza emparejando letras sin restricciones de nombres.

Conservamos la suma de perfiles de las $a=m_A$ filas. Entre todas las elecciones con esa suma y los mismos totales por color en cada fila, minimizamos la suma de cuadrados de todas las entradas. Dos perfiles distintos no pueden coincidir módulo dos. Si coincidieran, podríamos sustituir ambos por su promedio entero y mejorar estrictamente el mínimo. En particular quedan a lo sumo
$$
 q=2^{r(r+1)/2}
$$
perfiles distintos por clase. Uno de ellos, $H_A$, aparece al menos $a/q$ veces.

Consideremos ahora **una vez** cada perfil distinto de cada clase. Un cuadro contiene los tamaños de los $r$ colores y las entradas de todos estos perfiles. Satisface las ecuaciones homogéneas de totales por color mencionadas arriba. Un **paquete** es un cuadro no nulo de enteros no negativos que satisface esas mismas ecuaciones. En particular puede tener tamaño cero en algún color.

Hay una constante que solo depende de $r$ tal que todo cuadro se descompone en suma de paquetes con esa cota sobre la cantidad total de letras de cada paquete. En efecto, para cada una de las finitas listas de números de perfiles, tomamos las soluciones no nulas mínimas en el orden coordenada a coordenada. Son finitas por el lema de Dickson. Para verlo, de toda sucesión infinita de enteros no negativos se extrae una subsucesión infinita no decreciente, por repetición o por crecimiento. Se itera en las finitas coordenadas. Así no puede haber infinitos mínimos distintos. Restar una solución mínima dominada por el cuadro deja otra solución y disminuye su tamaño. Un cuadro sin letras es nulo.

Juntamos de a dos los paquetes mínimos idénticos, con un resto de uno si hace falta. Sean $K\ge1$ una cota de tamaño después de juntarlos y $J$ una cota de la cantidad de paquetes restantes sin juntar. Ambas dependen solo de $r$. Salvo en esos $J$ paquetes, cada color tiene cantidad par. Cada perfil se realiza por separado dentro de cada paquete, con las mismas letras inferiores en todos los perfiles de su clase. Fijamos para cada perfil una realización por paquete. Se concatenarán los paquetes en un orden común a todas las clases.

## 4. Tres operaciones con cortes

Durante la clase $A$ escribimos $w=b_A$. Llamamos paso derecho al que añade la nueva suelta de peso $w$ en el extremo derecho global. Dentro de un tramo de masa constante hace falta entonces que cada corte anterior tenga servidor con diferencia entre $0$ y $w$. Para un paso izquierdo la suelta se añade al comienzo global y las diferencias **locales**, antes de desplazar el tramo, deben estar entre $-w$ y $0$. Se pueden concatenar tramos de la misma orientación.

**Ida y vuelta.** Dados dos emparejamientos $H,R$ sobre las mismas letras de pesos a lo sumo $w$, existen disposiciones que sirven para ir de $H$ a $R$ en un paso derecho y volver en uno izquierdo. Se descompone la unión en caminos y ciclos alternados, admitiendo parejas comunes. En los caminos el orden de recorrido hace contiguas todas las parejas. Un corte de $H$ dentro de una pareja de $R$ usa su final. Para volver, uno de $R$ dentro de una pareja de $H$ usa su inicio. Las parejas comunes se copian.

En un ciclo de longitud $2d\ge4$ empezamos por una letra de peso mínimo y recorremos primero una arista de $H$. Con letras numeradas por el recorrido, usamos $12,34,\ldots$ en $H$ y $23,45,\ldots,(2d)1$ en $R$. El corte $j$ de $R$ supera al correspondiente de $H$ en el peso de la letra $2j+1$ menos el de la primera, para $1\le j<d$. Es una diferencia entre cero y $w$. Los extremos coinciden. Esto prueba también la vuelta. Se permite que entre ida y vuelta entren sueltas al final de cada paquete, pues quedan fuera del tramo de las letras inferiores.

**Cambio de orden.** En un mismo perfil podemos permutar los bloques. Para pasar de masas $u,v$ a $v,u$ con $0<u,v\le2w$, solo importa el corte $u$. En paso derecho sirve $v$ si $0\le v-u\le w$, o $v+u$ si $v\le w$. En paso izquierdo sirve localmente $v$ si $0\le u-v\le w$, o cero si $u\le w$. Siempre hay una opción. Por tanto
$$
 D=2K^2
$$
pasos alternados, derecho e izquierdo, bastan para reordenar simultáneamente los bloques dentro de cada paquete. Se programa una transposición adyacente por paquete cada dos pasos, usando la orientación que convenga y dejando el otro paso sin cambio. Se completan con pausas hasta $D$. Las sueltas que entren en los extremos globales quedan allí mientras tanto.

**Cambio de clase.** Usamos el argumento de la letra provisional de [Arcoíris por inducción, §4](ARCOIRIS_INDUCCION.md) dentro del paquete elegido. Supongamos que se han puesto todas las letras de $A$ salvo la última $g$. En cada paquete el perfil $H_A$ está completado con sueltas de $A$ disponibles. Queremos pasar a $H_{A+1}$. Podemos fijar de antemano las dos disposiciones de este paso. En los paquetes anteriores al de $g$ usamos la ida, con diferencias positivas o nulas. En los posteriores invertimos las dos listas de una ida para obtener diferencias negativas o nulas. En el paquete de $g$ agregamos provisionalmente $g$ suelta en la fila vieja. Su componente en la unión es un camino, tal vez trivial. Lo ponemos al final del paquete, con $g$ al final del camino. Las otras componentes usan la ida. Al borrar $g$ de la fila vieja, cada corte del camino sigue teniendo un servidor en la ventana, por el propio orden de letras del camino. Esto incluye el caso de una pareja final con $g$. Los paquetes posteriores se desplazan en $w$, como se requiere. Para la última clase se puede usar una fila ficticia toda suelta y omitirla al terminar.

## 5. Cómo llegar a las posiciones de la fila final

El número de filas usadas para cambios dependerá solo de $r$. Para precisar los márgenes, fijemos
$$
 B=(q+1)(D+2),\qquad C=rBK,\qquad V=2B(C+B+1).
$$
En el orden de los paquetes reservamos una zona inicial y una final, cada una de a lo sumo $rB$ paquetes, con al menos $B$ letras de **cada** color en cada zona. Para la inicial basta reunir a lo sumo $B$ paquetes por color. De entre los demás se arma la final. Esto es posible para $m_i>2C+V+1$, pues solo se retiran a lo sumo $C$ letras por zona. Lo que queda es la zona central. Fijamos para cada clase $V$ letras centrales y otra letra central $g$ distinta, que será la última de su clase. Con ello se eligen las disposiciones en todos los cambios de clase por el §4. Así, en cada clase se debe ir de una disposición inicial prescrita de $H_A$ a otra final prescrita del mismo perfil completado con las $a-1$ sueltas de su clase. La inicial de la primera clase es vacía.

Llamemos $H=H_A$ y sean $R_1,\ldots,R_s$ los otros perfiles, con multiplicidades $e_1,\ldots,e_s$. Así $s<q$. La construcción que sigue usa los $a-1$ pasos internos de la clase. El cambio a la próxima clase queda aparte.

1. Partimos en $H$. Para cada $R_j$ usamos $D$ pasos de cambio de orden en $H$ sobre las letras inferiores para preparar la ida. Pasamos a $R_j$ por la derecha, repetimos allí $e_j-1$ pasos y volvemos a $H$ por la izquierda. En las repeticiones agregamos cada nueva $A$ al final de algún paquete, separada del tramo de letras inferiores. Conservamos también las $A$ ya presentes al final de cada paquete durante todos los cambios de perfil. Las que se añaden en los $D$ pasos y en la ida y la vuelta quedan en los extremos **globales**.
2. Tras la última vuelta hacemos las repeticiones restantes de $H$, poniendo cada $A$ al final de su paquete. Reservamos todavía $D+V$ pasos en $H$ para las operaciones siguientes. Hasta aquí no fusionamos sueltas de $A$ en la descripción. El §6 indicará en qué pasos podemos hacerlo.
3. Hacemos $D$ pasos en $H$ para ordenar cada paquete según su disposición final, omitiendo las letras aún ausentes o que esperan en los extremos globales. Las $D$ nuevas letras esperan también en esos extremos. En total quedan allí $s(D+2)+D\le B$ letras. Sabíamos de antemano cuántas irían a la izquierda y cuántas a la derecha, porque las polaridades están fijas. Las de la izquierda tienen destinos en la zona inicial, las de la derecha en la final. Se reservan esos destinos antes de los pasos 1 y 2. En esos dos pasos todas las demás letras de $A$, salvo las $V$ reservadas y $g$, se distribuyen a sus paquetes respectivos. Las sueltas del mismo peso pueden renombrarse libremente.
4. Usamos los últimos $V$ pasos para llevar las letras que esperan a sus destinos. En cada paso entra una de las $V$ letras centrales en la posición que le corresponde según la disposición final, restringida a las letras presentes. Simultáneamente, en la zona inicial se puede mover una letra de la espera izquierda hacia la derecha a través de un bloque vecino de masa $u\le2w$. En efecto, al pasar de $w,u$ a $u,w$ el corte $w$ usa $u$ si $u\ge w$ y $u+w$ en otro caso. En la zona final se puede hacer el movimiento reflejado, pues la inserción central desplaza esa zona en $w$. Todo lo demás queda fijo salvo ese desplazamiento. Cada zona tiene a lo sumo $C$ letras en total al terminar. Ordenando las sueltas iguales de modo que no deban cruzarse entre sí, a cada una de las que esperan le bastan $C+B$ movimientos. Sirven $V$ pasos incluso si se atienden de a una. Si sobran pasos solo se insertan sus letras centrales.

Justifiquemos el recuento de filas en el paso 2. Si $h$ es el número de filas de $H$, se necesitan una inicial, $s(D+1)$ para preparaciones y vueltas y $D+V$ para las operaciones finales. Hay $h\ge a/q$. Basta pedir $a/q\ge 1+B+V$. Las filas de los otros perfiles se usan exactamente según sus multiplicidades. El orden de los paquetes es el mismo en toda la construcción, incluso al pasar a la clase siguiente.

## 6. Ternas internas

Quedan las fusiones $AA$ en filas de la clase $A$. Si hay $F$ ternas internas, entonces $3F\le\binom a2$ por disjunción de pares. Llamemos ordinarios a los pasos de repetición en los puntos 1 y 2 donde entra una letra al final de un paquete. Hay a lo sumo
$$
 L=B+V
$$
pasos internos no ordinarios. Asignamos las llegadas ordinarias llenando un paquete por vez hasta completar las plazas que se le destinaron. En cada paquete se pueden emparejar las $A$ de su cola por parejas consecutivas desde el comienzo de la cola.

**Activación.** Solo activamos dichas parejas en filas que tienen paso ordinario tanto de entrada como de salida. En cada una se puede elegir cualquier subconjunto. En las transiciones ordinarias se conserva el orden de todas las letras y se inserta una $A$. Un corte antiguo trasladado sin aumento que divida una pareja usa el final de esa pareja. Si se trasladó con aumento $w$ y divide una pareja, usa su inicio. Cuando coincide con el lugar de inserción se puede tomar el borde anterior a la nueva letra y aplicar la primera regla. Esto prueba las ventanas incluso con activaciones arbitrarias. Los otros pasos tienen abiertas todas las parejas $AA$ en ambas filas.

**Cantidad.** En la fila con $t$ letras de $A$ ya insertadas hay al menos $t-L$ llegadas ordinarias. En las filas admisibles para activación siguen en las colas. A lo sumo $J+B+V+1$ paquetes pueden tener una cantidad total impar de plazas ordinarias, pues salvo los $J$ restos todos los colores tenían cantidad par y solo se apartaron las esperas, las $V$ llegadas centrales y $g$. Además puede haber un paquete a medio llenar. Así en cada fila admisible hay al menos
$$
 (t-L-J-B-V-2)/2
$$
parejas disponibles. De las $a$ filas, a lo sumo $2L+2$ quedan excluidas por los pasos no ordinarios y los extremos. La oferta total es al menos
$$
 \frac{a(a-1)}4-\frac{a(L+J+B+V+2)}2-\frac{(2L+2)a}2 .
$$
Para $a>1+6(3L+J+B+V+4)$ esta cantidad supera $a(a-1)/6$. Elegimos exactamente $F$ activaciones.

Las tres condiciones de tamaño del §5 y de este cálculo dependen solo de $r$. Se toma $M(r)$ que las satisfaga simultáneamente para todo $a\ge M(r)$. Hemos pagado todas las ternas y verificado todas las ventanas. El §2 concluye. $\square$

## 7. Alcance

La prueba da una pila virtual. El promedio de perfiles y las activaciones internas no tienen por qué provenir de las contracciones del matroide dado. El umbral por Dickson no pretende ser útil para el cálculo. La dificultad con $AAi$ es que una letra de la clase que está entrando puede tener que formar pareja con una inferior desde su llegada. Dejar todas las llegadas en los extremos durante los cambios ya no preserva la oferta requerida. Tampoco se obtiene el caso de pesos todos distintos.

## 8. Verificación

Se hicieron dos revisiones independientes a mano, [primera](REVISION_PAQUETES.md) y [segunda](REVISION_PAQUETES_B.md). Se incorporó la cota explícita suficiente del §6 y se precisó el antecedente de la letra provisional. Un intercambio no se puede orientar solo por el signo de la diferencia, como muestran $u=1,v=18,w=10$. El §4 distingue también el caso en que la diferencia supera la ventana.

El [control local](control_paquetes.py) verifica las idas y vueltas y la transición con letra provisional con todos los pares de emparejamientos de hasta seis letras y tres asignaciones de pesos. También revisa todas las transposiciones con $1\le w\le64$ y masas enteras de $1$ a $2w$. Véase el [registro](control_paquetes.log). El cálculo no evalúa el umbral de Dickson ni interviene en la prueba.

**Continuación.** [Todos los tipos](TODOS_LOS_TIPOS.md) resuelve también $AAi$ con las demás ternas y sin margen. La extensión usa parejas que se mantienen activas en los pasos de reordenación y un reparto por turnos complementarios.
