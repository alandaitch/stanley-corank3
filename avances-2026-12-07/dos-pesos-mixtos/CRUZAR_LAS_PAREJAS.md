# Cruzar las parejas al insertar triples

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos. Use en los puntos de su simplificación los pesos de sus clases paralelas. Fije un punto $p$ y llame rayos a las rectas por $p$ sin el propio $p$. Las transversales son las rectas que evitan $p$.

**Teorema candidato a mano.** Suponga que toda transversal pesa a lo sumo seis y que cada rayo es de uno de los tipos siguientes.

* Un punto unitario, solo o junto a un punto de peso tres.
* Una cantidad positiva de puntos de peso tres sin otros puntos.

Si hay $G\ge86$ rayos del primer tipo, el vector $h$ del complejo de independencia de $N^*$ es una O-sucesión pura.

En la notación de [Dos masas impares](DOS_MASAS_RESIDUALES_IMPARES.md), DM, hay $G$ masas residuales impares de valor uno. Resolvemos una dificultad que aparece si se intenta insertar en el segundo rayo de una pareja de columnas. El corte usual separa las marcas de algunas celdas que dependen de ellas. Desplazaremos el corte una columna hacia la izquierda solo hasta la altura común de la pareja. La franja vertical adicional puede pagarse incluso en ausencia de partes de tamaño uno.

Usamos también [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md), TC, [Esquinas](ESQUINAS_PARA_MASAS_PARES.md), EP, [Compensar](COMPENSAR_LAS_ESQUINAS.md), CE, [Compensaciones con masa impar](COMPENSACION_CON_MASA_IMPAR.md), MI, y [El rayo de una unidad](EL_RAYO_DE_UNA_UNIDAD.md), RU. Los puntos de peso tres se llaman triples y los rayos del primer tipo que tienen un triple se llaman mixtos. Se puede suponer que hay al menos dos mixtos por [Insertar pesos tres](INSERTAR_PESOS_TRES.md).

Primero se quitan todos los triples. Queda una escalera de columnas de alturas $G-1,G-2,\ldots,0$. Se toman las columnas de dos en dos desde la izquierda. Llamaremos $R$ a la primera posición de cada pareja y $D$ a la segunda. Si queda suelta la última columna vacía se toma como posición $R$. Se asignarán los $G$ rayos a las posiciones, incluyendo los mixtos, antes de emparejar las columnas.

## 2. Cobros y orden de los rayos

Un triple de un rayo mixto tiene partes residuales de tamaños uno, dos y tres, las cantidades de unitarios en las transversales por ese triple que contienen unitarios. Sean $a,b,c$ las cantidades de partes de esos tres tamaños en ese orden. Se cumple
$$
               a+2b+3c=G-1,\qquad d=b+3c .
$$
Ponemos $d=0$ en los rayos sin triple. Una parte de tamaño dos usa una pareja de unitarios y una parte de tamaño tres usa tres parejas. Ninguna se repite porque dos triples en distintos rayos no pueden estar en una transversal con otro punto. En consecuencia
$$
                         \sum d\le G(G-1)/2 .                         \tag{1}
$$

Sea $X$ la cantidad de posiciones anteriores a una posición y $Y=G-1-X$. Una inserción en posición $R$ usará las capacidades ordinarias $X,Y$. También la última posición usa las capacidades ordinarias, incluso si es $D$. En toda otra posición $D$ se usará el **cruce** del §3, que deja capacidades $X-1,Y$. Denote por $Z$ la primera capacidad en cada caso, siempre par salvo posiblemente la de la posición final. Las dos posiciones de una pareja que no contenga la posición final tienen el mismo $Z$.

Elegimos el orden con estas reglas.

1. La penúltima posición tiene $d\le(G-1)/2$.
2. Ningún cruce recibe un rayo que tenga triple y $a=b=0$.
3. Todo cruce con $Z<18$ tiene $d\le G-5$.
4. Si hay a lo sumo diez mixtos, van todos en posiciones $R$ de valores $Z=18,20,\ldots$ consecutivos. En otro caso las posiciones $R$ de $Z=0$ y $Z=18$ son mixtas.

Para la cuarta regla con a lo sumo diez mixtos las demás se cumplen directamente. En el otro caso reserve para la penúltima posición un rayo con $d\le(G-1)/2$, por (1). Si es posible se reserva uno sin triple. Quedan al menos diez mixtos. Fuera de los cruces y de la penúltima posición quedan $G/2$ plazas si $G$ es par y $(G+1)/2$ si $G$ es impar. Dentro de ellas ubique tantos mixtos como quepan, en orden de preferencia por $d$ mayor, de modo que se usen las dos posiciones indicadas en la regla 4. Estas plazas alcanzan para los rayos con $a=b=0$ y triple, pues cada uno de ellos cuesta $G-1$ en (1). Entre los demás rayos que quedan para cruces hay suficientes con $d\le G-5$ para las primeras nueve parejas. En efecto los de $d\ge G-4$ son a lo sumo $G(G-1)/(2(G-4))\le G/2+2$. Por la preferencia ya aplicada quedan a lo sumo dos de ellos para cruces y pueden colocarse más tarde.

## 3. El cruce

Se insertan los triples de los mixtos por orden. Usamos coordenadas desde cero. Sean $P$ la cantidad de triples ya insertados y $x=X+3P$. Las columnas anteriores a $x$ deben crecer en tres y el rayo actual debe pasar de una a cuatro columnas, de altura $Y$.

En el paso ordinario se aplica EP, §2. En el cruce, las columnas $x-1,x$ tienen alturas $Y+1,Y$. En efecto son las dos columnas residuales de la pareja actual y, si se insertó el triple de la posición $R$ de esa pareja, las tres nuevas columnas se pusieron **antes** de ella. El desnivel de una celda en $(x-1,Y)$ es una suelta de TC. Se procede así.

* Suba tres filas las columnas anteriores a $x-1$.
* Mueva tres columnas a la derecha las de abscisa al menos $x-1$ hasta la altura común $Y$, es decir, en las filas $0,\ldots,Y-1$. También se desplazan las columnas posteriores enteras.
* Retire la suelta y deje en la columna $x-1$ una tira de cuatro filas desde el índice $Y$.

Esto deja por cubrir la tira horizontal $H$ de ancho $Z+3P=x-1$ y altura tres, la vertical $V$ de ancho tres y alto $Y$ inmediatamente a su derecha, ambas desde la base, y la tira de cuatro sobre la primera columna de $V$. Las columnas resultantes tienen las alturas pedidas.

Si $a\ge1$, consuma una parte uno y ponga en la tira superior un bloque vertical de tres, con marca arriba, seguido de la suelta. Si $a=0$, consuma una parte dos, ponga una columna de cuatro con marca arriba y agregue una parte uno a las partes restantes. Es posible porque $b>0$ por la regla 2. Con $[j]=1+\cdots+t^{j-1}$, la identidad que incluye la suelta es
$$
                         [3][2]+1=[4]+[3] .                           \tag{2}
$$
En ambos casos las partes restantes suman $Z+Y$. Las dos tiras usuales toman esas partes y los $P$ treses adicionales en $H$ por EP, §2. La tira de cuatro da las edades $(2,1,0,0)$ o $(3,2,1,0)$ desde abajo. No hay vecinas a su derecha. Su celda inferior protege la esquina superior izquierda de $V$.

La pareja movida conserva sus marcas y todas las sucesoras necesarias dentro de su altura común. La suelta que se retiró no hacía falta para ninguna edad de la propia pareja. Se verifican los contactos a la izquierda en el §5.

## 4. Las dos tiras usuales

Ponemos los rectángulos ordinarios de EP, §2, con los treses juntos, primeros en $H$ los $P$ adicionales y en $V$ los treses abajo. Si en $V$ no hay treses se empieza con un dos siempre que haya alguno. La última posición no necesita reparto. En la penúltima se requiere un uno en $V$ pues $Y=1$. Si es mixta, la primera regla del §2 implica $a\ge3c$ por la fórmula de $d$. Si $G$ es par, $a$ es impar y ya hay un uno. Si $G$ es impar, se trata de un cruce. Para $a\ge2$ queda un uno después de retirar el del cruce. Para $a\le1$ se tiene $c=0$ y $a=0$ por paridad. La segunda opción de (2) suministra el uno.

En todas las demás posiciones $Z$ es par y $Y$ es par positivo o impar al menos tres. Valen la clasificación de las cuatro excepciones al reparto de CE, §2, y MI, §2. En particular si $Z=0$ o $Z=18$ no hay excepción. Si hay excepción, el número de treses residuales de ese paso es al menos
$$
                         (G-2-2)/3>27 ,
$$
pues las partes cortas de la lista tras el posible cruce suman a lo sumo dos. Por tanto un cruce con $Z<18$ nunca es excepcional, por la regla 3 del §2 y $3c\le d$.

### Evitar marcas de una inserción anterior

La regla de intercambio de CE, §3, se mantiene. Antes de insertar en un rayo con mixto anterior $j$, la base hasta el comienzo del tramo residual consta de la base de $H_j$ y la de $V_j$. La tira de cuatro si la hubo está por encima de esa base. En ella $V_j$ puede tener una sola marca, en su tercera columna, cuando es de puros unos. El tramo de celdas residuales empieza en abscisa $3P+Z_j$. En efecto el último paso dejó $Z_j+3(P-1)$ celdas de $H_j$ y tres de $V_j$ antes de las antiguas celdas residuales. Si interviene un cruce inmediatamente después de una inserción en la posición $R$ de su misma pareja, el tramo residual consultado puede ser vacío. Como siempre los primeros $P$ treses de $H$ comienzan antes de $3P$, incluso si se les antepone una parte corta.

Cuando una marca de $V_j$ de puros unos podría interferir, se elige para los comienzos la clase cero o la de la longitud de una parte corta antepuesta, como en CE. Si hace falta, ante un paso con tres residual y $Y_j\ge3$, se intercambia ese tres por tres unos de $V_j$ y en la nueva $H$ se puede anteponer uno, haciendo ordinario el paso. El tres recibido se pone al fondo de $V_j$. El intercambio usa solo partes de las dos tiras usuales y mantiene el total de sus histogramas. Si $Z=0$, el paso ordinario no precisa desplazar los treses de $H$. En efecto solo puede haber un mixto anterior en la primera posición, y su eventual marca de la base está en abscisa dos, mientras el único tres estaría en abscisa cero.

Cuando $Y_j\le2$, si la posición actual es penúltima siempre hay una parte corta en $H$ por la cota $3c\le d\le(G-1)/2$. En la última posición se usa una parte corta si la hay y, si hiciera falta desplazar una serie de puros treses, se aplica la compensación horizontal de CE, §3. Aquí $Z_j\ge G-4$.

### Tratamiento de las excepciones que quedan

Se usa la compensación
$$
                  [3]^2+6[2]=[2][4]+[2]^2+4[2]+1                     \tag{3}
$$
de CE, §§2–3, en los casos siguientes.

* Si $Z\ge18$, toda excepción que quede se compensa. En efecto $Z=18$ no es excepcional. En la situación de hasta diez mixtos el primero tiene $Z=18$ y en el resto de los casos hay un mixto en esa posición $R$. Para cada excepción posterior el mixto anterior $j$ satisface $Z_j\ge18$. Esto ahorra seis reservas, de acuerdo con CE, §4. Precisamente los seis primeros treses residuales en $H$ empiezan antes de $3P+Z_j$. Hay espacio pues $Z\ge20$ y la única disposición que aparta cuatro unidades en $H$ tiene $Z\equiv1\bmod3$, lo que para $Z$ par en este tramo exige $Z\ge22$. Las demás apartan a lo sumo dos unidades. La compensación puramente horizontal de la última posición tiene el mismo margen.
* Si $Z<18$ y hay excepción, estamos en una posición $R$. Si la posición $D$ de la misma pareja es mixta, también se compensa. Esta vez se ahorran al menos seis reservas en $V$ porque $Y\ge G-17$ y las vecinas a la derecha de $V$ las dará el cruce inmediato, sin pedir dominós a la pareja residual. Los fragmentos de CE consumen a lo sumo dos filas de $V$.
* Si $Z<18$ y la posición $D$ asociada no es mixta, se usa la esquina de EP, §§3–6, en la excepción. No se abrirá la pareja por dentro. Hay altura común de sobra para los dibujos I, II y III pues vale $Y-1\ge G-18$.

Los ahorros usan treses residuales diferentes en cada inserción. En particular si un rayo usó (3), su tira $V$ no era de puros unos y no le afecta un intercambio posterior.

## 5. Verificar las uniones

Las parejas de TC se colocarán como en el §6, de modo que ninguna tenga que proteger a la que queda a su izquierda cuando se abra un corte entre las dos. Verificamos la regla de EP de que cada celda positiva tenga edad uno más el mínimo de sus sucesoras presentes.

### Pasos donde no se desplaza la pareja

En una posición $R$ la altura común de la pareja es $Y-1$. En una $V$ ordinaria el último comienzo de tres que puede pedir una celda sin marca tiene índice a lo sumo $Y-3$. Lo mismo vale tras las compensaciones de CE. En las únicas esquinas de EP la pareja tiene al menos siete filas comunes. Para la primera columna se pide protección solo debajo de la fila superior, que en su porción aislada es una suelta. En particular para $Y=1$ o $Y=2$ no hay ningún pedido de la derecha. Las posiciones finales se resuelven con una sola tira horizontal. Al llegar a un nuevo corte quedan a la izquierda por entero las aperturas anteriores, incluidas sus esquinas. Las comprobaciones de EP y CE para la pareja anterior usan solo que la columna derecha tiene edad a lo sumo tres y que un rectángulo de altura cuatro no puede comenzar en la fila de índice $Y-4$ de esa columna antes del traslado. Esto último sigue de TC, (4), pues la pareja siguiente tiene altura común a lo sumo $Y$. No hay corte dentro de la última pareja cuando se inserta en la posición final $D$, porque su segunda columna no tiene celdas.

### Pasos de cruce

Sea ahora $Y$ la altura de la posición $D$ que se inserta. Se abre en el borde izquierdo de la pareja de altura común $Y$, conservando sus dos columnas juntas en esas filas. En $V$ no hay esquina de EP. La tira de cuatro de (2) no necesita apoyo de las tres columnas siguientes. Las edades del borde derecho de $V$ y las reservas que puede pedir en la primera columna de la pareja son las de una tira usual de altura $Y$.

Si la posición $R$ de esa pareja no era mixta, queda a la izquierda de $V$ desde la fila tres la columna derecha de la pareja anterior trasladada, cuando exista. En las filas correspondientes a $V$ bastan los contactos de CE, §2, también cuando haya un fragmento de altura uno. En las cuatro filas de la tira de arriba la vecina de la izquierda procedía de las filas $Y-3,Y-2,Y-1,Y$ de la pareja anterior, omitiendo las filas negativas. La primera de esas cuatro admite edad hasta tres frente a la nueva tira. En la segunda basta edad hasta dos, y en las dos restantes hasta uno. Esto vale porque los rectángulos de altura cuatro de esa pareja llegan como máximo hasta altura $Y-3$ si existen, y los de altura tres hasta $Y$, por las capacidades del §6. En cuadrados, dominós y sueltas la columna derecha tiene edades a lo sumo uno.

Si $R$ era mixta, en el mismo lugar queda su $V$ anterior, ahora trasladada tres filas hacia arriba. Estaba hecha con rectángulos ordinarios o con la compensación de CE. Por ello su borde derecho tiene edades a lo sumo dos. La primera columna de la nueva $V$ tiene desde la fila tres edades al menos uno, incluso con el fragmento de altura uno en la fila final. Para las cuatro filas superiores se repite la comprobación anterior, pues la $V$ anterior tenía altura $Y+1$ y en las dos filas más altas su borde derecho tiene edades a lo sumo uno. No se usa ninguna marca de la pareja antigua para realizar distancias en esa $V$ anterior. Así quedan justificadas tanto su protección como la economía del §4.

En todos los pasos, el encuentro de las dos tiras usuales por debajo de la fila tres y el contacto de la tira horizontal con las filas que la preceden siguen siendo los de CE. En un cruce con $Y<3$ la tira vertical superior continúa junto a $H$ en las primeras filas. La última columna de $H$ necesita a su derecha solo una celda sin marca en fila cero si tiene edad dos en esa fila, y la primera fila de $V$ lo cumple. En particular todas las edades asignadas se satisfacen en el tablero una vez efectuados los pasos pertinentes. No se exige que estuvieran realizadas antes de abrir los cortes.

## 6. Tablero residual, reservas y cierre

Sean $S,M,\alpha,\beta,\gamma,A,q,L$ los parámetros de TC. Aquí $A=\binom G2$ y $S\ge A/5$ porque todos los puntos residuales son unitarios. La pérdida $L=A-4q$ es menor que $2G$ por TC, (2). En particular $S\ge L$. Llamemos $e$ al número de compensaciones por (3), incluyendo las horizontales. Ponga $N_1$ igual al número de pasos en que se requiere una esquina de EP con $a=1$ en la notación de esa esquina, antes de elegir el dibujo simple o I.

Por la cuenta de CE cada tres residual original usa una transversal residual de masa tres, diferente para cada uno. Las compensaciones y las esquinas se eligieron en pasos que no cedieron treses en los intercambios. Las eventuales ganancias de unos de (2) tampoco aumentan la cantidad de treses. Por el §4,
$$
 28(e+N_1)\le M,\qquad \alpha'=\alpha+e,\qquad M'=M-6e\ge0 .
$$
Con $C'=3\alpha'+2\beta+\gamma$ queda
$$
       A=4C'+2M'+S,\qquad 4(q-C')=2M'+S-L\ge4N_1 .
$$
Bastan entonces las capacidades de TC, §§3–4, para los rectángulos de altura cuatro y tres con $\alpha'$ en lugar de $\alpha$. En efecto $12\alpha'\le A$ y $8\alpha'+6\beta\le3A/4$ como en CE. Se usan solo las capacidades básicas de altura tres, sin la plaza adicional de TC para altura siguiente uno. Esto conserva las cotas TC, (5). Al no necesitar ganancia en cuadrados se pueden distribuir libremente las $\beta$ barras dentro de las capacidades. Se liberan las protecciones en los cortes como en EP, §5, cuando corresponda. Aún se dispone de las $N_1$ plazas de cuadrados para I. Los desniveles de las parejas son exactamente una suelta por pareja, en total $\lfloor G/2\rfloor$, antes de insertar. Cada uso de (2) en la segunda modalidad toma una suelta diferente, la del desnivel de la propia pareja, y la devuelve en el histograma conjunto por esa identidad.

### Pedidos de celdas sin marca

La cuenta de EP, §6, y CE, §4, con la opción I de DM, §6, se mantiene. En particular I necesita reservar un dominó vertical en la primera columna y a lo sumo uno adicional más arriba. El otro dominó girado se puede partir si no hay un pedido separado en la segunda columna. Los pasos con (3) se descontaron por los ahorros del §4. En la posición $R$ con cruce inmediatamente posterior no hay consumo de dominós por el borde derecho de $V$, por el §5. Las peticiones de $H$ sobre el tramo residual se cargan a los treses residuales como en EP. La primera columna de la pareja de un cruce no queda comprometida por ninguna otra inserción vertical de la pareja. Si se requiere la rotación de la base en una pareja que recibió II, en ella está disponible III por el §4. Las rotaciones ordinarias no afectan las protecciones de la fila uno, pues los rectángulos de altura tres del tablero residual nunca empiezan ahí y los comienzos ordinarios de treses en $V$ tienen índice cero o al menos dos.

Para la única posible pareja de altura común uno no se necesita la rotación. Se trata de la penúltima y antepenúltima posiciones para $G$ impar. Solo la posición final puede pedir protección sobre esa pareja desde $H$ y todo comienzo de tres ordinario queda al menos tres posiciones antes del final de la tira. Tampoco se usa la suelta del desnivel de una pareja de altura común cero para proteger $H$. Las esquinas con petición superior distinta de un comienzo de tres están en $Z<18$, lejos de estas posiciones. Una petición en la primera columna de la primera pareja para anteponer rayos de solo triples no alcanza la suelta de esa pareja, pues el último comienzo de tres vertical posible está a lo sumo en índice $G-3$.

De los dominós del tablero residual se conservan $M'+\beta$, incluidos los reservados, y se parten los restantes como en TC. Los rayos de solo triples se anteponen con la regla de RU, §6. Si hubo más de diez mixtos, el primero fue la posición inicial, con $H$ vacía y $V$ ordinaria. Todas las $H$ que pasan a cubrir esa primera columna tienen la base sin marca. Si hubo hasta diez mixtos, la primera pareja quedó entera sin inserciones propias y solo se consultan las filas múltiplos de tres de su primera columna en el tramo residual, como en RU. Se reservan los dominós que necesiten esos treses residuales, contados también dentro de $M$. En ambos casos se completa el histograma. La identidad (2) conserva las contribuciones de cada cruce, y (3) las de las compensaciones con sus seis dominós. [Contacto y rectángulos](CONTACTO_Y_TRES_CAIDAS.md), §2, concluye la prueba. $\square$

## 7. Control auxiliar

Desde la carpeta de la nota, con el programa de TC y Python 3.12 con aserciones activas, se puede reproducir el [registro](cruzar_las_parejas.log).

~~~sh
python3 -B control_cruzar_las_parejas.py | diff - cruzar_las_parejas.log
~~~

El [programa](control_cruzar_las_parejas.py) adapta el de DM y usa el cálculo de objetivo de TC. Se comprueban 141 geometrías con $86\le G\le91$, sus histogramas y las edades por la regla local. Se incluyen rayos con muchas partes de tamaño tres, cruces con y sin inserción en la posición $R$, rectas residuales de masa seis y un grupo de ejemplos con un rayo de solo triples.

Para $G$ impar se ensaya también la familia con todas las posiciones mixtas, donde el triple del rayo $i$ está en una transversal con los unitarios de $i+j$ e $i-j$ para cada $1\le j\le(G-1)/2$, con índices módulo $G$. Como dos es invertible módulo $G$, cada pareja de unitarios aparece exactamente una vez. No hay partes residuales de tamaño uno y todos los cruces usan (2) con la columna de cuatro.

Se verificaron 3 315 533 celdas, con 144 cruces que usan una parte uno, 138 que usan un dos y 48 compensaciones, la mitad con ahorros sobre la tira vertical. Los ensayos ilustran la prueba a mano.
