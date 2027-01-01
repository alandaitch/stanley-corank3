# Tres centros y ternas entre dos conjuntos ordenados por peso

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Tenemos tres centros de peso común $A$ en un matroide simple de rango tres. Los demás puntos se reparten entre dos conjuntos $X,Y$. Toda recta de al menos tres puntos que toca $X\cup Y$ es una terna con un centro, un punto de $X$ y uno de $Y$. Los centros pueden ser colineales. Todos los pesos son enteros positivos.

**Teorema.** Si todo peso en $X$ es a lo sumo todo peso en $Y$, el vector $h$ del dual de la expansión es una O-sucesión pura. No se limita el peso $A$.

Con centros independientes ya vale el resultado de [TRES_EMPAREJAMIENTOS](TRES_EMPAREJAMIENTOS.md), incluso con pesos distintos de centros y sin la bipartición. El caso aquí de interés es la recta de tres centros. Incluye el ejemplo del plano de Fano de [CENTROS_SEPARADORES, §5](CENTROS_SEPARADORES.md). La prueba es a mano.

Ordenamos primero $X$ y después $Y$, con pesos no decrecientes. Para cada $y\in Y$ sea $N_y\subset X$ el conjunto de sus vecinos por las ternas. Hay a lo sumo tres vecinos por $y$, pues se usan centros distintos. También cada $x\in X$ aparece en a lo sumo tres conjuntos $N_y$. Los conjuntos se consideran con sus índices y pueden repetirse.

## 2. Dos colores con permiso de cambio

Usamos el siguiente lema combinatorio. Sea una lista ordenada de ternas de elementos de un conjunto finito. Cada elemento aparece a lo sumo tres veces. En cada terna se puede distinguir un elemento de modo que los otros dos reciban colores opuestos, izquierdo y derecho. El color de un elemento se mantiene entre apariciones sucesivas salvo que una aparición distinguida permite **cambiar el color** para el futuro. No se exige un color en la aparición distinguida.

### Una asignación de representantes

Por Hall hay un representante distinto para cada terna. En efecto, cualquier subfamilia de $h$ ternas tiene $3h$ apariciones y cada elemento aparece a lo sumo tres veces. Formamos un digrafo en los elementos. Desde cada representante salen dos arcos hacia los otros dos elementos de su terna. Los demás vértices no tienen salidas. Llamamos tiempo del representante al índice de su terna.

En cada representante entran a lo sumo dos arcos. Toda componente fuertemente conexa sin salidas que contenga un representante consta solo de representantes. Sus grados de salida internos son dos, de modo que los grados de entrada internos también son dos en cada vértice. No hay arcos desde fuera hacia una componente de este tipo.

Fuera de estas componentes cada representante tiene un camino a un vértice sin salidas. Elegimos una de sus dos salidas que reduzca la distancia al conjunto de los vértices sin salidas. Usamos como pareja de colores opuestos el representante y el destino elegido. El tercer elemento se distingue. Las aristas elegidas forman un bosque, pues se orientan con a lo sumo una salida por vértice y no hay ciclos dirigidos. Una coloración fija del bosque cumple la regla.

### Romper un ciclo en cada componente cerrada

Trabajamos en una componente cerrada de representantes. El digrafo interno es fuertemente conexo, con dos entradas y dos salidas por vértice. No tiene lazos ni dos arcos iguales. Queremos un vértice $z$ cuyos dos predecesores $p,a$ cumplan las dos condiciones siguientes.

- El tiempo de $a$ está estrictamente entre el de $p$ y el de $z$.
- Quitar el arco $a\to z$ conserva la conexión fuerte.

Para ello, si existe un subconjunto propio no vacío con una sola salida, tomamos uno minimal $U$ por inclusión. Si no existe usamos toda la componente como $U$. Todo subconjunto tiene el mismo número de entradas que de salidas, al sumar los grados internos. En el primer caso llega un solo arco desde fuera a $U$. Además $U$ no puede ser unitario porque cada vértice tiene dos salidas.

Ningún arco con ambos extremos en $U$ puede romper la conexión fuerte al quitarlo. De lo contrario habría un subconjunto propio no vacío $V$ cuya única salida fuese ese arco. Basta tomar una componente final del digrafo después de quitarlo. En particular $V$ separa dos vértices de $U$. Si $U$ era toda la componente, se contradice su elección. En el otro caso $V$ no puede estar contenido en $U$ por minimalidad. Escribimos $c(S)$ para la cantidad de arcos con un solo extremo en $S$, sin atender al sentido. Entonces
$$
 4=c(U)+c(V)\ge c(U\setminus V)+c(V\setminus U)\ge4+2 .
$$
La primera desigualdad sale contando arco por arco. La segunda usa la minimalidad de $U$ para su subconjunto propio no vacío $U\setminus V$, y conexión fuerte para $V\setminus U$. Esto es imposible.

Entre el representante de tiempo menor de $U$ y el de tiempo mayor, alguno no recibe entradas desde fuera de $U$. Lo llamamos $z$. Sus dos predecesores son distintos y ambos tiempos quedan del mismo lado del de $z$. Al intermedio lo llamamos $a$ y al otro $p$. Quedan probadas las dos condiciones.

En el digrafo sin $a\to z$ elegimos un ciclo dirigido simple que contiene el arco $p\to z$. Existe por conexión fuerte. En ese ciclo elegimos la salida que lo recorre. En los demás vértices elegimos una salida que reduzca la distancia al ciclo en el mismo digrafo. Otra vez se exige oposición de colores en la pareja elegida de cada terna y se distingue el tercer elemento. En particular, en la terna representada por $a$ se distingue $z$.

El grafo elegido consta de un solo ciclo con árboles unidos a él. Contamos dos arcos opuestos como ciclo de longitud dos. En $z$ las dos aristas del ciclo corresponden a los tiempos de $p$ y $z$. El único otro tiempo en que aparece $z$ es el de $a$, intermedio y distinguido. Por eso podemos partir $z$ en dos copias, una para cada arista del ciclo. Queda un árbol. Lo coloreamos con los dos colores, permitiendo el cambio en $z$ al pasar por el tiempo de $a$. Los demás elementos mantienen sus colores. Esto prueba el lema.

## 3. Usar el cambio dentro de las contracciones

Aplicamos el lema a los $N_y$ de tamaño tres, en el orden fijado en §1. En cada uno, el vecino distinguido irá en la parte del centro medio. Los otros dos van uno a la izquierda y otro a la derecha. Para $|N_y|=1,2$ distinguimos un vecino cualquiera. El otro, si lo hay, usa su color vigente. Para $N_y$ vacío no distinguimos a nadie. Las apariciones adicionales no requieren ningún cambio de color.

Insertamos los exteriores uno por uno en el orden de §1. En la fila de cada inserción usamos la contracción del nuevo punto sobre los centros y los exteriores anteriores. Antes de fusionar en los extremos escribimos
$$
 A,\ L,\ A+h,\ R,\ A .
 \tag{1}
$$
Aquí $L,R$ son listas de exteriores anteriores. La letra de masa $h$ es el vecino distinguido si lo hay, y se toma $h=0$ si no lo hay. Ese vecino no figura en $L,R$. Si hay un vecino izquierdo se pone primero en $L$ y se fusiona con el primer centro. Si hay uno derecho se pone último en $R$ y se fusiona con el último centro. Las letras restantes están sueltas. Como los centros pesan igual, estas son exactamente las masas de la contracción. Para las inserciones de $X$ no hay vecinos anteriores.

Ponemos desde el principio cada $x$ en su lado inicial. Puede cambiar de lado al salir de la parte central, tras un tiempo distinguido. Los puntos de $Y$ nunca son vecinos anteriores. Los distribuimos como sigue para que las masas de $L$ y $R$, medidas **antes** de las fusiones de extremos, no disminuyan en ningún paso.

- Al pasar de una fila a la siguiente se agrega a la lista el pivote de la fila anterior, de peso $b$. Si el nuevo distinguido estaba en $L$ o en $R$, dejamos el pivote en ese mismo lado. Reemplaza una letra de peso a lo sumo $b$. Si el nuevo distinguido es el propio pivote, no hay que cubrir ninguna baja. Si no hay baja ni el pivote va al centro, lo ponemos en el lado que corresponda para $X$ y en cualquiera para $Y$.
- Si el distinguido anterior deja el centro, lo agregamos en su lado vigente. Si sigue siendo el mismo, permanece allí.

Hay una precisión en el paso al **primer** punto de $Y$. Allí el pivote que entra en las listas puede ser el último punto de $X$, con su lado prescrito. Si el nuevo distinguido ya estaba en $L$ o en $R$, elegimos su lado antes de esta primera aparición distinguida igual al del pivote. Es libre porque no hubo antes ninguna fila con vecinos. Si el pivote es el distinguido, el caso ya está cubierto. Desde el segundo punto de $Y$, el pivote anterior siempre pertenece a $Y$ y su lado es libre. Si algún conjunto es vacío solo hacen falta filas sin fusiones.

## 4. Ventana y cierre

Consideremos los cortes anteriores entre el primer centro y la parte central. Sean $l_0,l_1$ las masas anterior y nueva de $L$. Medidos desde la izquierda, los cortes anteriores de esa zona están en $[A,A+l_0]$. En la fila nueva el primer corte disponible allí está a lo sumo en $A+b$ y el último está en $A+l_1$. La fusión inicial puede eliminar solo el comienzo de ese intervalo. Los saltos entre esos cortes son pesos individuales a lo sumo $b$. Como la masa de $L$ no disminuye, todo corte anterior $l$ de esa zona tiene testigo nuevo en $[l,l+b]$. Esto incluye listas vacías y listas de una letra fusionada.

Los demás cortes propios se miden desde la derecha usando $R$. Por simetría vale la misma comparación. Al convertirla a posiciones desde la izquierda se obtiene la ventana de nuevo porque la masa total crece en $b$. No hay corte dentro de la parte central.

La pieza inicial es la de los tres centros, vacía en rango dos. Si son independientes usamos la dilatación del ideal unitario. Su proyección cabe en la escalera de las tres partes $A,A,A$. El pegado de las losas de las contracciones es el de [CENTROS_SEPARADORES, §3](CENTROS_SEPARADORES.md). Cada proyección cabe por la ventana, la serie se obtiene por borrado y contracción y las esquinas al final de los espesores tienen grado total igual a la masa final menos tres tras los traslados correspondientes. Se obtiene el ideal puro. $\square$

## 5. Intentos y límites

Un color fijo para cada punto de $X$ puede fallar por el ejemplo de siete ternas de vecinos de CENTROS_SEPARADORES, §5. En el argumento nuevo, tomar representantes distintos y elegir cualquier salida todavía podría dejar ciclos impares. La eliminación de $a\to z$ permite romper cada ciclo elegido en una aparición intermedia distinguida.

La separación en $X,Y$ garantiza que, salvo en el primer paso entre conjuntos, la letra que reemplaza al distinguido no tiene un color futuro prescrito. Si una letra de reemplazo también debiera cumplir condiciones de color en las filas posteriores, no quedaría justificado ese traslado. Tampoco se permite asignar al centro medio cualquier vecino si los pesos de los tres centros son distintos.

[Revisión independiente](REVISION_TRES_CENTROS_BIPARTITO.md).
