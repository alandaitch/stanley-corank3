# Tiras de cuatro filas y transversales de masa seis

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

**Teorema candidato a mano.** Sea $N$ de rango tres sin lazos. Asignamos a los puntos de su simplificación los pesos enteros positivos dados por las multiplicidades de las clases paralelas. Fije un punto $p$. Llame rayos a las rectas por $p$ sin el propio $p$, y transversales a las rectas que evitan $p$. La masa de un conjunto es la suma de sus pesos. Suponga lo siguiente.

* Todas las transversales tienen masa a lo sumo seis.
* Fuera de $p$ no hay puntos de peso tres.
* Para cada rayo, la masa aportada por los pesos uno y dos en los otros rayos es al menos 85.

Entonces el vector $h$ del complejo de independencia de $N^*$ es una O-sucesión pura.

Por [Contacto y rectángulos para tres caídas](CONTACTO_Y_TRES_CAIDAS.md), abreviado CT, §1, la primera hipótesis se cumple si $p$ tiene peso al menos seis y $h_{r-4}\ge h_{r-5}$, con $r$ el rango de $N^*$ y los índices negativos de valor cero.

### El tablero reducido

Todo peso fuera de $p$ es a lo sumo cinco y los de pesos cuatro y cinco, si existen, están en un solo rayo. Los retiramos poniéndolos en las primeras columnas como en CT, §3. En efecto las alturas de sus partes son a lo sumo dos, luego las edades en esas columnas están protegidas contra cualquier marca a su derecha. Basta resolver los rayos restantes, prescribiendo el primero si alguno de los retirados estaba en él.

Anotamos $u_i$ unitarios y $d_i$ dobles en cada rayo no vacío. Sus masas son $g_i=u_i+2d_i$. Escribimos $u,d,G$ para los totales. Sea $s=G-\max_i g_i\ge85$. Usaremos el tablero de franjas de ancho $g_i$ y altura $\sum_{j>i}g_j$, alineadas en la base, de área
$$
                     A=\sum_{i<j}g_i g_j\ge Gs/2.                       \tag{1}
$$
La edad de una celda es el mínimo número de pasos a la derecha o hacia arriba hasta una marca. Por CT, §2, basta tener edades finitas con el histograma dado por la suma de los polinomios $T$ de CT, (1), sobre las transversales restantes.

Usamos el orden de CT, §4, con el primer rayo prescrito si hace falta. En el caso de una única masa impar ponemos ese rayo al final. Si se lo necesita primero, basta trasponer el tablero al terminar, pues esto invierte el orden de las franjas y conserva edades. Si se necesita primero otro rayo, se puede respetar la prescripción directamente. Para una única masa impar la pérdida de (2) no depende de su posición.

Sea $k$ el número de masas impares y $h=\lfloor k/2\rfloor$. Empareje las columnas desde la izquierda completando con una vacía si hace falta. Denote por $a_j\ge b_j$ las dos alturas de la pareja $j$ y prolongue por ceros. Por CT, (6), para $q=\sum_j\lfloor b_j/2\rfloor$ y $L=A-4q$ valen
$$
 \begin{gathered}
 L\le G+\max(0,\lfloor(k-2)/2\rfloor),\qquad
 L\le G\quad\text{si } k\text{ es par},\\
 L=0\quad(k=0),\qquad L=G-g_*\quad(k=1),
 \end{gathered}                                                       \tag{2}
$$
donde $g_*$ es la masa impar en el último caso.

## 2. Descomponer las transversales

Ponga $[j]=1+t+\cdots+t^{j-1}$. En cualquier transversal de pesos uno y dos se pueden sustituir dos unitarios por un doble mientras se registre una unidad de histograma en edad cero por cada sustitución. Se sigue de CT, (1), pues $1-2t+t^2=(1-t)^2$. Con un punto restante el polinomio es cero.

Denotemos por $S$ la suma sobre las transversales de la parte entera de la mitad del número de unitarios en la transversal. Es el total de las unidades que se registran. Sean $\alpha,\beta,\gamma,M$ las cantidades de transversales de masas seis, cinco, cuatro y tres respectivamente. Tras las sustituciones, según la masa de dos a seis, se obtiene
$$
        0,\quad [2],\quad [2]^2,\quad [2][3]+[2],\quad
                    [2][4]+[2]^2 .
$$
Por tanto el objetivo es
$$
       S+(M+\beta)[2]+(\gamma+\alpha)[2]^2
               +\beta[2][3]+\alpha[2][4].                            \tag{3}
$$
Aquí cada producto $[2][b]$ se realiza por un rectángulo de ancho dos y altura $b$ con una marca en la esquina superior derecha, siempre que las edades en él no se acorten. Defina
$$
        C=3\alpha+2\beta+\gamma,\qquad J=2M+S,\qquad B=J+2\beta.
$$
Se tiene $A=4C+J$. Sean $U,V$ las cantidades de parejas entre rayos distintos de tipo $11,12$, respectivamente. Entonces $S\ge U/5$ ya que $\lfloor v/2\rfloor\ge\binom v2/5$ para $0\le v\le6$. Como $U\ge\binom k2$ se sigue por integridad que $S\ge h$. Además $S\equiv h\bmod2$ por el área.

## 3. Colocar todos los rectángulos de altura cuatro

En la altura común $b_j$ de cada pareja apilaremos primero $f_j$ rectángulos de altura cuatro, desde abajo. Buscamos
$$
 \begin{gathered}
    f_1\ge f_2\ge\cdots\ge0,\quad\sum f_j=\alpha,\qquad
    f_j\le r_j=\max(0,\lfloor(b_{j+2}-3)/4\rfloor),\\
    2f_1\le\alpha\quad\text{cuando }\alpha\ge2 .
 \end{gathered}                                                      \tag{4}
$$
Para $\alpha=0$ no hace falta colocar nada. Las capacidades son decrecientes en sentido amplio. Además $b_5\ge s-9$ porque, al llegar a la décima columna, las franjas anteriores consumen como máximo nueve columnas y la actual tiene masa a lo sumo $G-s$. Así $r_3>0$. Cuando $\alpha=1$ se usa $f_1=1$ y el resto cero.

Para $\alpha\ge2$, se tiene
$$
                          8\sum r_j\ge A-11G .
$$
En efecto $\sum (a_j-b_j)\le G$ por el orden de alturas, por lo que $2\sum b_j\ge A-G$. Omitir los dos primeros términos $2b_j$ pierde como máximo $4G$. Pasar de $2b_{j+2}$ a $8r_j$ pierde a lo sumo doce en cada uno de a lo sumo $G/2$ términos positivos. Trunque ahora las capacidades en $\lfloor\alpha/2\rfloor$. Si dos de ellas ya alcanzaban ese valor, hay plazas para todas las copias por $r_3>0$. En otro caso la pérdida en ocho veces la suma es a lo sumo $2G$ y
$$
                      A-13G\ge 2A/3\ge8\alpha
$$
por (1) y (3). En ambos casos basta llenar sucesivamente las capacidades truncadas hasta completar $\alpha$.

### Cuadrados de protección

En la pareja $j\ge2$, sobre sus $f_j$ rectángulos, coloque dos cuadrados de lado dos por cada una de las $f_{j-1}-f_j$ capas adicionales de la pareja anterior. Así se cubre hasta altura $4f_{j-1}$. Para $\alpha=1$ basta un solo cuadrado en la segunda pareja, abajo. Llamemos $\ell_j$ a la altura ya ocupada en cada pareja. Tenemos
$$
     \ell_1=4f_1,\quad \ell_j=4f_{j-1}\ (j\ge2)
$$
con la única modificación $\ell_2=2$ si $\alpha=1$. Las alturas caben por (4). El número $F$ de cuadrados de protección cumple $F=2f_1\le\alpha$ cuando $\alpha\ge2$ y $F=\alpha$ en los demás casos. Además $\sum_j\ell_j=4\alpha+2F\le4\alpha+G$.

Los rectángulos de altura cuatro tienen a la derecha otro igual o los cuadrados de protección en las dos filas inferiores. En su columna derecha las dos edades inferiores son tres y dos. Ven inmediatamente a la derecha edades al menos dos y uno, respectivamente. Las dos filas superiores no necesitan protección. Por la regla local de edades de [Tiras de dos columnas](TIRAS_DE_DOS_COLUMNAS.md), abreviado TD, §2, las edades previstas se cumplen.

## 4. Completar el tablero

En cada pareja quedan por encima de $\ell_j$ plazas para rectángulos de altura tres. Solo usamos las primeras
$$
 w_j=\max(0,\lfloor(b_{j+1}-\ell_j)/3\rfloor).
$$
Así sus filas tienen vecinas a la derecha en la altura común de la pareja siguiente. Permitimos una plaza adicional si $b_j\ge3$ y $b_{j+1}=1$. En este caso $\ell_j=0$ por (4), aumentamos $w_j$ de cero a uno y únicamente la fila inferior del rectángulo de altura tres necesita la vecina a la derecha. Sea $W=\sum w_j$. Como en el §3,
$$
 \begin{aligned}
 6W&\ge 2\sum_j b_j-2b_1-2\sum_j\ell_j-2G\\
    &\ge A-8\alpha-7G.                                \tag{5}
 \end{aligned}
$$
En la primera línea se pierde por la parte entera a lo sumo cuatro por término con $b_{j+1}>0$. Aquí se usan $8\alpha+6\beta\le3A/4$, $12\alpha\le A$ y $A\ge40G$, que dan
$$
    6W\ge A/4+6\beta-7G\ge6\beta,\qquad
    6W\ge A/3-7G\ge6G.
$$
Así $W\ge\beta$ y $\sum_j\lfloor w_j/2\rfloor\ge W/2-G/4\ge G/4$.

Sea $O$ la cantidad de parejas con $b_j$ impar y $w_j\ge1$. Pondremos $n_j\le w_j$ rectángulos de altura tres en cada pareja hasta sumar $\beta$. Para terminar basta que
$$
            x=(C-q)_+\le\min(\beta,\lfloor(\beta+O)/2\rfloor).        \tag{6}
$$
En efecto el número de cuadrados disponibles, aparte de los de protección, es
$$
 \sum_j\lfloor(b_j-\ell_j-3n_j)/2\rfloor
  =q-2\alpha-F-2\beta+\sum_j\lfloor(n_j+(b_j\bmod2))/2\rfloor .
$$
Como en TD, §2, se puede hacer la última suma al menos $x$. Se toman las primeras copias en las $O$ parejas indicadas, hasta acabar las $\beta$ copias o alcanzar $O$. Las ganancias restantes se toman de dos en dos copias por pareja, hasta que se alcance $x$. La capacidad total de ganancias es al menos $\sum_j\lfloor w_j/2\rfloor\ge G/4\ge x$, pues $4(C-q)=L-J\le G$ por (2) y $J\ge h$. La condición (6) permite gastar las copias requeridas. Una vez alcanzado $x$, las copias aún pendientes se agregan hasta $\beta$ por (5). Con esa ganancia se dispone de al menos $\gamma+\alpha-F$ cuadrados.

Marque la esquina superior derecha de esos $\gamma+\alpha-F$ cuadrados. Cubra el resto de las alturas comunes con dominós horizontales y los desniveles con dominós verticales y $h$ sueltas como en TD, §2. En total hay $M+\beta+(S-h)/2$ dominós. La esquina inferior derecha de cada rectángulo de altura tres ve a su derecha una celda sin marca de la primera columna de la pareja siguiente. Se reserva el dominó de esa celda cuando corresponde. Hay a lo sumo $\beta$ reservas. Se mantienen exactamente $M+\beta$ dominós, incluidas las reservas, y se parten los demás en sueltas. Este procedimiento preserva las edades y da (3).

En particular, si $B\ge L$, entonces $4(C-q)=L-J\le2\beta$, de modo que $x\le\beta/2$ y basta lo anterior.

### Una sola masa impar

Suponga $k=1$. Entre las $L/2$ parejas anteriores al último rayo las alturas comunes son impares. Si $g_*\ge3$ todas tienen $b_j\ge3$. Si $g_*=1$, escriba $D_*$ para la mitad de la masa del penúltimo rayo. Entonces las primeras $L/2-D_*$ tienen $b_j\ge3$ y las siguientes $D_*$ tienen $b_j=1$. Para toda pareja con $b_j\ge3$ de esa lista, si $\ell_j>0$ se tiene $b_{j+1}\ge\ell_j+3$ por (4). Para $\ell_j=0$ basta $b_{j+1}\ge1$ por la plaza adicional. Como solo puede faltar la siguiente altura positiva en la última de las $L/2$ parejas, obtenemos
$$
 O\ge
 \begin{cases}
    L/2-1,&g_*\ge3,\\
    L/2-D_*,&g_*=1.
 \end{cases}
$$
En ambos casos $O\ge42$, pues en el segundo $L-2D_*\ge s-1$ al contar fuera del penúltimo rayo.

## 5. Las desigualdades de incidencia

Probaremos $B\ge L$ salvo en dos casos con una única masa impar, en los que verificaremos (6). Denote por $P,Q$ las cantidades de transversales $122,1122$. Las cotas siguientes se verifican término a término con la definición de $B$ en el §2.
$$
 \begin{gathered}
       B\ge(U+V)/5,\qquad B\ge V-U-2Q\ge V-3U,\qquad
       B\ge 2V-2P-7U .                                               \tag{7}
 \end{gathered}
$$
En efecto, para cada tipo el aporte a $B$ es el de la tabla.

| Tipo | $11$ | $12$ | $111$ | $22$ | $112$ | $1111$ | $122$ | $1112$ | $11111$ | $222$ | $1122$ | $11112$ | $111111$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $B$ | 1 | 2 | 3 | 0 | 1 | 2 | 2 | 3 | 4 | 0 | 1 | 2 | 3 |

Ponga $m=\max u_i,\ z=u-m$ y elija un rayo $I$ con $m$ unitarios. En él hay $d_0$ dobles y fuera de él $y=d-d_0$, con $z+2y\ge s$. Toda transversal de tipo $1122$ deja al menos dos parejas mixtas fuera de $I$. Restando las parejas mixtas exteriores en la segunda cota de (7) se obtiene
$$
             B\ge z d_0+m y-U,\qquad U\le mz+\binom z2 .             \tag{8}
$$

### $z\ge3$

Usamos $k\le z+1$, $L\le G+(z-1)/2$ y $G=m+z+2d$. Si $z\ge11$,
$$
              B\ge (U+V)/5=\tfrac1{10}\sum_i g_i(u-u_i)
                  \ge zG/10\ge L .
$$
Para $3\le z\le10$ ponemos $H=m+z+\lfloor(z-1)/2\rfloor$ y $U_+=mz+\binom z2$. Como $V\ge zd$, por (7)–(8) basta una de
$$
            (z-2)y\ge H+3U_+,\qquad (m-2)y\ge H+U_+ .                \tag{9}
$$
La tabla da para cada $z$ un corte $m_0$. La primera cota sirve para $m\le m_0$ y la segunda para $m\ge m_0+1$. Se indican los mínimos enteros de $y$ pedidos por cada cota en el extremo correspondiente. Para la segunda cota basta el extremo inferior de $m$ porque $(H+U_+)/(m-2)$ decrece para $m>2$.

| $z$ | $m_0$ | Primera en $m_0$ | Segunda en $m_0+1$ | $\lceil(85-z)/2\rceil$ |
|---:|---:|---:|---:|---:|
| 3 | 2 | 33 | 19 | 41 |
| 4 | 2 | 25 | 26 | 41 |
| 5 | 3 | 29 | 21 | 40 |
| 6 | 3 | 28 | 26 | 40 |
| 7 | 3 | 28 | 32 | 39 |
| 8 | 4 | 33 | 28 | 39 |
| 9 | 4 | 34 | 33 | 38 |
| 10 | 4 | 35 | 38 | 38 |

### $z=2$

Aquí $L\le G$ y $y\ge42$. Para $m\ge3$ basta (8), pues $(m-2)y\ge3m+3$. Si $m=2$, o bien los otros dos unitarios están juntos y $L=0$, o bien $U=5,\ V\ge2d+y$ y basta $V-3U$.

Si $m=1$ hay tres rayos con un unitario cada uno. Sean $d_1\le d_2\le d_3$ las cantidades de dobles en esos rayos y $e$ la cantidad de los demás dobles. Entonces $U=3,\ V=2d+e$ y, por CT, (6), $L\le G-2d_1$. Si $e+2d_1\ge12$ basta $V-3U$. En otro caso $d_1+d_2+e\ge42$ al contar fuera del tercer rayo y $d_3\ge31\ge e+12$. Por cada unitario, las transversales $122$ tienen parejas de dobles disjuntas. Cada pareja contiene uno de los $e$ externos o un doble del menor de los otros dos rayos. Por tanto $P\le2d_1+d_2+3e$. Por (7),
$$
       B\ge2V-2P-21\ge2d+2(d_3-d_1)-2e-21\ge G-2d_1 .
$$

### $z=1$

Llame $I'$ al otro rayo con un unitario y escriba $y=d_1+e$ con $d_1$ dobles en $I'$ y $e$ fuera de $I,I'$. Tenemos $y\ge42$.

Las $d_0$ parejas del unitario de $I'$ con un doble de $I$ usan transversales diferentes de tipo $12$ o $122$, con aporte dos a $B$ por pareja. Las $m$ parejas de unitarios usan otras tantas transversales distintas, cada una con aporte uno a $B$. Entre estas últimas consumen a lo sumo $2m$ de las $my$ parejas de un unitario de $I$ con un doble exterior. Las restantes están en transversales de tipo $12$ o $122$, que dan al menos uno por pareja mixta. Se sigue que
$$
                            B\ge 2d_0+m(y-1).
$$
Si $m\ge3$ esto da $B\ge G\ge L$. Si $m=1$, la misma prueba con los dos rayos da directamente $B\ge2d_0+2d_1+1=L$, ya que las transversales de las $d_0+d_1$ parejas mixtas entre ellos son distintas.

Queda $m=2$. La única masa impar es la de $I'$. Se tiene $L=2+2d_0+2e$, así que $B\ge L-4$. Si $x>0$, entonces
$$
              4x=L-2M-S,\qquad  x\le\beta/2+1.
$$
Hay dos parejas de unitarios entre rayos y por tanto $S=2$. Cada transversal de masa cinco es de tipo $122$ y ninguna transversal tiene tres unitarios. Así $M\ge V-2\beta-8$ al descontar las dos transversales con dos unitarios, con $V=d_0+2d_1+3e$. La primera igualdad da $4x\le4\beta+16-4y$, por lo que $\beta\ge y-3\ge39$. En consecuencia $x\le\beta$ y $2x\le\beta+O$ por el §4. Esto prueba (6).

### $z=0$

Si $m$ es par vale $L=0$. Si es impar hay una sola masa impar y $L=2y$. Para $m\ge3$ se tiene $B\ge V=my$ por (7) porque $U=0$. Si $m=1$ todas las transversales con el unitario son de tipo $12$ o $122$. Se tiene $S=0,\ M=y-2\beta$ y $x=\beta\le y/2$. Si $g_*\ge3$ basta $O\ge y-1$ y $y\ge43$. Cuando $g_*=1$, cada $122$ que contiene al único unitario necesita un doble fuera del penúltimo rayo, distinto para cada transversal. Así $\beta\le y-D_*\le O$, lo que prueba (6).

En todos los casos el §4 termina el tablero. El §1 y CT, §2, dan el ideal puro buscado. Además el tablero reducido cumple que toda celda sin vecina arriba o sin vecina a la derecha tiene edad a lo sumo uno. En efecto todo rectángulo de altura tres o cuatro está protegido en el lado derecho al menos en las filas que lo requieren y todos los lados superiores tienen edad a lo sumo uno. Esta propiedad se conserva al trasponer. $\square$

## 6. Control auxiliar

El [programa](control_tiras_de_cuatro_filas.py) y su [registro](tiras_de_cuatro_filas.log) verifican los márgenes de (9) y 123 tableros completos, con 2 571 765 celdas. Se usan tres órdenes por muestra, cambiando el rayo prescrito. Cada muestra da las masas por rayo y las transversales con al menos tres puntos. Se comprueba que no se repita ninguna pareja y se completan las parejas restantes entre rayos como transversales de dos puntos. Con las rectas por $p$ esto define la geometría de rango tres. El programa compara las edades efectivas con las previstas y calcula el objetivo por el numerador de CT, (1).

Se incluyen casos con $x=\beta=32$, con $x=42,\ \beta=82$ y con $x=\beta=43$ y masas $(86,1000,1)$. Este último ejemplo, señalado en la revisión, necesita la plaza adicional del §4 para ese orden. También se prueban ejemplos con $\alpha=0,1,2,3$, con un único tipo de transversal de cada masa desde tres hasta seis y con mezclas. Las pruebas de los §§1–5 son independientes del control.

Para reproducir desde la carpeta de la nota con Python 3.12 y aserciones activas, ejecutar

~~~sh
python3 -B control_tiras_de_cuatro_filas.py | diff - tiras_de_cuatro_filas.log
~~~
