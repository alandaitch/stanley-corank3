# Una prueba finita para cualquier número fijo de filas y colores

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Pregunta que se decide

Fijemos dos enteros $r,h\ge1$. Tenemos $r$ puntos llamados centros y una base de puntos ordinarios de $h$ colores. Se permite cualquier número de puntos de cada color. Un color significa un peso entero positivo común. Los centros pueden tener pesos propios y en el orden por pesos se pueden intercalar entre los colores de la base. Fijamos un orden débil de los pesos, sin fijar sus valores.

Suponemos que el matroide es simple de rango tres, que las rectas tienen a lo sumo tres puntos y que **cada terna contiene al menos un centro**. Por terna entendemos una recta de tres puntos. En particular los ordinarios forman una restricción uniforme.

Por cada terna guardamos solo sus centros y los colores de sus ordinarios, con multiplicidades. El **perfil** consta de los tamaños de los colores y las cantidades de ternas de cada clase así descrita. Los centros se distinguen individualmente.

**Teorema.** Con $r,h$ y el orden débil fijos se pueden construir por algoritmo los dos conjuntos siguientes, como uniones finitas de conjuntos de la forma
$$
 u+\mathbb N v_1+\cdots+\mathbb N v_s . \tag{1}
$$

1. Los perfiles que provienen de algún matroide como el anterior.
2. Entre ellos, los que admiten una pila por dominancia con todos los ordinarios al principio, en un orden cualquiera de los centros entre los permitidos. Se puede dar una lista de órdenes permitidos o tomarlos todos.

La pila por dominancia exige un mismo testigo para cada corte sobre todo el orden débil de pesos. Para la base uniforme basta comenzar con los ordinarios por peso no decreciente. Se precisa en §§2 y 4 por qué para este comienzo da igual permitir también otros órdenes de los ordinarios.

En particular se decide si **todos** los matroides descritos admiten esta construcción. Si la respuesta es negativa se puede dar un perfil y un matroide testigo. También se puede preguntar si el conjunto de perfiles que fallan es finito o si los hay con todas las clases simultáneamente tan grandes como se quiera. En el caso finito se pueden listar todos. Ninguna de las fallas del criterio implica por sí sola que falle Stanley.

Para los perfiles del segundo conjunto, el vector $h$ del dual de la expansión es una O-sucesión pura para todos los pesos del orden débil fijado. Aquí $h$ como subíndice o en «vector $h$» tiene su sentido habitual y es independiente del número de colores.

[Semilinealidad para simplificación fija](../../continuacion-ponderada/geometry/SEMILINEAL.md) decide la existencia de **cualquier** ideal puro para una geometría fija y todos los pesos. Aquí fijamos solo las cantidades de colores y centros. Los perfiles, el número de rectas y el número de puntos son variables. El método abarca la clase específica de pilas indicada. Las [tablas de tres pesos](TRES_PESOS_TABLA.md) y [Tres sobre dos](TRES_SOBRE_DOS.md) usan reducciones particulares por pares repetidos. El argumento de §3 se aplica también cuando las repeticiones no están dadas de antemano.

El intercambio de vértices del §5 y la repetición del §3 tienen antecedentes en [Decisión rectangular uniforme](../../continuacion-ponderada/local/DECISION_RECTANGULAR_UNIFORME.md). Para el uso de puntos distinguidos y autómatas véase [Decisión con masa exterior fija](../../continuacion-ponderada/raiz/DECIDIR_CON_MASA_EXTERIOR_FIJA.md). Aquí se conservan los colores al intercambiar, y el autómata lee en paralelo las palabras de los centros.

La [extensión a rectas largas](FILAS_FIJAS_LARGAS.md) deja como única condición sobre las rectas que ninguna tenga tres ordinarios.

## 2. Un autómata para las ventanas

Ordenemos los niveles de peso $0<w_1<\cdots<w_s$. Las clases empatadas tienen un mismo nivel aunque las conservemos como colores o nombres distintos. En cada prefijo de una palabra contamos
$$
 N_j=\#\{\text{letras de nivel al menos }j\},\qquad 1\le j\le s .
$$
En particular $N_1$ cuenta todas las letras. Con $w_0=0$ la masa del prefijo es $\sum_j(w_j-w_{j-1})N_j$.

Una transición agrega una letra de nivel $a$. Para cada corte de bloques de la palabra vieja exigimos un corte de la nueva con
$$
 0\le N_j^{\rm nueva}-N_j^{\rm vieja}\le\mathbf1_{j\le a}\quad(1\le j\le s). \tag{2}
$$
Estas son exactamente las condiciones para que **ese par de cortes** satisfaga la ventana en todos los pesos. La suficiencia es la descomposición de la masa. Para la necesidad podemos agrandar arbitrariamente uno de los incrementos $w_j-w_{j-1}$ manteniendo los demás iguales a uno. Este es el criterio de [dominancia de la raíz, §5](../../RESULTADO.md) agrupado por niveles. No se supone que la letra añadida sea máxima.

**Lema.** Para una cantidad fija de palabras con letras de un alfabeto finito y bloques de longitud acotada por $D$, las pilas que satisfacen (2) entre palabras consecutivas se reconocen mediante un autómata finito. Se puede pedir además que cada palabra pertenezca a cualquier lenguaje regular fijado. El inventario exacto de las letras y los bloques se impondrá en §3.

*Prueba.* Leemos todas las palabras en paralelo desde la izquierda, **una letra por fila en cada columna**, rellenando al final con blancos. Codificamos cada bloque por su tipo y un índice de posición dentro del bloque. La legalidad de los índices, el final de una palabra y la diferencia de una unidad entre las longitudes de dos filas consecutivas se controlan con memoria finita. Se puede usar un blanco terminal común para cerrar todas las comparaciones.

Para un par de filas guardamos las diferencias $d_j(u)$ entre los recuentos de la nueva y la vieja tras $u$ letras en ambas. En un corte viejo de longitud $u$ hay solo dos opciones de testigo, de longitud $u$ o $u+1$, por (2) para $j=1$. La primera se comprueba en el acto. Para la segunda guardamos la petición hasta la columna siguiente. Ahí se usa la diferencia previa más la contribución de la nueva letra de la fila nueva. En ambas opciones se verifica también que el testigo sea corte. Se incluyen los cortes extremos.

En un corte viejo, si la transición es válida, cada $d_j(u)$ está entre $-1$ y $1$. En efecto, al pasar de $u$ a $u+1$ en la fila nueva se añade cero o uno. Entre dos cortes viejos cada columna simultánea modifica cada $d_j$ en a lo sumo uno. Antes de llegar al corte siguiente han pasado a lo sumo $D-1$ columnas desde el anterior. Por tanto en todas las columnas comunes basta guardar enteros entre $-D$ y $D$. Si se sale del intervalo se rechaza. La última columna extra de la nueva solo comprueba la petición pendiente. Esto construye el autómata, tomando el producto con los controles de cada fila. $\square$

El límite de tamaño de bloque se puede deducir de la primera fila. En cualquier paso, si un bloque nuevo va de la longitud $u$ a la longitud $u+v$, ningún entero entre $u+1$ y $u+v-2$ puede ser corte viejo. Los dos posibles servidores serían interiores a ese bloque. Para $v\ge2$ hay por tanto un bloque viejo de longitud al menos $v-1$, pues el final de la palabra vieja tiene longitud al menos $u+v-1$. Si la primera fila tiene máximo $D_0$, en $r$ pasos basta $D_0+r$. Esta observación también sirve fuera de las ternas.

## 3. De las palabras a los perfiles

Marcamos los tipos de bloque que interesan, incluidos los de una sola letra. Al leer el primer símbolo de un bloque en una fila sumamos la unidad de ese tipo y fila. Una columna puede sumar varias unidades. El autómata tiene un número finito de estados y cada transición lleva un vector fijo de enteros no negativos.

**Lema.** Los vectores de sumas de los recorridos aceptados forman efectivamente una unión finita de conjuntos (1).

*Prueba.* Numeramos los estados. Las expresiones de caminos que solo admiten como estados internos los primeros $i$ se forman con unión, concatenación y repetición desde cero veces. Al permitir el estado $i$ se agregan a los caminos anteriores los que llegan hasta él, repiten algún número de circuitos en él y salen hacia el destino, cada parte con estados internos anteriores. Se empieza con las aristas individuales y los caminos vacíos entre estados iguales.

En los vectores la unión se mantiene y la concatenación pasa a suma de conjuntos. Para la repetición, si
$$
 S=\bigcup_{i=1}^k (u_i+M_i)
$$
con $M_i$ generado aditivamente por una lista finita, las sumas de un número arbitrario de elementos de $S$ forman
$$
 \bigcup_{I\subseteq\{1,\ldots,k\}}
 \left(\sum_{i\in I}u_i+\sum_{i\in I}(\mathbb N u_i+M_i)\right).
$$
En efecto, $I$ señala las partes usadas al menos una vez. Sus generadores libres pueden asignarse todos al primer uso de cada una. La parte vacía aporta el cero. Esto prueba el lema. $\square$

Usaremos la equivalencia efectiva entre conjuntos semilineales y fórmulas de aritmética de Presburger, como en la [nota de semilinealidad](../../continuacion-ponderada/geometry/SEMILINEAL.md), que cita [Ginsburg y Spanier](https://doi.org/10.2140/pjm.1966.16.285). En particular se pueden imponer igualdades y desigualdades lineales, cuantificar enteros y tomar complementos. Para las decisiones basta la dirección inmediata que escribe (1) con variables de multiplicidad y usa la decidibilidad de esa aritmética.

## 4. El segundo conjunto, supuesto realizable el perfil

Fijemos un orden de los centros. La palabra del primer centro tiene todas las letras ordinarias. Sus bloques de dos corresponden a las ternas que forma con dos ordinarios. En general, la palabra de un centro contiene también los centros anteriores con sus propios nombres y una vez cada uno. Cada terna determina una pareja en la palabra del último centro que contiene. Queda por tanto fijado el número exacto de bloques de cada tipo, por ecuaciones lineales del perfil. Las sueltas de cada clase se deducen de los inventarios totales y los pares. Las negativas se excluyen.

El autómata de §2 con $D=2$ y el lema de §3 deciden estos perfiles, una vez impuestas las ecuaciones. El conjunto es el mismo si exigimos que los bloques sean los **reales** de cada palabra. En efecto, para cualquiera de los matroides de ese perfil, en cada fila se asignan las parejas de igual tipo a sus lugares y luego las sueltas. Las identidades de las letras ordinarias de igual color no afectan a (2). Una letra que es suelta en una fila puede estar emparejada en otra. La asignación de los nombres en cada fila por separado da una pila del mismo matroide.

Para comprobar el ingreso a la primera palabra, ordenamos las letras de sus parejas internamente y abrimos todas las parejas. En la base uniforme insertamos los puntos ordinarios por peso no decreciente, con todas las letras de cada fila sueltas en el orden inducido por esa lista abierta. Cada ingreso hasta la última fila ordinaria conserva los cortes o añade el peso de la letra ingresada.

Desde la última fila ordinaria se incorpora la última letra ordinaria $g$, de peso máximo entre ellas, y se cierran las parejas. Para un corte viejo usamos su posición antes o después de la inserción según caiga a la izquierda o a la derecha de $g$, eligiendo cualquiera de las dos si se inserta justo en el corte. Si queda dentro de una pareja cerrada, cuando no hubo desplazamiento usamos el final de la pareja y cuando se desplazó por $g$ usamos su principio. En el primer caso se añade el peso de una sola letra que no supera al de $g$. En el segundo se resta de ese peso máximo el de una sola letra. Estos testigos satisfacen (2). Con cero ordinarios se empieza directamente en los centros. Así el orden de los ordinarios nunca empeora el criterio si se elige el orden creciente. La misma construcción de entrada por apertura se usa en [Centros alternados, §3](CENTROS_ALTERNADOS.md).

Se toma la unión finita sobre órdenes permitidos de los centros. Por el [teorema de la pila](../../RESULTADO.md) cada éxito da la pureza y la serie indicadas. Falta justificar el filtro de realizabilidad geométrica.

## 5. Cuándo se pueden asignar las parejas sin repeticiones

**Lema.** Los perfiles realizables del §1 se describen por una fórmula efectiva de Presburger.

*Prueba.* Las ternas entre centros son datos finitos. Para las que usan dos centros y un ordinario, cada par de centros admite una sola elección o ninguna. Elegimos cuáles de esos ordinarios coinciden y sus colores. Hay a lo sumo $\binom r2$ nombres. Los llamamos distinguidos y descontamos su cantidad del tamaño de su color. En esta elección finita se rechaza cualquier par de puntos ya usado dos veces y se verifican todas las cifras del perfil que se han tratado. Los puntos restantes de cada color son libres.

Para cada color separamos por casos si hay hasta $2r+2$ puntos libres o más. Si hay hasta $2r+2$, fijamos el número y damos un nombre distinto a cada uno. Los llamamos también distinguidos. Los colores con más de $2r+2$ libres conservan su conjunto de libres sin nombres, aparte de los distinguidos que ya tuviesen. El número total de puntos distinguidos está acotado en función de $r,h$.

Quedan los emparejamientos de ordinarios, uno por centro. Para cada centro elegimos los pares entre distinguidos, y para cada distinguido restante si se empareja con un libre y de qué color. Verificamos que los pares entre distinguidos no se repitan en centros diferentes y que ningún par centro y distinguido se haya usado antes en otra terna. Para los pares entre libres solo quedan cantidades por ambos colores y centro. Todas son variables enteras no negativas. Se exige la suma correcta en cada tipo del perfil. Para cada centro la cantidad de plazas de libres de cada color, contando dos para un par del mismo color, no excede la disponibilidad. Las condiciones hasta aquí son necesarias y lineales, con uniones finitas por las elecciones.

Fijemos un sistema de tales cantidades. Realizamos un centro tras otro. En cada uno asignamos inyectivamente los libres de cada color a sus plazas, incluyendo en la fila como sueltos los demás libres de ese color. Se obtiene un emparejamiento. Queremos evitar todo par de ordinarios que ya hubiera sido usado por los centros anteriores. El grafo de estos pares prohibidos tiene grado máximo a lo sumo $r-1$.

Si se repite una arista $xy$, al menos un extremo $x$ es libre. Intercambiamos su plaza con la de otro libre $x'$ del mismo color, incluso si está suelto. Excluimos los candidatos siguientes.

- Los extremos $x,y$.
- Los vecinos prohibidos de $y$, a lo sumo $r-1$.
- Los que tienen como pareja actual a un vecino prohibido de $x$, a lo sumo $r-1$ porque el emparejamiento es disjunto.

Quedan candidatos, pues solo se excluyeron a lo sumo $2r$ y ese color tenía más de $2r+2$ libres. Se elimina la repetición sin crear ninguna nueva. Ninguna pareja con centros de las ternas ya fijadas se ve perjudicada, pues solo se han cambiado los lugares de dos puntos libres. El número de aristas repetidas en esta fila disminuye. Al terminar todas las filas no se repite ningún par.

Las ternas obtenidas definen un matroide simple de rango tres siempre que haya alguna terna de puntos que no esté en la lista. Se declaran bases esas ternas restantes. Para el intercambio, al conservar dos puntos se prohíbe a lo sumo un tercero. Si hay una sola opción desde la otra base, da precisamente esa base. Con al menos cuatro puntos siempre queda una base, y todo par se completa a una base. Con tres puntos exigimos que no haya terna prohibida. Se excluyen tamaños menores. Son condiciones lineales por casos. Esto termina la prueba del lema. $\square$

Se intersectan ahora las dos descripciones de §§4 y 5. Las preguntas del teorema se escriben con cuantificadores enteros. Por ejemplo, para preguntar si hay fallas simultáneamente grandes se exige que para todo $M$ exista un perfil realizable fuera del segundo conjunto con al menos $M$ puntos de cada color. Para listar un conjunto finito basta buscar una cota en todas sus coordenadas una vez decidida su existencia. Las asignaciones del lema dan la geometría del contraejemplo al criterio cuando corresponda. $\square$

## 6. Alcance

La realizabilidad del §5 es exacta para la geometría de §1. Si se impone una base con ternas propias en dos colores, el autómata todavía permite una fila inicial $R$ con el contacto de [Dos sobre dos](DOS_SOBRE_DOS.md). La condición sobre la suelta de $C$ se comprueba con memoria finita. Se debe suministrar como dato el número de mixtas de esa fila y justificar aparte la bajada y los parámetros realizables de la base.

El procedimiento proporciona una decisión para cada número fijo de filas y colores. No se da una cota práctica al tamaño del autómata tras las eliminaciones. No se ha probado que la decisión sea siempre afirmativa, ni se decide aquí la existencia de pilas en que cada peso numérico tenga sus propios testigos.

[Revisión independiente](REVISION_FILAS_FIJAS.md).
