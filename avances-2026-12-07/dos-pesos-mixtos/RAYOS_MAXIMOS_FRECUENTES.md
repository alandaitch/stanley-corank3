# Rayos máximos frecuentes de cualquier tamaño acotado

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Fijamos $H\ge2$ entero y $\eta>0$. En un matroide simple de rango tres hay una recta completa $T$ de centros de pesos enteros positivos arbitrarios. Los $n$ exteriores tienen un peso común entero positivo $w$. Toda recta distinta de $T$ contiene a lo sumo $H+1$ exteriores.

Los rayos de cada centro son los grupos en que las rectas por ese centro reparten los exteriores. Su altura es uno menos que el tamaño máximo de un grupo. Admitimos en cada centro las condiciones siguientes.

- Altura cero o uno sin otra restricción.
- Altura $h\ge2$ con al menos $\eta n$ grupos de tamaño $h+1$.

**Teorema.** Para $n$ suficientemente grande según $H,\eta$, el vector $h$ del dual de la expansión es una O-sucesión pura.

No se pide que todas las alturas sean iguales. En los tamaños no máximos se permiten cantidades arbitrarias de grupos. Las rectas que evitan a los centros no tienen ninguna condición de frecuencia. La prueba es a mano. Usamos [BANDAS_BINOMIALES](BANDAS_BINOMIALES.md), abreviada BB, y [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md), abreviada CR.

## 2. Columnas grandes y extremo de coste acotado por un múltiplo de $n$

Suponemos una sucesión de fallos con $n\to\infty$. Cada centro tiene una columna cuya base de peso es la del centro y cuyas entradas son las de la bolsa de BB, §1. Una recta libre de $h+1$ puntos evita los centros y da partes de tamaños $1,\ldots,h$ en unidades de $w$. Se pueden agrupar arbitrariamente en columnas de base nula por CR, §2.

Un salto de longitud $l$ se da en el instante $n-l$ y aporta una unidad a cada una de las últimas $l$ filas. Un estado de longitudes distintas $S\subseteq[1,n-1]$ da valores $H_S(r)$ iguales al número de sus saltos hasta el instante $r$ inclusive. Su coste es $\sum_{l\in S}l$. Recordamos que (P) de CR pide incrementos de cero o uno en todo prefijo de columnas.

Ponemos
$$
 \gamma=\frac1{100(H+1)^3},\qquad l=\lfloor\gamma n\rfloor .
$$
Los centros de altura al menos dos son grandes. También son grandes los binarios de carga al menos $l$, donde la carga es la cantidad de pares en sus rayos. El resto son binarios pequeños, incluso los de carga cero. Denotamos por $B$ la suma de sus cargas.

### 2.1. Si $B>10n$

Dejamos en el núcleo al menos dos centros. Para ello conservamos todos los grandes y, si hace falta, hasta dos binarios pequeños. Retiramos los demás binarios pequeños en una cadena por carga creciente. Sus pares se vuelven libres. Contamos sus unos por separado.

A la izquierda de la tabla hacemos una columna de unidades de longitud $n-1$ para la pared de reinserción. Después tomamos los tres saltos de longitudes
$$
 \lfloor n/5\rfloor,\quad \lfloor n/5\rfloor+1,\quad \lfloor n/5\rfloor+2 .
$$
Colocamos en ese segundo tramo los binarios pequeños conservados y completamos con columnas libres de carga uno hasta sumar esas tres longitudes. Se cumple (P) por CR, §3, pues las longitudes mayorizan las cargas y son disjuntas del primer salto. Cada carga es menor que $n/5$. Hay suficientes unos libres porque $B>10n$ y de $B$ solo se descuentan para los conservados a lo sumo $2l$.

Llamamos $G$ al coste de los cuatro saltos. Cumplen $2G/n<4$ desde cierto índice. Los $B-G$ unos restantes pasan a las rectas libres de tamaño dos para el paso siguiente.

### 2.2. Convertir casi todas las partes libres en grandes

Para cada $h=1,\ldots,H$ hacemos grupos de $l$ rectas libres de tamaño $h+1$ hasta que sobren menos de $l$ de ese tamaño. Cada grupo entero da una columna grande de peso propio cero. Su partición para BB tiene $l$ grupos de tamaño $h+1$ y el resto unitarios. Es posible porque $(h+1)l\le n$. Estos grupos son solo datos de la tabla. No se pide disjunción entre las rectas reales.

Con todas las partes sobrantes hacemos una columna en orden no decreciente. La altura máxima presente aporta todos los tamaños menores, así que sus saltos son distintos. Si no hay partes no colocamos ninguna columna. Para su coste $R$ tenemos
$$
 R\le l\sum_{h=1}^H\binom{h+1}2<n/100 .
$$
En el caso de §2.1 ponemos esta columna después de los cuatro saltos. No hay coincidencias de longitudes. El coste exterior hasta aquí es $F=G+R$. El número de saltos es al menos $\lfloor2F/n\rfloor$ porque $2G/n<4$ y $2R/n<1$.

### 2.3. Si $B\le10n$

Conservamos todos los centros. Los pares de los binarios pequeños no entraron en el fondo de §2.2. Ponemos primero la columna sobrante de coste $R$ y después los binarios pequeños. Queremos un estado de salida con al menos $\lfloor2F/n\rfloor$ saltos para $F=B+R$. Para $B=0$ basta el estado de §2.2. En los demás casos aplicamos CR, §3, con las siguientes elecciones.

- Si $0<B<n/5$, alargamos en $B$ la mayor longitud existente, o empezamos con la longitud $B$ si no había ninguna. El incremento entre estados vale uno en $B$ filas y cero en las demás. Se puede hacer con cualquier lista de cargas de esa suma. Aquí $\lfloor2F/n\rfloor=0$.
- Si $n/5\le B\le3n/4$, agregamos la longitud $B$. Alcanza un salto para la cota inferior.
- Si $3n/4<B<n$, agregamos $\lfloor0.55n\rfloor$ y la diferencia hasta $B$. Son distintas y cada una supera cada carga. Se alcanza la cota con dos saltos.
- Si $B\ge n$ tomamos $a=\lfloor 2B/n\rfloor$ longitudes distintas de suma $B$ y a distancia a lo sumo $a+1$ de la media. Se obtienen con enteros consecutivos de suma máxima que no exceda $B$, subiendo en uno los últimos términos necesarios. Tenemos $2\le a\le20$ y $n/2\le B/a<3n/4$. Se cumple la mayoración. Si $R=0$ ya hay $a=\lfloor2F/n\rfloor$ saltos. En otro caso la columna inicial agrega al menos uno, suficiente porque $2R/n<1$.

En los tres últimos casos las longitudes se agregan sin coincidencias. Llamamos $S$ al estado final del extremo izquierdo de §2 en cualquiera de los casos. Así $F=O(n)$, $|S|=O_H(1)$ y
$$
 |S|\ge\lfloor2F/n\rfloor . \tag{1}
$$

## 3. Preparar los bordes con varias listas binarias

Las grandes, reales o de base nula, satisfacen BB con $\min(\eta,\gamma/2)$ desde cierto índice. Su coste total es $\binom n2-F$ y cada coste individual está entre $\min(\eta,\gamma/2)n$ y $Hn/2$. Hay por tanto una cantidad de orden $n$ de grandes. Fijamos los bordes $v_j$ y el entero par $b$ de BB.

### 3.1. Una clase de perfiles próximos

Elegimos dos bloques de $m$ grandes cada uno que irán antes y después de las grandes restantes. Adaptamos [TERNAS_PROPORCIONALES, §4](TERNAS_PROPORCIONALES.md). Pasando a una subsucesión, podemos elegir una altura $h$ y una subfamilia de cardinal creciente tal que, para $1\le j\le h$, las cargas
$$
 x_{ij}=\#\{\text{entradas de la columna }i\text{ al menos }j\}
$$
cumplan $x_{ij}/n\to y_j$ uniformemente en la subfamilia. En efecto separamos alturas y dividimos el cubo de dimensión $h$ en celdas de lado del orden de $n^{-1/(2H)}$. La más poblada tiene cardinal creciente y podemos pedir convergencia de sus centros geométricos. Tenemos
$$
 1>y_1>y_2>\cdots>y_h>0 ,
$$
pues cada grupo máximo aporta una vez cada valor desde cero hasta $h$. Fijaremos $m$ suficientemente grande y constante después de conocer estos límites.

Dividimos el intervalo de longitudes normalizadas $[0,1]$ por umbrales estrictamente entre $y_j,y_{j+1}$. Cada lista $j$ de cada bloque usará el intervalo correspondiente a $y_j$. Para los valores en los umbrales rompemos empates de modo fijo. Todos los saltos de la primera lista son anteriores a los de la segunda y así sucesivamente.

### 3.2. Prescribir y completar los saltos

Elegimos las filas centrales de los bordes a distancia acotada de $nv_j$ evitando todos los saltos de $S$ en los $2b$ pasos de cada intervalo de borde. Repartimos esos pasos alternativamente entre los bloques izquierdo y derecho. Cada salto prescrito se asigna a la lista indicada por su longitud dividida por $n$.

Para cada bloque y cada $j$ elegimos $m$ longitudes distintas en total, incluidas las prescritas. Su suma debe ser la de las cargas $x_{ij}$ para las $m$ columnas del bloque. Evitamos todos los saltos de $S$, los de las demás listas y las demás prescripciones. Pedimos además mayoración sobre esas cargas.

Damos la justificación. Cada lista tiene una cantidad acotada de prescripciones independiente de $m$. Para $m$ suficientemente grande queda un número de posiciones libres al menos diez. La media de las longitudes faltantes dividida por $n$ queda tan cerca de $y_j$ como queramos, eligiendo primero $m$ y luego $n$ grandes. Salvo las dos últimas elegimos las faltantes a distancia acotada de esa media en unidades enteras, evitando las prohibidas. Queda una suma para las dos últimas igual al doble de la media salvo un error acotado. Elegimos una de ellas un poco por debajo de la media, a distancia de orden $n$, y la otra queda por la suma. Se mantiene margen dentro del intervalo de la lista por la elección interior de $y_j$. Hay opciones aun evitando las prohibiciones directas y reflejadas, que son una cantidad acotada.

Por tanto la menor y la mayor longitud de la lista completa están separadas de su media común con las cargas por al menos un múltiplo positivo de $n$. Las sumas parciales de las longitudes ordenadas de mayor a menor y centradas en la media son cóncavas. En los índices primero y penúltimo tienen ese mismo margen. Luego lo tienen para cada índice propio. Para las cargas centradas, las sumas parciales son $o(n)$ por la convergencia uniforme y porque $m$ es fijo. Esto da la mayoración.

### 3.3. Sumar las listas en las mismas columnas

Leemos el bloque izquierdo desde la izquierda, con estado de entrada $S$. El derecho se lee desde la derecha, empezando con el vacío. Para cada lista $j$ hacemos una tabla binaria desde el estado alcanzado por las anteriores hasta el que añade los $m$ saltos de esa lista. Es posible por CR, §3, en el mismo orden de columnas en todas las listas del bloque.

Al sumar las $h$ tablas en las mismas $m$ columnas queda la bolsa correcta en cada columna. En efecto cuando empieza una lista posterior, las anteriores ya son enteramente de unos porque alcanzaron suma de fila $m$. Hasta su primer salto cada lista es nula. Por eso la cantidad de entradas al menos $j$ de la columna $i$ es exactamente $x_{ij}$. Los prefijos conservan (P). Durante cada paso las listas anteriores están completas y las posteriores están nulas en las dos filas comparadas. La contribución de las anteriores a un prefijo puede diferir de su contribución al estado de entrada de la lista en uso, pero solo por una constante en esas dos filas. Si ninguna lista cambia de suma se puede elegir la última que ya empezó, o la primera si no empezó ninguna. La misma justificación cubre la transición en que una lista acaba de empezar o acaba de completarse.

## 4. Completar la tabla

Sean $P,Q$ los estados de los extremos después de incluir los dos bloques, leídos cada uno desde el extremo respectivo. Son disjuntos, por §3.2. Para las $p$ grandes restantes ponemos
$$
 A_r=H_P(r),\qquad k_r=r-H_P(r)-H_Q(r).
$$
Como $|P|+|Q|=O_{H,m}(1)$, tenemos $k_r=r+O_{H,m}(1)$. Sus incrementos son cero o uno por disjunción y $k_0=0$. También $A$ y $A+k$ tienen los incrementos pedidos. En los bordes $k$ es constante y $A$ sube $b/2$ por mitad.

Sea $E$ el coste de las $2m$ grandes de los dos bloques. Tenemos $2E/n\le2mh$ porque cada columna elegida tiene altura $h$. El parámetro $M$ de BB para las restantes grandes vale
$$
 M=n-1-2(F+E)/n .
$$
Por (1) y porque $2mh$ es entero,
$$
 |P|+|Q|=|S|+2mh\ge\lfloor 2(F+E)/n\rfloor .
$$
Así $k_r\le k_{n-1}\le\lceil M\rceil$. Tenemos $\sum_r k_r=nM/2$ por los costes exactos de los tramos exteriores y $k_r=Mr/n+O_{H,m}(1)$ uniformemente. Como $p$ sigue siendo de orden $n$, se aplica BB.

Al invertir el bloque derecho, cada prefijo allí es $r$ menos un prefijo contado desde la derecha. Cumple (P). Hay al menos dos centros reales en el núcleo. El balance y la pila de CR, §2, dan la serie y la pureza del núcleo. Si se retiraron binarios, la primera unidad de longitud $n-1$ garantiza la parte inicial de al menos $w$ en toda fila positiva. Se reinsertan por [PARED_LATERAL, §2](PARED_LATERAL.md) con refinamiento de los perfiles binarios en orden inverso. Esto contradice la sucesión de fallos y prueba el teorema. $\square$

## 5. Límite

El estado de §2.3 puede quedarse por debajo de $2F/n$. Por ejemplo, con $R=0$ y $B=2n/3$ elige una sola longitud en vez de alcanzar $4/3$ saltos. Por eso usamos el techo permitido en BB para la última fila. Ese techo hace suficiente la cota con piso en (1).

La selección de listas separadas requiere que las alturas del bloque elegido tengan frecuencias finales positivas en la escala de $n$. Además BB usa esa condición en todas las demás grandes. No se resuelve el caso de perfiles arbitrarios de altura mayor que dos.

[Revisión independiente](REVISION_RAYOS_MAXIMOS_FRECUENTES.md).
