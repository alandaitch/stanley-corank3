# Ampliación con $O(n^{9/4})$ puntos nuevos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general de Stanley.

## 1. Proposición

Sea $S$ un espacio lineal de rango tres sobre $n$ puntos con un orden cualquiera. Se puede ampliar por $O(n^{9/4})$ puntos nuevos, con la misma conclusión sobre pila real de [Ampliación por diseños](TD_AMPLIACION.md). Se preservan las rectas originales. Las nuevas no exceden el máximo largo original. Las copias tienen asignado un índice original de cuyo peso dependen. Los puntos originales van al final en el orden prescrito, y la ampliación, el orden completo, las disposiciones y los servidores se eligen antes de fijar los pesos positivos. Para largo máximo original acotado salen $O(n^2)$ puntos nuevos.

Elegimos un entero $1\le K\le n$. Para rectas de tamaño a lo sumo $K$ la construcción usará $O(n^2 K)$ puntos en total. Para las mayores empleamos $O(n^2+n^{5/2}/K)$. Se toma $K=\lceil n^{1/4}\rceil$, o el tamaño máximo original si es acotado.

Numeramos los originales $1,\ldots,n$. Solo tratamos las rectas originales de tamaño $k\ge3$. Para cada una escribimos sus índices $x_1<\cdots<x_k$. Hacemos las peticiones de TD_AMPLIACION. Para todo original $i\notin L$ con $i<x_k$ y $t=|L_{<i}|\ge2$ se necesita una recta por $i$ y una copia de cada índice $x_1,\ldots,x_t$. Las copias son puntos distintos, sin paralelismo. Al final del arranque agregamos listas de copias libres separadas para las posiciones formales, como en el §7.

## 2. Capas de rectas

Una capa de longitud $t$ para $L$ consta de $m$ rectas disjuntas. Cada una lleva una copia de cada índice $x_1,\ldots,x_t$. Se dispone de $m$ copias por índice. Tomando $m$ potencia de dos con $m\ge k$, se pueden usar en total hasta $m$ capas de cualesquiera longitudes entre $2$ y $k-1$ sin repetir pares.

En efecto, fijamos $v_1,\ldots,v_{k-1}$ distintos en el cuerpo de tamaño $m$. Numeramos las copias por el cuerpo. Para una capa de pendiente $b$, sus rectas llevan las copias $a+bv_j$ de las clases $x_j$, para $1\le j\le t$, una recta por cada $a$ del cuerpo. Se usan pendientes distintas por capa. Dos valores en dos clases fijan $a,b$. Se permite extender una recta de capa con un solo punto adicional que será un original o un auxiliar. Las no extendidas también se conservan, incluso como pares.

## 3. Rectas cortas y sus centros auxiliares

Tomamos $m$ la menor potencia de dos con $m\ge16nK$. Reservamos $m$ copias de cada uno de los $n$ índices. A diferencia del §6, **estas copias son comunes a todas las rectas cortas**. Distintas rectas originales solo comparten un índice, de modo que sus capas nunca repiten un par de copias.

Para cada recta corta $L$ y cada $t$ pedido por los originales, ponemos una capa de longitud $t$. Basta una porque hay a lo sumo $n$ peticiones. Extendemos una recta distinta con cada centro solicitante. En un mismo centro $i$ las distintas $L$ que lo piden pueden tener índices en común. Para que no se use dos veces la misma copia en ese centro, elegimos las rectas de capa vorazmente. Para una petición de longitud $t$, como máximo $n$ usos anteriores por cada índice pueden bloquear una copia, porque hay a lo sumo $n$ rectas originales por ese índice y cada una pide a $i$ a lo sumo una vez. Cada copia bloquea una sola recta de la capa. A esto se agregan como máximo $n$ rectas ya usadas de esa capa. Así se excluyen a lo sumo $Kn+n<m$ opciones.

Añadiremos capas para atender centros auxiliares. Cada uno será un punto nuevo fuera de las $mn$ copias, con peso de un índice indicado después. Siempre se insertan antes de los originales. Un centro auxiliar que prepara la clase $h$ solo puede extender rectas de capas sobre índices estrictamente menores que $h$. Ninguna recta de tamaño mayor que dos contiene dos auxiliares ni un auxiliar y un original.

Insertaremos las clases de las $mn$ copias en orden creciente $h=1,\ldots,n$. Consideremos $h=x_j$ en una recta corta $L$. Cada copia de $h$ pertenece a una recta de cada capa de $L$ de longitud al menos $j$. Si $j\ge3$, en la palabra de esa copia aparecen por tanto
$$
 d_{L,h}=\#\{\text{capas de }L\text{ de longitud al menos } j\}
$$
bloques de índices $x_1,\ldots,x_{j-1}$, uno por capa. Las capas que contienen a $h$ solo se pueden haber extendido por un original o un auxiliar de una clase posterior, así que el punto de extensión todavía no está presente. Si $j\le2$ no hay bloque de dos o más letras. No se forman otros bloques no triviales. En particular las copias anteriores de la misma clase y todos los auxiliares ya presentes son sueltos.

## 4. Preparación de la clase $h$

Describimos primero las posiciones deseadas. La asignación de capas adicionales se hace en el §5. Escribimos $m$ tandas, cada una con una posición por cada índice ya completado, y después una cola para todos los auxiliares anteriores. Durante la inserción de $h$, sus copias van entrando al final de una tanda cada una, hasta tener una por tanda. Solo se fijan índices de las posiciones. Se puede cambiar la identidad física de una copia en cada palabra.

Para cada $L$ que pide $d_{L,h}>0$ bloques con $h=x_j$, $j\ge3$, queremos un bloque de los $j-1$ índices anteriores de $L$ en cada una de las primeras $d_{L,h}$ tandas. Esos conjuntos de índices son disjuntos para las distintas $L$ por $h$. Sumando sus tamaños hay a lo sumo $h-1$. No importa cómo estén ordenadas las tandas al empezar.

Cuando termina una clase, basta abrir todos los grupos para el centro siguiente y añadir la última copia de la clase en su tanda. Ese centro es el primer auxiliar de la preparación siguiente, o bien la primera copia de la clase siguiente si no hay nada que preparar. En el segundo caso tampoco se exigen bloques. Al inicio no hay letras.

**Operación.** En las tandas elegidas movemos una posición de índice $p$ hacia la izquierda hasta el comienzo de cada tanda. Era suelta. Se puede fusionar inmediatamente con el bloque inicial anterior, o dejarla suelta. En las demás tandas no se cambia nada. Se añade al final de la cola la letra del auxiliar que era centro anterior, de índice $p$. En cada tanda afectada, un corte dentro de lo que la posición cruzó se sirve después de las mismas letras, con un $p$ adicional. El corte al comienzo de la tanda se conserva. Los cortes desde la posición antigua de $p$ en adelante se conservan. Estos testigos siguen presentes al fusionar con el bloque inicial. Las masas totales de las tandas no cambian, de modo que las operaciones son simultáneas, con ventana de un solo $p$.

Para cada $L$ atendida en la preparación, en un orden fijo, hacemos esa operación en sus primeras $d_{L,h}$ tandas con $x_1,\ldots,x_{j-1}$ sucesivamente. Primero $x_1$ queda suelta. Después cada nueva letra se fusiona con el prefijo ya reunido, que queda en orden inverso. Se conservan los demás bloques. Es posible porque las listas de distintas $L$ son disjuntas. Si una letra ya estaba al comienzo, el primer movimiento no cambia nada.

Sean $p_1,\ldots,p_c$ los índices de las operaciones de la clase, $c\le h-1$. Usamos $c$ auxiliares de esos índices antes de la primera copia de $h$. El primero ve la palabra abierta. El auxiliar número $v+1$ ve el resultado de la operación $v$ para $v<c$. La primera copia de $h$ ve el resultado de la última operación. Así cada **auxiliar** exige, para cada $L$ ya iniciada con segmento armado de longitud $s\ge2$, exactamente $d_{L,h}$ bloques del prefijo de longitud $s$ de $L$. Si todavía no se empezó una lista o solo se tomó una letra, no exige nada de ella.

Las $m$ copias de $h$ ven las mismas cantidades de bloques por el §3. Basta elegir una biyección entre los bloques de cada $L$ y las posiciones de esos bloques. Las demás letras se realizan por índice con las sueltas restantes. Esto vale también para los auxiliares en cuanto se atiendan sus peticiones. En las transiciones dentro de la clase se añade una copia de $h$ al final de una tanda aún sin ella, sin modificar los bloques previos. Los cortes se conservan o se desplazan en el vector de ese índice.

## 5. Elección hacia atrás y cota de capas

Partimos de las capas de los originales. Preparamos las clases en sentido decreciente $h=n,\ldots,1$ para definir sus auxiliares y las capas que necesitan. En este orden ya conocemos todos los $d_{L,h}$ de la clase actual. En efecto sus propios auxiliares y los de clases anteriores solo exigirán capas sobre clases menores que $h$.

Fijemos $L$ y $h=x_j$. Escribimos $d=d_{L,h}>0$ y $j\ge3$. Para cada largo $s$ con $2\le s<j$, sea $E_s$ la cantidad de auxiliares de esta preparación que piden grupos de longitud $s$ de $L$. Se tiene $\sum E_s\le n$. En una capa nueva de longitud $s$ podemos atender a $\lfloor m/d\rfloor$ auxiliares, extendiendo $d$ rectas distintas por cada uno. Las rectas son disjuntas dentro de la capa. Para un mismo auxiliar no puede haber conflicto entre distintas $L$ porque sus listas en esta preparación son disjuntas. Cada recta se extiende una sola vez. No hay conflictos con las capas usadas por los originales.

Si $D$ es el número de capas de $L$ antes de este paso y $D\le m$, entonces $d\le D$ y la cantidad nueva de capas es a lo sumo
$$
 \sum_{s=2}^{j-1}\left\lceil\frac{E_s}{\lfloor m/d\rfloor}\right\rceil
 \le K+\frac{2nd}{m}.
$$
Para $d=0$ o $j\le2$ no se agrega nada. Por tanto el nuevo total es a lo sumo $(1+2n/m)D+K$. Partimos de $D\le K$ y solo hay $K$ pasos posibles para esta recta, pues $h$ debe pertenecer a $L$. En cualquier prefijo de la recurrencia
$$
 D\le(K+1)K(1+2n/m)^K\le 2K^2 e^{1/8}<4K^2\le m.
$$
Esto prueba inductivamente que alcanzan las pendientes y justifica la construcción. El costo de las clases cortas es $mn<32n^2K$ por las copias y a lo sumo $n(n-1)/2$ por los auxiliares.

## 6. Rectas largas

Para cada $L$ con $k>K$ tomamos copias privadas de esta recta, sin compartirlas con las del §3 ni con las demás rectas largas. Sea $m_L$ la menor potencia de dos al menos $\max(2k,\sqrt{2n})$. Usamos $m_L$ copias de cada uno de los primeros $k-1$ índices de $L$. Si hay $f_t$ peticiones originales de longitud $t$, ponemos $\lceil f_t/m_L\rceil$ capas de longitud $t$. En total hay a lo sumo $n/m_L+k\le m_L$ capas. Completamos hasta $m_L$ capas con capas de longitud $k-1$. Las de cada longitud tienen rectas suficientes para extender una por cada petición correspondiente. No hay conflicto porque un centro pide a lo sumo una recta en esta pieza.

Usamos el arranque de TD_AMPLIACION con la siguiente modificación. Al insertar la copia número $p$ de la clase $j\ge2$ tenemos $m_L$ lugares para los bloques que contendrían una copia de cada clase anterior. En cada capa de longitud al menos $j$ hay efectivamente uno de esos bloques por la copia actual. Para las demás capas las letras correspondientes quedan sueltas. En efecto, cada clase anterior aporta $m_L$ copias y se usa exactamente una por capa que llega hasta $j$. Las no usadas no pueden estar en otros bloques no triviales. En los primeros $b_j$ lugares ponemos las listas abiertas de los índices $x_1,\ldots,x_{j-1}$, donde $b_j$ es el número de capas de longitud menor que $j$. Los demás lugares llevan bloques enteros. Las sueltas propias de índice $x_j$ se intercalan después de cada uno de los primeros $p-1$ lugares.

Dentro de una clase se añade una suelta como en TD_AMPLIACION. Al cambiar de clase los lugares ya abiertos siguen abiertos, pues $b_{j+1}\ge b_j$. Sus cortes interiores se conservan. Los finales de los lugares anteriores usan los finales correspondientes con un $x_j$ más, y los cortes tras los separadores se conservan. En la primera clase todo es suelto. A la salida de la última basta abrir y agregar la última copia al final. Las piezas se concatenan anteponiendo lo terminado como sueltas, igual que en TD_AMPLIACION. Esto incluye la transición desde la construcción corta a la primera pieza larga, en la que se abren los bloques y se añade la última letra corta en su tanda.

El número de copias adicionales está acotado por
$$
 \sum_{k>K}(k-1)m_L
 \le \sum_{k>K}\left(4k(k-1)+2\sqrt{2n}(k-1)\right)
 \le n(n-1)(4+2\sqrt{2n}/K),
$$
donde las sumas son sobre las rectas relevantes. Usamos la disjunción de pares ordenados.

## 7. Las listas de los originales

Para cada recta original de al menos tres puntos insertamos finalmente una lista de $k-1$ copias libres, de los índices $x_1,\ldots,x_{k-1}$ en orden. Las incorporamos en la cola global después de todas las piezas. Cuestan a lo sumo $n(n-1)/3$. Se abre la salida anterior al comenzar estas inserciones. Si no hubo rectas originales de tamaño tres o más, se puede omitir toda la construcción y usar directamente palabras abiertas.

Completamos los pares aún no cubiertos con rectas de dos puntos. No se repitió ningún par. Dos copias de clase que están en una capa determinan los índices y la recta original, y la pendiente y el parámetro de la recta de capa. Los pares con centros auxiliares y con originales se cuidaron en su asignación. Cada recta nueva contiene a lo sumo un original. La restricción a los originales y su rango tres quedan preservados. Las rectas nuevas tienen a lo sumo $k$ puntos para la recta original que las origina.

Ya se aplica el argumento de AMPLIACION_REAL, §3. En las palabras de los originales se dejan las posiciones de las tandas, auxiliares y piezas largas como sueltas. Se usan las listas libres para los bloques de cada recta y al final se agregan las posiciones de los originales anteriores en orden. En el centro $i\le x_k$ el prefijo de la lista de $L$ con índices menores que $i$ se agrupa. Si tiene longitud al menos dos, se realiza con los originales de $L$ cuando $i\in L$ y con las copias de su petición cuando $i\notin L$. Para $i>x_k$ se abre la lista. No se exige dos veces una misma letra y todos los bloques necesarios se realizan así, porque un original no pertenece a otras rectas nuevas de tres o más puntos. Las demás posiciones se completan por índice. El centro 1 solo tiene sueltas. Cada corte perdido de $i$ a $i+1$ se sirve al final del grupo que creció en la posición de $i$, con un índice $i$ adicional. Todos los demás se conservan. Se detiene el borrado al quedar una recta.

Todas las ventanas se verificaron con multiplicidades de índices. La cuenta del §1 sale de los §§5–7. $\square$

## Observación de alcance

Las rectas de las copias pueden cruzarse. No se concluye que la geometría original admita pila en el orden dado. El mecanismo que evita repetir los pares de las copias durante el arranque es reservar capas enteras antes de conocer qué letras ocuparán las posiciones en cada palabra. El control de la recurrencia usa que los auxiliares de $h$ solo agrupan prefijos formados por índices estrictamente menores que $h$.

## 8. Ajuste opcional del parámetro

Si solo interesa la cota asintótica, se puede ganar un factor $\sqrt{\log n}$. En el §3 ordenamos las peticiones originales por tamaño $k$ no creciente de su recta. En el momento de resolver una de ellas, cada índice solicitado aparece en a lo sumo $(n-1)/(k-1)$ rectas ya vistas del mismo centro. En efecto, esas rectas tienen tamaño al menos $k$, concurren en el índice solicitado y fuera de él son disjuntas. Puesto que se piden $t\le k-1$ índices, se excluyen a lo sumo $n-1$ rectas de la capa por compartir copias con lo ya elegido para el mismo centro, y a lo sumo $n$ por usos previos de esa capa. Basta $m\ge2n$.

Para $n$ suficientemente grande tomamos
$$
 K=\left\lceil n^{1/4}\sqrt{\log n}\right\rceil,
 \qquad m=\text{menor potencia de dos mayor o igual que }16nK/\log n.
$$
El logaritmo es natural. Tenemos $K\le n$ y $m\ge2n$ a partir de cierto índice. La prueba de la recurrencia queda igual hasta
$$
 D\le 2K^2 e^{2nK/m}\le 2K^2n^{1/8}=o(n)<m.
$$
Esto cierra nuevamente la inducción sobre las capas. Las cantidades $mn$ y $n^{5/2}/K$ son ambas $O(n^{9/4}/\sqrt{\log n})$. Los cargos cuadráticos son menores. Para los tamaños finitos restantes se puede usar el §1 sin este ajuste.

[Revisión independiente por IA](REVISION_NUEVE_CUARTOS.md). Las ventanas se verifican a mano.
