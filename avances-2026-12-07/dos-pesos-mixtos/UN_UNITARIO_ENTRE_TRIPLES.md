# Un unitario entre dobles y triples de varios rayos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado sin umbral

Sea $N$ de rango tres sin lazos. En su simplificación el peso de un punto es la multiplicidad de su clase paralela. Fije un punto $p$ y llame rayos a las rectas por $p$ sin el propio $p$. Las rectas que evitan $p$ son las transversales, incluidas las de dos puntos.

**Teorema candidato a mano.** Si las transversales tienen masa a lo sumo seis y fuera de $p$ hay a lo sumo un punto de peso uno, entonces el vector $h$ del complejo de independencia de $N^*$ es una O-sucesión pura.

Como en [Contacto y rectángulos](CONTACTO_Y_TRES_CAIDAS.md), CT, §1, la condición de las transversales se cumple en particular si $p$ tiene peso al menos seis y $h_{r-4}\ge h_{r-5}$, con $r$ el rango del dual. No se exige cota inferior de masa, ni que los puntos de peso tres se sitúen en pocos rayos. La prueba usa [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md), TC, y [Esquinas para masas pares](ESQUINAS_PARA_MASAS_PARES.md), EP, para las identidades y el método de inserción. Aquí las disponibilidades se prueban directamente.

Los pesos fuera de $p$ no superan cinco porque cada punto tiene otro en un rayo distinto. Retire los de pesos cuatro y cinco, que de existir ocupan un único rayo. En ese caso todos los de peso tres fuera de $p$ también están en ese rayo. Volveremos al final a los pesos retirados. Llamamos unitario, doble y triple a un punto exterior de peso uno, dos y tres, respectivamente.

Para un orden de los rayos de masas actuales $g_i$ se usa el tablero de CT, §2. El rayo $i$ aporta $g_i$ columnas de altura $\sum_{j>i} g_j$ alineadas en la base, y las coordenadas empiezan en cero. Una edad es la distancia mínima desde la celda a una marca subiendo o avanzando a la derecha. Las marcas tienen edad cero y cada otra edad debe ser uno más el mínimo de las edades de las vecinas de arriba y derecha presentes. Se requiere que haya alguna. Por CT basta realizar el histograma de edades dado por la suma de CT, (1), sobre las transversales. En lo que sigue $[a]=1+t+\cdots+t^{a-1}$. Al incorporar un punto de peso $a$ se añade un término $[a][c]$ por cada transversal que lo contiene y tiene masa $c>0$ aparte de ese punto. Esto se deduce de CT, (1), por sustracción y vale también si antes solo había un punto de esa transversal.

## 2. El tablero sin triples

Retire también los triples y conserve por ahora solo los rayos de masa positiva. Si hay unitario, su rayo se pone al final. Los demás rayos solo tienen dobles. Asignaremos una pareja de columnas a cada doble. Si hay una columna del unitario es de altura cero. Para una pareja correspondiente a un doble $a$ en el rayo $i$ escriba $D_a$ para el número de dobles en rayos posteriores. Su altura es $2D_a+\epsilon_a$ donde $\epsilon_a=1$ si hay un unitario en un rayo posterior y cero en otro caso.

A cada transversal de tipo $222$ o $122$ asígnele el doble que aparece en el primero de sus rayos. Escriba $\alpha_a,\beta_a$ para los conteos respectivos asignados a $a$. En el segundo tipo el unitario está al final y los dos dobles son de rayos distintos del suyo. Como la pareja de $a$ con el unitario no se repite, y tampoco las de $a$ con dobles posteriores,
$$
        \beta_a\le\epsilon_a,\qquad 2\alpha_a+\beta_a\le D_a .
$$

Llene cada pareja desde abajo, con una marca en la esquina superior derecha de cada rectángulo.

* Si $\epsilon_a=1$ use primero un rectángulo de altura tres si $\beta_a=1$, o un dominó horizontal si $\beta_a=0$.
* Apile luego $\alpha_a$ rectángulos de altura cuatro y $D_a-2\alpha_a-\beta_a$ cuadrados de lado dos.

Se cumplen las edades por suma de distancias al vértice marcado de cada pieza. Las filas superiores de una pareja tienen en el borde superior de cada pieza edades uno y cero. En la columna derecha de un rectángulo de altura cuatro hay que proteger las dos primeras filas, desde abajo, con edades a la derecha al menos dos y uno si existen. Considere primero el caso con unitario. Los rectángulos de altura cuatro empiezan en filas impares. Toda pareja siguiente de altura positiva tiene en su primera columna edades al menos dos en las filas impares y al menos uno en todas las filas, incluida la base. Esto también protege la fila inferior de un rectángulo de altura tres, que solo pide una celda sin marca. Sin unitario las piezas tienen altura dos o cuatro desde la base y la protección para las alturas cuatro se lee en filas pares. La primera columna de cada pareja está siempre sin marcas.

Para comprobar el histograma, empiece contando un cuadrado por cada pareja de dobles de rayos distintos y un dominó por cada pareja de un doble y el unitario de rayos distintos. En una transversal $222$ la contribución correcta de TC, (3), es $[2][4]+[2]^2$, que cambia dos de los tres cuadrados por un rectángulo de altura cuatro. En una $122$ es $[2][3]+[2]$, que cambia un cuadrado y un dominó por un rectángulo de altura tres. Son exactamente las sustituciones efectuadas. Estos tipos agotan las transversales residuales de más de dos puntos.

## 3. Orden y presupuesto de dominós

Con unitario, para cada rayo $i$ de solo dobles en el tablero residual sean

* $d_i$ el número de sus dobles,
* $b_i$ el número de ellos que participan en una transversal de tipo $122$,
* $t_i$ el número de triples retirados de ese rayo que están con el unitario y un doble en una transversal $123$.

La pareja formada por el unitario y cualquier doble solo se usa una vez. El doble de cada transversal contada por los $t_i$ pertenece a uno de esos rayos de solo dobles. Por tanto
$$
                      \sum_i t_i\le\sum_i(d_i-b_i).                   \tag{1}
$$
Por el §2 hay al menos $d_i-b_i$ parejas de columnas del rayo $i$ con un dominó en la base, cualquiera que sea el orden de los rayos.

Hace falta elegir el orden solo si el rayo del unitario tiene masa residual uno y algún $t_i$ es positivo. En ese caso hay por lo menos dos rayos de dobles, puesto que un triple y un doble en una transversal con el unitario deben estar en rayos distintos. Tome una lista circular arbitraria de los rayos de dobles. Por (1) hay dos consecutivos $j,i$ en ese orden con
$$
                              t_i\le d_j-b_j .                        \tag{2}
$$
En efecto, la suma de las desigualdades estrictas contrarias contradice (1). Póngalos como los dos últimos rayos de dobles, inmediatamente antes del unitario. Elija $t_i$ parejas del rayo $j$ con dominó en la base.

Cuando se retiraron pesos cuatro o cinco hay, como mucho, un rayo que tenía triples. Si es un rayo de dobles lo ponemos primero entre esos rayos. Esto es compatible con (2) porque, de haber por lo menos dos rayos de dobles, se puede dejar al final uno con $t_i=0$. Si hay solo un rayo de dobles y el unitario tiene masa residual uno, todos los $t_i$ son cero. Si el rayo de los pesos altos es el del unitario se mantiene último. Sin unitario ordenamos los rayos para poner primero el de los pesos altos si tiene masa residual positiva.

## 4. Agregar los triples

Recorra los rayos residuales en el orden fijado. Para cada triple que se repone en un rayo, sea $X$ la masa residual anterior, $Y$ la posterior y $P$ el número de triples repuestos en los rayos anteriores. Use la inserción de EP, §2, con $x=X+3P$. Se suben tres filas las columnas de abscisa menor que $x$ y se trasladan tres columnas a la derecha las restantes. Se completa abajo con una tira horizontal $H$ de ancho $x$ y altura tres, seguida de una tira vertical $V$ de ancho tres y altura $Y$. En cada nueva inserción del mismo rayo se repite el procedimiento con el mismo $x$.

Cada uno de los $P$ triples previos exige $[3]^2$, pues dos triples en rayos distintos solo pueden formar una transversal de dos puntos. En las tiras llamamos parte de longitud $c$ a un rectángulo de tres por $c$, con $c$ medido horizontalmente en $H$ o verticalmente en $V$. Se marca su esquina superior derecha. Dará $[3][c]$ salvo por un cambio indicado más abajo. Los dobles exteriores al rayo actual exigen partes de dos y el posible unitario de otro rayo, una parte de uno. La única modificación ocurre en las transversales $123$ por el triple actual, donde un dos y un uno se reemplazan por un tres.

**Sin unitario exterior al rayo actual.** Use en $H$ los $P$ treses y complete $H,V$ con doses. Si el rayo actual es el del unitario y algún tres de $H$ empieza debajo de una marca, se usará el ajuste del §5.

**Con unitario en un rayo posterior y $Y\ge3$.** Use igualmente en $H$ los $P$ treses seguidos de doses. En $V$ ponga doses seguidos por un uno arriba. Si hay una transversal $123$ por este triple, ponga en cambio un tres en la base de $V$ y complete con doses. El recuento es válido aunque el doble de esa transversal estuviera en un rayo anterior, pues solo importa la lista de las longitudes.

**Con $Y=1$.** Esto solo ocurre en el último rayo de dobles $i$ y con el unitario solo en el último rayo residual. Ponga siempre el uno en $V$, y en $H$ ponga los $P$ treses y luego los doses. Antes de corregir, aun para los $t_i$ triples del §3 se están contando un uno y un dos en lugar de un tres. Se hace la siguiente corrección conjunta, en la **primera** inserción de un triple de $i$ si $t_i>0$.

Inmediatamente encima de la parte de doses de $H$ quedan las bases residuales del rayo $j$ del §3 en las últimas $2d_j$ abscisas. En efecto cada inserción anterior trasladó tres columnas a la derecha la franja de $j$, incluso al insertar en el propio $j$. Todas esas abscisas incluyen completas las parejas, pues los doses empiezan en $3P$ y las masas residuales anteriores son pares. En cada una de las $t_i$ parejas elegidas quite la marca del dos de $H$. Así ese rectángulo de altura tres se une al dominó de la base residual haciendo un rectángulo de altura cuatro, con la marca de ese dominó. El cambio de histograma en la unión es
$$
      [2][4]-[2][3]-[2]=[3]^2-[3][2]-[3] .                           \tag{3}
$$
Por tanto se han pagado todas las transversales $123$ de ese rayo, incluso si sus triples se reponen después.

## 5. Verificación de los contactos

Las comprobaciones siguientes justifican los productos usados en (3) y en las partes ordinarias.

* El corte no separa ninguna pareja del tablero residual. En el primer paso de un rayo nuevo las tiras del anterior quedan enteras a la izquierda. En la repetición de un mismo rayo la anterior $H$ queda a la izquierda y la anterior $V$ queda a la derecha. Ninguna marca necesaria de una tira está en la otra. Los rectángulos alargados de (3) se mueven junto con sus dominós en cada paso posterior.
* A partir de la fila tres el borde izquierdo de $V$ encuentra las columnas trasladadas. Si hay contacto, en ese borde las edades son al menos dos. En la columna antigua que queda a su izquierda solo pueden requerir protección las edades hasta tres. En efecto, en el primer corte la última columna de la izquierda es la derecha de una pareja residual, salvo la posible parte baja de tiras anteriores que ya tienen su marca en la propia pieza. En las repeticiones esa columna termina una parte horizontal con edades a lo sumo tres. Para (3) se tiene $Y=1$ y encima de esa fila no hay contacto.
* A la derecha de $V$ solo un tres requiere protección, en su fila inferior. La vecina, si existe, es de la primera columna de una pareja residual o de una tira $V$ anterior. Está sin marcar. Entre las piezas verticales de una misma tira se mantiene la regla local porque la fila superior de cada una tiene edades $2,1,0$ y la inferior de la siguiente solo puede tener una marca en su última columna.
* En $H$ todas las piezas ordinarias son de altura tres. El único pedido superior de cada tres es una celda sin marca encima de su primera columna. En la parte de doses no hace falta protección arriba. Los rectángulos de altura cuatro de (3) tienen a su derecha, en las filas cero y uno, edades al menos dos y uno cuando hay vecinas. Si son los últimos, la primera edad de $V$ es dos y no hay vecina en la fila uno. En la fila dos se baja a edad uno en el extremo derecho, y en la tres el dominó conserva sus edades. Las demás uniones horizontales solo piden una celda sin marca en la base de la pieza siguiente, incluida $V$ si está presente.

### Los comienzos de treses

En la primera inserción de un rayo los $P$ comienzos de treses de $H$ están en abscisas menores que $3P$. Antes del traslado, la base en esas abscisas consta de celdas de tiras anteriores. En efecto, si hubo alguna inserción previa y la última de ellas tenía $P'$ triples anteriores en otros rayos, su $H$ mide al menos $3P'$ y a continuación están todas las tiras verticales de su rayo, una por cada triple allí. Esa base no tiene marcas salvo si $Y=1$ en el rayo anterior. En las repeticiones de un rayo se encuentra arriba la base de una $H$, siempre sin marcas.

El único caso pendiente es así la primera inserción de un triple en el rayo del unitario después de una inserción con $Y=1$. Las posibles marcas están en las terceras columnas de las tiras $V$ de ancho tres, en una sola clase módulo tres. Si esa clase es la de cero, anteponga un dos en $H$ y luego los $P$ treses, seguidos por los demás doses. Hay al menos un dos porque el rayo anterior tenía dobles. Todos los comienzos siguen siendo menores que $3P$. Así se mantienen las edades también en este caso.

### Rayos sin masa residual y pesos altos

El tablero inicial podía ser vacío. Si hay celdas, su primera columna no tiene marcas en la base ni en las filas de índice múltiplo de tres. Esta propiedad se mantiene al trasladarla hacia arriba y agregar una $H$ sin marcas en la base, o al anteponer una $V$, cuya primera columna nunca tiene marcas. Reincorpore ahora los rayos que solo tenían triples entre los pesos de uno a tres. Se anteponen por rayos completos, usando para cada triple tres columnas nuevas con todas sus partes de tamaño tres abajo y las de tamaño uno o dos encima, como en [Insertar pesos tres](INSERTAR_PESOS_TRES.md), §4. Los treses empiezan en filas múltiplos de tres y quedan protegidos. La propiedad de la primera columna se mantiene.

Si hay pesos cuatro o cinco, todos son de un mismo rayo y no hay triples en ningún otro. Si ese rayo ya tiene peso positivo está primero por el §3 o por el paso anterior, o está último y se traspone todo el tablero para que quede primero. Si no lo hay se abre al principio. Para cada peso alto se anteponen sus columnas con las partes correspondientes, todas de tamaño a lo sumo dos. Las edades del borde derecho no superan uno, de modo que no requieren protección. Se llega al histograma indicado en el §1 y CT, §2, da el ideal puro. $\square$


## 6. Control auxiliar

El [programa](control_un_unitario_entre_triples.py) comprueba que las incidencias no repitan parejas, completa las transversales de dos puntos y evalúa CT, (1), directamente en las rectas originales. En la construcción conserva únicamente las marcas. Al terminar vuelve a calcular cada edad desde los bordes y compara la distribución completa. El [registro](un_unitario_entre_triples.log) se reproduce desde esta carpeta con Python 3.12 y las aserciones activas.

~~~sh
python3 -B control_un_unitario_entre_triples.py | diff - un_unitario_entre_triples.log
~~~

Se usaron 3 115 ejemplos pequeños con incidencias elegidas por semilla fija, 30 ejemplos de igualdad en (1) y otros 49 ensayos con pesos altos, con repeticiones. En los de igualdad el unitario comparte rayo con un triple y cada otro rayo tiene $n$ dobles y $n$ triples. Cada triple de esos rayos está con el unitario y un doble del rayo siguiente en orden circular. Se ensayó hasta $n=31$. En total se verificaron 1 602 379 edades, con 1 247 rectángulos alargados y 124 tableros que usaron varios simultáneamente. Estos ensayos no intervienen en la demostración.
