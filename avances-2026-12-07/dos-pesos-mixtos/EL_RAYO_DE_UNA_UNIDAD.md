# El rayo de una unidad residual

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y elección del orden

Sea $N$ de rango tres sin lazos. Los pesos de los puntos de su simplificación son los tamaños de las clases paralelas. Fije un punto $p$ y llame rayos a las rectas por $p$ sin el propio $p$. Sean $g_i$ las masas de los rayos que se obtienen contando solo los pesos uno y dos, y $G=\sum_i g_i$. Las transversales son las rectas que evitan a $p$.

**Teorema candidato a mano.** Suponga que cada transversal tiene masa a lo sumo seis, que $G-\max_i g_i\ge85$ y que a lo sumo una de las masas $g_i$ es impar. Entonces el vector $h$ del complejo de independencia de $N^*$ es una O-sucesión pura.

El paso nuevo es una única masa impar de valor uno. Los demás casos son [Compensar las esquinas](COMPENSAR_LAS_ESQUINAS.md), CE, y [Compensaciones con una masa impar](COMPENSACION_CON_MASA_IMPAR.md), MI. Usaremos también [Esquinas para masas pares](ESQUINAS_PARA_MASAS_PARES.md), EP, y [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md), TC.

Sea $R$ el rayo de masa residual uno y $n$ el número de unitarios exteriores a $R$ entre los demás rayos. Es par. Si $n=0$ sirve [Un unitario entre dobles y triples](UN_UNITARIO_ENTRE_TRIPLES.md). Supondremos $n\ge2$. Como en CE, §1, se redujo a los pesos uno, dos y tres fuera de $p$ con al menos dos rayos mixtos, es decir, de masa residual positiva que contienen triples. Un rayo activo es uno con algún triple en una transversal $123$ o $1113$.

Ordenamos los rayos de masa residual positiva. Reservamos un rayo par $D$ junto con $R$ para las dos últimas posiciones y usamos sobre los demás la regla de poner primero los activos, luego los otros mixtos y finalmente los no mixtos.

* **Orden I.** Si hay un rayo de masa al menos ocho, tómelo como $D$ y termine en $R,D$. Si todas las masas son menores que ocho y todos los rayos pares son activos, elija cualquier $D$ y termine también en $R,D$.
* **Orden II.** En los demás casos elija un rayo par no activo como $D$ y termine en $D,R$. Se tiene $g_D\le6$.

Hay por lo menos dos rayos pares por la hipótesis sobre $G-\max g_i$. Sean $X_i,Y_i$ las sumas residuales antes y después de $i$. Antes de los dos rayos reservados $X_i$ es par e $Y_i$ es impar al menos tres. Si en ese sector hay un activo, el primero es activo. En el orden I con $g_D\le6$ el anterior inmediato $j$ a $R$ es activo y
$$
                    X_j=G-1-g_D-g_j\ge G-13 .                       \tag{1}
$$
Esto usa que en ese caso todos los rayos pares son activos.

## 2. Insertar y compensar

Partimos del tablero de TC sin los triples. Una inserción en el rayo $i$ requiere las dos tiras $H,V$ de EP, §2, con capacidades $X=X_i,\ Y=Y_i$, aparte de los $P$ treses adicionales en $H$ por los triples ya insertados en otros rayos. Los ordinarios de longitud $c$ aportan $[3][c]$, con $[b]=1+t+\cdots+t^{b-1}$. Usamos la tabla de CE, §2, para las cuatro excepciones al reparto directo y la misma compensación
$$
                  [3]^2+6[2]=[2][4]+[2]^2+4[2]+1 .                  \tag{2}
$$
Antes de los dos últimos rayos aplicamos MI, §2, con sus intercambios de tres unos por un tres, sus esquinas para una excepción aislada y sus compensaciones para excepciones repetidas. La sustitución corta de MI para $Y=5$ sigue disponible porque la primera pareja residual del rayo en cuestión tiene esa altura.

En el último rayo todas las partes van a $H$, incluso si $X$ es impar. Seguimos CE, §3, haciendo las inserciones ordinarias antes de las excepciones en cada rayo y dando prioridad a un paso ordinario con un tres residual si existe. Si para proteger el comienzo de los treses de la primera $H$ se encuentra en el mixto anterior una $V$ de puros unos de altura al menos tres, se aplica el intercambio o desplazamiento de CE, §3. Si la altura de esa $V$ es uno o dos, el mixto actual es el último rayo. Se desplazan los comienzos mediante una parte corta si está disponible. Si solo hay treses y es necesario el desplazamiento, se usa la compensación enteramente horizontal de CE, §3. En este caso la masa anterior al penúltimo rayo es $G-1-g_D$. En el orden I se tiene $g_D=2$ y en el II se tiene $g_D\le6$. Luego sobran los seis treses iniciales residuales que no consultan la base antigua de TC, tal como en CE, §4. Si entre el último mixto y el actual queda algún no mixto, la altura posterior al último mixto es por lo menos tres.

### El penúltimo rayo

En el orden II se inserta en $D$ con $Y=1$ solo si $D$ es mixto. No es activo. Las partes residuales suman un número impar y valen uno o dos. Se puede enviar un uno a $V$. Para proteger la primera $H$ con un desplazamiento se dispone de una parte corta en $H$ pues $X\ge G-7$.

En el orden I se inserta en $R$, si es mixto, con $X,Y$ pares y $Y=g_D$. Se aplican los intercambios de CE, §3. Si quedan al menos dos excepciones se compensan todas como allí. Cuando solo queda una y $Y\le6$ se compensa también, con las seis reservas ahorradas por (1) como en CE, §4. En efecto incluso después de las partes cortas y los fragmentos de (2) hay seis treses residuales al principio de la serie de treses de $H$, a continuación de los $P$ adicionales, que no requieren una reserva. Si queda solo una excepción y $Y\ge8$, se aplica el §3 de esta nota cuando sea la primera inserción en $R$. En cualquier otra inserción del mismo rayo se puede usar la opción simple de EP con los contactos y el intercambio interno de CE. Como siempre, la esquina que no se compensa queda al final de las inserciones de su rayo.

## 3. La columna sin pareja del orden I

El corte para insertar en $R$ se hace antes de su única columna residual, de altura par $Y=g_D$. No se la empareja horizontalmente porque la siguiente tiene altura cero. El corte en el rayo final $D$ se hace a la derecha de esa columna, que queda entera. Ningún comienzo de tres de la última $H$ puede afectar a la columna, pues estos comienzos están al menos tres posiciones antes del extremo y la columna ocupa la última posición de la parte anterior.

En la primera inserción en $R$ se pueden necesitar algunas celdas sin marca de esta columna, a la derecha de la nueva $V$. A cada una se le reservará un dominó vertical que comience allí. En el caso ordinario son los comienzos de los treses verticales. Cuando se compensa por (2) ocurre lo mismo, pues los fragmentos de altura uno y dos de CE no piden protección. En particular el primer pedido podría estar en fila dos en vez de cero. Los índices pedidos distan al menos tres y el último es a lo sumo $Y-3$.

Si la primera inserción es la única excepción que requiere esquina, con $Y\ge8$, sean $a=1,2$ los anchos en $H$ de la tabla de CE. Para $a=1$ usamos I de EP y para $a=2$ una variante de la pieza corta de MI. Escribimos solo las edades de $H,V$ desde arriba.

~~~text
a=1   210  321  0432   1321   2432
a=2   210  321  432    321    00432  11321  22432
~~~

La primera opción recibe dos treses, la segunda tres. Las primeras dos filas desde abajo de la columna antigua deben ser un dominó vertical, igual que las siguientes dos. La segunda opción pide además una celda sin marca en fila cuatro, para la que reservamos otro dominó vertical. En efecto las edades derechas del dibujo de $a=2$ son $2,1,2,1,2,1,0$ desde abajo. Los dos unos inferiores ven sendas marcas a la derecha en las filas uno y tres. Las edades de la primera columna de $V$ son al menos dos desde la fila tres en ambos dibujos. No se pide protección encima de $H$. Los demás treses de $V$ empiezan en fila cinco o siete y avanzan de tres en tres. Si hay que poner un uno adicional arriba de la segunda opción se dispone de la fila necesaria. Las demás uniones con las partes ordinarias se comprueban como en EP.

En todos los casos el número $m$ de pedidos de la columna aislada es a lo sumo la cantidad de treses residuales de esa inserción y $m\le n$. Para ver la última desigualdad, antes de los intercambios cada tres provenía de al menos un unitario en otro rayo, distinto para cada tres. Si la primera tira recibiese un tres por intercambio posterior porque era de puros unos, solo tendría ese pedido y $n\ge2$.

### Las sueltas necesarias

El número $S$ de sueltas de TC, §2, satisface
$$
                                S\ge n .                              \tag{3}
$$
Sea $l$ la cantidad máxima de unitarios en un rayo distinto de $R$. Para $l\ge3$, los $l$ puntos del rayo elegido determinan con el unitario de $R$ otras tantas transversales distintas, cada una con al menos una contribución a $S$. Cada uno de los restantes $n-l$ unitarios forma al menos $l-1$ parejas con el rayo elegido en transversales que no pasan por el unitario de $R$. Una de estas transversales con $b$ unitarios contiene a lo sumo $b-1$ parejas de ese tipo y contribuye $\lfloor b/2\rfloor\ge(b-1)/2$. Resulta $S\ge l+(l-1)(n-l)/2\ge n$.

En otro caso $l=2$ y hay $n/2$ rayos con dos unitarios. Hay $n^2/2$ parejas de unitarios entre rayos, contando el de $R$. Para $n\ge10$ basta $S\ge n^2/10$ por TC. Para $n=8$ la misma cota da $S\ge7$ y $S$ es par. Para $n=6,4$ hay a lo sumo cuatro unitarios en cada transversal y $S\ge(n^2/2)/3$, suficiente por paridad. Para $n=2$ las dos parejas van por separado.

Tras reservar los $m$ dominós se completan los huecos de la columna con dominós verticales y una suelta por hueco impar. El número de sueltas usado es par y a lo sumo $m+1$. Si $m$ es par es a lo sumo $m$ y si $m$ es impar es a lo sumo $n$ por paridad de $n$. Por (3) basta $S$. Si no hay inserción en $R$ y una pieza de TC pidiera la fila cero de esa columna, se puede dejar allí el primer dominó del emparejamiento sin sueltas. En el §5 evitaremos incluso esa petición.

## 4. La última fila de parejas del orden II

En este orden la franja de $D$ en el tablero residual tiene altura uno y ancho par $g_D\le6$. El único cambio necesario en esta franja puede proceder de la primera $H$ del rayo $R$. Sus peticiones superiores son los comienzos de treses ordinarios. Si alcanzan esta franja, reserve a partir de cada posición pedida un dominó horizontal hacia la derecha. Son factibles porque esas posiciones distan al menos tres y la última queda al menos tres posiciones antes del fin de $H$. Se pagan con los treses residuales correspondientes. En el §5 se evita que haya otra petición en la franja de $D$.

Cubra los intervalos libres por dominós horizontales y una suelta por longitud impar. Se requieren a lo sumo seis sueltas, y una cantidad par. Si no se llegó a pedir ninguna posición, no se necesita ninguna suelta. En caso contrario $n\ge6$. En efecto esa petición tiene abscisa al menos $3P+G-1-g_D$ antes del traslado de $H$, con $P$ como en el §2. La serie de treses empieza en abscisa a lo sumo dos. Se necesitan por tanto más de veinte treses residuales en la inserción, pues $G-1-g_D\ge G-7$. Antes de los intercambios había al menos esa cantidad, porque esta es la última etapa y solo puede ceder treses. Cada uno usaba un unitario distinto fuera de $R$. Vale (3) para ambos órdenes, así que alcanzan las sueltas.

## 5. Capacidad del tablero residual

Se usan las cantidades de TC, §§2–4. Las columnas se emparejan desde la izquierda, incluyendo una de altura cero al final si es necesario. En el orden I la columna de $R$ se empareja con una vacía. En el orden II todas las parejas de altura positiva tienen alturas iguales dentro de la pareja. En ambos órdenes
$$
                 L=A-4q=G-1,\qquad q=\sum_j\lfloor b_j/2\rfloor ,
$$
con $A$ el área y $b_j$ la altura común disponible en la pareja. En efecto hasta llegar a $R$ todas las parejas completas tienen altura impar. En el orden I se añade la pérdida $g_D$ de la columna aislada.

Llamemos $e$ al número de compensaciones por (2), incluida la enteramente horizontal si la hay. Llamemos $N_1$ a la cantidad de opciones I del §3 de EP en las parejas ordinarias, excluyendo la columna aislada. En la construcción se emplean $\alpha'=\alpha+e$ y $M'=M-6e$. Se requiere
$$
        x=(3\alpha'+2\beta+\gamma+N_1-q)_+
$$
de ganancia en cuadrados, igual que en MI, §4.

Si $e+N_1>0$ se tiene $28(e+N_1)\le M$, como en MI, §3, también para la compensación horizontal que usa una inserción de puros treses. El argumento de MI, (2), con $a\ge28$ treses de una de esas inserciones se mantiene. Ahora basta $G\ge3a+1$, pues puede tratarse del rayo $R$. Con la misma notación $B=2M+S+2\beta$ obtenemos
$$
 B\ge a(G-4)/20,\qquad
 B-12e-4N_1\ge 11B/14\ge11(G-4)/10\ge G .
$$
En efecto la suma de masas ajenas a cada uno de los $a$ unitarios elegidos es al menos $a(G-3a/2-2)$ y sirve la cota de TC, (7). Así $4x\le2\beta$ y también $4x\le G$, esto último por $2M\ge12e+4N_1$.

Se colocan los rectángulos de altura cuatro y los cuadrados de protección como en TC. Las desigualdades $12\alpha'\le A$, $8\alpha'+6\beta\le3A/4$ siguen de la cuenta de área de CE. Para los rectángulos de altura tres use solo las capacidades básicas
$$
               w_j=\max(0,\lfloor(b_{j+1}-\ell_j)/3\rfloor)
$$
de TC, §4, **sin** la plaza adicional para la altura siguiente uno. Por tanto ningún rectángulo de altura tres pide protección en la columna aislada ni en las parejas de altura uno. Las cotas de TC, (5), para $\sum w_j$ y $\sum\lfloor w_j/2\rfloor$ se deducen con las capacidades básicas, pues allí se descuentan ya hasta cuatro unidades por cada término positivo antes de la parte entera. Por ello si $x\le\beta/2$ se obtiene la ganancia necesaria.

Si $e=N_1=0$, basta TC, §5, con la siguiente verificación sobre la ausencia de la plaza adicional y el cambio de orden. La pérdida $L$ es la misma. Como hay una única masa impar y al menos tres unitarios, el único caso de TC en que podría faltar $B\ge L$ es el de dos unitarios en un rayo y un tercero en $R$. En ese caso TC, §5, da $x\le\beta$ y $2x\le\beta+2$. Hay al menos dos parejas de altura impar con capacidad básica positiva. En efecto las primeras dos tienen $b_{j+1}\ge85-5$ y si $\ell_j>0$ se cumple $b_{j+1}\ge\ell_j+3$ por TC, (4), incluida la modificación para una única copia de altura cuatro. Esto da (6) de TC sin la plaza adicional. Si $B\ge L$ se usa directamente $4x\le2\beta$.

## 6. Reservas y cierre

Como en EP y MI se liberan los cuadrados de protección que admiten la separación en los cortes de inserción. Las parejas completas antes de las zonas de los §§3–4 tienen altura al menos tres y admiten las rotaciones de la base. Las reservas para los rectángulos de altura tres de TC no superan $\beta$. Para las opciones I de las parejas ordinarias sigue valiendo la tercera reserva de EP, pues un rayo activo en el sector inicial con $X,Y>0$ está precedido por un primer rayo activo. Las nuevas esquinas de la columna aislada solo piden dos o tres reservas, pagadas por sus propios treses.

Los pagos de seis treses residuales por compensación están separados de las reservas. Para $b\ge2$ excepciones compensadas en un mismo rayo se cuenta con los $28(b-1)\ge6b$ treses de las posteriores a la primera, como en CE, §4. Los casos de compensación aislada son los ya cubiertos en el §2. Las demás peticiones se pagan por EP, §6, y CE, §4, contando asimismo los comienzos de treses que ahora se protegen en los §§3–4. Por tanto se han reservado a lo sumo $M'+\beta$ dominós.

Puede ocurrir que el primer rayo del orden no sea mixto. Para anteponer los rayos de solo triples se empieza, como en EP, con la tira de la primera inserción que se vaya a anteponer. Si hay $P_0$ triples ya insertados, ponga antes sus $P_0$ partes de tamaño tres, luego los treses residuales y después el resto. Las primeras $3P_0$ filas de la primera columna del tablero construido contienen en las posiciones múltiplos de tres las bases de las primeras columnas de las $H$ de las $P_0$ inserciones. Están sin marcas. Si el primer rayo era mixto ya valía la condición de EP. En caso contrario, los demás pedidos son en la primera columna residual en filas múltiplos de tres. En rectángulos y cuadrados ya están protegidos. En dominós horizontales reserve los correspondientes con cargo a esos treses residuales, que aún no se habían usado para ninguna reserva ni compensación. Si la base se había rotado en esa pareja, el único pedido que puede alcanzarla es en fila cero y se conserva el dominó vertical respectivo. Los respectivos treses de las transversales por rayos de solo triples también estaban incluidos en la cota $M$ por EP, §2. Así la cota total de reservas no cambia.

Si se usaron $s_0$ sueltas en el §3 o el §4, tenemos $s_0\le S$ y $s_0$ par. Quedan antes de partir los dominós $M'+\beta+(S-s_0)/2$ de ellos. Se conservan $M'+\beta$, incluidas las reservas, y se parten los demás. Esto deja las edades correctas. El resto de los rayos de solo triples se antepone como en EP. La identidad (2) y las verificaciones anteriores dan el histograma necesario y [Contacto y rectángulos](CONTACTO_Y_TRES_CAIDAS.md), §2, concluye. $\square$

## 7. Control auxiliar

Desde esta carpeta, con las aserciones activas y el módulo de TC presente, se puede reproducir el [registro](el_rayo_de_una_unidad.log).

~~~sh
python3 -B control_el_rayo_de_una_unidad.py | diff - el_rayo_de_una_unidad.log
~~~

El [programa](control_el_rayo_de_una_unidad.py) importa de TC la función que computa el objetivo por transversales. Genera 48 ejemplos en orden I con $X=92,94$, $Y=2,4,8,10,14,16$ en $R$ y $1,2,5,12$ triples allí. Las transversales de esos triples se construyen por traslaciones para producir muchas partes de tamaño tres. Agrega tres ejemplos en orden II y dos ejemplos en orden I, uno con dobles y otro con un rayo de solo triples. En cada uno comprueba las dimensiones, las edades por sucesoras y el histograma de todo el tablero. En total son 1 664 118 celdas. Se usan las dos esquinas del §3 en dos y seis ocasiones respectivamente, las cuatro parejas de residuos de las compensaciones en 58 ocasiones cada una y una compensación enteramente horizontal. Las sueltas usadas en los §§3 y 4 son respectivamente 92 y cuatro acumuladas. El control ilustra los pasos de la prueba a mano.
