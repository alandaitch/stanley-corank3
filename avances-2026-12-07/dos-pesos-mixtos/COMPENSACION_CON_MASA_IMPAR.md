# Compensaciones cuando una masa residual es impar

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y orden de los rayos

En las condiciones de [Compensar las esquinas](COMPENSAR_LAS_ESQUINAS.md), CE, se puede permitir una masa residual impar de valor al menos tres. Usamos también [Esquinas para masas pares](ESQUINAS_PARA_MASAS_PARES.md), EP, y [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md), TC.

**Teorema candidato a mano.** Sea $N$ de rango tres sin lazos. Ponga en cada punto de su simplificación como peso el tamaño de la clase paralela correspondiente. Fije un punto $p$ y llame rayos a las rectas por $p$ sin el propio $p$. Sean $g_i$ la masa de los puntos de pesos uno y dos del rayo $i$ y $G=\sum_i g_i$. Suponga que las rectas que evitan $p$ tienen masa a lo sumo seis y que $G-\max_i g_i\ge85$. Si hay una sola $g_i$ impar y esa masa es al menos tres, entonces el vector $h$ del complejo de independencia de $N^*$ es una O-sucesión pura.

Como en CE basta tratar el caso con pesos a lo sumo tres fuera de $p$ y al menos dos rayos mixtos. Se usan las definiciones y notaciones de CE, §1. Entre los rayos con $g_i>0$ dejamos el de masa impar $g_*$ al final. En los demás ponemos primero los activos, luego los otros mixtos y finalmente los no mixtos. Así el primer rayo es mixto. Para cada inserción el ancho residual anterior $X=X_i$ es par. La altura $Y=Y_i$ de la tira vertical es cero en el último rayo y es impar al menos tres en los demás. En el tablero residual, antes de los rayos de solo triples, todas las columnas de altura positiva vienen en parejas de la misma altura impar. No se separa ninguna al insertar.

## 2. Cambios en las tiras

Se siguen las reglas de CE, §§2–3, con estos cambios. En el último rayo todo va a la tira horizontal. Con $Y>0$ las excepciones al reparto de las partes residuales entre $X,Y$ son las mismas cuatro de la tabla de CE, §2. En efecto, si $X=0$ no hay excepción. Si hay al menos un uno y caben los treses, se puede completar con unos y doses por paridad de los restos. Si no hay unos, el número de treses es impar. Para completarlos con doses se necesita un número par de treses en $X$ y uno impar en $Y$. La segunda capacidad admite al menos uno por ser $Y\ge3$. Si el número de treses no excede
$\lfloor X/3\rfloor+\lfloor Y/3\rfloor$, solo hay fallo cuando la primera de esas cotas es impar y la segunda par y se necesitan todas las plazas. Esto da residuos $(1,1)$ y un único dos. Si los treses exceden las plazas, la suma de residuos es al menos tres y aparecen las demás filas de la tabla.

Se conservan los intercambios de CE, §3. Cuando es necesario intercambiar con una tira anterior de puros unos, su altura es al menos tres y no hace falta la compensación enteramente horizontal.

* Cuando restan al menos dos excepciones en un rayo, se compensan todas. En la tabla de CE el fragmento de alto uno tiene $Y\equiv1\bmod3$ y por ello $Y\ge7$. La protección del borde anterior de la tira sigue siendo la del §2 de CE.
* Cuando resta una sola excepción se usa siempre la esquina de EP. Si $Y=3$, nunca hay excepción. Para $Y\ge7$ todas las opciones tienen espacio, pues III necesita siete filas y, si además requiere un uno en la parte superior, entonces $Y\equiv2\bmod3$ y $Y\ge11$ en este caso. Para $Y=5$ la opción de $a=1$ de EP cabe tal cual. Con $a=2$ hay un uno adicional en la tira vertical y se usan la opción simple o II con ese uno, salvo si hay que pasar de II a III por una rotación.

En este último caso, en vez de III usamos las siguientes filas desde arriba. Los tres dígitos de las filas cortas son de la tira vertical $V$. Las largas incluyen a la izquierda dos columnas de $H$.

~~~text
  210
  321
00432
11321
22432
~~~

La contribución es $2[3]^2+[3]$ en lugar de los dos treses y el uno. En las dos primeras columnas residuales de la derecha se usan los dos dominós verticales de la rotación en las filas cero y uno y se pide además una celda sin marca en la primera columna de la fila dos. La primera columna residual tiene así edades uno, cero y al menos uno desde abajo. Las tres edades inferiores de la última columna del dibujo son dos, uno y dos. Cumplen la regla local, y la columna izquierda de $V$ tiene edades al menos dos desde la fila tres. Los dos ceros superiores de la parte de $H$ evitan peticiones arriba. La base no tiene marcas. Se pagan a lo sumo tres reservas con los dos treses y el pedido que provocó la rotación, como en EP, §6.

## 3. La pérdida de cuadrados

Sean $e$ la cantidad de compensaciones de CE, $N_1$ el número de opciones I de EP y $M,\alpha,\beta,\gamma,S,A$ las cantidades del tablero residual de TC. Se mantienen los pagos de CE, §4. En cada rayo con $b\ge2$ excepciones por compensar se tienen al menos $28(b-1)\ge6b$ treses residuales en las inserciones posteriores a la primera de ellas, todos sin pedir reservas en el tablero residual. Para I se mantiene la tercera reserva de EP porque el primer rayo es activo si algún activo tiene $X,Y>0$.

Usaremos $\alpha'=\alpha+e$, $M'=M-6e$ como en CE. Con $J=2M+S$, $B=J+2\beta$ y $L=G-g_*$ de TC, demostraremos
$$
                B-12e-4N_1\ge L\qquad\text{si }e+N_1>0 .            \tag{1}
$$
Se tienen $28(e+N_1)\le M$. En efecto cada inserción contada por $e$ o $N_1$ parte de una excepción que contiene al menos 28 treses residuales, puesto que $X+Y\ge85$ y las partes cortas suman a lo sumo dos. La inserción que llega a la tabla no ha cedido treses en los intercambios. Cada tres residual correspondía originalmente a una transversal residual distinta de masa tres.

Elija una de esas inserciones, del rayo $i$, y sean $a\ge28$ sus treses residuales. En cada uno de ellos elija un unitario. Esto es posible porque los tipos con el triple son $123$ o $1113$. Los unitarios elegidos son distintos y pertenecen a otros rayos. Sean $n_j$ sus cantidades por rayo y $n=\max n_j$. Fuera del rayo $i$ hay $3a+d$ unidades de masa con $d\le2$, y para $j\ne i$ vale
$$
                       g_j\le 2a-n_j+d .
$$
En efecto un rayo aporta a cada tres a lo sumo dos y a lo sumo uno si contiene al unitario elegido de ese tres. Resulta
$$
                    \sum_j n_j g_j\le \tfrac32 a^2+2a .             \tag{2}
$$
Si $n\le a/2$, basta multiplicar $3a+d$ por $a/2$. Si $n>a/2$, para un rayo $j$ con $n_j=n$ se tiene
$$
 \sum_l n_l g_l\le n g_j+(a-n)(3a+d-g_j)
              \le n(2a-n+d)+(a-n)(a+n)
              \le \tfrac32 a^2+2a.
$$

Por TC, (7), con $U,V$ las cuentas de parejas de tipos $11,12$ entre rayos,
$$
 B\ge (U+V)/5
   \ge \tfrac1{10}\sum_j n_j(G-g_j)
   \ge a(G-2)/20 .
$$
Para la segunda desigualdad, al usar todos los unitarios en lugar de los elegidos la suma cuenta dos veces cada pareja de ambos tipos. Para la última se aplican (2) y $G\ge3a+2$. Se concluye
$$
    B-12e-4N_1\ge B-3M/7\ge11B/14
                      \ge11(G-2)/10\ge G ,
$$
lo que prueba (1).

## 4. Completar el tablero

Se usan los rectángulos y cuadrados de protección de TC, §3, con $\alpha'$ y $M'$. Las cotas de área de CE siguen siendo válidas. La cantidad de cuadrados que hay que poder alojar debe incluir una plaza más por cada opción I, pues en esa pareja se reservan las dos filas inferiores a dominós verticales. Con $q=(A-L)/4$ de TC se requiere por tanto la ganancia
$$
              x=(3\alpha'+2\beta+\gamma+N_1-q)_+ .
$$
Si $e=N_1=0$ se aplica TC sin cambio. En los demás casos (1) y $A=4(3\alpha+2\beta+\gamma)+J$ dan $4x\le2\beta$. También $4x\le L\le G$ porque $M\ge28(e+N_1)$. El argumento de TC, §4, para conseguir $x$ mediante rectángulos de altura tres es válido con estas cotas, pues $x\le\beta/2$ y hay capacidad de ganancias al menos $G/4$.

En la primera pareja de un rayo que vaya a recibir una inserción se permite la liberación de cuadrados de EP, §5. En efecto, cuando no hay rectángulos de altura cuatro en esa pareja, los cuadrados bajos destinados a proteger a la pareja anterior se hacen innecesarios en el corte. Al bajarse los posibles rectángulos de altura tres, la altura liberada es par y el número de plazas de cuadrado, incluyendo las liberadas, no cambia. La plaza de TC para una pareja seguida de otra de altura uno no aparece aquí. Si al final de una pareja queda una sola fila, se pone allí un dominó horizontal como en TC. Las rotaciones en parejas libres de rectángulos y cuadrados solo necesitan dos filas, disponibles al ser la altura al menos tres.

Así se aplica la cuenta de reservas de CE y EP, con el ajuste del §2. La primera columna conserva la condición de EP para anteponer rayos de solo triples. Por [Contacto y rectángulos](CONTACTO_Y_TRES_CAIDAS.md), §2, el tablero da el ideal puro requerido. $\square$


## 5. Comprobaciones auxiliares

El [programa](control_compensacion_con_masa_impar.py) adapta el de CE y usa la función de objetivo del control de TC. El [registro](compensacion_con_masa_impar.log) se reproduce en la carpeta de la nota con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_compensacion_con_masa_impar.py | diff - compensacion_con_masa_impar.log
~~~

Se ensayan las masas posteriores $Y=3,5,7,9,11$ con $X=92,94$ y cantidades de triples $1,2,5,12$ en el rayo de masa residual cuatro que separa ambas partes. En otros dos ensayos también el último rayo tiene un triple con todas las partes residuales de tamaño tres. Esto provoca las dos rotaciones que usan III y la nueva pieza del §2, escrita IV en el registro. En el primer ensayo del registro hay un solo unitario y se necesita ganar plazas para cuadrados. En total se probaron 114 compensaciones y se verificaron 1 380 539 edades de 43 tableros junto con sus histogramas. La prueba no depende de estos ensayos.
