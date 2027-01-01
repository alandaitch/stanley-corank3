# Revisión independiente de la reducción a frecuencias de pesos

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [REDUCCION_PESOS](REDUCCION_PESOS.md) desde las construcciones de las bases y la fórmula por soportes. En §6 es esencial pedir ideales locales puros. La revisión es a mano.

## 1. Paso común y bases

En $z=l-1$, para un extremo $l$ de la columna siguiente, el extremo de la anterior es el primero que alcanza $l$. En toda la parte que termina en $l$ el exceso es máximo allí. Esto prueba la equivalencia de (V), incluido el tramo final. La escalera de una palabra individual admite la proyección de (I) porque $e(z)\le z+B$.

La sección central cierra entre columnas por (V). La pieza de $T$ entra por $x=W$. En la pieza de $Q$, si $x$ pertenece a la columna $i$ desde uno, el índice unitario en $x$ es $i-1$. El de $y$ es a lo sumo $d-i-2$. Así la altura requerida al cruzar $z=D$ es a lo sumo $(d-i-1)A$ donde hay puntos. Cada esquina central candidata a maximal tiene coordenadas $iA-1$, $(d-i)A+D-e(z)-1$ y $e(z)-1$. Su grado es $W+D-3$. En el centro $y+z\le W+D-A-2$. Las piezas de $T$ y $Q$ cumplen el nuevo (I) por grado y dilatación, respectivamente.

Dos puntos distintos de $Q$ con uno de $T$ siempre generan. Para un solo punto de $Q$, sus clases al contraerlo reúnen exactamente las parejas y las letras sueltas. Se aplican los dos términos de [COLORES, §2](COLORES.md). En una pareja de pesos $v,w$ tras un prefijo de masa $c$, la pérdida ocupa $[c,c+v)\times[D-c-v-w,D-c-v)$ en $(z,y)$. Los rectángulos de una misma columna son disjuntos. Su contribución, incluido el traslado y el espesor, es $u^{W+D-A-v-w}[A][v][w]$. Por tanto basta conservar las frecuencias. En rango menor que tres no hay soportes generadores y la pieza correspondiente es vacía.

Verifiqué las cotas de [INDUCCION_UNIVERSAL, §2](INDUCCION_UNIVERSAL.md). Para un color dilatado y para la cuadrícula de dos colores vale $y+z\le D-B-2$. En la versión partida de [TRES_MAS_UNO](TRES_MAS_UNO.md), la primera cuadrícula comienza en $y=A_2$, la segunda en $z=A_1$. En la fórmula de la primera de ellas en INDUCCION_UNIVERSAL hay que leer $A_2$ en el desplazamiento. Sumando el tramo propio se obtiene $A_1+A_2$ en ambas. En el [cubo](CUBO_TRES_PESOS.md) la caja y la cuadrícula 23 dan $y+z\le W_2+W_3-2$. Las cuadrículas 12 y 13 añaden a lo sumo $W_1-w_1$. Los traslados satisfacen la misma cota final por el grado unitario. Las rebajas solo reducen alturas. Esto verifica la compatibilidad con (I) bajo las hipótesis de cada base.

## 2. Caminos, ciclos y dos pesos

En un camino, cada extremo pedido o bien coincide con un extremo anterior o bien cae entre las dos letras de una pareja. En el segundo caso alcanza avanzar una letra. En un ciclo alternante, al empezar por una arista de la segunda columna desde un mínimo $v_1$, las primeras $j$ parejas cubren $v_1,\ldots,v_{2j}$ en esa columna y $v_2,\ldots,v_{2j+1}$ en la anterior. El exceso tiene el signo requerido y es a lo sumo $B$. Para una arista común solo se compara el total de la componente. La concatenación conserva las ventanas por igualdad de las masas de cada componente.

Las aperturas de la columna anterior solo adelantan sus extremos. En la variante por bloques, conservar completo el inicio de la segunda sucesión permite usar la comparación entre contenedores. Dentro de cada sucesión se pierde como máximo una letra por extremo. La separación cuesta una columna por grupo. Así el costo positivo es $\lceil3\chi/2\rceil$ o $\lceil3\chi/2\rceil-1$ si se puede omitir la separación final. Con $\chi=0$ basta usar palabras individuales.

Con dos pesos, mover dos parejas mixtas conserva las capacidades totales por paridad. La caída final entre columnas ordenadas es a lo sumo dos en cada paso interior. En la zona común mixta las grillas de paso $a+b$ están desfasadas en $0,a$ o $2a$. El exceso es a lo sumo $b$. En el borde izquierdo la diferencia de inicios es a lo sumo $2a<a+b$. En el derecho hay a lo sumo dos tramos de longitud $b$ y el otro extremo alcanza como mínimo el final de cada tramo. Fuera de la zona mixta mayor se comparan grillas puras alineadas. Esto confirma el uso de [ESCALONES](ESCALONES.md). La última apertura usa el orden de su propia columna y evita exigir una caída hasta cero.

## 3. Uniforme y sustituciones por intervalos

En $s_{i-1}\le z<s_i$, fijar el primer corte $s_i$ maximiza el lado central para cada segundo corte. La sección es por tanto la escalera de la palabra restante. Clasificar los soportes por la primera letra da su serie. La caja de cortes $s_i,s_j$ requiere un extremo en $[s_i,s_j]$. Dos fusiones disjuntas nunca borran dos cortes consecutivos. La elección de la palabra después de ordenar la última columna es legítima para esta base.

Escribamos $D_I=D-L_I-R_I$ y $F_I=U\cap\{z\ge L_I,\ y\ge R_I\}$. Para alcanzar $F_I$ una caja debe tener $s_i>L_I$ y $s_j<D-R_I$. Esto sitúa ambos cortes en el interior de $I$. El recorte es exactamente la caja local trasladada. Para dos intervalos distintos, alcanzar los dos recortes exigiría $z+y\ge D$, imposible. Cada $F_I$ es superior dentro de $U$. Por eso ningún descenso desde fuera entra en él. Desde un traslado local solo hay que comprobar los descensos que permanecen en su propio recorte. Allí basta el cierre local.

Si una caja interna conserva un punto con $z<L_I$, mover el primer corte al inicio del intervalo produce una caja intacta que lo contiene. Para $y<R_I$ se mueve el segundo corte al final. La frontera necesaria es propia y el lado central no disminuye. Cada punto conservado queda bajo una esquina intacta o un maximal local trasladado. Con ideales locales puros de grado $D_I-3$ o vacíos en rango menor, todos esos máximos tienen grado $D-3$.

Los soportes que dejan de generar al pasar del uniforme a $T$ están contenidos en un único intervalo. El factor por no usar puntos exteriores a ese intervalo es $u^{D-D_I}$. Coincide con el grado del traslado. Para un intervalo monocromo de peso $a$, dividir las tres coordenadas por $a$ y tomar partes enteras identifica $U_I$ con el símplice unitario dilatado. Esto incluye todo ideal obtenido por D′ y dilatación.

**Necesidad de pureza local.** Con seis puntos unitarios y únicas rectas largas $123,145,246$ se tiene $h=(1,3,6,7)$. El símplice hasta grado tres sin $x^3,x^2y,x^2z$ es un ideal de esa serie contenido en el uniforme. Sin embargo $x^2$ es maximal de grado dos. Por eso en §6 se pide también pureza y se conserva el orden de la palabra en cada intervalo.
