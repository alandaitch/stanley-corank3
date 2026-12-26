# Centros de pesos sin cota superior con posiciones desde los dos bordes

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Tomamos la geometría y la entrada de [Masa media por centro](MEDIA_POR_CENTRO.md), en adelante MC. En un matroide simple de rango tres con pesos enteros positivos hay una base no vacía $Q$ de masa total $D$ y una lista no vacía de centros. Ninguna recta contiene tres centros. Cada centro reparte $Q$ en los grupos determinados por sus rectas, incluidas las sueltas. Sea $K$ el mayor peso de un grupo entre todas esas listas. Se ordenan los centros por peso no decreciente salvo el último, de peso libre. La entrada de MC, §2, vale por ejemplo si $Q$ es uniforme y los grupos del primer centro tienen a lo sumo dos puntos cada uno.

**Teorema.** Si hay $r$ centros, cada uno salvo el último pesa al menos $5K$ y
$$
 D\ge (r+2)K ,
$$
el vector $h$ del dual de la expansión es una O-sucesión pura. No se acota la diferencia entre los pesos de los centros.

La prueba da una segunda versión con un número arbitrario de centros respecto del tamaño de la base. Usaremos el siguiente criterio en ambas. Numeramos las filas por el número $m$ de centros anteriores. En cada fila denotamos por $v_m(t)$ la masa del grupo de $Q$ que está en el mismo bloque que el centro anterior $t$, o cero si no lo hay. Sean $W_m$ el peso de la última letra de centro incorporada en la fila $m\ge1$ y
$$
 J_m=\{t\text{ anterior} : w(t)>W_m-K\}.
$$

**Criterio.** Manteniendo el umbral $5K$ basta que para $m\ge1$
$$
 D\ \ge\ (|J_m|+3)K+\sum_{t\notin J_m} v_m(t),                  \tag{1}
$$
donde la suma abarca los demás centros anteriores. También se puede emplear en todas las filas el conjunto de todos los centros anteriores en vez de $J_m$, lo que da el teorema porque $m\le r-1$. No hay condición para $m=0$.

Por ejemplo, sea $Q$ uniforme con $n$ puntos de peso $w$ y supongamos que las rectas mixtas de al menos tres puntos son ternas de dos centros. Entonces $K=w$. Si en cada intervalo de pesos de la forma $(W-w,W]$ hay a lo sumo $a$ centros salvo el último, y en cada fila hay a lo sumo $n-a-3$ aristas hacia centros de peso a lo sumo $W_m-w$, vale (1). Los centros pueden ser todos de pesos distintos.

Para una base de peso común, [Sitios unitarios](SITIOS_UNITARIOS.md) ya permitía hasta $n$ centros con todas las ternas y umbral $w$, sin dispersión. [Intercalar marcas](INTERCALAR_MARCAS.md) también permite pesos libres con otras condiciones de tamaño. Aquí no se pide peso común, se admiten grupos largos con la entrada indicada y, en (1), las posiciones se liberan a medida que las letras dejan de necesitar protección.

## 2. Los dos órdenes

Normalizamos todas las masas por $K$ en la prueba. Los bloques ordinarios miden a lo sumo uno y las letras de centro que llegan a las palabras pesan al menos cinco. Las zonas por verificar son las de MC, §2. Una parte de masa $u$ en la posición $s$ solo impide cortes viejos en $(s,s+u-W_m)$. Por tanto solo pueden tener zona no vacía los centros con grupo de base y pertenecientes a $J_m$. Su longitud es a lo sumo uno. Todos los demás bloques se pueden escribir en la zona central sin más condiciones.

Disponemos los centros de $J_m$ desde los dos bordes. En un borde bajo se lee desde el extremo hacia el interior, y análogamente en el otro borde, denominado alto. Al avanzar una fila se intercambian los nombres. Usamos la siguiente regla sobre las identidades de las letras.

1. En cada lado, retiramos hacia la zona central los centros que salen de $J_m$.
2. Los que se conservan permanecen del mismo lado físico en el mismo orden desde ese borde.
3. En el borde que ahora es bajo ponemos primero la letra que llega, de peso $W_m$.

Los centros que dejan de usarse son siempre un sufijo de cada lista, pues los centros de un mismo lado están en orden de llegada inverso y los pesos $W_m$ no decrecen. Tampoco se reincorpora ninguno de ellos. Con todos los centros en vez de $J_m$ no se retira ninguno.

Para una posición con $j$ centros anteriores en su lado, sea $P$ la suma de sus $j$ pesos, excluyendo las letras de $Q$. Queremos que el inicio del bloque de centro se halle a lo sumo una unidad por debajo del objetivo siguiente, sin superarlo.
$$
 \begin{array}{c|c}
 \text{bajo}&P+j\\
 \text{alto}&P+j+3
 \end{array}                                                     \tag{2}
$$
A diferencia de MC, §3, se usa la suma exacta de los centros más exteriores, que se sabe cómo cambiará en el paso siguiente.

## 3. Relleno

Como en MC reservamos en el borde alto el grupo ordinario de la recta por el centro de la fila y el de la siguiente, si tiene puntos en $Q$. Es un bloque ordinario por la condición sobre tres centros. Si hay una primera posición alta, ese bloque es el primero del relleno hasta tres. Si falta el lado alto, el bloque reservado se coloca al extremo alto fuera del sector bajo. En la fila cero se usa el orden de entrada y se hace corresponder la primera posición baja de la fila uno al extremo con el grupo de los dos primeros centros, si lo hay.

No movemos ninguna letra ordinaria que ya esté en un bloque mixto. Las otras se usan en sus bloques reales, con redondeo hacia abajo al rellenar los objetivos. Para un lado, miramos solo la cantidad de masa de la base ya escrita. Antes del centro de índice $j$ debe alcanzar sin exceder $j$ o $j+3$, respectivamente, con error a lo sumo uno. Alcanzamos este margen agregando bloques ordinarios hasta que el siguiente excedería el objetivo. El grupo adherido añade a lo sumo uno, así que en la siguiente posición no se ha excedido su objetivo.

Para comprobar que alcanzan los bloques ordinarios, en un lado con $l\ge1$ posiciones y objetivo inicial $a=0$ o $3$, la necesidad acumulada de relleno hasta cada posición $j$ es
$$
 a+j-\sum_{i<j}v_i^* ,
$$
donde $v_i^*$ son las masas adheridas de ese lado. La necesidad es no decreciente. Al final es como máximo $a+l-\sum_{i<l}v_i^*$. Sumando ambos lados, la condición (1) garantiza la disponibilidad incluso si se reserva hasta una unidad cuando el lado alto está vacío. La reserva en un lado alto no vacío ya hace parte del relleno, con masa a lo sumo uno frente a un objetivo inicial de tres. El resto queda en el medio junto con los bloques de centros descartados. El bloque bajo inicial comienza exactamente en cero.

## 4. Ventanas sin usar el máximo de los centros

Si el centro $t$ ocupa ahora un lugar alto, en el mismo borde tenía antes la misma posición baja. Los pesos de los centros que lo preceden son idénticos y en la misma cantidad. Por (2) el comienzo nuevo está a distancia entre dos y cuatro hacia adelante desde el comienzo viejo. La zona de longitud a lo sumo uno está dentro del bloque viejo, de masa al menos cinco.

Si $t$ ocupa ahora un lugar bajo de índice $j\ge1$, tenía antes el lugar alto de índice $j-1$. El único centro adicional que lo precede es el que se incorpora. La diferencia de inicios es por tanto de $W_m-3$ a $W_m-1$. Es positiva. El extremo final de la zona, medido desde el inicio viejo, queda a lo sumo a distancia
$$
 (W_m-1)+w(t)+v_m(t)-W_m\le w(t).
$$
El bloque viejo pesaba al menos $w(t)$, **aunque el centro que se incorpora sea mucho más pesado**. El bloque bajo inicial tiene zona de longitud exactamente igual a la masa de su grupo de base y ésta es la reserva del borde alto anterior. La misma comparación vale en la fila uno por la entrada elegida.

Al invertir la lectura un avance $v$ cambia a $W_m-v$. Los dos sectores son compatibles simultáneamente, pues cada zona se comprobó sobre la palabra vieja completa. Las ventanas y las masas de las contracciones reales dan la conclusión como en MC. $\square$

[Revisión independiente y variante por máximos en la ronda 4](REVISION_CENTROS_RECIENTES.md).
