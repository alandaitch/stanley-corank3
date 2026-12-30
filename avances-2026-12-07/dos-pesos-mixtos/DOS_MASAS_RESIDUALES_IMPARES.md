# Dos masas residuales impares

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y órdenes

Sea $N$ de rango tres sin lazos. En la simplificación use como peso de cada punto la multiplicidad de su clase paralela. Fije un punto $p$. Las rectas por $p$, quitando ese punto, se llaman rayos. Las otras rectas son transversales. La masa residual $g_i$ de cada rayo es la suma de los pesos uno y dos en él. Sea $G=\sum g_i$.

**Teorema candidato a mano.** Si toda transversal tiene masa a lo sumo seis, $G-\max g_i\ge85$ y a lo sumo dos masas residuales son impares, entonces el vector $h$ del complejo de independencia de $N^*$ es una O-sucesión pura.

Usamos [El rayo de una unidad](EL_RAYO_DE_UNA_UNIDAD.md), RU, [Compensaciones con masa impar](COMPENSACION_CON_MASA_IMPAR.md), MI, [Compensar las esquinas](COMPENSAR_LAS_ESQUINAS.md), CE, [Esquinas para masas pares](ESQUINAS_PARA_MASAS_PARES.md), EP, y [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md), TC. Por RU y la reducción de CE basta probar el caso de exactamente dos masas impares, con pesos a lo sumo tres fuera de $p$ y al menos dos rayos mixtos. Los mixtos son los rayos con $g_i>0$ y algún triple. Se llaman activos los que tienen un triple en una transversal de tipo $123$ o $1113$. Sea $u$ el número de unitarios fuera de $p$, par y al menos dos.

Retiramos los triples, ordenamos los rayos con $g_i>0$ y usamos el tablero residual de TC. Para una inserción en $i$ sean $X_i,Y_i$ las sumas de las masas residuales antes y después del rayo $i$. En cada grupo de rayos pares se ponen primero los activos, después los otros mixtos y al final los demás. Llamaremos $R,D$ a los rayos impares con $g_R\le g_D$.

**Orden final.** Termine en $R,D$ si $g_R+g_D\ge6$. Se usa este orden también si $u=2$ y $(g_R,g_D)=(1,3)$. Si $u=2$ y $g_R=g_D=1$, se usa el orden final cuando alguno de los dos rayos admite que en cada inserción suya haya una parte residual de tamaño uno, lo que incluye el caso de un rayo sin triples. Elija tal rayo como $R$.

**Orden interior.** En los demás casos $g_R=1$, $g_D=b\in\{1,3\}$. Termine en un grupo de rayos pares de masa total $Y$ con
$$
                   8\le Y\le (G-1-b)/2 .
$$
Si existe un rayo par en ese intervalo se toma él solo. En otro caso todos los rayos pares salvo a lo sumo uno tienen masa residual a lo sumo seis. Sin ese posible máximo queda masa par al menos $85-1-b\ge81$, así que podemos acumular rayos hasta llegar a $14\le Y\le18$. Ponga $R,D$ consecutivos justo antes del grupo final y detrás de todos los otros rayos pares. Se tiene $X_R=G-1-b-Y\ge40$ y $X_D=X_R+1$.

El principio del orden interior es dejar aparte la única columna de $R$ y la última columna de $D$. En el tablero residual podemos atender esas columnas por separado antes de abrir los cortes de las inserciones. Todas las demás columnas se emparejan **dentro** de cada rayo, de izquierda a derecha. En el orden final dejamos aparte solo la última columna de $R$ y omitimos todas las columnas vacías de $D$. Ninguna inserción corta una pareja.

## 2. Inserciones y excepciones

Seguimos las convenciones de EP, §§2–4. En el rayo $i$ cada triple que se agrega tiene partes residuales de tamaños uno, dos y tres, de suma $X+Y_i$ con $X=X_i$. Son las masas de las transversales por el triple sin el propio triple y restringidas a los puntos de pesos uno y dos. Si $P$ es la cantidad de triples ya insertados en otros rayos se añaden $P$ partes de tamaño tres. La tira horizontal $H$ tiene capacidad $X+3P$ y la vertical $V$ tiene capacidad $Y_i$. Reservamos los $P$ treses en $H$. En el resto de las dos capacidades aplicamos CE, §§2–3, y MI, §2.

En efecto, las capacidades positivas son pares salvo en la inserción en $R$ con $Y_R$ impar, la del $D$ interior con $X_D$ impar y la del $D$ final con $Y_D=0$. En esta última todo va a $H$. Cuando la capacidad impar es al menos tres se aplica MI, §2, intercambiando las capacidades para verificar el criterio de existencia si corresponde. El reparto de las cuatro excepciones usa siempre las posiciones de CE, §2, pues en la fila de residuos $(1,1)$ se tiene $X\ge4$ aun si es impar. Si $Y_R=1$ en el orden final, por elección de $R$ hay una parte de tamaño uno para $V$.

Las excepciones tienen al menos 28 treses residuales. Por ello no aparecen cuando $u=2$, pues cada tres viene de un unitario distinto. En el grupo par inicial, si $g_R+g_D\ge6$, el único valor posible de $Y_i<8$ en el orden final es seis, que no da excepciones. En el orden interior, si en el grupo final hay un activo con $0<Y_i<8$, el grupo tiene masa entre 14 y 18. Por el orden, el mixto anterior $j$ es activo en el mismo grupo y $X_j\ge40$. Esto vale también para el mixto inmediatamente anterior a un último rayo activo cuando la tira vertical de ese mixto sea de altura dos y haya que hacer la compensación horizontal de CE. En efecto debe haber más de un rayo en el grupo y el penúltimo mixto tiene que estar en él. Si el grupo consiste en un solo rayo, este tiene masa al menos ocho.

En cada rayo hacemos primero las inserciones ordinarias, con preferencia para una con algún tres residual. Se usan los intercambios de tres unos por un tres de CE, §3. Si la $V$ de puros unos del mixto anterior tiene altura uno o dos, los casos no contemplados en CE solo surgen en el orden final con $u=2$. La inserción actual siempre tiene una parte corta en $H$ para elegir la clase de los comienzos de treses, pues hay a lo sumo dos treses residuales y la longitud de $H$ sin los $P$ treses es al menos $G-2$. Cuando $Y_R=1$ se mantiene el uno elegido para $V$. El intercambio posterior con el mixto siguiente no puede quitar ese uno en altura uno.

Después de los intercambios se compensan todas las excepciones que queden en cada rayo si hay dos o más, usando
$$
              [3]^2+6[2]=[2][4]+[2]^2+4[2]+1
$$
como en CE. En el grupo par final también se compensa una excepción aislada con $Y_i<8$. En el caso horizontal del último rayo se mantiene la regla de CE, §3. El ahorro de las seis reservas de CE, §4, sigue valiendo. Basta $X_j\ge40$ porque los primeros seis treses residuales en $H$ empiezan antes de $3P+X_j$ y, aun descontando las partes cortas, hay espacio de sobra para ellos.

Para una sola excepción no compensada se usa la esquina de EP, con la opción corta de MI si $Y_i=5$. Si la inserción es la primera de su rayo y enfrenta una columna aislada a la derecha, se usa el §3 siguiente. En todos los casos los contactos de CE son los mismos. En particular, en la primera inserción con fragmento de altura uno, la última pareja anterior a la tira, si está en el sector donde se colocan rectángulos altos, cumple $4f_j\le Y_i-3$ cuando $f_j>0$, ya que la pareja $j+2$ empieza en el rayo actual o más lejos. Una columna aislada solo tiene edades cero y uno. Así queda protegida también la celda anterior a dicho fragmento. La altura uno de la columna aislada de $R$ en el caso extremo nunca necesita una esquina.
## 3. Columnas aisladas y sueltas

A la derecha de la primera $V$ de un rayo con una sola columna aislada y sin pareja propia, se siguen las reglas de RU, §3. Los pedidos en esa columna se atienden con dominós verticales que empiezan en las filas pedidas. Los treses ordinarios de $V$ se ponen desde abajo, salvo los fragmentos de CE que determinan la posición. Para una primera esquina de ancho $a=1$ se usa el primer dibujo de RU, §3, con pedidos en filas cero y dos. Para $a=2$ se usa el segundo de RU, con pedidos en cero, dos y cuatro. Si $Y_R=5$ y $a=2$ se usa el dibujo de MI, §2, con pedidos en cero y dos. Todos estos dibujos exigen en la columna de la derecha solo las edades del primer dominó o los dos primeros dominós y una celda adicional sin marca al comienzo del último dominó pedido. La segunda columna a la derecha de $V$ no interviene en los dibujos. Para altura cinco, el dibujo de MI usa el uno adicional de la fila de residuos $(2,2)$. El dibujo de $a=1$ cabe desde altura cinco. El otro de $a=2$ cabe desde siete, pues si necesita un uno adicional encima y la altura supera cinco, es al menos ocho.

Sea $m_i$ el número de pedidos de esa $V$, cero en ausencia de pedido. Si $m_i>0$, los inicios de dominós distan al menos dos, el primero está en fila cero o dos y el último no supera $Y_i-2$. El costo es a lo sumo un dominó por tres residual de la tira, contando también los dibujos. Cuando la columna aislada es la última de un rayo con al menos una pareja propia, no le corresponde ninguna de esas peticiones y ponemos $m_i=0$.

Puede pedirse además la celda inferior de la columna para proteger un comienzo de una $H$ posterior. Basta entonces reservar el dominó que comienza en fila cero si no se había reservado. La petición adicional se paga como en EP, §6. En el orden final la columna aislada es la última anterior a la $H$ terminal. Allí nunca hay tal petición pues un tres no puede empezar en la última posición. En particular no se necesita el dominó en la columna de altura uno.

Complete por dominós verticales los huecos de cada columna aislada, dejando una suelta por intervalo impar. Se usan a lo sumo $m_i$ sueltas cuando $m_i>0$ porque el intervalo antes del primer pedido de $V$ es par y la posible reserva adicional en fila cero mantiene esa paridad. Si $m_i=0$ se usa una suelta en altura impar y ninguna en altura par. Veremos que el total $s_0$ queda acotado por las $S$ sueltas de TC, §2, que es una cantidad impar por el área.

### Una columna de un rayo con un unitario

Si $g_R=1$, sea $n=u-1$ el número de unitarios fuera de $R$. Se tiene
$$
                                S\ge n .                                \tag{1}
$$
Cuando el máximo de unitarios por rayo exterior a $R$ es al menos tres vale la prueba de RU, §3, con igual recuento. En otro caso $D$ tiene un unitario y los demás rayos con unitarios tienen dos cada uno. Hay $(n^2+1)/2$ parejas de unitarios entre rayos. Para $n\ge9$ basta la quinta parte por TC, §2, y paridad de $S$ en $n=9$. Para $n=7$ hay a lo sumo una transversal con cinco unitarios, pues tendría que contener los de $R,D$. Las demás contienen a lo sumo cuatro. La primera aportaría dos a $S$ por diez parejas y las otras aportan al menos la tercera parte de sus parejas, con lo que $S\ge7$. Para $n=5$ o $n=3$ vale la tercera parte en todas y basta la paridad. Para $n=1$ queda una pareja.

Cada tres residual de una inserción en $R$ tiene al menos un unitario fuera de $R$, distinto en cada tres de esa inserción. Si recibió un tres después porque su $V$ era de puros unos, esta solo pide un dominó. Así $m_R\le n$. Esto resuelve los casos en que la columna de $R$ es la única con pedidos verticales, pues en el orden interior la de $D$ tiene altura par. Si $g_R>1$ en el orden final se tiene $s_0=1\le S$ directamente.

### Dos rayos de masa uno en el orden interior

Aquí tomamos una precaución en las primeras inserciones en $R$ y $D$. Al hacer un reparto ordinario se maximiza la cantidad de treses residuales en $H$, respetando el uno inicial si se necesita para desplazar los comienzos. Si quedan al menos dos treses en $V$ habrá al menos diez en $H$ sin contar los $P$. De lo contrario, como $X\ge40$, quedarían en $H$ al menos doce unidades de masa en partes cortas además del posible uno reservado. Se pueden pasar seis de ellas a $V$ a cambio de dos treses. Basta usar tres doses o completar con unos si hay menos de tres doses.

En una excepción todavía hay en $H$ al menos diez treses residuales fuera de la esquina o de los fragmentos por $X\ge40$. Si la $V$ es de puros unos y recibe un tres en un intercambio posterior, su único pedido ya está permitido. En consecuencia en ambos rayos
$$
                       m_i\le\max(1,u-1-10).
$$
Si $u\le12$, basta una suelta por la paridad de las alturas. Para $u\ge14$, sea $l$ el máximo número de unitarios en un rayo par. Si $l\le4$, hay al menos $u(u-4)/2$ parejas de unitarios entre rayos y
$$
                       S\ge u(u-4)/10\ge2u-22 .
$$
Si $l\ge6$, elija un rayo con $l$ unitarios. Sus parejas con los dos de $R,D$ usan al menos $2l-1$ transversales distintas pues solo una puede contener a ambos. Cada una da al menos una unidad a $S$. Cada uno de los $u-2-l$ unitarios restantes forma al menos $l-2$ parejas con el rayo elegido en transversales que evitan esos dos unitarios de $R,D$. En una de esas transversales con $h$ unitarios hay a lo sumo $h-1$ parejas de esa cuenta, por lo que
$$
             S\ge 2l-1+(u-2-l)(l-2)/2\ge 2u-5 .
$$
Esto verifica siempre $s_0\le S$.

## 4. La pérdida de plazas

Usamos $A,\alpha,\beta,\gamma,M,S,B=2M+S+2\beta$ de TC. Denotemos por $q$ la suma de las partes enteras de la mitad de cada altura de pareja, contando todas las parejas. Entonces
$$
 L=A-4q=
 \begin{cases}
    g_R-1+g_D&\text{en el orden final},\\
    2Y+b&\text{en el orden interior}.
 \end{cases}                                                        \tag{2}
$$
En efecto solo las parejas de $R$ en el orden final tienen altura impar. Se pierde además el área de las columnas aisladas. En particular $L\le G-1$.

Afirmamos $B\ge L$. Para $u\ge4$ la prueba de TC, §5, con dos masas impares da $B\ge G$. En efecto si $z$, la cantidad de unitarios fuera de un rayo con el máximo número de ellos, es al menos tres se usa (9) de esa nota o la cota $zG/10$ para $z\ge11$. Para $z=2$ el máximo es al menos dos, y para $z=1$ es al menos tres. Los apartados correspondientes dan $B\ge G$, pues el caso de dos unitarios juntos y otros dos juntos no tiene masas impares.

Si $u=2$, el orden final tiene exactamente la pérdida de TC con los dos rayos impares juntos al final. Las parejas entre sus unitarios y los dobles del otro rayo, y la pareja de unitarios, aportan al menos $g_R+g_D-1$ a $B$ como allí.

Queda $u=2$ en el orden interior. Aquí $g_R=g_D=1$. Hay $d=(G-2)/2$ dobles. En el tablero residual, sea $v\le2$ la cantidad de dobles en la transversal por ambos unitarios. Para cada unitario $i$ cuente $a_i$ transversales residuales de tipo $12$ por él. Las otras que evitan al segundo unitario son de tipo $122$, así que
$$
                a_i\equiv d-v\pmod2,\qquad
                B=1+2(d-v)+a_1+a_2 .
$$
Por la elección del orden ambos rayos tienen al menos una inserción sin partes de tamaño uno. El único unitario exterior al rayo de esa inserción solo puede estar entonces en una parte de tamaño tres junto a un doble. Así $a_i\ge1$ para ambos. Si $v\le1$ resulta $B\ge2d+1$. Para $v=2$ y $d$ par, cada $a_i\ge2$ y se obtiene lo mismo. Con $v=2$ y $d$ impar queda $B\ge2d-1$ pero $Y$ es par a lo sumo $d$, de modo que $L=2Y+1\le2d-1$. Esto demuestra la afirmación.

### Compensaciones y ganancia

Sean $e$ el total de compensaciones y $N_1$ la cantidad de primeras inserciones de rayo no compensadas que requieren una esquina con $a=1$ y enfrentan una pareja propia. Se cuenta antes de colocar los rectángulos y por tanto se incluye también cada una que al final use la esquina simple. No se cuentan los dibujos para columnas aisladas. Se aplican las cuentas de RU, §5. Con $\alpha'=\alpha+e$ y $M'=M-6e$ se tiene
$$
      A=12\alpha'+8\beta+4\gamma+2M'+S,\qquad 28(e+N_1)\le M .
$$
Si $e+N_1>0$, la prueba de RU con $G\ge3a+1$ da $B-12e-4N_1\ge G$. Es aplicable porque cada compensación y cada esquina de las contadas por $N_1$ proviene de una inserción original de al menos 28 treses residuales sin haber cedido ninguno. Como $B\ge L$ en todos los casos y $2M\ge12e+4N_1$, la ganancia de plazas que pedimos es
$$
   x=(3\alpha'+2\beta+\gamma+N_1-q)_+,\qquad
                  4x\le 2\beta,\qquad 4x\le G .                       \tag{3}
$$

## 5. Pavimento con parejas

En el orden final se admiten todas las parejas de altura positiva para la colocación de rectángulos de alturas cuatro y tres. En el orden interior solo se admiten las del grupo par inicial. Todas las parejas pueden recibir cuadrados y dominós. Llamemos $b_j$ a las alturas de las parejas admitidas, seguidas de ceros. Forman un tramo inicial sin columnas interpuestas y
$$
                2\sum_j b_j\ge A-3G,\qquad A\ge85G/2 .
$$
En el orden final se omitió una columna. En el interior se omiten $b+(b+1)Y$ celdas de $R,D$ y el área interna del grupo final. Para un grupo de un solo rayo se tiene $b+(b+1)Y\le 2G$ y no hay área interna. Con varios rayos la pérdida conjunta es a lo sumo $3+4\cdot18+18^2/2\le3G$.

Coloque los rectángulos de altura cuatro y los cuadrados de protección de TC, §3, usando $\alpha'$. Se verifica su (4) con las capacidades $r_j=\max(0,\lfloor(b_{j+2}-3)/4\rfloor)$. La quinta pareja está admitida y tiene altura al menos $85-9$ pues en el orden interior $X_R\ge40$ y en el final la única columna aislada es la última de altura positiva. Para el caso final con $g_R=1$ se cuenta antes de $R$ al menos $85-1$ de masa. De la estimación anterior se sigue
$$
             8\sum_j r_j\ge A-13G\ge 2A/3\ge8\alpha' .
$$
En efecto se pierden a lo sumo $4G$ por las primeras dos parejas y $6G$ por las partes enteras, además de $3G$ ya descontados. Para $\alpha'\ge2$ se trunca en $\lfloor\alpha'/2\rfloor$. Si al menos dos capacidades alcanzan el tope basta $r_3>0$ para cubrir la eventual unidad restante. Si solo una lo supera se pierden a lo sumo $2G$ adicionales en ocho veces la suma. En este caso $\alpha'<G$ porque $r_1\le G/4$, así que $A-15G\ge8\alpha'$. Los casos $\alpha'\le1$ son los de TC.

Sea $\ell_j$ la altura ocupada tras esos pasos. Use las capacidades de TC para altura tres sin plaza adicional,
$$
          w_j=\max(0,\lfloor(b_{j+1}-\ell_j)/3\rfloor).
$$
Como $\sum\ell_j\le4\alpha'+G$, se obtiene
$$
        6\sum_j w_j\ge A-8\alpha'-9G\ge6\beta ,
$$
pues $8\alpha'+6\beta\le3A/4$. Para la capacidad de ganancias usamos
$$
 12\sum_j\left\lfloor w_j/2\right\rfloor
                  \ge A-8\alpha'-11G\ge3G.                           \tag{4}
$$
En efecto en el orden interior, con alturas pares, al redondear cada $b_{j+1}-\ell_j$ a múltiplo de seis se pierden a lo sumo cuatro unidades. Con el factor dos la pérdida total es a lo sumo $4G$, a sumar a $3G+2G+2G$ por el tramo omitido, la primera pareja y las protecciones. En el orden final la pérdida de redondeo es a lo sumo $5G$ pero se había omitido como máximo $G$ en vez de $3G$. Por fin $8\alpha'\le2A/3$ y $A/3\ge85G/6$.

En virtud de (3) y (4) se pueden poner primero $2x$ rectángulos de altura tres de dos en dos en una misma pareja, para ganar al menos $x$ plazas de cuadrados por TC, §4. Después se termina de distribuir los $\beta$ rectángulos. Ninguno exige protección en columna aislada. Se liberan los cuadrados de protección en los cortes de inserción cuando corresponda por EP, §5. Bajar los rectángulos de altura tres una distancia par conserva la cuenta. Con las ganancias ya previstas caben los $\alpha'+\gamma$ cuadrados incluidos los de protección y se dejan las dos filas necesarias en cada opción I, que usa a lo sumo una de las $N_1$ plazas adicionales.

## 6. Reservas y conclusión

Se siguen las reservas y rotaciones de EP, §6, CE, §4, y RU, §6. En toda pareja de altura positiva hay al menos dos filas, pues las únicas posibles alturas uno están en columnas aisladas. En la alternativa II de EP con rotación se usa III o la pieza de altura cinco de MI. Las liberaciones siguen siendo válidas porque las tres filas inferiores de $H$ suben con la siguiente inserción en ese rayo y en la nueva $V$ la primera columna ofrece las edades de protección requeridas desde la fila tres, con la salvedad del fragmento de altura uno ya examinada en el §2.

Precisamos una economía de EP, §6, que permite cualquier primera posición para el rayo activo. La alternativa I de EP, en pareja ordinaria, gira dos dominós a verticales. En la primera columna de esa pareja hace falta el dominó de las filas cero y uno y se puede necesitar una reserva en fila dos. **El segundo dominó vertical se puede partir.** La celda de la fila cero de la primera columna tiene edad uno por su propia marca inmediata superior. La marca nueva de su derecha no la acorta. El resto de las edades de la esquina se comprueba sin acceder a la segunda columna. Si la fila cero de la segunda columna se necesita sin marca para otro pedido de una tira horizontal, se conserva el dominó con cargo a ese pedido. Así los dos treses de la propia opción I alcanzan para pagar sus reservas.

En la cuenta total se separan seis pagos por compensación como en el §2 y CE, §4. Los pedidos en columnas aisladas ya se pagaron por los treses respectivos. Los del resto los cubren las reservas ordinarias de EP y CE. Cuando el primer rayo no sea mixto se incluyen los posibles pedidos de la primera inserción de los rayos de solo triples según RU, §6. En este caso la primera columna está en una pareja y solo se pide allí en filas múltiplos de tres. Si el primer rayo es mixto, se usa directamente el final de EP.

Con $s_0$ sueltas iniciales en las columnas aisladas quedan antes de partir los dominós $M'+\beta+(S-s_0)/2$ de ellos. Se conservan $M'+\beta$, incluidas las reservas. Partir los restantes deja las $S$ sueltas de TC. Las aperturas, compensaciones y uniones ya verificadas realizan el histograma prescrito de las transversales. Concluye [Contacto y rectángulos](CONTACTO_Y_TRES_CAIDAS.md), §2. $\square$

## 7. Control auxiliar

Desde la misma carpeta que el programa de TC, con Python 3.12 y las aserciones activas, se reproduce el [registro](dos_masas_residuales_impares.log).

~~~sh
python3 -B control_dos_masas_residuales_impares.py | diff - dos_masas_residuales_impares.log
~~~

El [programa](control_dos_masas_residuales_impares.py) adapta el de RU y usa el cálculo de objetivo del de TC. Se ensayan 108 geometrías, en 56 casos con el orden final y en 52 con el interior. Entre ellas hay 102 con uno, dos o cuatro triples en cada uno de los dos rayos impares. Se construyen las transversales por esos triples agrupando los puntos de los demás rayos en la mayor cantidad posible de ternas. Se completan las parejas que falten entre rayos. En los otros seis casos solo hay dos unitarios y en cuatro de estos se incluye una transversal de tipo $1122$ con $L=B$. Esos cuatro ejemplos requieren respectivamente 40, 41, 42 y 43 plazas de ganancia en cuadrados. Los últimos dos ejemplos tienen además un rayo de solo triples.

Se verifican el histograma y las distancias a marcas por la regla local, con 756 412 celdas en total. Aparecen 192 compensaciones, dos opciones I en parejas ordinarias, las dos esquinas largas del §3 y la corta de altura cinco. La prueba de los §§1–6 es a mano.
