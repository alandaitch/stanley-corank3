# Compensar las esquinas con rectángulos y cuadrados

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ de rango tres sin lazos. Fije un punto $p$ de su simplificación y use por peso en cada punto el tamaño de la clase paralela correspondiente. Las rectas por $p$, quitando ese punto, son los rayos y las que evitan $p$ son las transversales. Sea $g_i$ la masa aportada en el rayo $i$ por los puntos de pesos uno y dos. Ponga $G=\sum_i g_i$.

**Teorema candidato a mano.** Si todas las transversales tienen masa a lo sumo seis, cada $g_i$ es par y $G-\max_i g_i\ge85$, entonces el vector $h$ del complejo de independencia de $N^*$ es una O-sucesión pura.

No se limita la cantidad ni la posición de los puntos de peso tres, llamados triples. Si $p$ tiene peso al menos seis, basta para la hipótesis de las transversales que $h_{r-4}\ge h_{r-5}$, donde $r$ es el rango de $N^*$, por [Contacto y rectángulos](CONTACTO_Y_TRES_CAIDAS.md), CT. Usamos también [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md), TC, [Insertar pesos tres](INSERTAR_PESOS_TRES.md), IT, y [Esquinas para masas pares](ESQUINAS_PARA_MASAS_PARES.md), EP. La instancia que revisó EP y el autor de esta nota encontraron la misma compensación de histogramas. La primera sugirió además aprovechar el borde superior de una tira vertical.

Por IT y EP, §1, basta estudiar pesos uno, dos y tres fuera de $p$, con al menos dos rayos mixtos, que son los de masa residual $g_i>0$ que contienen triples. Primero se construye el tablero residual de TC, retirando todos los triples. Los rayos con $g_i=0$ se recuperan al final. Entre los de masa residual positiva, se llaman activos los mixtos que tienen algún triple en una transversal de tipo $123$ o $1113$.

Conservamos el orden de EP, §1, en los casos previstos allí.

* Si los rayos no activos suman masa residual al menos ocho, van primero los activos, luego los demás mixtos y al final los restantes.
* En otro caso, si alguna masa alcanza ocho, reserve para el final un rayo así y ordene los demás por la regla anterior.
* Si ninguna de las dos opciones sirve, aplique la primera regla sin exigir el umbral de ocho. Llamaremos a este caso el orden de masas pequeñas.

Para $X_i=\sum_{j<i}g_j$, $Y_i=\sum_{j>i}g_j$, en los dos primeros órdenes se cumple $Y_i=0$ o $Y_i\ge8$ para cada activo. En el último orden se tiene $g_i\le6$ y la masa no activa es menor que ocho. En él, para cada activo con $Y_i<8$ hay un mixto inmediatamente anterior $j=i-1$, que también es activo, y
$$
              X_j=G-g_j-g_i-Y_i\ge G-18\ge67.                    \tag{1}
$$
En efecto, la masa anterior es positiva y todos los rayos anteriores a ese activo son activos.

## 2. Compensar un tres

Por EP, §2, en una inserción de un triple del rayo $i$ se trasladan tres filas hacia arriba las columnas a la izquierda de $x=X_i+3P$ y tres columnas a la derecha las demás, donde $P$ cuenta los triples ya insertados en rayos anteriores. Se debe llenar la tira horizontal $H$ de ancho $x$ y altura tres, junto con la vertical $V$ de ancho tres y altura $Y=Y_i$ a su derecha. Ambas empiezan en la base. Las partes residuales de la inserción son unos, doses y treses de suma $X_i+Y_i$. Se agrega un tres por cada uno de los $P$ triples. Cada parte $c$ pide un histograma de edades $[3][c]$ con $[b]=1+t+\cdots+t^{b-1}$. Los rectángulos ordinarios de EP tienen su única marca en la esquina superior derecha.

Usamos la identidad
$$
                 [3]^2+6[2]=[2][4]+[2]^2+4[2]+1 .                 \tag{2}
$$
Al compensar un tres **residual**, las tiras reciben en su lugar un fragmento de longitud uno y otro de longitud dos. En el de área tres se coloca un dominó y una suelta. En el de área seis, tres dominós. Se ajustará en el tablero residual la contribución restante, cambiando seis dominós por un rectángulo de altura cuatro y un cuadrado. En particular la operación conserva tanto las áreas como el histograma total.

Las cuatro excepciones al reparto directo entre $X=X_i$ e $Y$ de EP, §4, admiten las siguientes compensaciones. En la segunda columna figuran todas las partes residuales distintas de tres antes de compensar. Se consignan por separado las partes ordinarias cortas y los dos fragmentos nuevos.

| $(X\bmod3,Y\bmod3)$ | Partes cortas | Ordinaria en $H$ | Fragmento en $H$ | Fragmento en $V$ |
|:---:|:---:|:---:|:---:|:---:|
| $(1,2)$ | ninguna | — | 1 | 2 |
| $(2,1)$ | ninguna | — | 2 | 1 |
| $(1,1)$ | un dos | 2 | 2 | 1 |
| $(2,2)$ | un uno | 1 | 1 | 2 |

Queda espacio en ambas tiras para rectángulos de tamaño tres por tres, incluyendo los $P$ primeros de $H$. En la tercera fila se usa $X\ge4$ por paridad. Cada excepción tiene al menos 28 treses residuales, pues $X+Y\ge85$ es par y las partes cortas suman a lo sumo dos.

### Posiciones y contactos

En $H$ van los treses desde la izquierda, luego la posible parte ordinaria corta y después el fragmento. En este se ponen los dominós verticales en las dos filas inferiores y la fila superior se cubre por un dominó horizontal o una suelta. La fila de la base queda sin marcas. El borde derecho tiene edades a lo sumo una y en el izquierdo la celda de la base está sin marcar. El fragmento no necesita protección superior y protege al rectángulo contiguo de su izquierda.

En $V$ use lo siguiente. Los espacios indicados se completan por rectángulos de tres por tres.

* Si el fragmento mide dos de alto, use abajo tres dominós verticales. La única marca en su primera columna está en la fila de índice uno. En las inserciones posteriores que usen esta misma disposición, los treses verticales empiezan en las filas de índices $2,5,8,\ldots$.
* Si mide uno, se usa horizontalmente un dominó a la izquierda y una suelta a la derecha. En la **primera inserción** del rayo se coloca en la fila $Y-1$. En cualquier otra, en la fila tres. Aquí $Y\ge4$ y $Y\equiv1\bmod3$. La primera columna del fragmento tiene edad uno y está encima de la esquina superior izquierda de un rectángulo de tres por tres. Basta esa edad para protegerla. La primera columna de toda la tira queda sin marcas.

Verifiquemos en especial el borde izquierdo de $V$. En la primera inserción del rayo este borde encuentra al tablero residual a partir de la fila tres. Allí sus edades son al menos dos salvo por la posible fila $Y-1$ del fragmento de altura uno. La celda de la pareja residual previa con que se encuentra ese fragmento está a altura $Y-4$ antes del traslado. En la columna derecha de esa pareja solo los rectángulos de altura cuatro pueden tener edad tres, en sus bases. Si la pareja es la número $j$, la parte apilada con esos rectángulos tiene altura $4f_j\le b_{j+2}-3\le Y-3$ si $f_j>0$, por TC, (4). En efecto la pareja siguiente ya empieza en el rayo de altura $Y$. Por tanto a altura $Y-4$ no puede empezar uno de esos rectángulos. Se requiere a lo sumo una celda sin marca, que está disponible.

En una inserción posterior, el fragmento de altura uno en fila tres ve a su izquierda la esquina inferior derecha de la $H$ anterior, de edad a lo sumo dos, siempre que se hubieran usado rectángulos ordinarios o fragmentos. En las filas a partir de la sexta se mantienen las edades al menos dos del borde izquierdo de $V$. Por la derecha, si hay una $V$ anterior ordinaria, toda su primera columna tiene edades al menos dos. Si la anterior es compensada, sus fragmentos de $V$ tienen el mismo alto porque este depende solo de $Y$ módulo tres. La marca de la fila uno cuando el alto es dos nunca coincide con el comienzo de un tres vertical de la tira nueva. Las partes de $H$ siempre tienen sus sucesoras necesarias en la propia tira. Así los contactos se mantienen por la regla local de EP, §2.

## 3. Elegir las inserciones

Seguimos EP, §4, haciendo primero las inserciones ordinarias de cada rayo, con prioridad para una que tenga un tres residual si existe. Dejamos al final del rayo las excepciones de su tabla, en cualquier orden.

Se hacen los intercambios de tres unos por un tres de EP, §4, con estas precisiones.

1. Al iniciar un rayo mixto, la anterior $H$ y las $V$ del mixto previo no tienen marcas en la base salvo las $V$ ordinarias de puros unos. Las tiras compensadas tampoco tienen marcas allí. Cuando se requiere intercambio con el mixto anterior $j$, mientras $Y_j\ge3$, se usa exactamente el de EP. Cuando el paso actual no dispone de un tres residual se antepone o se pospone una parte corta de $H$ para evitar las marcas, como allí.
2. Para una excepción de tipo $(1,2)$ que sigue en el mismo rayo a una $V$ de puros unos se puede hacer el intercambio interno si $Y\ge3$. En caso de que siga otra excepción de ese tipo tras una nueva $V$ de puros unos se repite la regla. Las excepciones que se convierten así en inserciones ordinarias preceden a las que todavía requieren la tabla. Si $Y=2$, se aplica directamente la compensación, cuyo fragmento inferior en $V$ no exige nada a la derecha.
3. Una $V$ de puros unos de altura dos en el mixto anterior $j$ requiere una regla especial si la primera inserción actual posee un tres residual. En este caso $Y_j=2$ fuerza $g_i=2$, $Y_i=0$ y el rayo actual es activo. Solo ocurre en el orden de masas pequeñas. Toda la tira es horizontal. Si existe una parte corta ordinaria, se elige si va antes o después de los treses para evitar la clase con marcas. Si solo hay treses y hace falta desplazar sus comienzos, compense un tres residual por (2). Ponga el fragmento de ancho uno **primero** y el de ancho dos **último**, con las mismas posiciones de dominós que en el §2. Los treses empiezan ahora en la clase uno en lugar de cero y quedan protegidos frente a las marcas del mixto anterior. No hay nueva petición de los fragmentos. Esta compensación se cuenta también en el §4.

Como en EP, tras un intercambio la tira que recibió un tres abajo en lugar de tres unos pierde su marca de la base y mantiene la protección que podía prestar a otra tira. Si era la primera vertical del rayo, el comienzo de ese tres puede requerir una reserva en el tablero residual. El paso que recibió los unos en lugar del tres se resuelve de forma ordinaria.

Tras esos cambios, en cada rayo se procede de la siguiente manera.

* Si resta una sola excepción y $Y\ge8$, se usa la esquina de EP, §§3–6. Es la última inserción y las previas del mismo rayo fueron ordinarias. Se mantienen las condiciones de EP, entre ellas el uso del primer rayo activo en la cuenta de la tercera reserva de I.
* Si restan al menos dos excepciones, o si $Y<8$, se compensan todas las que resten. Ninguna de ellas separará una esquina de EP en el mismo rayo. Queda permitido repetir las compensaciones porque los contactos del §2 se comprobaron para inserciones sucesivas.

La posible marca en fila uno de una $V$ compensada solo afecta a los contactos ya examinados en el §2. La primera inserción del siguiente mixto solo consulta la base de las tiras anteriores, y su corte pasa a la derecha del bloque anterior entero. Los intercambios posteriores nunca alteran una $V$ compensada.

## 4. Reservas y conclusión

Use $M,\alpha,\beta,\gamma,S$ de TC, §2, para el tablero residual. Cada tres residual de una inserción viene de una transversal $123$ o $1113$, que al quitar los triples deja una de las $M$ transversales de masa tres. Las transversales obtenidas son distintas, de modo que la lista conjunta de treses residuales tiene a lo sumo $M$ elementos. Los intercambios anteriores no cambian este total.

Sea $e$ el número total de compensaciones, incluida la horizontal del §3 si ocurre. Mostramos que pueden apartarse seis treses residuales por compensación, sin utilizarlos para pagar reservas ni para contar esquinas de EP.

* En un rayo con $b\ge2$ excepciones compensadas tras los intercambios, las últimas $b-1$ no consultan al tablero residual. Sobre $H$ hay otra $H$ de base sin marcas y a la derecha de $V$ hay otra $V$ que da la protección necesaria. Estas $b-1$ excepciones disponían antes de (2) de al menos $28(b-1)\ge6b$ treses residuales. El tres que se compensa forma parte de la lista que se cuenta antes de (2).
* Si queda una excepción compensada sola con $Y<8$, o si se usa la compensación enteramente horizontal, vale (1). Los treses ordinarios de $H$ empiezan en $0,3,\ldots$ o en $1,4,\ldots$ en el caso horizontal. Después de los $P$ primeros quedan al menos seis treses residuales en esa tira, pues $X\ge67$ y se ocupan a lo sumo cuatro posiciones por las partes cortas y los fragmentos. En la primera inserción los seis primeros de esos treses residuales empiezan antes de $3P+X_j$, donde comienza el tramo residual de la base anterior por EP, §4. Se eligió la clase de abscisas para evitar las marcas. Si es una inserción posterior, hay una $H$ de base sin marcas encima. En ambos casos se ahorran las seis reservas.

Los pagos de EP, §6, usan a lo sumo un tres residual por petición ordinaria sobre $H$ o a la derecha de $V$. Para las inserciones compensadas se mantiene esta cuenta porque los fragmentos no originan peticiones, y los $P$ treses iniciales de $H$ siguen empezando antes de la posición $3P$. En una primera $V$ compensada, los comienzos de rectángulos ordinarios que podrían pedir protección a la pareja residual están en filas de índice cero o superior a uno. Así no hay interferencia en fila uno con las rotaciones de dominós de EP. Las opciones I, II y III de EP conservan todos sus pagos. En particular I dispone del tres que no consultó al tramo residual en su propia tira $H$ o cuyo pedido ya estaba atendido por el primer rayo. Ninguna inserción que usa esas opciones ha cedido treses de su propia lista para pagar (2).

Se emplean ahora en la construcción residual las cantidades
$$
              \alpha'=\alpha+e,\qquad M'=M-6e
$$
sin cambiar las otras. Se tiene $M'\ge0$ por la cuenta anterior. El área y la igualdad de TC, (3), con el ajuste de (2), dan
$$
           A=12\alpha'+8\beta+4\gamma+2M'+S.
$$
Por ello $12\alpha'\le A$ y $8\alpha'+6\beta\le3A/4$. Son las cotas que se usan en TC, §§3–4, para colocar los rectángulos altos y sus cuadrados de protección. Como todas las masas son pares, $q=A/4$ en TC y no hace falta ninguna ganancia para los cuadrados. Para las $N_1$ opciones I de EP se tiene $2N_1\le M'$ por sus treses propios y
$$
            A/4-(3\alpha'+2\beta+\gamma)=(2M'+S)/4\ge N_1 .
$$
Por tanto se conserva el espacio para los dominós de I, aplicando la liberación de cuadrados de EP, §5. Se retienen $M'+\beta$ dominós, suficientes por la cuenta de reservas y los $\beta$ rectángulos de altura tres. Los demás se parten como en EP.

Queda el histograma de TC con los ajustes indicados y las tiras de todas las inserciones, que por (2) suman el histograma correcto. La primera columna no tiene marcas en filas múltiplos de tres, como en EP, pues el primer rayo mixto se inserta por rectángulos ordinarios con $X_1=0$ y toda $H$ posterior tiene la base sin marcas. Se anteponen los rayos de solo triples como en EP, §6. Finalmente CT, §2, da el ideal puro buscado. $\square$


## 5. Control auxiliar

El [programa](control_compensar_las_esquinas.py) amplía el control de EP y usa las funciones de ejemplos de este y la de objetivo de TC. El [registro](compensar_las_esquinas.log) se reproduce desde la carpeta de la nota con Python 3.12 y las aserciones activas.

~~~sh
python3 -B control_compensar_las_esquinas.py | diff - compensar_las_esquinas.log
~~~

Para $X\in\{92,94\}$, $Y\in\{2,4,8,10\}$ se toman dos unitarios en cada rayo y se añaden uno, dos, cinco o doce triples al rayo que separa ambas masas. Cada triple de ese rayo recibe todas las partes de tamaño tres que permite la masa residual, mediante traslaciones cíclicas en tres grupos de unitarios. Se añade un triple activo en cada rayo anterior y se comprueba que ninguna pareja se reutilice. Hay otro caso con $X=90,\ Y=0$ para la compensación enteramente horizontal. Se prueban además las 54 geometrías de EP. En el conjunto de los ensayos se realizaron 39 compensaciones por cada una de las cuatro filas de la tabla y una horizontal. Se verificaron las edades de las 1 747 423 celdas de los 87 tableros y el histograma completo en cada caso. Los ensayos no intervienen en la prueba.
