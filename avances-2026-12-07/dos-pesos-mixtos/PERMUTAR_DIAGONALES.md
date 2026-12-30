# Permutar las diagonales para cuatro caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultados

Sea $N$ de rango tres sin lazos. Cada punto de su simplificación
tiene por peso la multiplicidad de su clase paralela. Sean $n$
el peso total, $m$ la cantidad de puntos, $\rho=n-3$ y $\mathbf h$
el vector del complejo de independencia de $N^*$.
Usamos cero para índices negativos.
La masa de un conjunto es la suma de sus pesos.
Se incluyen las rectas de dos puntos.

**Teorema PDIA1, candidato asistido por cómputo.**
Supongamos que hay un punto $p$ tal que toda recta que evita
$p$ tiene masa a lo sumo seis.
Entonces $\mathbf h$ es una O-sucesión pura.

La parte asistida consiste en un barrido de particiones y
en la verificación de una lista de marcaciones explícitas.
El §7 delimita el alcance del barrido.

**Corolario PDIA2, candidato asistido por cómputo.**
Si $\mathbf h_{\rho-5}\le\mathbf h_{\rho-4}$ y hay algún
peso de al menos seis, se tiene la misma conclusión.
En particular si
$$
          \mathbf h_{\rho-5}\le\mathbf h_{\rho-4}>
          \mathbf h_{\rho-3},
$$
la conclusión vale para $n$ suficientemente grande, sin
restricción de pesos. No se da umbral explícito.

En efecto, para la primera afirmación basta tomar como $p$
el punto de peso al menos seis y aplicar
[Contacto](CONTACTO_Y_TRES_CAIDAS.md), CT, §1, con parámetro
cuatro. En el caso restante se tiene $n\le5m$, y para $m$
suficientemente grande se aplica el corolario de
[Tiras con seis exteriores](TIRAS_CON_SEIS_EXTERIORES.md).

## 2. Reducción a pesos uno y dos

Las transversales son las rectas que evitan $p$.
Los rayos son las rectas por $p$ sin el propio $p$.
Los puntos ligeros son los de peso uno o dos distintos
de $p$. Nos bastan los casos con ligeros en al menos tres rayos
y con al menos dos unitarios ligeros, por CT, §2, y
[Un unitario](UN_UNITARIO_ENTRE_TRIPLES.md).

Usemos [Intercalar los triples](INTERCALAR_LOS_TRIPLES.md),
ITR, §§2–3. Después de retirar las partes de peso mayor que
dos, solo se consideran los rayos con masa ligera positiva
$g_i$. Sean
$$
 G=\sum g_i,\qquad r=\max g_i,\qquad s=G-r,\qquad
 A=\sum_{i<j}g_i g_j=rs+D.
$$
Así $s\ge2$ y $D$ cuenta productos de masas entre los rayos
distintos de uno de masa $r$.

Las transversales ligeras son las de la restricción a $p$
y los ligeros. Para cada una con $v$ unitarios sumamos
$\lfloor v/2\rfloor$ al total $S$. Llamemos
$\alpha,\beta,\gamma,M$ a las cantidades de transversales
ligeras de masa seis, cinco, cuatro y tres respectivamente.
Con $[d]=1+t+\cdots+t^{d-1}$, el histograma requerido es
$$
     S+(M+\beta)[2]+(\gamma+\alpha)[2]^2+
                   \beta[2][3]+\alpha[2][4] .                     \tag{1}
$$
Es la descomposición de
[Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md), TC, §2.
Definamos
$$
 J=2M+S,\qquad B=J+2\beta,\qquad K=J+4\beta .
$$
Si $k$ es la cantidad de masas impares y $h=\lfloor k/2\rfloor$,
entonces
$$
 \begin{gathered}
 A=12\alpha+8\beta+4\gamma+J,\qquad 4\alpha+2\beta\le D,\\
 S\ge\max\{h,k(k-1)/10\},\qquad S\equiv h\pmod2 .                 \tag{2}
 \end{gathered}
$$
En efecto, al omitir el rayo elegido de masa $r$, en cada
transversal de masa seis quedan productos de pesos de pares
por al menos cuatro y en cada una de masa cinco por al menos dos.
La cota de $S$ y su paridad se dan en TC.

### Libertad en las alturas

Daremos una lista $P$ que contiene una vez los enteros
$g_i,g_i-1,\ldots,1$ por cada rayo, en orden a elegir.
En la columna $x$ desde cero ponemos altura
$$
                             H_x=G-x-P_x .
$$
Pedimos alturas no negativas y no crecientes con $H_0=s$.
En efecto, en ITR, §2, basta la igualdad del multiconjunto de
$x+H_x$ con el del tablero de rayos y la cota $x+H_x\le G-1$.
Al anteponer las columnas retiradas, la suma recibe el mismo
desplazamiento que en ITR y $H_0=s$ mantiene el orden de alturas.

Marcamos celdas con edad cero. En las otras la edad es la
distancia mínima a una marca avanzando arriba o a la derecha.
Se requiere obtener (1) y, por ITR, §3, evitar marcas de
la primera columna en las filas desde cero
$$
                      0,3,\ldots,3f-3                               \tag{3}
$$
que estén presentes, donde $f\le M$ y $3f\le G$.

## 3. Elección de la lista y cotas de incidencia

Agrupamos las columnas desde la izquierda en parejas de alturas
$a_i\ge b_i$, completando con ceros. Buscamos
$\delta_i=a_i-b_i\in\{0,1\}$ con $\sum\delta_i=h$.
Si $o$ cuenta los $b_i$ impares, la pérdida al llenar con
cuadrados de lado dos es entonces
$$
                L=A-4\sum_i\lfloor b_i/2\rfloor=h+2o.
$$
Llamamos camino de $v$ a $w$ a la lista $v,v-1,\ldots,w$,
vacía cuando $v<w$. Ponemos $E$ igual a la suma de las
masas pares.

### $G$ par

Ordenemos las masas impares $v_1\ge\cdots\ge v_{2h}$.
Para cada pareja consecutiva $v=v_{2j-1},w=v_{2j}$
ponemos, en este orden,

1. el camino de $v$ a $w+1$,
2. dos entradas $w$,
3. dos copias del camino de $w-1$ a uno.

Para cada masa par usamos el camino completo hasta uno.
Todas las masas pares se ponen antes de las impares cuando
$r$ es par, y después en otro caso. Las pares se ordenan
de mayor a menor.

La lista reúne las entradas necesarias. Los descensos entre
entradas sucesivas son de a lo sumo uno, comienza en $r$
y termina en uno, de donde las condiciones sobre $H_x$.
Cada tramo de la enumeración tiene longitud par. El primero
da parejas iguales de altura impar, el segundo un desnivel
unitario con $b_i$ par, el tercero parejas iguales de altura
par. Los caminos de masas pares dan parejas iguales de altura
par. Así
$$
             L_0=h+\sum_{j=1}^{h}(v_{2j-1}-v_{2j}) .
$$

Tenemos $B\ge L_0$. Para $k=0$ es inmediato.
En otro caso $L_0\le h+v_1-1$.
Miremos un rayo de masa $v_1$. Hay $z$ unitarios fuera de él,
con $z$ impar y $z\ge k-1$.
Las transversales de distintos puntos de ese rayo son distintas.
Para un unitario del rayo, cada transversal con $t$ de esos
unitarios exteriores da al menos $t/2$ a $B$. Para un doble
la misma cota vale y si $t$ es impar da al menos $t/2+3/2$,
como se comprueba para $t=1,3$.
Por integridad y por la paridad de $z$, cada unitario aporta
al menos $h$ y cada doble al menos $h+1$.
Como hay al menos un unitario, el total es al menos
$h+(v_1-1)(h+1)/2\ge L_0$.

Hay una variante para asegurar (3). Si $v_1=v_2=r\ge3$ y
$B\ge L_0+4$, empezamos con dos copias del camino de $r$
a $r-1$ y aplicamos la receta a esta primera pareja con
$v=w=r-2$. Las dos parejas iniciales son iguales dentro de
cada una, de altura impar. Así $L=L_0+4$. En todos los
otros casos $L=L_0$. Tenemos siempre
$$
                               B\ge L.                              \tag{4}
$$

Los sitios (3) existentes están en la altura común de la primera
pareja. En efecto, si $r=1$ esto se sigue de $3f\le G$.
Para $r>1$ solo se podría perder un sitio si
$v_1=v_2=r$ y $3f-3\ge s-1$ sin usar la variante.
Entonces $B\ge h+2\lceil s/3\rceil$ y $s\ge4$.
Si $k=2$, esto da $B\ge L_0+4$.
Si $k\ge4$, se tiene $s\ge2v_3+1$ y $L_0\le h+v_3-1$.
Para $v_3=1$ basta $s\ge4$, y para $v_3\ge3$ impar se tiene
$2\lceil(2v_3+1)/3\rceil\ge v_3+3$. Otra vez correspondería
usar la variante.

### $G$ impar

Para cada masa impar $v$ usamos el camino de $v$ a dos.
Para cada par usamos el camino completo hasta uno.
Ponemos primero el camino de $r$, luego los demás de masas
pares en orden decreciente y después los restantes de masas
impares. Cerramos con $k$ entradas uno.

De nuevo se dan las condiciones de la lista y de $H_x$.
Los caminos dan parejas iguales, de altura par para masas
impares y de altura impar para masas pares. Las entradas
finales dan $h$ desniveles unitarios con alturas comunes
$2h-1,2h-3,\ldots,1$ y una última columna vacía.
Por tanto $L=E+3h$. Las filas (3) quedan en la altura común
de la primera pareja por la misma cuenta para $r=1$, y por
$H_1=s$ en otro caso.

Definamos
$$
 \eta=\begin{cases}
 1&k=3,\ E>0,\\
 2&k=5,\\
 0&\text{en otro caso},
 \end{cases}
 \qquad Q=\left\lceil\frac{E/2+\eta}{2}\right\rceil .
$$
Afirmamos
$$
                      K\ge L,\qquad B\ge L-2Q .                    \tag{5}
$$

Sean $u$ el total de unitarios, $u_e,d_e$ los unitarios
y dobles en rayos de masa par, de modo que $E=u_e+2d_e$.
Cada doble de estos rayos ve un número impar de unitarios
en otros rayos. Seleccionemos para él una transversal con
cantidad impar de unitarios. Carguemos en ella dos unidades
de $K$ y una de $B$ por ese doble. Los tipos posibles son
$12,122,1112$. En el segundo tipo pueden darse dos cargas
de dobles distintos.
Las contribuciones que quedan en cada transversal con
$t\ge2$ unitarios son al menos las indicadas.

| $t$ | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| $K$ | 1 | 3 | 2 | 6 | 3 |
| $B$ | 1 | 2 | 2 | 4 | 3 |

Las demás conservan contribución no negativa.
Basta que las sumas de las dos filas sobre las transversales
alcancen $u_e+3h$ y $u_e+3h-\eta$ respectivamente, pues
$d_e\le E/2$. Para la segunda se permitirá usar lo que quede
en exceso de la tabla.

Cada fila paga al menos media unidad por incidencia de un
unitario con una transversal de al menos dos unitarios.
Se tiene $u_e+3h\le u+h-1$. Sea $m_0$ el máximo de unitarios
en un rayo y $z=u-m_0$. Para $z=0$ el objetivo $u_e+3h$ es
cero. Para $z=1$ las $m_0$ transversales de los pares dan lo
necesario, pues $k=1$. Si $m_0\ge3$ y $z\ge2$, hay al menos
$m_0(z+1)$ incidencias, ya que cada uno de los $z$ ve a los
$m_0$ en transversales distintas. Como $2h\le z$ y
$(m_0-3)z-m_0+2\ge-1$, por integridad basta la mitad de
ese número redondeada hacia arriba.

Queda $m_0\le2$. Si $u\ge13$, cada unitario ve al menos once
otros unitarios y necesita tres transversales o más, lo que
basta. Para $u\le11$ sea $l$ la cantidad de rayos con dos
unitarios, de modo que $k=u-2l$. Tomemos una transversal
con el máximo $t$ de unitarios. Sea $x=\min(l,t,u-t)$.
La cantidad de incidencias es al menos
$$
 (u-t)t-x+t\left(1+\left\lceil\frac{u-t}{t-1}\right\rceil\right)
          -x\,{\bf1}_{(u-t-1)\bmod(t-1)=0}.                          \tag{6}
$$
En efecto cada unitario exterior ve a los $t$ en transversales
distintas salvo la posible omisión del unitario de su rayo.
A la inversa, para cada uno de los $t$, los exteriores llegan
de a lo sumo $t-1$ a la vez. Hay a lo sumo $x$ omisiones y
solo se reduce el techo en el residuo indicado.

A (6) sumemos para cada fila el doble del valor tabulado para
esa transversal menos $t$, y restemos $2u+k-3=2(u+h-1)$.
Estos son los mínimos en $2\le t\le\min(6,u-l)$ y
$0\le l\le(u-1)/2$.

| $u$ | 3 | 5 | 7 | 9 | 11 |
|---|---:|---:|---:|---:|---:|
| $K$ | 0 | 0 | 0 | 6 | 8 |
| $B$ | $-2$ | $-4$ | 0 | 6 | 8 |

Las entradas negativas solo se dan con $l=0$ y $t=u$.
Las cubre $\eta$ salvo con $u=k=3,E=0$. En ese caso la
transversal con tres unitarios contiene un punto de cada rayo
y no puede tener un doble. Por ser $111$, da tres a $B$.
Esto prueba (5).

## 4. Un criterio por parejas

Las filas de cada pareja se leen desde abajo, a partir de cero.
Fuera de la lista usamos $a_i=b_i=\delta_i=0$.
Marcaremos la esquina superior derecha de cada pieza rectangular.
Los desniveles $\delta_i=1$ se ocupan con una suelta marcada.
Para $G$ par pongamos $Q=0$.

### Rectángulos de altura cuatro

Se permiten dos listas de límites $c_i$. En la ordinaria
$c_i=b_i$. En la segunda, que solo necesitaremos para $G$
impar, se reemplaza cada $b_i$ impar por $(b_i-3)_+$.
Para $G$ impar ambas listas son no crecientes. En efecto,
para pasar de una altura común impar a una par positiva
se entra en el camino de una masa impar de al menos tres.
La altura baja entonces al menos tres.

Tomamos las posiciones $(y,i)$ con $y=0,4,8,\ldots$ y
$$
             c_i\ge y+4,\qquad
             c_{i+1}\ge y+2\ \text{o bien}\ a_{i+1}\le y.           \tag{7}
$$
Sea $T$ su cantidad. Si $T\ge\alpha$ colocamos un rectángulo
de ancho dos y altura cuatro en las primeras $\alpha$,
en orden creciente de $y$ y luego de $i$. La base es $y$.
Si a la derecha hay celdas en la fila $y$ y no hemos puesto
allí otro de esos rectángulos, ponemos en esa pareja un
cuadrado de lado dos con base $y$. Por (7) cabe y se usan
a lo sumo $\alpha$ de los $\gamma+\alpha$ cuadrados de (1).
Las dos primeras filas del lado derecho de cada rectángulo
ven a la derecha edades al menos dos y uno respectivamente,
cuando hay vecinas. Esto basta por la regla local de TC, §3.

Sea $m_i$ la altura alcanzada en la pareja, cero si no hubo
piezas. Es par y $m_i\le c_i$. Los huecos por debajo son de
altura par. En cada nivel $y$, entre las parejas con
$c_i\ge y+4$ solo la última puede fallar (7).
Antes del último nivel utilizado hemos tomado todas las
posiciones permitidas. En cada nivel la ocupación bajo los
$m_i$ puede exceder en a lo sumo cuatro filas la de los
rectángulos de altura cuatro en ese nivel, pues solo puede
añadirse la pareja inmediatamente siguiente. En particular
$$
                           \sum_i m_i\le4\alpha+s.                  \tag{8}
$$

### Rectángulos de altura tres

Defina $n_i=b_i-m_i$, $\epsilon_i=b_i\bmod2$ y
$w_i=\lfloor n_i/3\rfloor$.
Ponga $t_i=w_i$, salvo cuando se dan simultáneamente

* $\delta_{i+1}=1$ y $3w_i=n_i$,
* $b_{i+1}=m_i+3j$ para algún $0\le j<w_i$.

En esa excepción ponga $t_i=w_i-1$.
Defina
$$
 Z=\sum t_i,\qquad X=\sum\left\lfloor
 \frac{t_i+\epsilon_i}{2}\right\rfloor,\qquad
 O=\sum_{t_i>0}\epsilon_i,\qquad x=\max(0,(L-J)/4).
$$
El entero $x$ mide la falta de plazas para cuadrados.
Basta que
$$
                T\ge\alpha,\quad Z\ge\beta,\quad X\ge x,\quad
                   O\ge 2x-\beta .                                \tag{9}
$$
En efecto, por (4) o (5), $x\le\beta$ y $2x-\beta\le Q$.
Además $x\le\lfloor\beta/2\rfloor$ para $G$ par.

Pongamos $l_i\le t_i$ rectángulos de altura tres en cada pareja
hasta sumar $\beta$. Los apilamos desde $m_i$.
La única marca de la primera columna vecina antes de partir
dominós podría estar en la fila $b_{i+1}$ con
$\delta_{i+1}=1$. Si coincide con una base de estos
rectángulos, sobra al menos una fila de las $n_i$ por la regla
de excepción. Traslademos la pila hacia arriba una fila si
sobró una sola y dos si sobraron al menos dos. Ninguna base
coincide ahora con la marca y el número de plazas de cuadrados
se conserva.

Respecto de la capacidad inicial $\sum\lfloor b_i/2\rfloor$,
cada rectángulo de altura cuatro consume dos plazas. Los de
altura tres consumen en total
$$
                 2\beta-\sum_i\lfloor(l_i+\epsilon_i)/2\rfloor.
$$
Esto cuenta igualmente los huecos de altura par bajo los $m_i$
y considera ya ocupados los cuadrados de protección.
Alcanzar una suma de ganancias de al menos $x$ deja sitio
para los $\gamma+\alpha$ cuadrados, incluidos esos de
protección, por (2) y la fórmula de $L$.

Para alcanzar $x$, usemos primero una copia por pareja
con $t_i>0$ y $\epsilon_i=1$, hasta llegar a $x$ o agotar
las $O$ oportunidades. Cada ganancia adicional requiere dos
copias en la misma pareja. Hay capacidad porque $X\ge x$ y
hay copias porque $x\le\beta$ y $2x-\beta\le O$. Las copias
que aún falten para llegar a $\beta$ caben por $Z\ge\beta$.

### Terminación

Pongamos los cuadrados y cubramos el resto de las alturas
comunes con dominós horizontales, marcados a la derecha.
La cantidad de dominós es $M+\beta+(S-h)/2$ por (1) y (2).
Cada base de un rectángulo de altura tres pide dejar sin
marca la celda que la sigue a la derecha, si existe.
Acabamos de asegurar esto antes de partir dominós.
También se cumplen (3) por el §3. Reservemos el dominó de
cada celda requerida cuando lo haya. Son a lo sumo
$\beta+f\le\beta+M$. Conservemos exactamente $M+\beta$
dominós, incluidos los de reserva, y partamos los demás
en sueltas marcadas. Por la regla local de edades todas
las piezas conservan las previstas. Esto da (1).

## 5. El caso de área grande

Supongamos $G\ge13$ y
$$
                         A\ge15G+6s+h .                            \tag{10}
$$
Tomemos la segunda lista de límites para $G$ impar y la
ordinaria para $G$ par.

Para $G$ impar se tiene $O\ge Q$ con esta elección.
En efecto las parejas de altura común impar $b_i\ge3$
conservan al menos tres filas. Con $n_i=3$ la excepción
de $t_i$ solo podría ocurrir con $b_{i+1}=m_i$
y $\delta_{i+1}=1$. Las parejas con desnivel tienen
$b_{i+1}$ impar, mientras $m_i$ es par. Para $n_i>3$
siempre queda plaza.
Si $k\ge3$ las $E/2$ parejas de masas pares tienen altura
al menos tres y se suman $h-1$ de la escalera terminal.
Esto basta para $Q$. Si $k=1$, entre las $E/2$ parejas
solo el último rayo de masa par podría dar altura uno.
Hay por lo menos dos masas pares y la última es la menor,
de modo que $O\ge E/4$.

Hay a lo sumo $G/2$ parejas y
$2\sum b_i=A-h$. Ahora $b_i-4\lfloor c_i/4\rfloor\le5$
y en cada nivel se pierde a lo sumo una plaza por (7).
Por tanto
$$
                8T\ge A-h-5G-2s\ge8\alpha .
$$
La última desigualdad sale de (10) y $12\alpha\le A-h$.

Usando $\delta_{i+1}$ se tiene
$$
     3t_i\ge n_i-2-\delta_{i+1},\qquad
     6\lfloor(t_i+\epsilon_i)/2\rfloor\ge
                  n_i-4+3\epsilon_i-2\delta_{i+1}.
$$
Para la segunda basta tomar los seis residuos de $n_i$
módulo seis, recordando que la excepción solo reduce
$t_i$ si $3\mid n_i$. Sumando y usando (8) resulta
$$
 \begin{aligned}
   6Z&\ge A-8\alpha-2G-2s-3h,\\
  12X&\ge A-8\alpha-4G-2s-5h+6o.
 \end{aligned}                                                     \tag{11}
$$

Para $Z\ge\beta$, por $8\alpha+6\beta\le3(A-J)/4$, basta
$A\ge8G+8s+12h-3J$. Para $X\ge x$, por $8\alpha\le2(A-J)/3$
y $L=h+2o$, basta $A\ge12G+6s+24h-11J$.
Por (2) se tiene $J\ge\max(h,h(2h-1)/5)$, de donde
$12h-3J\le34$ y $24h-11J\le39$ tomando los máximos
cuadráticos o los enteros vecinos. Ambas cotas de área se
siguen de (10) porque $s<G$ y $G\ge13$. Esto demuestra (9).
En particular sirve todo $s\ge43$, pues $A\ge Gs/2$.

## 6. El caso de un rayo muy grande

Supongamos $r\ge s^2+s+40$. La lista comienza con un camino
de longitud al menos $r-s$. Por tanto hay al menos $D+2$
parejas iniciales con altura común $s$, sin desniveles,
pues $D\le s(s-1)/2$.

Usemos la lista ordinaria de límites.
Si $s\le3$ tenemos $\alpha=0$ por (2), y para $s=2$
también $\beta=0$. Para $s\ge4$ podemos colocar las
$\alpha$ piezas en el primer nivel de las parejas iniciales
y proteger la última con un cuadrado adicional cuando
$\alpha>0$. Quedan al menos $\beta$ parejas iniciales libres
con sucesora también sin desnivel, por (2).
Para $s\ge3$ dan $Z\ge\beta$.
Si $s$ es impar y $s\ge3$ dan además $O,X\ge\beta$.
Si $s$ es par y $s\ge6$, dan $X\ge\beta$.
En este último caso solo podría faltar $O$ si $G$ es impar.
Entonces $r$ es impar y fuera de su camino inicial quedan
sin ocupar las parejas de altura común impar del §5, lo cual
da $O\ge Q$ como allí.

Para $s=4$ probaremos $J\ge L$, que da $x=0$.
Si no hay unitarios fuera del rayo de masa $r$, quedan dos
dobles exteriores. Las únicas transversales con unitarios
son de tipos $12,122$ y hay a lo sumo una $122$.
Con $u\ge2$ unitarios se tiene entonces $J\ge4u-4\ge4$
y $L\le4$.
Si hay algún unitario exterior, sean $U,V$ los números
de pares entre rayos de tipos $11,12$. Se tiene $U+2V\ge r$
tomando los pares de ese unitario con el rayo grande.
Al pasar de $U+2V$ a $J$ se descuenta a lo sumo cuatro
por pareja entre puntos exteriores a ese rayo. En efecto
para una transversal de dos puntos el descuento es cero,
para tres es a lo sumo cuatro y para cuatro o más es a lo
sumo doce, con al menos tres parejas exteriores en este
último caso. Se verifica contando los unos y doses hasta
masa seis. Así $J\ge r-4\binom42>L$, ya que $L\le4+3\cdot2$
por el §3. Con esto queda probado (9).

## 7. Barrido finito

Faltan $2\le s\le42$ y $r<s^2+s+40$ donde no se aplicó
el §5. Recorremos las particiones de $s$ en al menos dos
partes y añadimos una masa $r$ al menos igual a la mayor
parte. Paramos para esa partición en cuanto $s>15$, $G\ge13$
y (10), pues al aumentar $r$ crece $A-15G-6s$ al menos
en uno por paso y $h$ crece a lo sumo en uno.

Por cada lista del §3, incluidas las dos posibilidades
cuando se puede usar la variante, probamos (9) en los
siguientes niveles de detalle.

1. Por (2) basta recorrer
$$
 0\le\alpha\le\min\{\lfloor(A-h)/12\rfloor,\lfloor D/4\rfloor\}.
$$
Para cada $\alpha$ tomamos las cotas
$$
 b_*=\min\{\lfloor(A-12\alpha-h)/8\rfloor,
                  \lfloor(D-4\alpha)/2\rfloor\},\qquad
 x_*=\min\{\lfloor(L-h)/4\rfloor,b_*\}.
$$
Para $G$ par se puede sustituir $b_*$ por
$\lfloor b_*/2\rfloor$ en la fórmula de $x_*$.
Basta comprobar (9) con $b_*,x_*,\min(Q,x_*)$ en lugar
de $\beta,x,2x-\beta$ respectivamente, pues $x\le\beta$.
Se puede elegir cualquiera de las dos listas de límites
para $G$ impar.

2. Si falla ese criterio para algún $\alpha$, recorremos
$\beta=0,\ldots,b_*$ y
$J=A-12\alpha-8\beta-4\gamma$ para $\gamma\ge0$ mientras
se mantenga la cota inferior de (2) para $S$. Imponemos
$K\ge L$ y $B\ge L-2Q$, usando para $G$ par la lista
que indica $B$. Se prueba (9) con los valores exactos.

3. Cuando sigue sin bastar, recorremos $M=0,\ldots,\lfloor J/2\rfloor$.
Para cada masa $g_i$ se permiten todas las opciones
$u_i+2d_i=g_i$ de unitarios y dobles, con al menos dos
unitarios en total. Repartimos los conteos
$\alpha,\beta,\gamma,M$ entre todos los tipos de transversales
de su masa formados con unos y doses. El número de transversales
$11$ completa $S=J-2M$ según el §2 y se exige no negativo.
Las cuentas de pares $11,22$ deben coincidir entre la lista
de tipos y los pares de rayos. Por el área también coincide
la de $12$. Para cada tipo usado con $w$ dobles y $v$
unitarios necesitamos al menos $w+v$ rayos, al menos $w$
con dobles y al menos $v$ con unitarios.
Al omitir un rayo cualquiera quedan de ese tipo al menos
$$
       \binom{(v-1)_+}2,\quad \binom{(w-1)_+}2,\quad
       (wv-\max(w,v))_+
$$
pares de las respectivas clases $11,22,12$ por transversal.
Se exige que las sumas de estos mínimos no excedan los
pares disponibles al omitir ese rayo.

Por cada tupla de masas y $\alpha,\beta,J,M$ que sobrevive
a todos los pasos pedimos una marcación explícita en un
tablero ordinario de franjas, con una masa máxima primera.
La [tabla](marcas_permutar_diagonales.txt) indica por fila
$\alpha,\beta,J,M$, la cantidad de rayos, las masas en orden
del tablero y finalmente una cadena de ceros y unos.
Se lee una columna tras otra de izquierda a derecha y dentro
de cada columna de abajo arriba. Uno indica marca.
Verificamos las edades de todas las celdas frente a (1) y
la ausencia de marcas en (3) con $f=\min(M,\lfloor G/3\rfloor)$.

El barrido termina con 40 tuplas y todas tienen certificado.
Los filtros solo se usan como condiciones necesarias.
No se necesita realizar geométricamente las listas de tipos
que sobreviven. Se obtiene (1) con (3) en todos los casos.
El §2 concluye la prueba de PDIA1. $\square$

## 8. Reproducción

El [verificador](control_permutar_diagonales.cpp) solo necesita
la biblioteca estándar de C++17 y la tabla de marcas indicada.
Las marcaciones se hallaron por búsqueda con Z3 y se certifican
por lectura directa sin usar ese programa.
El [registro](permutar_diagonales.log) da los acumulados al
terminar cada valor de $s$.

Se recorrieron 996 339 listas de masas. Contando las dos
opciones del §3 cuando correspondía hubo 1 021 601 tableros.
Se examinaron 49 056 863 valores de $\alpha$ en esos tableros.
Para evitar repetir las sumas al colocar una pieza de altura
cuatro se actualizan solo los sumandos de las parejas afectadas.
Hubo 118 pasos al nivel 2 del §7 y 119 al nivel 3, pues un
valor de $\alpha$ puede producir varias tuplas pendientes.
Los 40 certificados suman 1 640 celdas.

La ejecución completa se reproduce en la carpeta de la nota
con aserciones activas.

~~~sh
c++ -O3 -std=c++17 control_permutar_diagonales.cpp -o control_permutar_diagonales
./control_permutar_diagonales | diff - permutar_diagonales.log
~~~
