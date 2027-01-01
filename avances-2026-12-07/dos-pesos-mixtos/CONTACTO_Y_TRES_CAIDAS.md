# Contacto y rectángulos para tres caídas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato a mano.** Sea $N$ de rango tres sin lazos y sea $p$ un punto de su simplificación. Los pesos positivos son las multiplicidades de las clases paralelas. La masa es la suma de los pesos. Los rayos son las rectas por $p$ sin el propio $p$. Llamamos transversales a las rectas que evitan $p$, incluidas las de dos puntos. Supongamos que toda transversal tiene masa a lo sumo cinco. Para que el vector $h$ del complejo de independencia de $N^*$ sea una O-sucesión pura basta cualquiera de las dos condiciones.

1. Los puntos de peso uno fuera de $p$ están en a lo sumo dos rayos.
2. Para cada rayo, la masa de los puntos de pesos uno y dos de **los otros rayos** suma al menos 82.

El certificado sirve para todo peso positivo de $p$. En particular la segunda condición vale si la masa de los otros rayos, contando todos los pesos, suma al menos 82 para cada rayo y el rayo de los pesos tres o cuatro es de masa máxima incluso después de quitar esos pesos.

**Versión para $k$ caídas.** Sean $k\ge1$ y $a=\lceil(k+1)/2\rceil$. Si las transversales tienen masa a lo sumo $k+2$ y los puntos de peso menor que $a$ fuera de $p$ están en a lo sumo un rayo, se tiene la misma conclusión. Para $1\le k\le6$ se admiten hasta dos rayos con esos puntos.

La versión para $k=3$ incluye la condición 1. Las hipótesis sobre las transversales se obtienen si, con $r$ el rango del dual y $h_i=0$ para $i<0$,
$$
        a_p\ge k+2,\qquad h_{r-k}\ge h_{r-k-1}.
$$
En efecto, si $n=r+3$ y $k+2\ge n$, las masas ya son menores. En otro caso aplíquese [Diferencias](DIFERENCIAS.md), (2), con $z=k+2$. La diferencia es el opuesto de la suma de los excesos positivos de las transversales sobre $z$, después de truncar todos los pesos en $z$. Si una masa supera $z$ antes de truncar también lo supera después, pues hay al menos dos puntos en la recta. Esto prueba la consecuencia.

## 2. El tablero y los contactos

Usamos [Marcas](../../continuacion-ponderada/raiz/MARCAS.md) y la construcción de [Contacto entre rayos](CONTACTO_ENTRE_RAYOS.md), §3. Ordenemos los rayos, de masas $g_i$. El tablero contiene una franja de columnas de ancho $g_i$ y altura $\sum_{j>i}g_j$ por cada rayo, de izquierda a derecha y con la misma base. La edad de una celda es la menor cantidad de pasos arriba o a la derecha para llegar a una marca. Todas deben ser finitas.

Escribimos $[a]=1+t+\cdots+t^{a-1}$. A cada transversal de pesos $a_1,\ldots,a_j$ y masa $w$ le corresponde el polinomio
$$
 T(a_1,\ldots,a_j)=
 \frac{j-1-\sum_i t^{a_i}+t^w}{(1-t)^2}
 =\sum_{i<j}[a_i]\left[\sum_{l>i} a_l\right].                       \tag{1}
$$
La suma de la derecha recorre los $j-1$ primeros puntos. La igualdad sale por telescopaje y muestra que el orden no importa. El polinomio es la serie invertida de rango dos de la recta, como en [Cuadrados por rayos](CUADRADOS_RAYOS.md), §2, abreviado CR. Para un punto solo tomamos $T=0$. Basta realizar como histograma de edades la suma de (1) sobre las transversales.

Recordemos la justificación. Si la eliminación de la clase de $p$ tiene rango dos se toma el producto de su escalera de rango dos por una cadena de longitud $a_p$. En caso contrario, con masa total $G'$ en los rayos, sea $E'$ el tablero. Para $(x,y)\in E'$ con coordenadas desde cero y edad $d(x,y)$, tomamos una columna de $G'+a_p-2-x-y-d(x,y)$ monomios en la tercera variable desde exponente cero. Todas las columnas tienen altura positiva, pues $x+y+d(x,y)$ es la menor suma de coordenadas de una marca dominante y las esquinas del tablero tienen suma $G'-2$. Las columnas forman la unión de las cajas de las marcas con maximales de grado $G'+a_p-3$. Al multiplicar la serie por $1-t$ queda la serie del tablero menos $\sum_{(x,y)\in E'}t^{G'+a_p-2-d(x,y)}$. Con el histograma indicado es la identidad de eliminación y contracción de Marcas, (1) y (2).

### Contacto

Dividimos cada franja en columnas de anchos iguales a los pesos de sus puntos. En la columna de un punto $x$ tomamos como partes verticales las masas positivas de las rectas por $x$ restringidas a los rayos posteriores. Suman la altura requerida. Ordenamos sus partes de abajo arriba y marcamos las esquinas superiores derechas de los rectángulos resultantes. Llamamos cortes a las sumas de prefijos no vacíos, incluido el total de la columna.

Para cada columna siguiente de ancho $b$ y cada corte $s$ de ella, basta que la columna anterior tenga un corte en $[s,s+b]$. En efecto al pasar de una celda a la inmediata de la derecha la suma de coordenadas de la esquina asignada no decrece. En esa fila la altura de la esquina izquierda es a lo sumo el primer corte izquierdo que alcanza $s$, mientras que el avance horizontal es $b$. La monotonía al subir es directa. Luego las edades coinciden con las distancias a las esquinas asignadas. Cada rectángulo de lados $c,d$ aporta $[c][d]$, y cada transversal toma a lo sumo un punto de cada rayo, así que se obtiene exactamente (1).

El contacto vale si cada parte anterior mide a lo sumo $b+1$, pues el primer corte que alcanza $s$ no pasa de $s+b$. También vale si las dos listas de partes son idénticas.

### Uno o dos rayos con puntos de peso menor que $a$

Con uno solo lo ponemos al final. Las columnas de altura positiva tienen ancho al menos $a$. Cada parte mide a lo sumo $k+2-a\le a+1$. Esto demuestra la versión para todo $k$ con un rayo excepcional.

Si hay dos, se ponen al final. Las columnas del penúltimo rayo llevan todas una misma lista de partes, la de pesos del último. La única transición por analizar va de la última columna anterior a las del penúltimo rayo, si existe. En la columna de llegada ponemos un punto de peso $b$ máximo entre ambos rayos, eligiendo para ello cuál va penúltimo. En la columna de salida las partes miden a lo sumo
$$
                        \min(k+2-a,2b).
$$
Esto alcanza si $b=1$ o si $b+1\ge k+2-a$. Para $k\le6$ solo queda $b=2$ y partes de hasta cuatro. Cada parte de cuatro reúne dos puntos de peso dos, uno de cada rayo. Si hay $q$ de esas partes, la lista común de llegada contiene $d\ge q$ doses y los demás pesos son unos. Sea $s_*$ la suma de esta lista. Ponemos primero las partes de cuatro en la columna de salida, salvo si $s_*\equiv1\bmod4$. En ese caso comenzamos por una parte menor y luego siguen todas las partes de cuatro. En este caso el total impar $s_*$ obliga a que el último rayo tenga algún unitario, que no puede participar en una parte de cuatro. Por tanto existe esa parte menor.

Sea $c$ esa parte inicial o cero cuando no se usa. En la lista común están prohibidos los cortes
$$
              c+1,\ c+5,\ \ldots,\ c+4q-3
$$
que no excedan $s_*$. El propio $s_*$ nunca está prohibido por la elección de $c$. Todos los prohibidos tienen una paridad común. En $[1,s_*-1]$ hay por lo menos $d$ posiciones de esa paridad, pues si $s_*$ es par se eligió $c=0$. Se omiten los cortes prohibidos y se completa a $d$ omisiones de esa misma paridad. Como no son consecutivas, los cortes restantes dan exactamente $d$ doses y todos los unos requeridos. Esto garantiza el contacto y prueba la versión anunciada. $\square$

## 3. Retirar los pesos tres y cuatro

En adelante la masa transversal máxima es a lo sumo cinco y se aplica la condición 2 del teorema. Podemos suponer que los unitarios aparecen en al menos tres rayos por el §2. Todo punto distinto de $p$ pertenece a una transversal tomando otro punto en otro rayo, así que su peso es a lo sumo cuatro. Todos los de pesos tres y cuatro están en un mismo rayo $A$ porque dos en rayos distintos darían una transversal de masa al menos seis.

Si hay tales pesos ponemos $A$ primero y las columnas de esos puntos al comienzo de su franja. La construcción del §2 usa en ellas partes de altura a lo sumo dos, y de altura a lo sumo uno si el ancho es cuatro. En consecuencia las edades allí no se acortan aunque se marque todo a la derecha. En efecto, para una celda a distancia horizontal $j$ del extremo de su columna la esquina asignada se alcanza en a lo sumo $j+1$ pasos, que es el mínimo para llegar a otra columna a la derecha.

Tras retirar esas columnas queda el tablero correspondiente a los puntos de pesos uno y dos. Si queda una parte de $A$ ese rayo sigue en primer lugar. Cada transversal con un punto retirado da en las columnas retiradas el primer término de la suma en (1). Queda la transversal restringida a los otros puntos si son dos o más, sin contribución si solo queda uno. Por tanto basta resolver el tablero restante con un primer rayo prescrito si hace falta. Usamos $g_i$ para las nuevas masas y $G=\sum g_i$. Escribimos
$$
          s=G-\max_i g_i\ge82,\qquad
          A_E=\sum_{i<j}g_i g_j\ge Gs/2\ge41G.                       \tag{2}
$$
Aquí y en lo sucesivo $s$ mide masa. La igualdad para el área y la primera cota salen por suma sobre los rayos.

## 4. Objetivos de edades

Sea $(u_i,d_i)$ el par de cantidades de unitarios y dobles en el rayo $i$, con totales $u,d$. Escribimos $U,V,D$ para las cantidades de parejas entre rayos distintos de tipos $11,12,22$. Por (2) se tiene $A_E=U+2V+4D$. Como en CR tomamos $R,Q,T$ para las cantidades de transversales de tipos $112,1111,111$, respectivamente. Añadimos $P,H,E$ para las de tipos $122,1112,11111$, en ese orden. Cada pareja entre rayos cuenta una vez, de donde
$$
   P\le D,\qquad 2P+2R+3H\le V,\qquad R+6Q+3T+3H+10E\le U.          \tag{3}
$$

Para cualquier pieza con histograma $(a_0,a_1,a_2,a_3)$ usaremos los parámetros enteros $C,M,S,N_3$ definidos por
$$
       (a_0,a_1,a_2,a_3)=(C+M+S,2C+M-N_3,C,N_3).
$$
Son aditivos y el área vale $4C+2M+S$. Una celda marcada da una unidad de $S$, un dominó con marca en su extremo superior o derecho da una unidad de $M$, y un cuadrado de dos por dos con marca arriba a la derecha da una unidad de $C$. Las demás entradas son cero en los tres casos.

Para el objetivo usamos (1). Las transversales de masa cinco que quedan dan los histogramas $(2,3,2,1)$, $(3,3,2,1)$ y $(4,3,2,1)$ para $122,1112,11111$. Cada una pide dos unidades de $C$, una de $N_3$ y respectivamente cero, una y dos de $S$. Contando también las de masa inferior se obtiene
$$
 \begin{aligned}
       C&=D+R+Q+P+2H+2E,\qquad N_3=P+H+E,\\
       M&=V-2P-2R-3H+T,\qquad S=U-4Q-2T-2H-8E .
 \end{aligned}                                                       \tag{4}
$$
Por (3) se tiene
$$
                  C\ge2N_3,\qquad M\ge0,\qquad S\ge U/5.             \tag{5}
$$

### Cuadrados completos

Sea $k_0$ el número de masas impares y $h=\lfloor k_0/2\rfloor$. Alineamos la cuadrícula de dos por dos con el origen en ambos ejes. Sea $q$ el número de cuadrados completos y $L=A_E-4q$. Usamos el orden de CR, §4, respetando el primer rayo si hace falta. Las celdas que no están en cuadrados completos admiten dominós y $h$ celdas sueltas. Si $b_1\le\cdots\le b_{k_0}$ son las masas impares,
$$
  L\le
  \begin{cases}
       \sum b_i-h,& k_0\text{ par},\\
       G-\sum b_i+2\sum_{i=2}^{h+1}b_i+h,& k_0\text{ impar}.
  \end{cases}                                                        \tag{6}
$$
En particular $L\le G+h-1$ si hay impares, y $L=0$ en otro caso.

En efecto, se emparejan las columnas consecutivas, completando la última con una vacía si hace falta. En cada pareja se cuentan los cuadrados desde abajo, un dominó si la altura común es impar y dominós verticales sobre la diferencia de alturas. Los saltos impares dentro de parejas ocurren al entrar en las masas impares segunda, cuarta y siguientes pares, dejando las $h$ sueltas. Con $k_0$ par se ponen juntas las masas impares, antes o después de las pares. Cada dos impares consecutivas emparejadas de tamaños $b,c$ pierden $b+c-1$ celdas en su rectángulo interno y no hay otras pérdidas.

Con $k_0$ impar, el doble del número de columnas con índice par, contando desde uno, del rayo $i$ es $g_i+\epsilon_i$, donde $\epsilon_i=0$ si la masa es par, y en las impares alterna $-1,+1,\ldots,-1$. Las filas del rayo en el orden inverso dan la misma cuenta. Así $4q=\sum_{i<j}(g_i+\epsilon_i)(g_j+\epsilon_j)$, de donde $L=G+\sum_i g_i\epsilon_i+h$. Se asignan los $h$ impares menores disponibles a las posiciones positivas, después de respetar el primer rayo. Esto da (6). En la suma con signos, cada positivo se empareja con uno negativo de masa al menos igual y sobra un negativo.

Hay suficientes sueltas, pues $U\ge\binom{k_0}2$, así que $S\ge h$ por (5) e integridad, también para $k_0=2,3,4$. Además $S\equiv h\bmod2$ por el área.

## 5. Pérdida de celdas y número de treses

Mostramos
$$
                  B=2M+S+2N_3\ge L .                              \tag{7}
$$
Se tiene $B=U+2V-2P-4R-6H-6E-4Q$. De (3),
$$
       B\ge U/3+2P,\qquad B\ge V-U.                               \tag{8}
$$
En efecto la primera cota emplea $2V\ge4P+4R+6H$. Para la segunda se usa $V\ge2P+2R+3H$ y $2R+3H+6E+4Q\le2U$.

Sea $m=\max u_i$ y $z=u-m\ge2$. En un rayo con $m$ unitarios haya $d_0$ dobles y fuera de él $y=d-d_0$. Entonces
$$
 \begin{gathered}
     U\ge zu/2,\qquad V\ge zd,\qquad
     U\le mz+\binom z2,\qquad V\ge zd_0+ay,\quad a=\max(m,z),\\
     z+2y\ge82,\qquad k_0\le z+1,\qquad L\le G+z/2 .
 \end{gathered}
$$
Cada doble exterior ve al menos $m$ unitarios de otro rayo y al menos $z$ en total de otros rayos. Las demás cotas cuentan parejas y usan (2) y (6).

Si $z\ge17$, tomando pesos $15/17$ y $2/17$ en (8) obtenemos $B\ge (3U+2V)/17\ge3u/2+2d\ge L$.

Si $2\le z\le16$ y $a\ge3$, tenemos $y\ge33$ y
$$
   B-L\ge (z-2)d_0+(a-2)y-m(z+1)-\binom z2-3z/2\ge0 .
$$
Para la última desigualdad basta
$$
                (a-2)33\ge a(z+1)+z(z+2)/2 .
$$
El margen crece con $a$ y basta $a=\max(3,z)$. Para $z=2$ se verifica directamente y para $3\le z\le16$ el margen es cóncavo y no negativo en ambos extremos.

Queda $z=2$ y $m\le2$. Si $m=2$ la distribución positiva de unitarios es $(2,1,1)$. Sean $d_1,d_2$ los dobles en los dos rayos con un unitario cada uno. Tenemos $U=5$, $V\ge2d+d_1+d_2$, $L=1+2(d_1+d_2)$. Luego $V-U\ge L$ pues $d\ge39$.

Si $m=1$ escribamos $d_1\le d_2\le d_3$ para las cantidades de dobles en los tres rayos con un unitario cada uno y $e=d-d_1-d_2-d_3$. Se tiene
$$
       U=3,\quad V=2d+e,\qquad L\le G-2d_1 .
$$
La cota para $L$ sale de (6). Con $e\ge6$ basta $V-U$. Con $e\le5$ se tiene $d\ge40$ y $d_3\ge12$. Por el unitario del rayo $i$, una transversal $122$ usa al menos uno de los dobles externos a los tres rayos o uno del menor de los otros dos rayos. Cada doble puede usarse una sola vez por ese unitario. Así $P\le2d_1+d_2+3e$. Como $R+3H\le3$ y $Q=E=0$ obtenemos
$$
       B\ge2V-2P-9\ge 2d+2(d_3-d_1)-2e-9\ge G-2d_1 .
$$
Esto prueba (7).

## 6. Rectángulos de cuatro columnas

Pongamos $x=(C-q)_+$. Por (7) y $4(C-q)=L-2M-S$,
$$
                2x\le N_3,\qquad x\le L/4\le3G/8 .                \tag{9}
$$
Los rectángulos de la tabla tienen ancho cuatro y altura cuatro o seis. Las filas de edades se leen de arriba abajo. Se marcan los ceros.

| $C$ | $M$ | $S$ | $N_3$ | Filas |
|---:|---:|---:|---:|---|
| 4 | 0 | 0 | 1 | 1010 2121 0210 1321 |
| 4 | 0 | 0 | 2 | 1010 2121 3210 0321 |
| 6 | 0 | 0 | 3 | 1010 2121 3210 0321 1210 0321 |
| 6 | 0 | 0 | 4 | 0010 1121 2210 3321 3210 0321 |
| 7 | $-2$ | 0 | 2 | 1010 2121 3210 1021 2110 3221 |
| 7 | $-2$ | 0 | 3 | 1010 2121 3210 0321 1210 2321 |

Se comprueba en cada matriz que todo valor positivo es uno más el menor valor entre sus vecinas inmediatas arriba y a la derecha, ignorando las ausentes. Además toda celda del borde superior o derecho tiene edad a lo sumo uno. Luego las distancias siguen siendo las mismas aunque se marquen celdas exteriores.

Con una cuadrícula de cuatro por seis alineada con el origen hay al menos $P_0$ rectángulos completos, donde
$$
              P_0=\left\lceil\frac{A_E-8G}{24}\right\rceil .
$$
En efecto toda celda que permanezca en el tablero al avanzar tres a la derecha y cinco arriba pertenece a uno completo. Se excluyen a lo sumo tres celdas por fila y luego cinco por columna. Cada rectángulo es unión de seis cuadrados completos. Por (2), (5) y (9),
$$
          P_0\ge x,\qquad
          4P_0\ge A_E/8+3G/8\ge N_3+x .                            \tag{10}
$$
Para la segunda desigualdad basta $A_E\ge41G$.

### Reparto

Si $x>0$, se usan $x$ rectángulos de las dos últimas filas de la tabla. Se distribuyen exactamente $\min(N_3,3x)$ treses entre ellos por (9). Se gastan $6x$ cuadrados de la cuadrícula, dando $7x$ unidades de $C$. En todos los casos hay ahora $n=(N_3-3x)_+$ treses por colocar. Se usan tantas copias de la fila de cuatro treses como quepan y una de las primeras tres filas si hay resto. Esto emplea $\lceil n/4\rceil$ emplazamientos adicionales, disponibles por (10).

Tenemos que verificar que el total de unidades de $C$ consumidas no pase de $C$. Si $x>0$, entonces
$$
                C\ge (A_E-L)/4\ge79G/8 .
$$
Para $n=0$ esto excede $7x$. Si $n>0$, el consumo no pasa de
$$
  7x+6\lceil n/4\rceil\le 5x/2+3N_3/2+9/2\le C .
$$
Para la última desigualdad usamos $N_3\le C/2$, $5x/2\le15G/16$ y $G\ge82$.

Si $x=0$, por cada grupo de cuatro treses se consumen seis unidades de $C$, dos menos que el doble del tamaño del grupo. El resto de dos o tres consume exactamente el doble, y el de uno consume cuatro. Por (5) basta salvo cuando $N_3=1$ y $C=2$ o $3$.

Fuera de esta excepción, si el consumo de $C$ fue $c$, se ocuparon $c-x$ cuadrados de la cuadrícula. Hay $q-c+x\ge C-c$ cuadrados libres. Marque el superior derecho de cada uno de $C-c$ cuadrados. Desarme los demás en dominós. Quedan los $h$ sitios sueltos ya citados en el §4, y se parte en sueltas la cantidad de dominós necesaria hasta llegar a $S$. Esto es posible por $S\ge h$, la paridad y la igualdad del área restante con $2(M+2x)+S$. Las piezas de las dos últimas filas habían aportado $-2x$ a $M$, así que se llega exactamente a (4).

### Un solo tres con $C\le3$

Aquí $D\le3$. Si todos los dobles pertenecen a un rayo, por (2) hay al menos 82 unitarios. Si hay dobles en dos o más rayos, $D\ge d-1$ por las parejas entre el rayo que más dobles contiene y los demás. Así $d\le4$ y $u\ge74$. Con $d=0$ también se alcanza esta última cota. Por tanto $S\ge U/5\ge u/5$ permite $S\ge h+2$ si $h\le10$. Para $h\ge11$ se sigue de $U\ge\binom{2h}2$.

En un emplazamiento de cuatro por cuatro use la pieza de tres por tres con filas $100,210,321$ desde arriba, alineada abajo a la izquierda. Aporta $C=2,M=0,S=1,N_3=1$ y está protegida como en la tabla. Sus siete celdas complementarias admiten tres dominós y una suelta. Todavía se dispone de $q-4\ge C-2$ cuadrados por (2). Se procede como antes, con $h+2$ sueltas iniciales. Así se realizan todos los histogramas. El §2 da el ideal puro correspondiente. $\square$

## 7. Control

El [programa](control_contacto_y_tres_caidas.py) y su [registro](contacto_y_tres_caidas.log) sirven para verificar las piezas, los contactos del §2 y ejemplos completos. Se comprobaron 29 700 contactos y 4 933 coeficientes entre 93 ideales. Se incluyeron ejemplos con exceso $x=21,22,28$ y con un único tres en el caso $C=2$. El programa y el registro no intervienen en la prueba. Se ejecuta desde la carpeta de la nota con Python 3.10 o posterior y las aserciones activas.

~~~sh
python3 -B control_contacto_y_tres_caidas.py | diff - contacto_y_tres_caidas.log
~~~
