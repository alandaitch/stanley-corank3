# Esquinas para masas pares con triples en varios rayos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos. Los puntos de su simplificación tienen como pesos los tamaños de las clases paralelas. Fije un punto $p$, llame rayos a las rectas por $p$ sin el propio $p$ y transversales a las rectas que evitan $p$. Un triple será un punto de peso tres fuera de $p$. La masa residual $g_i$ de un rayo es la suma de los pesos uno y dos en él. Ponga $G=\sum g_i$ y $s=G-\max g_i$.

**Teorema candidato a mano.** Suponga que todas las transversales tienen masa a lo sumo seis, que $s\ge85$ y que todas las masas residuales son pares. Llamemos excepcional a un triple si la suma de las masas residuales en las transversales por él de tipos $13$, $23$ o $113$ no supera dos. En particular, cada transversal $13$ contribuye uno y cada $23$ o $113$ contribuye dos. Suponga que en cada rayo con $g_i>0$ hay a lo sumo un triple excepcional. Para que el vector $h$ del complejo de independencia de $N^*$ sea una O-sucesión pura basta una de las siguientes condiciones.

1. Algún $g_i$ alcanza ocho.
2. Los $g_i$ de los rayos en que ningún triple pertenece a una transversal de pesos $123$ o $1113$ suman al menos ocho. Esto incluye en la cuenta todos los rayos sin triples.

Se permite un triple en cada rayo de masa residual positiva, aunque todos esos triples sean excepcionales. En un rayo con varios triples basta en realidad que a lo sumo una de las reparticiones residuales necesite las excepciones del §4 para el orden que se use. Los demás triples pueden ser arbitrariamente numerosos. La condición de masa transversal se obtiene, por ejemplo, si $a_p\ge6$ y $h_{r-4}\ge h_{r-5}$, con $r$ el rango del dual y la convención de [Contacto y rectángulos](CONTACTO_Y_TRES_CAIDAS.md), CT. Usamos también [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md), TC, e [Insertar pesos tres](INSERTAR_PESOS_TRES.md), IT. Como en IT, si hay pesos mayores que tres fuera de $p$ hay a lo sumo un rayo que contenga triples y vale su primer criterio. En lo sucesivo solo hay pesos uno, dos y tres fuera de $p$.

Llamamos mixto a un rayo con $g_i>0$ y algún triple. Si hay a lo sumo uno de ellos se aplica IT. En lo sucesivo hay al menos dos. Un rayo mixto es activo si uno de sus triples está en una transversal de tipo $123$ o $1113$. Retiramos primero todos los triples. Para ordenar los rayos de masa residual positiva usamos esta regla.

* Si vale la condición 2, ponemos primero los activos, después los otros mixtos y finalmente los restantes.
* En otro caso reservamos para el final uno con $g_i\ge8$, necesariamente activo, y usamos sobre los demás el mismo orden.

En ambas reglas el primer rayo es mixto. Ponemos
$$
                     X_i=\sum_{j<i}g_j,\qquad Y_i=\sum_{j>i}g_j .
$$
En particular $X_i,Y_i$ son pares. En un rayo activo $Y_i=0$ o $Y_i\ge8$. Si un activo tiene $X_i,Y_i>0$, el primero de los rayos es activo también.

## 2. El crecimiento en una esquina

Usamos el tablero de CT con las masas actuales de los rayos, primero con las residuales. Las celdas tienen coordenadas desde cero. Llamamos edad a la mínima distancia a una marca avanzando a la derecha o arriba. La regla local es que cada entrada positiva ha de valer uno más el mínimo de las sucesoras presentes, con alguna de ellas presente, y los ceros son las marcas.

Los triples de los mixtos se agregan por orden de rayo. A cada paso en el rayo $i$ le corresponden partes $c=1,2,3$ de suma $X_i+Y_i$ para las interacciones con pesos residuales. Son las masas, sin el triple, de las transversales por ese triple que contienen algún punto residual. Escribimos $P$ para el número de triples repuestos en rayos anteriores. Se añaden $P$ partes más de tamaño tres pues dos triples de rayos distintos determinan una transversal ordinaria. Por CT, (1), e IT, §1, se necesita sumar al histograma de edades
$$
             \sum_c[3][c],\qquad [a]=1+t+\dots+t^{a-1}.               \tag{1}
$$
Podemos intercambiar partes entre pasos siempre que conservemos sus sumas y la lista conjunta. Se mantendrán las $P$ partes adicionales en cada paso. Las demás se llamarán residuales. Si $M$ es el número de transversales de masa tres tras retirar todos los triples, la cantidad conjunta de partes residuales de tamaño tres es a lo sumo $M$. En efecto provienen de los tipos $123,1113$, que dejan transversales de masa tres distintas.

Para insertar el triple sea $x=X_i+3P$, $y=Y_i$. Traslade tres unidades hacia arriba las columnas de abscisa menor que $x$ y tres a la derecha las demás. El tablero requerido se completa exactamente con dos rectángulos contiguos en la base,
$$
                    H=[0,x)\times[0,3),\qquad
                    V=[x,x+3)\times[0,y).
$$
Los intervalos toman valores enteros. En efecto la altura del rayo $i$ no cambia, las alturas anteriores crecen en tres y la anchura de ese rayo crece en tres. Esto funciona también al volver al mismo rayo, siempre en la misma abscisa $x$.

Usaremos rectángulos de ancho $c$ en $H$ y de alto $c$ en $V$ con una marca en la esquina superior derecha. Llamamos ordinarios a estos rectángulos. Aportan $[3][c]$. Las edades de la fila superior de $H$ son de cero a dos. Solo una edad dos, al comienzo de una parte de tamaño tres, exige que la vecina de arriba quede sin marca. Lo mismo ocurre en el borde derecho de $V$, en la posición inferior de cada parte de tamaño tres. Dentro de $H$ y de $V$ basta observar que la fila inferior de $H$ y la columna izquierda de $V$ tienen edades al menos dos. Si ambos están presentes esto protege también la última columna de $H$ al pasar a $V$.

## 3. Dos tablas para el encuentro de las tiras

En los casos donde las partes no admitan el reparto entre $H,V$ vamos a llenar a la vez las últimas $a$ columnas de $H$ y las primeras $6-a$ filas de $V$, con $a=1,2$. La siguiente tabla da de arriba abajo los dígitos de las filas. Las filas cortas se alinean a la derecha. La contribución es $2[3]^2$ en ambos casos.

~~~text
a=1    210   321   2102    3213    4324
a=2    210   21021 32132   43243
~~~

Llamaremos simples a estas dos opciones. Por el borde derecho en $V$ requieren que la columna contigua tenga al menos las siguientes edades desde abajo, si las celdas existen.
$$
               (3,2,1)\quad(a=1),\qquad (2,1)\quad(a=2).          \tag{2}
$$
En $H$ se necesita una celda sin marca justo encima de la primera columna de esas $a$. Estas peticiones se leen de la regla local.

Ofrecemos las siguientes alternativas. Las filas cortas de tres dígitos son siempre columnas de $V$, las filas largas empiezan en las últimas $a$ columnas de $H$ y dos dígitos adicionales tras una barra designan las dos primeras columnas antiguas a la derecha de $V$.

~~~text
I     210   321   0432      1321|00   2432|11
II    210   10321 21432     32432
III   210   210   321       432       10432|10   21321|00   32432|11
~~~

* I toma $a=1$ y dos partes de tamaño tres. A la derecha utiliza dos dominós, los rota a verticales y requiere una celda sin marca en la fila de índice dos en la primera columna antigua.
* II toma $a=2$ y dos partes de tamaño tres. Requiere edad exactamente uno en la primera columna antigua en fila cero y una celda sin marca en la misma columna en fila uno. Se reservarán allí dos dominós horizontales.
* III toma $a=2$ y **tres** partes de tamaño tres, usando siete filas de $V$. Utiliza a la derecha dos dominós verticales y uno horizontal, y requiere una celda sin marca en la primera columna antigua en la fila tres.

En las tres alternativas la fila superior de la porción de $H$ no pide protección. En el recuento, incluyendo los dígitos tras la barra, se obtienen $2[3]^2+2[2]$, $2[3]^2$, $3[3]^2+3[2]$, respectivamente. Cada dominó de la porción antigua aporta $[2]$. En todos los dibujos la fila inferior de $H$ y la de $V$ carecen de marcas, y la primera columna de $V$ desde la fila tres tiene edad al menos dos. En esa columna las primeras tres posiciones admiten a la izquierda una copia simple del mismo $a$ por (2). Para $a=2$ solo se piden las dos primeras. Las celdas de esa columna en las filas múltiplos de tres no tienen marca.

La tabla se completa con rectángulos ordinarios a su izquierda en $H$ y arriba en $V$. La última columna del rectángulo ordinario de la izquierda necesita únicamente una vecina sin marca en la fila inferior. La primera columna de la fila más alta de la porción de $V$ tiene edad dos y queda protegida por el rectángulo ordinario de encima si lo hay. Esto comprueba los contactos internos.

## 4. Repartir las partes

En cada rayo se hacen primero las inserciones que se resuelven por rectángulos ordinarios con las dos capacidades siguientes. Entre ellas se da prioridad a una con al menos un tres residual si la hay. Una inserción que necesite el §3 se deja para el final del rayo. Será esencial que sea la última, pues al volver a insertar en la misma abscisa se separan las dos partes que se encuentran en la esquina.

### Dos capacidades pares

Por ahora consideramos las partes residuales de un paso y las capacidades $X=X_i,\ Y=Y_i$. Siempre que se puedan repartir, se llenan $H,V$ por separado, añadiendo a $H$ las $P$ partes de tamaño tres de las parejas de triples. Los treses de $V$ se ponen al principio, desde abajo. Si no hay treses se comienza por un dos cuando se pueda. En $H$ los treses van juntos al principio desde la izquierda, permitiendo que se anteponga una parte corta si se indica. Los $P$ treses adicionales van primero dentro de los treses.

Para ver qué queda fuera del reparto suponga $X,Y>0$. Sean $n_1,n_2,n_3$ los números de las partes residuales, $r=X\bmod3$, $s'=Y\bmod3$. Cuando quepan los treses y $n_1>0$, los unos permiten cubrir los restos impares. En efecto, si hay dos restos impares $n_1$ es par y positivo. Si $n_1=0$ hay que poner un número par de treses en cada capacidad. Como $n_3$ es par, solo hay una excepción adicional cuando $\lfloor X/3\rfloor,\lfloor Y/3\rfloor$ son ambos impares y todas esas plazas se necesitan. Entonces $r=s'=1$. Si directamente los treses exceden las plazas se debe tener $r+s'\ge3$. Así la siguiente lista agota las excepciones.

| $(r,s')$ | Partes aparte de los treses | Disposición |
|---|---|---|
| $(1,2)$ | ninguna | $a=1$ |
| $(2,1)$ | ninguna | $a=2$ |
| $(1,1)$ | un dos | el dos primero en $H$, luego $a=2$ |
| $(2,2)$ | un uno | el uno al final de $V$, con $a=2$ |

En cada fila use una de las opciones de esquina del §3. Las demás longitudes son múltiplos de tres tras descontar lo indicado. Los $P$ treses adicionales todavía entran en la parte ordinaria inicial de $H$. Como $Y\ge8$ hay espacio en $V$ incluso para III. En la fila de un dos se tiene $X\ge4$.

Cada excepción usa a lo sumo dos unidades de masa en partes cortas. Así por hipótesis hay a lo sumo una por rayo. El orden prescrito permite repetir tanto como haga falta las inserciones por rectángulos ordinarios.

### Contacto entre pasos antes de usar el tablero residual

Se fijan los repartos antes de construir el tablero residual. Un intercambio indicado abajo puede modificar la lista de una tira prevista anteriormente. No se cambia el orden de los pasos.

Al repetir en un mismo rayo, a la derecha de $V$ queda la primera columna de la $V$ anterior, que es ordinaria. Tiene edades al menos dos. Esto basta para una nueva tira ordinaria o la opción simple de $a=2$. Para la opción simple de $a=1$ basta que la $V$ anterior comience por un dos o un tres, pues entonces se alcanzan los valores pedidos por (2). Si esa $V$ era de puros unos, intercambie tres de ellos por un tres residual de la inserción actual. Ponga el tres recibido abajo. En la actual quedan al menos tres unos y se resuelve enteramente por rectángulos ordinarios. La razón es que con dos unos ya se puede llenar una capacidad cualquiera y dejar el resto para la otra. Basta tomar sucesivamente partes no unitarias mientras la siguiente quepa. Si alguna no cabe queda una diferencia de a lo sumo dos, y si se agotan todas, los unos restantes bastan. Las partes de tamaño tres en $V$ se siguen colocando primero.

Falta proteger la primera $H$ de cada rayo cuando hay un mixto anterior. Las demás $H$ están inmediatamente debajo de una $H$ anterior sin marcas en su fila inferior. Si entre ambos mixtos hubiera rayos sin triples, se entiende por anterior el último mixto. Justo antes del paso, la fila de la base hasta $x-1$ está formada, en orden, por

* la base de la última $H$ de ese mixto anterior, quizá vacía,
* las bases de las tiras $V$ de ese mixto,
* las celdas residuales correspondientes a las longitudes desde el mixto anterior inclusive hasta $i$ sin incluirlo.

Esto se sigue del desplazamiento de las tiras. Entre las tiras $V$ de ese mixto anterior solo pueden aparecer marcas en la base si una $V$ se llenó de puros unos, y en ese caso solo en su tercera columna. Las posibles marcas tienen una misma abscisa módulo tres. El tramo residual comienza en $3P+X_j$ si $j$ es el mixto anterior. Las porciones de los dibujos I y III a la derecha de la barra pertenecen a ese tramo y quedan sin marcas en la base.

Si no hay tiras $V$ de puros unos entre las anteriores no hace falta cambio. Si las hay y la primera inserción actual tiene algún tres residual, intercambie uno de ellos con tres unos de una de esas $V$ y ponga el tres recibido abajo en ella. El intercambio cabe, pues al llegar a un rayo activo anterior al final quedan al menos ocho unidades después de él, y si el último rayo es activo en el segundo orden su masa es al menos ocho. Las dos afirmaciones se refieren a los órdenes del §1. Así en cualquiera de los casos $Y_j\ge8$. En la nueva inserción reserve un uno para $H$ y complete el reparto con los al menos dos unos restantes como antes. Si la primera inserción actual no tiene treses residuales, llena la parte residual de $H$ con unos y doses y en particular dispone de una parte corta en ella pues $X_i\ge2$.

En ambos casos se puede situar el comienzo de la serie de treses de $H$ en abscisa cero o después de esa parte corta, a elección. Se elige para evitar la clase de abscisas con posibles marcas en la base de las $V$ anteriores. Un intercambio posterior que haga pasar tres unos de una $V$ a un tres al comienzo de esa misma $V$ solo elimina su marca de la base. Su borde izquierdo sigue teniendo edades al menos dos y ahora cumple (2) para ambos tipos. Si esa $V$ era la primera de su rayo, se protegerá su nuevo tres como se indica abajo.

Los primeros $P$ comienzos de treses de $H$ tienen abscisas estrictamente menores que $3P$ aun si se antepone una parte corta. Por ello nunca piden protección al tramo residual. Cualquier comienzo de tres ordinario en ese tramo se puede cobrar a un tres residual distinto.

## 5. Preparar las columnas residuales

Trabajamos en el tablero de TC, sin los triples. La abscisa $X_i$ está entre parejas de columnas porque las masas residuales son pares. En cada pareja las dos alturas coinciden y son pares. Permitimos desde el principio separar las parejas situadas a ambos lados de un corte $X_i$ que recibirá una inserción. Las celdas de TC tienen sus marcas asignadas dentro de su propia pareja. En todo borde derecho de pareja las edades no superan tres. Tras separar en $x$ y subir la parte de la izquierda tres filas, el borde que queda a la izquierda de la nueva $V$ solo la encuentra desde la fila tres. Allí la $V$ tiene edades al menos dos. Por tanto en esos bordes no se necesita protección de la pareja contigua antigua. Si se vuelve al mismo rayo, la parte que se separa incluye además una $H$ ordinaria, de última columna con edades a lo sumo dos y con sus sucesoras necesarias en la propia tira. Al pasar a un rayo distinto, la esquina anterior completa queda a la izquierda del nuevo corte.

### Rectángulos, cuadrados y dominós

Con las cantidades de TC, §§2–4, se tiene que realizar la suma de histogramas
$$
 S+(M+\beta)[2]+(\gamma+\alpha)[2]^2+\beta[2][3]+\alpha[2][4] .
$$
Use la colocación de TC para los rectángulos de altura cuatro y los de altura tres. Mantenga los cuadrados que protegen a los de altura cuatro, excepto los de una pareja que sigue inmediatamente a un corte que va a separarse y que no tiene rectángulos de altura cuatro. En esa pareja se pueden liberar todos sus cuadrados de protección. Si ya se habían previsto rectángulos de altura tres encima de ellos, bájelos en esa pareja hasta la base. Esto no excede la altura permitida por TC para que la pareja siguiente pueda protegerlos. En nuestra situación las alturas comunes son pares y no interviene la plaza adicional de TC con altura siguiente uno. Los rectángulos mantienen los contactos entre capas de una pareja. La primera columna de un rectángulo de altura tres no tiene marcas, como se requiere si protege al de la izquierda.

En las primeras dos columnas residuales del rayo $i$ que tengan que recibir la opción de $a=1$ en **su primera inserción**, haga lo siguiente. Si empiezan por un rectángulo de altura tres o cuatro, use la opción simple. Ya se cumple (2). En otro caso use I y reserve las dos filas inferiores para sus dominós. Para contar las plazas de cuadrados observe que si $N_1$ es el número de esas opciones I, entonces $2N_1\le M$ porque cada una usa dos treses residuales de la esquina. Sean $A_0$ el área del tablero residual, $Q=A_0/4$ y $C=3\alpha+2\beta+\gamma$. Entonces
$$
                   Q-C=(2M+S)/4\ge N_1 .
$$
Como en TC, §4, tras los rectángulos se dispone de al menos $Q-2\alpha-2\beta$ plazas de cuadrado incluyendo los de protección. La liberación y el descenso anteriores conservan esta cuenta porque se trata de alturas pares. Las dos filas reservadas quitan una plaza cada vez, con lo que todavía caben los $\gamma+\alpha$ cuadrados incluyendo los de protección. Coloque primero los cuadrados sobre las partes ocupadas o reservadas, sin huecos debajo de ellos, y divida lo restante en dominós horizontales.

En la primera inserción de un rayo con $a=2$, use la opción simple si la primera pareja del rayo comienza por un rectángulo o un cuadrado. Si comienza por dominós, son dominós horizontales en toda la altura. Use II en principio. Podrá cambiarse a III en el paso siguiente de la prueba. En las esquinas que no son la primera inserción de su rayo use siempre las opciones simples, con el convenio de intercambios del §4.

## 6. Reservas y comprobación final

Antes de partir dominós para obtener sueltas hay $M+\beta+S/2$ dominós. El objetivo es conservar $M+\beta$. Una petición de dejar una celda sin marca se atiende gratuitamente si la celda ya pertenece a un rectángulo o cuadrado que cumple el pedido. Si es necesario conservar un dominó, se cuenta una reserva.

* Los rectángulos de altura tres de TC piden como máximo $\beta$ reservas en la primera columna de la pareja de su derecha, salvo en los cortes que se separan, donde no se necesitan. Ninguna de sus peticiones está en la fila uno, ya que empiezan en una fila par y avanzan después de tres en tres.
* A la derecha de $V$ en la primera inserción de cada rayo, cada tres ordinario necesita a lo sumo una reserva en la primera columna residual. En efecto esa columna no tiene marcas en los rectángulos ni en los cuadrados. Toda petición de ese tipo se cobra a un tres residual. En las inserciones siguientes de ese rayo se encuentra en cambio la $V$ anterior.
* Encima de $H$ solo interesan las peticiones en el tramo residual del §4. Para cada tres ordinario se usa a lo sumo una reserva, cobrada como allí. Las esquinas simples piden a lo sumo una en ese tramo por las dos partes de tamaño tres que usan. Las otras opciones no piden ninguna encima de $H$.

La petición sobre la base puede afectar a la segunda columna de una pareja que comienza por dominós horizontales. En ese caso se rotan los dos primeros dominós a verticales, reservando el de la columna pedida. Si había una petición en la primera columna en la fila cero, se conserva también el otro dominó con cargo a esa petición. No se perjudica a los rectángulos de TC por lo observado sobre la fila uno. Las partes de tamaño tres de una $V$ ordinaria piden en filas múltiplos de tres. En las opciones simples la altura inicial necesaria estaba garantizada por rectángulos o cuadrados, así que la rotación no se presenta en esa pareja. La opción I ya tiene las dos celdas inferiores sin marca.

La única interferencia en fila uno es la de II. Si hace falta la rotación en esa pareja, use III en lugar de II y del rectángulo de tres por tres inmediatamente encima de II. Se dispone de ese rectángulo por la lista del §4 y $Y_i\ge8$. Con III se reservan los tres dominós de la tabla y a lo sumo uno más en la fila tres. Se pagan con sus tres partes de tamaño tres y la petición que obligó a rotar. Sin rotación II cuesta a lo sumo dos reservas, como sus dos partes. Tanto II como III dejan sin marca la parte de la base correspondiente a $H,V$ y por ello no invalidan el §4.

### La tercera reserva de I

I pide dos dominós verticales y a lo sumo una reserva en la fila dos. Hay una unidad disponible además de sus dos partes de tamaño tres. En efecto I solo se usa en la primera inserción de su rayo y para el caso $X_i\equiv1\bmod3$, sin partes cortas. Luego $X_i\ge4$ y hay un primer tres ordinario residual en $H$ que empieza en $3P$. Si queda algún $X_j>0$ para el mixto anterior $j$, entonces $3P<3P+X_j$ y ese tres no pidió nada al tablero residual. Si $X_j=0$, el mixto anterior es el primer rayo y es activo por la regla de ordenación. En su primera inserción la $V$ empieza por un tres, ya que $X_j=0$, se dio prioridad a un paso con un tres residual y en esa posición no hay excepción de reparto. Esto exige la celda inferior izquierda del tablero residual sin marca. La celda pedida en $3P$ es precisamente esa celda, ya protegida. Así en ambos casos el primer tres residual de $H$ paga la posible tercera reserva. Las partes usadas para este fin son distintas de las que exigieron una rotación en la segunda columna.

Se conservan todos los dominós reservados y se completa hasta $M+\beta$ con cualesquiera otros. Se parten los restantes en sueltas. Las peticiones en dominós verticales se hicieron siempre en las celdas inferiores. Por ello se respetan las edades de todas las piezas y las celdas de edad uno conservan su marca vecina. El recuento de los §§2–3 da exactamente la suma de (1) y el histograma de TC.

Quedan los rayos formados solo por triples. Después de los pasos anteriores la primera columna no tiene marcas en las filas múltiplos de tres. Al comienzo de las inserciones, con $X_1=0$, esa columna es la izquierda de una $V$ ordinaria. Las inserciones en otros rayos trasladan hacia arriba tres unidades y dejan la nueva base sin marca. Se pueden anteponer, rayo por rayo, los triples restantes como en IT, §4, poniendo abajo todas las partes de tamaño tres. Cada nueva primera columna tampoco tiene marcas. Esto completa el histograma. CT, §2, da el ideal puro requerido. $\square$

## 7. Controles auxiliares

El [programa](control_esquinas_para_masas_pares.py) usa la rutina de objetivo del [control de TC](control_tiras_de_cuatro_filas.py). El [registro](esquinas_para_masas_pares.log) se reproduce desde la carpeta de la nota con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_esquinas_para_masas_pares.py | diff - esquinas_para_masas_pares.log
~~~

Se contrastaron las excepciones del §4 con las sumas de subconjuntos en 809 703 repartos. Las 666 parejas de capacidades y listas sin reparto directo coinciden con la tabla. En los 24 primeros ejemplos geométricos se usan los cuatro pares de residuos de la tabla y seis variantes de las incidencias. En la segunda posición se pide poner todas las partes posibles de tamaño tres. En las otras 30 geometrías se eligen incidencias mediante un generador con semilla fija. Se completan con parejas ordinarias entre rayos, comprobando la unicidad de recta en cada pareja. Se usaron los cinco dibujos de esquinas, incluidas dos sustituciones de II por III, además de 103 intercambios de partes entre rayos y uno en el mismo rayo. Para las 700 220 celdas de los 54 tableros se comprobaron las edades efectivas y los histogramas según CT, (1). Los ensayos no intervienen en la prueba.
