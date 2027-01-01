# Coste permitido bajo un corte arbitrariamente pequeño

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $H\ge3$ entero fijo. En un matroide simple de rango tres tenemos una recta completa $T$ de centros de pesos enteros positivos arbitrarios. Los $n$ exteriores tienen un peso común entero positivo. Toda otra recta contiene a lo sumo $H+1$ exteriores.

En cada centro, $s_j$ cuenta los rayos de tamaño al menos $j+1$ y $h$ es su altura, uno menos que el máximo tamaño de rayo. Llamamos excepcionales a los centros binarios de $h\le1$, a los de $h=2,s_1=1$ y a los de $h=3,s_2=1$. El fondo cuenta todos los pares exteriores sobre rectas que evitan a $T$ o que pasan por un centro excepcional. Cada centro aporta al fondo, si es excepcional, $\sum j s_j$ pares por sus rayos.

**Teorema.** Fijemos $c>0$. Existe $\delta>0$ que depende solo de $H,c$ con la siguiente propiedad. Para cada $\eta>0$ fijo, si $n$ es suficientemente grande según $H,c,\eta$, basta que

1. el fondo cuente al menos $c n^2$ pares,
2. cada centro no excepcional cumpla $s_{h-1}\ge\max(2,2h-6)$,
3. se tenga
$$
 \sum_{\substack{\text{no excepcionales}\\s_{h-1}<\eta n}} s_2
 \ \le\ \delta n^2
 \tag{1}
$$
para que el vector $h$ del dual de la expansión sea una O-sucesión pura.

**Para $H=3$ la segunda condición es automática.** En (1) solo se cuentan ternas y cuaternas de los centros indicados. La cantidad de pares en esos centros no se limita.

En particular para una sucesión con $n\to\infty$ que cumple 1 y 2, basta que
$$
 \lim_{\eta\downarrow0}\ \limsup_{n\to\infty}
 n^{-2}\sum_{\substack{\text{no excepcionales}\\s_{h-1}<\eta n}} s_2=0 .
$$
Elegimos un corte fijo con límite superior menor que $\delta$. Esta condición no requiere que exista un corte fijo con coste $o(n^2)$.

La prueba es a mano y no calcula $\delta$ ni el umbral. La separación de los parámetros es importante. Los grandes reales se hacen en un bloque propio con constantes que pueden depender de $\eta$. La unión final solo utiliza bloques de columnas artificiales con parámetros fijos.

## 2. Reducción por contradicción

Usamos [PICOS_Y_PARES](PICOS_Y_PARES.md), abreviada PP, [SALTOS_DISPERSOS](SALTOS_DISPERSOS.md), abreviada SD, y [PENULTIMO_NIVEL_FRECUENTE](PENULTIMO_NIVEL_FRECUENTE.md), abreviada PN. Recordamos que un estado $X$ es un conjunto de instantes distintos en $[1,n-1]$. Su valor $H_X(r)$ cuenta los instantes hasta $r$ inclusive. El coste $c(X)$ suma sus longitudes $n-j$. Ponemos $N=\binom n2$.

Si el teorema fuera falso, para cada entero $j$ grande habría un corte fijo $\eta_j>0$ con una sucesión de fallos de tamaños arbitrariamente grandes y cota $n^2/j$ en (1). Usaremos primero cada sucesión por separado. Después elegiremos un solo fallo de cada una de las sucesiones empleadas. En particular el corte solo podrá variar en la segunda etapa.

Podemos suponer que, para una constante $a>0$, en una infinidad de esas sucesiones hay fallos arbitrariamente grandes con
$$
 \sum_{\text{no excepcionales}}s_2\ge a n^2.
$$
En caso contrario podemos extraer una sucesión de fallos con esa suma $o(n^2)$. Se aplicaría SD con todos los no excepcionales en la segunda familia y la de grandes reales vacía. Esto es imposible. Nos restringimos a los índices $j$ indicados y a los fallos que cumplen la cota inferior.

Para $j$ fijo llamamos grandes reales a los no excepcionales con $s_{h-1}\ge\eta_j n$. Su coste $E_G$ es al menos $(a-1/j)n^2$. En particular hay de orden $n$ de ellos para $j$ fijo. La cota superior sobre su cantidad puede depender de $\eta_j$, la inferior no. El fondo da
$$
 g=E_G/N\le1-2c .
$$
Dividimos el resto de los no excepcionales en dos grupos como en SD.

- Los de $s_2>n/\sqrt j$ son a lo sumo $n/\sqrt j$. Serán las columnas adicionales de SD.
- En los demás se usa la reserva de PP, §3. Se apartan $t_1=\max(2,s_2)$ unos y $t_l=s_l$ partes de cada tamaño $l\ge2$. Su coste conjunto $D_0$ es $O_H(n^2/j)$. El resto son cargas binarias de coste total $B$.

No hacemos aún el transporte de los dos grupos. Las cotas pequeñas las usaremos tras la elección diagonal.

## 3. Preparación con $j$ fijo

### 3.1. Dos particiones de bandas

Preparamos las cadenas de reinserción y los extremos de PP, §§5.1 a 5.3. Incorporamos allí las artificiales de base nula. Dejan intactas las grandes reales y ambas familias del final de §2. Por la cota sobre el fondo disponemos de orden $n$ artificiales con parámetro de frecuencia que depende solo de $H$. Una subfamilia de orden $n$ tiene la misma partición. Podemos fijar su altura tomando una subsucesión. Estas columnas tienen $\lambda_{i0}>1/2$, en la notación de PN. Las posiciones de salto de los extremos de PP, antes de poner los bloques de borde, son las de las dos paredes entre uno y seis, y una cantidad acotada de instantes posteriores a $n/10$.

Tomamos dos particiones para el lema de bandas de PN.

- La de las artificiales solo usa el parámetro $1/(200(H+1)^3)$. La fijamos común a todos los $j$. Denotamos por $v_*>0$ su primer borde.
- La de las grandes reales usa $\eta_j$ y se fija por separado para cada $j$.

En ambas elegimos los intervalos de pasos de borde disjuntos entre sí y de los saltos ya puestos. Para $j$ fijo hay una cantidad fija de ellos. Aunque dos centros de intervalo pidan el mismo límite, se pueden desplazar en $O_j(1)$ posiciones.

### 3.2. Los estados exteriores

Usamos dos bloques de tamaño fijo para $j$ de la subfamilia artificial idéntica, según [RAYOS_MAXIMOS_FRECUENTES, §3](RAYOS_MAXIMOS_FRECUENTES.md). Llamamos $P_0,Q$ a los estados de los extremos completos leídos desde la izquierda y la derecha respectivamente. Pedimos los siguientes saltos.

- En los intervalos de borde de las artificiales los saltos se reparten alternativamente entre $P_0$ y $Q$.
- En los intervalos de borde de las reales ponemos en $P_0$ los saltos alternados y no ponemos ninguno en $Q$. Los pasos que no corresponden a $P_0$ se dejan vacíos en ambos.

Para los saltos de relleno excluimos todos los pasos de borde y las demás posiciones usadas. El argumento de listas da estos bloques. Solo se prescriben y excluyen cantidades acotadas para $j$ fijo. Los saltos no prescritos de esos bloques pueden tomarse posteriores a $n/5$, pues sus longitudes normalizadas se eligen en torno a las cargas normalizadas de una columna artificial. Éstas son menores que $1/100$ por el tamaño de los grupos de PP, §5.2. En la selección por mayoración se eligen los desvíos auxiliares suficientemente pequeños. Por tanto **$Q$ no tiene saltos entre el instante siete y $\min(v_*/2,1/10)n$** para $n$ suficientemente grande con $j$ fijo. Esta es la razón para no pedirle saltos en los bordes de las reales.

Los estados $P_0,Q$ son disjuntos y de cardinal $O_j(1)$. Repartimos todas las artificiales restantes en dos bloques alternando las columnas. Sus costes $E_1,E_2$ cumplen $E_i/N\ge\rho$ para un $\rho>0$ que depende solo de $c,H$, desde cierto índice para $j$ fijo. En efecto se usaron solo $O_j(1)$ columnas en los extremos y una proporción positiva de $n$ queda con coste individual al menos $n/(200(H+1)^3)$.

### 3.3. La tabla de las grandes reales

Tomamos un estado $J_G$ de coste $E_G$ y cardinal $\lfloor2E_G/n\rfloor$. Evitamos $P_0,Q$ y todos los pasos de borde. Se puede obtener con
$$
 H_{J_G}(r)=gr+o(n)\quad\text{uniformemente},\qquad
 H_{J_G}(r)\le gr\quad(0\le r\le n/5).
 \tag{2}
$$
En efecto usamos PP, §§2.2 y 4.1, para un solo color de densidad $g$, con ajuste simultáneo del cardinal. Se cumple $g(n-1)=2E_G/n$. Elegimos el intervalo de corrección después de $n/5$, en uno de los intervalos de longitud proporcional a $n$ libres para $j$ fijo. En las posiciones disponibles anteriores se sigue el piso del producto de la densidad por la cantidad de posiciones disponibles. Eso da la segunda cota.

Ponemos la tabla de grandes reales **inmediatamente después de $P_0$**. La entrada es $H_{P_0}$ y la suma propia es $H_{J_G}$. Ambas condiciones de incrementos valen por disjunción. En los bordes de las reales la suma propia es constante y la entrada sube en pasos alternados. El coste y el tope de PN son exactos. La primera cota de (2) da la aproximación uniforme pedida porque el número de grandes reales es de orden $n$ para $j$ fijo y $gr=(2E_G/n^2)r+O(1)$. Por PN la tabla existe desde cierto índice en la sucesión de este $j$. La salida de todo el extremo izquierdo es ahora
$$
 P=P_0\cup J_G .
$$
En los pasos de borde de las artificiales se mantiene el patrón de $P_0$.

## 4. Elegir la diagonal

Para cada uno de los índices $j$ tomamos un fallo de su sucesión suficientemente grande para que se haya cumplido todo el §3. Pedimos además tamaños estrictamente crecientes y

- $|P_0|+|Q|\le n/j$,
- error uniforme en la primera cota de (2) menor que $n/j$,
- las filas de borde de las artificiales a distancia a lo sumo $n/j$ de sus límites multiplicados por $n$.

Todo esto es posible porque cada vez se aplica §3 con $j$ fijo. En la nueva sucesión diagonal, $j\to\infty$. De ahora en adelante la tabla de las grandes reales **ya está hecha**. No se vuelve a invocar PN con su parámetro variable. Quedan solo los dos bloques de las artificiales, ambos con parámetros fijos, y las columnas adicionales y de transporte.

El coste $E_*$ de las adicionales es $o(n^2)$ por su cantidad y el coste individual a lo sumo $Hn/2$. El transporte de [TRANSPORTE_ALTURAS](TRANSPORTE_ALTURAS.md) para las columnas reservadas de §2 necesita largo $h_0=o(n)$ porque $D_0=o(n^2)$ y la mayor multiplicidad es a lo sumo $2+n/\sqrt j$. Los costes cumplen
$$
 c(P_0)+c(Q)+E_G+E_1+E_2+E_*+D_0+B=N .
 \tag{3}
$$

## 5. Unir los bloques artificiales

El orden restante es el primer bloque artificial, las adicionales, la tabla de transporte con sus cargas binarias, el segundo bloque artificial y el extremo derecho. Llamamos $X,X',Y$ a los tres estados sucesivos en torno a las adicionales y el transporte, como en SD, §4. Se pide
$$
 c(X)=c(P)+E_1,\qquad c(X')=c(X)+E_*,\qquad c(Y)=c(X')+D_0+B.
$$

La diferencia con SD es que $P$ puede tener cardinal de orden $n$. No lo incluimos entero en $X$. Solo se necesita $H_X(r)\ge H_P(r)$ y que en los pasos de borde de las artificiales coincidan sus incrementos.

### 5.1. El comienzo de los estados

Elegimos un entero $e=o(n)$ tendiendo a infinito con
$$
 h_0+|P_0|+|Q|+1=o(e).
$$
En los primeros $e$ pasos ponemos en los tres estados todos los instantes salvo los de $Q$. Ahí se cumple $H_X\ge H_P$ por disjunción de $P,Q$. Inmediatamente después situamos el intervalo de transporte $I$ de largo $h_0$. Está libre de $Q$ por §3.2. En $I$ usamos las prescripciones de SD. Los estados $X,X'$ llevan la entrada del transporte y $Y$ su salida. Al no pedir la inclusión de $P$ en $X$, no importa que $I$ contenga instantes de $P$.

### 5.2. Las demás posiciones reservadas

Fijamos en $X,X',Y$ los mismos incrementos que $P_0$ en los pasos de borde de las artificiales. Evitamos $Q$ en todos los estados. Aplicamos SD, §3, para obtener los instantes de las adicionales, evitando todas esas posiciones. Los movimientos están después de $2\sigma n$ salvo redondeo para $\sigma=1/(10(H+1))$. No hay que evitar $J_G$ ni las posiciones de $P_0$ fuera de los bordes de las artificiales. Se usan los mismos estados $U,V$ de SD.

Pasamos a una subsucesión donde $B$ es de orden $n^2$ o $B=o(n^2)$. En el segundo caso hacemos las parejas de desplazamiento de PP, §4.2, evitando las posiciones ya reservadas. Estas parejas ocupan $o(n)$ instantes después de $n/5$. Si $B=0$ no hay parejas. Las prescripciones en $X,X',Y$ siguen SD, §4.

Todas las posiciones reservadas son $o(n)$ en total. Quedan dos intervalos disponibles disjuntos de largo proporcional a $n$ dentro de
$$
 [\xi n,2\xi n],\qquad
 \xi=\min(v_*/10,\sigma/4,1/100).
$$
En efecto esa zona queda después de $I$ y antes de las adicionales, de las parejas y de los primeros bordes de las artificiales. Está libre de $Q$ por §3.2. No se imponen ahí las restricciones internas de las grandes reales.

### 5.3. Colores para las sumas exactas

Usamos PP, §§2.2 y 4, con el primer color de densidad
$$
 \alpha=g+E_1/N
$$
y el segundo de densidad $B/N$ cuando $B$ es de orden $n^2$. En el otro caso solo necesitamos el primero. Se cumplen las condiciones de separación con respecto a cero y uno porque $E_1/N,E_2/N\ge\rho$. El primer color va en todos los estados, el segundo solo en $Y$. Ajustamos exactamente el coste de $X$ después de descontar los instantes ya prescritos. El pedido para el primer color difiere de $\alpha N$ en $O(n(a_n+1))$ donde $a_n$ cuenta las posiciones reservadas. En efecto la diferencia adicional $c(P_0)$ está acotada por $n|P_0|$ y $|P_0|=o(e)$ con los primeros $e$ pasos reservados. Para el segundo color pedimos coste $B$ y cardinal $\lfloor2B/n\rfloor$ como en PP, §4.1. Los intervalos de corrección se escogen dentro de la región indicada en §5.2.

Así se cumplen los tres costes. Desde $X$ se llega a $X'$ por las adicionales de SD. Desde $X'$ se llega a $Y$ por el transporte y la tabla binaria de PP, §4. En efecto el segundo color, o los desplazamientos de sus parejas, solo aporta después de $I$, y la mayoración se conserva como allí. Estas pruebas solo usan los propios estados iniciales y finales de esos tramos.

### 5.4. No negatividad y bordes

Verificamos $H_X\ge H_P$ después de los primeros $e$ pasos. Hasta el extremo de $I$ tenemos $H_X\ge e-|Q|$ y
$$
 H_P\le |P_0|+g(e+h_0)
$$
por (2). Alcanza porque $1-g\ge2c$. Desde el final de $I$ hasta $\xi n$ se usa el piso de la densidad $\alpha$ en todos los instantes disponibles y no hay más reservas en esa región. Así
$$
 H_X(r)\ge e-|Q|+\alpha(r-e-h_0)-1,\qquad
 H_P(r)\le |P_0|+gr .
$$
La diferencia es positiva desde cierto índice porque $\alpha-g\ge\rho$ y $h_0+|Q|+|P_0|+1=o(e)$. Para $r\ge\xi n$ basta la aproximación uniforme $H_X-H_P=(E_1/N)r+o(n)$ de las dos construcciones.

Por otra parte $r-H_Q-H_Y\ge0$ por disjunción. Se cumple
$$
 r-H_Q-H_Y=(E_2/N)r+o(n)
$$
uniformemente por (3) y los colores. En los pasos de borde de las artificiales $X,Y$ coinciden con $P_0$ y $P$ también. Las dos sumas propias son constantes allí y las entradas de ambos bloques suben en pasos alternados. Las sumas de fila son exactas en coste total por la elección de $X,Y$.

Aplicamos PP, §2.1, a ambos bloques artificiales. La aproximación es la pedida por PN porque cada bloque tiene una cantidad de orden $n$ de columnas. La fracción de puntos unitarios da la holgura requerida. La unión de las tablas, el balance de las partes y las paredes opuestas de PP, §5, descartan la sucesión de fallos. Esto prueba el teorema. $\square$

## 6. Intento sin separar los bloques

Con las grandes reales y las artificiales mezcladas en cada bloque de PP, los parámetros de bandas pueden depender del corte $\eta$. La longitud permitida para el transporte puede entonces ser menor que la exigida por las columnas que quedaron bajo ese mismo corte. Tampoco sería válido usar la conclusión asintótica de PN directamente con $\eta$ variable. El bloque de §3.3 se hace por separado para resolver ambas dependencias.

El resultado no cubre una concentración arbitraria de coste en ternas o cuaternas de perfiles pequeños ni elimina la hipótesis sobre el fondo.

[Revisión independiente](REVISION_CORTE_UNIFORME.md).
