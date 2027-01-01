# Islas en el tablero ordinario con cualquier cantidad fija de caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado y reducción inicial

Quitamos los colazos de un matroide de corrango tres y tomamos
su dual $N$, de rango tres sin lazos. En su simplificación hay
$m$ puntos de pesos $a_x$ dados por las multiplicidades. Las
rectas incluyen las de dos puntos. Denotemos por $f_x$ la cantidad
de rectas por $x$, por $w_L$ la masa de la recta $L$ y por $e$
el menor número de puntos fuera de una recta. La masa es la suma
de pesos. Sean $n$ la masa total, $r=n-3$ y $h$ el vector del
complejo de independencia de $N^*$.

**Teorema candidato ITO1.** Para cada entero fijo $k\ge2$ y
cada $\epsilon>0$, si $h$ tiene a lo sumo $k$ caídas estrictas
y $e\ge\epsilon m$, entonces para $m$ suficientemente grande el
vector $h$ es una O-sucesión pura.

Usamos [Transversales de masa acotada](TRANSVERSALES_ACOTADAS.md),
TACT, [Frecuencias por intervalos](FRECUENCIAS_POR_INTERVALOS.md),
FPI, y [Tablero de frecuencias](TABLERO_DE_FRECUENCIAS.md), TDF.
La idea es usar el tablero de TACT con masas artificiales.
Una recta de masa máxima se cancela. A cada otra recta de masa
grande se le dedica una parte del contorno superior del tablero.
Esto permite reemplazar su masa por una constante al tratar las
edades altas en el resto del tablero.

Supongamos lo contrario a lo largo de una sucesión con
$m\to\infty$. Pasamos a subsucesiones cuando haga falta.
Por [Diferencias](DIFERENCIAS.md), §§2 y 3, podemos suponer
que hay una cantidad fija positiva de caídas y usar $k$ para
esa cantidad, permitiendo ahora $k=1$. Se tiene
$h_{r-k}\ge h_{r-k-1}$. Pongamos $s=k+2$.
Si hay un peso de al menos $s$, toda recta que evita ese punto
tiene masa a lo sumo $s$ por TACT, §2. Se aplica TACT con ese
punto, pues los exteriores a cada rayo son al menos $e$.
Este uso y los siguientes admiten aumentar la cota fija de
masas para satisfacer el mínimo del enunciado de TACT.

Por tanto todos los pesos son a lo sumo $s-1$, $n\asymp m$ y,
por Diferencias,
$$
                         \sum_L(w_L-s)_+\le n-s .                    \tag{1}
$$
Además $\min_x f_x\to\infty$. Si algún punto estuviera en una
cantidad acotada de rectas, toda transversal que lo evita
tomaría a lo sumo un punto de cada una. Tendría masa acotada
y se aplicaría TACT.

Sea $a$ el menor peso cuya cantidad tiende a infinito.
Hay $O(1)$ puntos menores, de peso menor que $a$.
Podemos suponer $a\ge2$ por
[Exterior sin cota](EXTERIOR_SIN_COTA.md).
Para dos puntos distintos $x,y$ en una recta $L$,
$$
             \epsilon m\le n-w_L\le s(f_x+f_y-2).
$$
En efecto las rectas de ambos haces excepto $L$ cuentan dos
veces la masa exterior y sus excesos sobre $s$ suman a lo sumo
$n-w_L$ por (1). Salvo a lo sumo un punto, todos tienen por
tanto $f_x-1\ge\epsilon m/(2s)$. En particular
$$
              \sum_{x:a_x=a}(f_x-1)/m\longrightarrow\infty .         \tag{2}
$$

## 2. Los índices de frecuencia superlineal

Denotemos por $V$ la suma de los polinomios $T_L$ de TACT, §2,
sobre las rectas de masa a lo sumo $s$, que llamamos buenas.
La suma de masas de las demás es $O(m)$ por (1).
Cada buena aporta en todos los índices de cero a $w_L-2$.
Sea $d$ el primer índice con $V_d=O(m)$, tomando subsucesiones
con $V_j/m\to\infty$ para $j<d$. Por (2), después de descartar
las rectas que tocan menores y las que no son buenas, todavía
hay una cantidad superlineal de buenas con un punto de peso $a$.
Sus masas son al menos $2a$. Entonces
$$
                    2a-1\le d\le s-1,\qquad D=d-1 .
$$
En particular $2a\le s$. El conjunto
$$
                      X=\{x:a_x\ge d+2\}
$$
tiene tamaño acotado. Cada recta buena que toca $X$ aporta en
$V_d$, de modo que las incidencias de $X$ suman $O(m)$ incluso
incluyendo las demás rectas. Se usa la cota inferior sobre $f_x$
salvo un punto.

Afirmamos que
$$
              V_{\le D}=\lambda U+\sum_R n_R R+O(m),\qquad
              \lambda/m\longrightarrow\infty,                       \tag{3}
$$
con $U$ interior y rectángulos $R$ como en TDF, (1).
En efecto, para $a\le j\le d$ las cantidades
$D_j(V)=(j+1)V_{j-1}-jV_j$ son superlineales.
Para $j=d$ es inmediato y para $a\le j<d$ damos el argumento de
[Incidencias sin cota](INCIDENCIAS_SIN_COTA.md), §2.

Si $D_j(V)=O(m)$, dividamos los puntos entre los de peso a lo
sumo $j$ y los demás. Toda buena mixta aporta positivamente a
$D_j$, comenzando su descomposición rectangular con un punto
de la primera clase. Lo mismo vale para toda buena con tal
punto que aporta en $V_j$. Se usa la fórmula de FPI1 para
$D_j$ de un rectángulo, válida también con lados menores que $a$.
Habría solo $O(m)$ buenas mixtas y, por (2) y $V_j/m\to\infty$,
cada clase tendría una cantidad superlineal de pares internos
sobre buenas.

En la clase más numerosa tomemos dos puntos distintos que
pertenezcan cada uno a $O(1)$ rectas no buenas y tengan $O(1)$
vecinos de la otra clase sobre buenas. Es posible por promedio.
Salvo $O(1)$ puntos de la otra clase, todo punto de ella está
en una no buena por cada uno de los dos elegidos. Las
intersecciones de dos de esas rectas distintas dan solo $O(1)$
puntos. Por tanto, salvo $O(1)$ puntos, la otra clase está en
una única no buena común o queda vacía. Sus pares sobre buenas
son $O(m)$, contradicción.

Descartemos las buenas que tocan menores y las que aportan en
$V_d$, en total $O(m)$. En la descomposición rectangular del
resto hay finitos tipos. Los de multiplicidades superlineales
cubren todos los índices de $a$ a $d$ por sus intervalos de
positividad de $D_j$, pasando a subsucesiones. Tomando una
copia de cada uno para $U$ y el mínimo de esas multiplicidades
para $\lambda$ se obtiene (3) por FPI1.

## 3. Un tablero con rayos artificiales

Sea $G=n-a$. Para cualquier lista de enteros positivos
$g_1,\ldots,g_l$ de suma $G$, tomemos el tablero de TACT, §2,
con esos anchos y alturas iguales a la suma de los posteriores.
Se trabaja desde cero, con pasos arriba y a la derecha. Usaremos
una lista construida numéricamente, sin exigir que sea la de
los rayos de un punto de $N$. Las esquinas del tablero tienen
suma de coordenadas $G-2\le n-3$.

Basta realizar el siguiente histograma $v$ como edades en el
tablero, entendido como identidad de polinomios en $z$,
$$
 (1-z)^2v(z)=h_r+\sum_L z^{w_L}-\sum_x(f_x-1)z^{a_x}
                 -\sum_{i=1}^l z^{a+g_i}+(l-1)z^a .                 \tag{4}
$$
En efecto, si $C(t)$ cuenta las celdas por suma de coordenadas,
$(1-t)^2 C(t)=1-\sum_i t^{G-g_i}+(l-1)t^G$.
Restarle el lado derecho de (4) en $z=t^{-1}$ multiplicado por
$t^n$ da el numerador de TACT, (1). Como ambas expresiones
antes y después de la resta son divisibles por $(1-t)^2$, el
lado derecho de (4) tiene raíz doble en uno y $v$ es un polinomio.
Al marcar, se toman como maximales los monomios de exponentes
$(i,j,n-3-i-j)$ de cada marca $(i,j)$. El mismo cálculo por
columnas de TACT da el vector $h$ al realizar (4).
La evaluación de $v$ en uno da el área del tablero, pues al
dividir por $(1-t)^2$ la resta anterior tiene la forma
$C(t)-t^{n-2}v(t^{-1})=(1-t)\sum h_jt^j$.

Para $u\ge1$ usemos $J_u(j)=(u-j-1)_+$. Leyendo (4) desde
los grados altos se obtiene para $j\ge0$
$$
 v_j=\sum_L J_{w_L}(j)-\sum_x(f_x-1)J_{a_x}(j)
                    -\sum_i J_{a+g_i}(j)+(l-1)J_a(j).             \tag{5}
$$
En efecto, la expansión de $z^u/(1-z)^2$ en potencias
decrecientes de $z$ da $J_u(j)$ en el índice $j$.
En cada índice fijo tenemos $v_j=V_j+O(m)$ por FPI, (2),
pues las rectas no buenas suman masa $O(m)$ y
$\sum_i(a+g_i)=O(m)$.

### Elección de las masas

Fijemos $N\ge a$ de [Dos marcas por bloque](DOS_MARCAS_POR_BLOQUE.md),
DMB1. Elijamos una constante entera $R_0$ suficientemente grande
para que $R_0>s+2a+N$ y $R_0-s$ supere la constante de longitud
del prefijo que se fija en el §6. Estas constantes solo dependen
de $a,s$. Fijemos después $M>R_0+2a+N$.
Llamemos grandes a las rectas de masa mayor que $M$.
Hay al menos dos, pues de lo contrario bastaría elegir en TACT
un punto de la única grande si existe. Sean $w_1,\ldots,w_t$
sus masas, en cualquier orden, con $t\ge2$.
Para $1\le i<t$ elijamos
$$
         R_0\le R_i<R_0+a,\qquad m_i=w_i-R_i\equiv0\pmod a .
$$
En la lista de rayos artificiales pondremos, en este orden,

* un prefijo de longitud total $S_0$,
* para $i=1,\ldots,t-1$, un grupo formado por $m_i/a$ rayos
  de tamaño $a$,
* un último rayo de tamaño $w_t-a$.

La longitud libre para el prefijo es
$$
       S_0=n-\sum_{i=1}^t w_i+\sum_{i<t}R_i
                        \ge(t-1)(R_0-s)                             \tag{6}
$$
por (1). Para hacer $S_0$ módulo $a$, elijamos a lo sumo
$a-1$ puntos fuera de la recta de masa $w_t$.
En efecto la masa de todos esos puntos es congruente con $S_0$,
y de cualquier $a$ pesos se puede eliminar una sucesión no vacía
de suma divisible por $a$ comparando los residuos de las sumas
de prefijos, incluida la vacía. Pongamos en el prefijo un rayo
del peso de cada punto elegido y completemos con rayos de tamaño
$a$. Los del primer tipo se llaman especiales. Su masa total
es a lo sumo $(a-1)(s-1)$.

## 4. Retirar las islas superiores

Sea $S_i=S_0+\sum_{l=1}^i m_l$ para $1\le i<t$.
En las columnas $S_{i-1}\le x<S_i$ tomemos la parte del tablero
con
$$
                         y\ge Y_i=G-S_{i-1}-w_i .
$$
La llamaremos isla $i$. Las bases descienden, pues
$$
 Y_i-Y_{i+1}=w_{i+1}-R_i\quad(1\le i<t-1),\qquad
 Y_{t-1}=w_t-a-R_{t-1}.
$$
Todas estas diferencias y la última altura son al menos $N$.
No hay columnas del tablero a la derecha de la última isla.
Por tanto la unión de islas es un conjunto superior dentro del
tablero. Su complemento es un ideal de orden.

Marquemos en las islas solo las esquinas del contorno del
tablero. En el grupo $i$ hay una de esas marcas por cada
rayo de tamaño $a$. En las coordenadas locales $(x',y')$
desde $(S_{i-1},Y_i)$, la parte sobre el rayo número $l$ del
grupo es el rectángulo
$$
          (l-1)a\le x'<la,\qquad 0\le y'<w_i-la .
$$
El de menor altura mide $R_i$. La marca es su esquina
superior derecha. Su triángulo inicial de radio $a-1$ queda
dentro y estos triángulos son disjuntos. La edad de cada celda
es exactamente
$$
                     G-2-x-y=w_i-2-x'-y' .
$$
En efecto todas las marcas de las islas tienen la misma suma
de coordenadas y ninguna celda de las islas puede llegar al
complemento.

En cada columna local las edades recorren un intervalo de
enteros desde $la-1-x'\le a-1$ hasta $w_i-2-x'$.
Para $j\ge a-1$ la cuenta en la isla resulta
$$
        \min\{m_i,J_{w_i}(j)\}=J_{w_i}(j)-J_{R_i}(j).              \tag{7}
$$
Sea $z$ el vector obtenido de $v$ descontando todas las cuentas
de las islas. Es el objetivo para el complemento, con el área
correcta. Las cuentas retiradas en cada índice fijo son $O(m)$
por (1) o por la anchura total. Así $z_{\le D}$ conserva (3).
Para $j>D$ el último rayo cancela el término de $w_t$ en (5),
los rayos de tamaño $a$ aportan cero pues $j\ge 2a-1$ y resulta
$$
 z_j=\sum_{L:w_L\le M}J_{w_L}(j)+\sum_{i<t}J_{R_i}(j)
            -\sum_x(f_x-1)J_{a_x}(j)-\sum_{g\ {\rm especial}}J_{a+g}(j).
                                                                        \tag{8}
$$
En particular $z_j=0$ para $j>M$. Por ahora es un vector
entero con signo. En el próximo apartado veremos la no
negatividad desde cierto término.

## 5. Los índices posteriores a $D$

Pongamos $A_0=D+1=d$. Llamemos términos positivos de (8) a
los $J_w$ de las dos primeras sumas, incluso si en algún
índice son cero. Corresponde uno a cada recta salvo la última
grande. En una grande de índice $i<t$ la masa usada es $R_i$.
Los términos de masa $w\ge d+2$ son $O(m)$, pues cada buena
de esas masas aporta en $V_d$ y hay $O(m)$ no buenas.

Cada término $J_{a_x}$ que interviene en los índices $j\ge d$
procede de un punto de $X$, de peso $h\ge d+2$. Para cada uno
de esos puntos, escojamos hasta $f_x-1$ rectas por él con término
positivo, sin otro punto de $X$ y con masa restante al menos $a$
tras retirar el peso $h$. Para las grandes se mide esa masa como
$R_i-h$, siempre mayor que $a$. Se pueden escoger $f_x-O(1)$
rectas, pues $|X|$ es acotado y para fallar la condición de masa
en una no grande se necesita uno de los $O(1)$ puntos menores.
No se usa dos veces una misma recta.

Emparejemos cada término elegido $J_w$ con una resta $J_h$.
Para $j\ge d$ formemos el vector $y$ con todas esas diferencias
$J_w-J_h$ y los términos positivos no emparejados.
Cada diferencia tiene $w-h\ge a$. Se han omitido de (8) solo
$O(1)$ restas. En todo índice en que alguna resta omitida sea
positiva la cuenta $y_j$ tiende a infinito, en la subsucesión
correspondiente. Para una resta $J_h$ basta considerar las
$f_x-O(1)$ parejas del mismo punto, pues cada diferencia es
positiva en todo el intervalo $d\le j\le w-2$ y $\min f_x$
tiende a infinito.

Para una resta especial $J_{a+g}$, consideremos el punto de
peso $g$ que dio ese rayo. En todas sus rectas salvo $O(1)$,
el término positivo tiene masa $w\ge a+g$. En efecto, se pierde
a lo sumo una última grande y las rectas con un punto menor
distinto del elegido. Cada $R_i$ sirve por su cota inferior.
Estos términos, emparejados o no, aportan hasta $a+g-2$.
De aquí la misma divergencia. Por tanto
$$
          z_j=y_j+o(1+y_j),\qquad y_j=O(m)\qquad(d\le j\le M).
$$
El vector $z$ es no negativo en estos índices desde cierto
término. Para los anteriores se usa $z_j=V_j+O(m)$ y la
divergencia de $V_j/m$.

El vector $y$ satisface la segunda condición de TDF con cota
de edad $M$. En detalle, los sumandos que lo forman tienen
finitos tipos y cada uno es positivo en un intervalo inicial
de los índices desde $d$, salvo los nulos que se omiten.
Desde el primer índice pendiente $A$, si $y_A$ tiende a
infinito pasemos a límites de las cuentas divididas por
$y_A$. Los límites positivos forman un intervalo $[A,B]$.
Las multiplicidades de los tipos que aportan en $A$ divididas
por $y_A$ también se pueden hacer converger. Todo tipo con
límite positivo tiene masa $w\le B+2$ y alguno tiene $w=B+2$.

Como en FPI2, una proyección de $J_w$ se escribe por telescopaje
quitando partes de tamaño $a$ hasta llegar a masa a lo sumo
$A+1$. Cada paso da el rectángulo de lados $a$ y la masa que
queda, ambos al menos $a$ pues $A\ge2a-1$. Para una diferencia
$J_w-J_h$ con $h\le A+1$ vale lo mismo. En otro caso dividamos
$w-h$ en sumandos entre $a$ y $2a-1$ y quitémoslos uno por uno.
Cada paso también da un rectángulo con ambos lados al menos
$a$, lado menor a lo sumo $A$ y grado a lo sumo $B$.
Hay uno que aporta en $B$ con coeficiente positivo en el límite.
Por FPI1, punto 2, el límite proyectado es interior en el
espacio exigido. Si hay más índices, se vuelve a empezar en
$B+1$ con escala de orden menor.

Si en un índice $A$ queda $y_A$ acotado, ninguna diferencia
$J_w-J_h$ que aporte allí puede tener $h>A+1$ desde cierto
término, pues el mismo punto da una cantidad divergente de
parejas que aportan allí. Por tanto desde $A$ solo se suman
rampas $J_w$, en cantidad acotada. Es la cola convexa de TDF.

## 6. Fondo en la parte restante

Para $1\le j<a$ pongamos
$$
            d_j(v)=(j+1)v_0-v_j,\qquad
            (R_u^*)_j=(j+1-u)_+ .
$$
A partir de ahora se trabaja en el complemento de las islas.
Por (4), leyendo desde los grados bajos, y porque las islas
tienen sus triángulos iniciales internos y disjuntos, se pide
$$
            d(z)=\sum_{x:a_x<a}(f_x-1)R_{a_x}^*
                         -\sum_{L:w_L<a}R_{w_L}^* .                 \tag{9}
$$
Haremos un fondo de edad máxima a lo sumo $2a-2$ con estos
déficits. Para todo múltiplo fijo $P$ de $a$ suficientemente
grande reservaremos cuadrados regulares de lado $P$ en una
cuadrícula común, salvo en $O_P(m)$ celdas.
En todas las piezas del fondo los triángulos iniciales estarán
dentro, aunque podrán superponerse en las piezas de ajuste de
déficits. Los déficits se suman al unir piezas porque ninguna
marca de otra pieza interviene a distancia menor que $a$.

### La forma del complemento

A la derecha del prefijo hay franjas de ancho $m_i$ y altura
$Y_i$, con base común. Sus anchos son múltiplos de $a$,
de al menos $N$. Usemos en todo el tablero una cuadrícula
de paso $P$ con origen $(S_0,G-S_0)$.
Fijemos $h_0$ entre $N$ y $N+a-1$ congruente con $G-S_0$
módulo $a$. En cada franja dejemos un resto inferior de altura
$h_0$ y otro superior entre $P$ y $P+a-1$ para que en medio
quede una altura múltiplo de $a$. Si $Y_i<h_0+2P$ se deja toda
la franja como resto. Estos restos se llenan por DMB1, pues
$Y_i\ge N$. Ocupan en total $O_P(m)$ celdas. Lo demás admite
la misma cuadrícula regular de paso $a$ con el origen indicado.
Reservemos sus cuadrados completos de paso $P$. La región es
escalonada con alturas no crecientes, de perímetro $O(m)$.
Por tanto la pérdida adicional es $O_P(m)$.

Bajo el prefijo está un rectángulo de ancho $S_0$ y altura
$G-S_0\ge w_t-a$. Encima queda la escalera interna de los
rayos del prefijo. Todo rectángulo de lados al menos $N$ admite
la reserva alineada con pérdida proporcional al perímetro,
con constante dependiente de $P$, por DMB, §5. Usaremos la
misma cuadrícula de paso $P$ con origen $(S_0,G-S_0)$.
Para el rectángulo bajo el prefijo se aplica directamente.

### Escalera interna del prefijo

Indicamos ahora la cota de longitud requerida en (6),
independiente de $P$. Hay a lo sumo $a-1$ rayos especiales,
de longitudes entre uno y $s-1$. Los demás tienen tamaño $a$.
Basta aislar los especiales en una parte de longitud acotada
de esta lista. Damos los detalles para que la cota de edad
sea $2a-2$ aun con longitudes pequeñas.

Sea $T$ múltiplo común de los enteros entre $a$ y $2a-1$ y
sea $C$ múltiplo de $a$ de al menos $N$. Elijamos un múltiplo
$H$ de $a$ con $H>2C+N+a(N+T)$.
Pidamos en (6) que $S_0$ supere $2H+(a-1)(s-1)$.
Tomemos dos grupos de rayos iguales a $a$, cada uno de
longitud total $H$. Pongamos entre ellos los rayos especiales
en orden de tamaño, primero los menores que $a$. Si los rayos
regulares sobrantes suman menos de $N$, agreguémoslos al
primer grupo. En otro caso déjense al final, como un grupo aparte.

Las escaleras internas de los grupos de rayos de tamaño $a$
se llenan con cuadrados regulares de ese lado. La eventualmente
larga admite reservar los cuadrados completos de paso $P$ con
pérdida $O_P(m)$ porque está al final del prefijo y la altura
de su base es $G-S_0$. Así coincide la fase de paso $a$ con el origen
elegido. Los cruces de la parte acotada de la lista con ese
último grupo, si existe, forman un rectángulo con ambos lados
al menos $N$ y área $O(m)$, que se llena por DMB1.

Para los cruces de los dos grupos de masa cercana a $H$ y los
especiales intercalados, apliquemos la absorción de
[Déficit de pesos menores](DEFICIT_DE_PESOS_MENORES.md), DPM,
§3. Precisemos el procedimiento. Sea $H'$ la longitud del
primer grupo. Llamemos $u_1,\ldots,u_b$ a las masas especiales
menores que $a$, y $v_1,\ldots,v_l$ a las demás especiales.
Sean $u=\sum u_i$ y $H_*=H+\sum v_i$.
Separadas las escaleras internas de ambos grupos regulares,
se tiene una franja de ancho $H'$ y altura $H_*+u$, y a su
derecha las de los especiales con sus alturas sucesivas.
Las primeras $H'-C$ columnas se llenan por DMB1.
En las siguientes $C+u$ columnas, por encima de la altura
$H_*-C$ queda la escalera de
$$
                         C,u_1,\ldots,u_b,C .
$$
Dividamos las longitudes $C$ en segmentos de tamaño $a$ y
mantengamos las demás. En los rectángulos entre intervalos
diferentes de la lista marquemos las esquinas superiores
derechas de las partes resultantes. Sus edades son las de
cada parte aislada porque las divisiones son comunes en ambas
direcciones. Las edades son a lo sumo $2a-2$ y todo triángulo
inicial queda dentro de esta escalera por las dos longitudes
extremas $C$.

Resta una columna rectangular de ancho $C+u$ y altura $H_*-C$,
seguida de las de anchos $v_i$ con alturas al menos $H$.
Se aplica la regla del §3 de
[Cara cuadrada](CARA_CUADRADA_FINITA.md), pues hay $l\le a-1$
adiciones y todas las alturas superan $N+l(N+T)$.
Esta parte se llena con triángulos iniciales disjuntos.

### Ajuste de los déficits

Solo la escalera con los $u_i$ puede aportar déficits.
Cada una de sus piezas de lados $i,j$ aporta el vector
$R_i^*+R_j^*-R_{i+j}^*$ por su histograma $[i][j]$.
Son $O(1)$ piezas. Al descontarlas de (9), las restas
pendientes son $O(1)$ términos $R_w^*$ donde $w<a$ es suma
de pesos menores presentes. Los términos positivos en los
índices de esos pesos tienden a infinito por la cota sobre
$\min f_x$ y son $O(m)$.

Como en DPM, §§2 y 4, cada resta de $R_{i+j}^*$ se puede
acompañar de $2R_i^*+2R_j^*$ con una pieza. Restando luego
los términos añadidos se llega por recursión a los pesos
presentes, donde alcanza el saldo positivo. Los términos
positivos restantes se realizan por DMB2. Estas operaciones
consumen $O(m)$ cuadrados de lado $P$, para $P$ suficientemente
grande, y todos sus triángulos quedan dentro de las piezas.
Hay cuadrados suficientes porque el área del complemento
dividida por $m$ tiende a infinito por (3). Se cumple (9) y
queda la reserva requerida para cada $P$.

## 7. Ensamblaje

Apliquemos TDFR1 al complemento con parámetro $m$, cota final
$M$, índice inicial máximo $D$ y objetivo $z$. Las frecuencias
iniciales son (3) y las posteriores satisfacen la condición
del §5. El fondo del §6 tiene los déficits pedidos y no da
cuentas por encima de $D$. Las dimensiones del tablero son
$O(m)$. Si hiciera falta ampliar el espesor fijo de los marcos
de FPI para usar la cota $M$, se elige ese espesor desde el
principio. Los argumentos de interioridad de FPI son válidos
para todo espesor fijo suficientemente grande.

En esta aplicación se usan las edades en presencia de las
marcas fijas de las islas. Justificamos explícitamente esta
versión de TDFR1. La unión de islas es superior, por lo que
sus propias edades son fijas. En el complemento los caminos
del fondo tienen longitud a lo sumo $2a-2$, y los destinos
de cualquiera de las sustituciones de TDF dan la cota $M$
dentro de la pieza sustituida. Permitir además los destinos
de las islas mantiene esas cotas. Ninguna marca de isla puede
intervenir en edades menores que $a$ del complemento, pues su
triángulo inicial está dentro de la isla.

En TDF, §3, se inmovilizan los cuadrados de paso $P$ con algún
vecino ausente. Como $P>M$, ninguna celda de un cuadrado libre
puede usar un destino exterior al complemento en ese radio.
Las celdas ajenas a la lista regular original no pueden usar
marcas sustituidas, por la misma distancia, y las de los
cuadrados regulares intactos conservan la cota $2a-2$.
Por tanto la protección de la cola y los cambios enteros valen
sin modificación. En el ajuste de frecuencias iniciales de TDF,
§4, las discrepancias de contacto con el exterior solo pueden
afectar a una banda de anchura fija junto al contorno del
complemento. Su área es $O(m)$ y las correcciones locales
protegidas no usan destinos de esa banda. Todo lo demás en
TDF depende solo de las cuentas, las dimensiones y la reserva.
Esto justifica la aplicación con las marcas exteriores fijas.

El histograma del complemento es ahora $z$. Al restituir las
cuentas de las islas se obtiene $v$. Por (4) se tiene el
ideal puro deseado, contradicción. $\square$

## 8. Controles auxiliares

La prueba de ITO1 es a mano. El [control](control_islas_en_el_tablero_ordinario.py)
usa para sus ensayos 120 geometrías con dos a seis rectas grandes,
disjuntas o en un haz, y las demás de dos puntos. Los parámetros
de separación van de dos a siete. Se usan umbrales pequeños para
ensayar las identidades, sin exigir las hipótesis de crecimiento
ni que los objetivos de esos ensayos sean no negativos.

Se calcula $h$ desde grados bajos por el numerador de la geometría.
Se cuentan las diagonales de los tableros y se extrae $v$ por la
identidad de columnas del §3. Se comprueban (5), (7), (8) y (9),
los empates de las islas, el cierre del complemento y las áreas.
Las edades de las islas se obtienen por distancias a las marcas.
Los tableros suman 5 238 184 celdas, de ellas 188 368 en las islas.

El [registro](islas_en_el_tablero_ordinario.log) se reproduce
con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_islas_en_el_tablero_ordinario.py | diff - islas_en_el_tablero_ordinario.log
~~~
