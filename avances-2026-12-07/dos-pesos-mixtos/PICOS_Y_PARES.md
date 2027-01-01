# Transportar las partes altas y ordenar los pares por separado

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

En un matroide simple de rango tres, los centros de una recta completa $T$ tienen pesos enteros positivos arbitrarios. Los $n$ exteriores tienen un peso común entero positivo. Toda recta distinta de $T$ tiene a lo sumo $H+1$ exteriores, para un entero fijo $H\ge3$. Una recta libre evita a $T$.

En cada centro, $s_j$ cuenta los rayos de tamaño al menos $j+1$. La altura $h$ es el mayor índice con $s_h>0$, o cero si no hay ninguno. Usamos el coste $\sum j s_j$ en pares exteriores. Llamamos excepcionales a los centros de las siguientes clases.

- Binarios, de altura cero o uno.
- Los de altura dos con $s_1=1$.
- Los de altura tres con $s_2=1$, llamados especiales en [UNA_CUATERNA_POR_CENTRO](UNA_CUATERNA_POR_CENTRO.md), abreviada UC.

**Teorema.** Consideremos una sucesión con $n\to\infty$. Suponemos que los excepcionales y las rectas libres cuentan en conjunto al menos $c n^2$ pares exteriores para algún $c>0$ fijo. Para algún $\eta>0$ fijo los centros restantes se pueden separar en dos familias.

1. Los grandes cumplen $s_{h-1}\ge\eta n$.
2. En cada centro de la otra familia se tiene $s_{h-1}\ge\max(2,2h-6)$. Además en esa familia
$$
 \sum s_2=o(n^2),\qquad \max s_2=o(n).
 \tag{1}
$$

Entonces desde cierto índice el vector $h$ del dual de la expansión es una O-sucesión pura. No imponemos a la segunda familia ninguna cota adicional sobre $\sum s_1$ ni sobre el mayor $s_1$. La prueba es a mano.

**En particular, para cuatro exteriores como máximo por recta distinta de $T$**, la cota individual de la segunda familia es automática tras separar los excepcionales. La condición (1) cuenta las ternas y cuaternas de esa familia. Los pares pueden costar una fracción positiva de $n^2$ incluso en ella.

Usamos [TRANSPORTE_ALTURAS](TRANSPORTE_ALTURAS.md), abreviada TA, [PENULTIMO_NIVEL_FRECUENTE](PENULTIMO_NIVEL_FRECUENTE.md), abreviada PN, y el balance de [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md), abreviada CR.

## 2. Dos preparativos

En el lenguaje de [TRANSPORTE_INTERIOR](TRANSPORTE_INTERIOR.md), abreviada TI, un estado es un conjunto $X$ de instantes en $[1,n-1]$. Su valor $H_X(r)$ cuenta sus elementos hasta $r$ inclusive y su coste $c(X)$ suma las longitudes $n-j$ de sus instantes $j$. El orden de filas es $r=0,\ldots,n-1$.

### 2.1. Bandas con holgura en el último piso

Podemos omitir el tope $k_r\le\lfloor M\rfloor$ del lema de PN si, para alguna constante $\rho>0$, la suma de las fracciones de puntos unitarios en las particiones satisface
$$
 \sum_{i=1}^p\lambda_{i0}\ge\rho p .
$$
En efecto el tope solo se usa al final de PN, §4, para interpolar en la última banda. En §3 de esa nota se logró suma de máximos de al menos $\sum_i(m_i+1-\alpha_i)=M+\sum_i\lambda_{i0}$. Esto basta porque la aproximación uniforme da $k_r\le M+o(p)$.

### 2.2. Dos costes prescritos con incrementos separados

Necesitaremos asignar dos colores disjuntos en instantes no reservados, pudiendo dejar instantes sin color. Hay $a_n=o(n)$ instantes reservados. Se supone que quedan disponibles dos intervalos disjuntos de longitud proporcional a $n$. Sea $N=\binom n2$. Se dan densidades $\alpha,\beta$ con
$$
 \alpha\ge\rho,\qquad \beta\ge\rho,\qquad \alpha+\beta\le1-\rho
$$
para algún $\rho>0$ fijo. Las densidades pueden variar con $n$. Los costes enteros pedidos para ambos colores son respectivamente
$$
 \alpha N+O(n(a_n+1)),\qquad \beta N+O(n(a_n+1)).
$$
Entonces se pueden lograr los dos costes exactos, con valores de estado $\alpha r+o(n)$ y $\beta r+o(n)$ uniformemente. También vale con solo el primer color y $\beta=0$.

Para verlo elegimos un entero $l=o(n)$ suficientemente grande para que $n(a_n+1)=o(l^2)$. Elegimos un entero fijo $D>1/\rho$. En uno de los intervalos disponibles usamos un subintervalo central de largo $l$ con dos vecinos de largo $Dl$, uno antes y otro después. En el central dejamos solo la primera densidad $\alpha$. La segunda se reemplaza allí por cero y en ambos vecinos por $\beta+\beta/(2D)$. El total y la suma ponderada esperados se conservan exactamente por simetría y porque las longitudes de los instantes son afines en el índice. En el otro intervalo disponible hacemos lo mismo con los colores cambiados. No se supera uno en ninguna posición. Con un solo color solo se necesita su intervalo central y no se cambia ninguna densidad.

Fuera de los intervalos centrales, en cada tramo de densidades constantes usamos los instantes disponibles en su orden. Para densidades $x,y$ ponemos el primer color por incrementos de $\lfloor xj\rfloor$ en la posición disponible de índice $j$. En las posiciones no tomadas hacemos lo mismo con densidad $y/(1-x)$ para el segundo color. Cada prefijo del tramo tiene error acotado respecto de las densidades en las posiciones disponibles. Por suma por partes el error de coste es $O(n)$ por tramo. Hay una cantidad acotada de tramos, ignorando los reservados al enumerar. Quitar los reservados altera los costes en $O(na_n)$.

Queda un coste para cada intervalo central, igual a su densidad por la suma de sus longitudes salvo $O(n(a_n+1))$. Elegimos el entero $d$ más próximo a la densidad por $l$. Si $\bar u$ es la media de las longitudes en ese intervalo, el coste pedido difiere de $d\bar u$ en $o(l^2)$. Los subconjuntos de $d$ longitudes consecutivamente disponibles alcanzan todos los enteros entre $d\bar u-d(l-d)/2$ y $d\bar u+d(l-d)/2$ por la regla de TI, §2. Como $d$ y $l-d$ son de orden $l$, se alcanza el coste. Esto vale independientemente para cada color. Solo se modificaron densidades en $O_\rho(l)$ posiciones. Sumando el error de los reservados y de los redondeos quedan las aproximaciones uniformes pedidas.

## 3. Reducción de las columnas interiores

Para un centro de la segunda familia reservamos
$$
 t_1=\max(2,s_2),\qquad t_j=s_j\quad(2\le j\le h).
$$
Es posible porque $s_1\ge s_2$ y $s_1\ge2$ tras separar los excepcionales. Estas multiplicidades cumplen TA. En altura dos el nuevo penúltimo valor es $t_1\ge2$. En las otras alturas se conserva el penúltimo.

Denotamos por $D_0$ el coste de todas las partes reservadas. Es $o(n^2)$ por (1). Su mayor multiplicidad es $o(n)$ por la segunda cota de (1). Usamos TA en un intervalo $I$ desde el instante diez, de largo $o(n)$. Denotamos por $X_I,Y_I$ los estados inicial y final determinados allí. Tienen el mismo cardinal. Los fijamos vacíos si no hacen falta.

El resto de la columna de cada centro son $s_1-t_1$ unos. Sea $B$ la suma de las cargas de este resto binario. Cada carga es a lo sumo $n/2$ porque los rayos no unitarios son disjuntos en un centro. Queremos usar esas entradas fuera de $I$ en el mismo orden de columnas que dio TA. Para ello sirve el siguiente paso.

## 4. Dos familias grandes y una tabla intermedia

Suponemos por ahora que tenemos los datos siguientes, que construiremos en §5.

- Dos bloques de grandes para el lema de PN, con número de columnas de orden $n$ en cada uno y parámetros comunes. En ambos se cumple la holgura de §2.1. Sus costes son $E_1,E_2$ de orden $n^2$.
- Dos estados exteriores $P,Q$ de cardinal acotado, leídos desde sus extremos respectivos. No tienen saltos comunes ni tocan $I$. En cada intervalo de borde de PN sus pasos se reparten alternativamente entre $P,Q$. Tenemos
$$
 c(P)+c(Q)+E_1+E_2+B+D_0=N .
 \tag{2}
$$

Buscamos los estados $X,Y$ antes y después de las columnas de §3. En $I$ llevan lo prescrito allí. En los instantes de $P$ ambos tienen salto y en los de $Q$ ninguno lo tiene. Pedimos
$$
 c(X)=c(P)+E_1,\qquad c(Y)=c(X)+B+D_0 .
$$
Escribimos $\alpha=E_1/N$. Como $E_2$ es de orden $n^2$, la suma $\alpha+B/N$ es menor que uno por una constante positiva.

### 4.1. Si $B$ es de orden $n^2$

Aplicamos §2.2 con $\beta=B/N$. Reservamos los instantes de $P,Q$, los de $I$ y todos los anteriores a $I$. Quedan dos intervalos de longitud proporcional a $n$ porque $|P|+|Q|$ está acotado. El primer color tiene coste pedido $E_1-c(X_I)$ y se usa en ambos estados. El segundo tiene coste $B$ y solo se usa en $Y$. Se cumplen las cotas de error de §2.2. Fuera de las posiciones obligatorias y de los colores no hay más saltos.

Sea $J$ el estado del segundo color. La diferencia de los estados fuera de $I$ da las sumas de filas $H_J(r)$ para los binarios. El máximo $q=|J|$ debe ser a lo sumo $2B/n$ para la cota directa de flujo. Podemos imponerlo como sigue. En §2.2 los recuentos de colores se pueden fijar también en enteros que difieran de $\alpha(n-1),\beta(n-1)$ en $O(a_n+1)$. En efecto, antes de completar los intervalos centrales el error neto de cantidades en cada color viene solo de los reservados y de los redondeos, pues los cambios de densidad tuvieron suma cero. Podemos cambiar el $d$ de cada centro en $O(a_n+1)$, lo que altera $d\bar u$ en $O(n(a_n+1))=o(l^2)$ y mantiene $d,l-d$ de orden $l$. Pedimos $q=\lfloor2B/n\rfloor$.

Para las $j\le q$ mayores cargas la cota necesaria de CR, §3, se obtiene por
$$
 \sum_r\min(j,H_J(r))\ge jB/q\ge jn/2 .
$$
Después basta el total. Así hay una tabla binaria en el orden de TA desde $X$ al estado que añade $J$, sin alterar todavía los instantes de $I$. Sus entradas se anulan en $I$ y antes, pues $J$ está después de ese intervalo.

### 4.2. Si $B=o(n^2)$

Pasamos a esta subsucesión si no hay otra con $B$ de orden $n^2$. Si $B>0$ tomamos longitudes de desplazamiento constantes $\lfloor n/2\rfloor$ y una última menor si hace falta, con suma $B$. Para cada una elegimos un instante final $a$ y uno inicial $b$ con $b-a$ igual al desplazamiento y $3n/4\le b\le4n/5$. Los extremos de las parejas serán todos distintos y evitarán $P,Q$. Es posible pues solo hay $o(n)$ prohibiciones directas y trasladadas. Ambos instantes quedan después de $I$.

Usamos los $b$ en $X$ y los $a$ en $Y$. En §2.2 de un solo color reservamos los instantes de estas parejas además de los indicados en §4.1. Hay intervalos de orden $n$ libres entre $n/10$ y $n/5$ porque allí no caen las parejas y $P,Q$ tienen cardinal acotado. Pedimos el coste $E_1$ menos los costes de $X_I$ y de los $b$. El color se usa en ambos estados. Así alcanzamos las dos sumas pedidas. Si $B=0$ no hay parejas.

Las sumas binarias son las de los desplazamientos de las parejas. Están soportadas después de $I$. El mismo argumento de TA, §2.1, con las longitudes $\lfloor n/2\rfloor$ salvo la última, da cualquier orden de los binarios, incluida la posible columna nula.

### 4.3. Sumar las tablas

En ambos casos sumamos la tabla de TA y la binaria en las mismas columnas. En los prefijos de la tabla binaria todos los instantes de $I$ están fijos, porque todas sus entradas se anulan hasta el fin de $I$. Reemplazamos en cada prefijo esos instantes por los del prefijo correspondiente de TA. Los cardinales dentro de $I$ son iguales en todos los pasos. Fuera de $I$ las entradas de TA son nulas y dentro las binarias lo son. Esto conserva las multiplicidades y (P). El nuevo estado final es $Y$.

Para los dos bloques grandes las entradas y sumas pedidas son respectivamente
$$
 (H_P,H_X-H_P),\qquad (H_Y,r-H_Q-H_Y).
$$
Las sumas son no negativas porque $P\subseteq X$ y $Y$ evita $Q$. Los cuatro estados dan los incrementos pedidos y en los bordes los saltos de $X,Y$ coinciden con los de $P$. Además se tiene uniformemente
$$
 H_X-H_P=(E_1/N)r+o(n),\qquad
 r-H_Q-H_Y=(E_2/N)r+o(n).
$$
En efecto se aplican §2.2, (2) y $D_0=o(n^2)$. En §4.2 las parejas aportan $o(n)$ saltos. Cambiar $E_i/N$ por $2E_i/n^2$ solo cambia el valor de fila en $O(1)$. Estas son las estimaciones de PN, con sus costes exactos. Aplica §2.1 a los dos bloques, lo que da la unión.

## 5. Grandes y extremos para la unión

### 5.1. Cadenas y paredes

Retiramos todos los excepcionales salvo los necesarios para conservar al menos dos centros en el núcleo. Si se conservan excepcionales son a lo sumo dos y los haremos por separado. Sus costes son $O(n)$ y sus saltos en orden de entradas no decreciente tienen longitudes de a lo sumo $n/2+1$.

Usamos las dos cadenas de UC, §4.2. Los especiales y los de altura dos con $s_1=1$ forman una. Los binarios forman la otra. Si ambas piden apoyo en las últimas $n-1$ filas, pasamos los especiales de máximo completo a la cadena de los binarios después de éstos, refinando el cuatro a dos pares. Así se puede elegir la cadena izquierda con la exigencia de $n-1$ filas si la hay. La derecha requiere a lo sumo $n-2$.

Usamos las tres longitudes $n-1,n-3,n-4$ a la izquierda y $n-2,n-5,n-6$ a la derecha. En cada lado con especiales reservamos una cuaterna de un especial retirado y hacemos la pared de UC, §2.2. Para una cadena con la condición de una sola terna y sin especiales reservamos una terna retirada y fusionamos una pareja al final. En las otras paredes usamos solo unidades. Si no hay cadena en un lado usamos igualmente las unidades.

Después de la pared derecha ponemos los excepcionales conservados, leyendo desde la derecha. Tras cada uno movemos sus saltos a longitudes distintas entre $0.81n$ y $0.83n$, como en UC, §7.2, usando únicamente unos. Los instantes anteriores a diez no aparecen en esos movimientos, salvo por las seis posiciones ya reservadas de las paredes que se dejan intactas. El coste de todos los unos adicionales de las paredes y los movimientos es a lo sumo $12n$ porque son seis longitudes de pared y a lo sumo seis saltos movidos. La suficiencia del fondo se verifica a continuación.

### 5.2. Convertir rectas libres en columnas grandes

Antes de pagar los unos adicionales, y descontadas las posibles ternas y cuaternas reservadas, el fondo libre cuesta todavía al menos $(c/2)n^2$. Cada altura $j$ de uno a $H$ corresponde a rectas libres de tamaño $j+1$. Hay una altura con cantidad de rectas de orden $n^2$ porque cada una cuesta a lo sumo $\binom{H+1}2$. En esa altura apartamos $C_0 n$ rectas con $C_0$ entero fijo mayor que $10^5(1+J_0)$, donde $J_0=10(H+1)^2$.

En cada altura $j$ agrupamos las rectas disponibles en grupos completos de
$$
 l=\left\lfloor\frac{n}{100(H+1)^3}\right\rfloor
$$
rectas de esa altura, como en [RAYOS_MAXIMOS_FRECUENTES, §2.2](RAYOS_MAXIMOS_FRECUENTES.md), abreviada RM. Cada grupo da una columna artificial de base nula con $l$ rayos de tamaño $j+1$ y los demás unitarios. Por CR solo importan las multiplicidades de las partes libres. Las columnas artificiales cumplen PN con una cota fija y su fracción de puntos unitarios supera $1/2$. Hay de orden $n$ de ellas y una subfamilia de orden $n$ con exactamente la misma partición.

### 5.3. Gastar el resto libre

Al resto de menos de $l$ rectas por altura le sumamos las $C_0n$ apartadas. El coste es $O_{H,C_0}(n)$. El coste en unos y doses es al menos $C_0n$ y hay al menos tantos unos como doses. Usamos las franjas de [RECTAS_LIBRES_ACOTADAS, §2.1](RECTAS_LIBRES_ACOTADAS.md) para todas las alturas mayores que dos. Empezamos con la longitud $\lfloor n/8\rfloor+1$ y avanzamos en orden creciente. Cada longitud usada cuesta al menos $n/8$ y el exceso de coste en unos y doses es a lo sumo $J_0n$. Se usan por tanto solo $O_{H,C_0}(1)$ longitudes y todas están en $[n/8,n/7]$ desde cierto índice.

Los unos cubren ese gasto y los $12n$ de §5.1 porque había por lo menos $C_0n/3$ unos. Tras ambos gastos, si $V$ es el número de doses pendientes y $U$ el coste ordinario restante, tenemos
$$
 U\ge(C_0-J_0-12)n,\qquad
 3V\le U+(J_0+12)n .
$$
La segunda cota es la de RECTAS_LIBRES_ACOTADAS, §2.1, con el gasto adicional en unos. Hacemos un tramo de unidades de coste $U$ con $a=\lceil4U/n\rceil$ saltos de longitudes distintas de media $U/a$. Se pueden tomar todas entre $n/5$ y $3n/10$, por enteros consecutivos corregidos en una unidad como en RM. En efecto $a$ es acotado y $0.24n\le U/a\le0.25n$. La capacidad de fusión es al menos $(U-n)/2\ge V$. Hacemos las $V$ fusiones como en [RECTA_TRES_ASINTOTICO, §3](RECTA_TRES_ASINTOTICO.md). Leemos desde la derecha primero la pared y los excepcionales de §5.1 y después estas unidades y las franjas. Los saltos de los distintos tramos son disjuntos. Los testigos de los cortes de las unidades dan la ventana aun al fusionar parejas, pues los extremos de cada pareja permanecen disponibles. Las franjas tienen su propia ventana con el prefijo de entrada dado por los tramos anteriores.

### 5.4. Bordes

Usamos PN para las grandes reales y artificiales con el parámetro común menor entre $\eta$ y $1/(200(H+1)^3)$. Primero fijamos los parámetros de la partición y el radio $b$ de los bordes del lema. Al elegir sus posiciones en las filas evitamos en cada intervalo de $2b$ pasos los instantes de los tramos exteriores anteriores. Esto solo requiere mover en una cantidad acotada las posiciones redondeadas. Como los bordes tienen límites interiores, tampoco caen en $I$.

Tomamos dos bloques de tamaño fijo suficiente en la subfamilia de columnas artificiales de la misma partición. Repartimos en forma alternada los pasos de cada intervalo de borde entre los dos. Se aplica exactamente RM, §3. Las cargas de cada lista divididas por $n$ tienen límites positivos estrictamente decrecientes y menores que uno, pues la altura y la proporción límite de los grupos no unitarios son fijas en una subsucesión. Las listas completan los saltos prescritos evitando las posiciones ya usadas. Todas las nuevas longitudes están a distancia proporcional a $n$ de $n$, luego los instantes no tocan $I$. Leídos desde la izquierda y desde la derecha respectivamente estos bloques entregan los estados $P,Q$ requeridos en §4, disjuntos y de cardinales acotados.

Las grandes restantes se reparten en dos familias alternando por separado las artificiales y las reales. En cada familia quedan de orden $n$ columnas artificiales y a lo sumo $O(n)$ reales, estas últimas por el coste individual mínimo. Se cumple la condición de §2.1. Los costes $E_1,E_2$ son de orden $n^2$ y se cumple (2) porque cada contribución a la tabla se descontó exactamente una vez.

## 6. Conclusión y límites

Aplicamos §4 y leemos desde la izquierda la tabla entera. En el tramo derecho las ventanas se reflejan usando el aumento de una unidad entre filas. Por CR el balance de las partes da la serie requerida y la ventana da la pureza. Las dos paredes de §5.1 permiten reinsertar las cadenas por [VIAJE_HUECOS, §3](VIAJE_HUECOS.md). Se descarta la sucesión de fallos y queda probado el teorema. $\square$

Si se intentara transportar los $s_1$ unos de todas las columnas de §3 junto con sus partes altas, el coste trasladado podría ser de orden $n^2$. El intervalo de TA ya no tendría que ser de largo $o(n)$. Por eso se recurre a un tramo binario con el orden ya elegido por el transporte.

La cota sobre la suma de los $s_2$ en (1) por sí sola tampoco implica la cota sobre el máximo. Una única columna de altura tres con $s_2$ proporcional a $n$ puede satisfacer la primera y violar la segunda. Sigue pendiente eliminar la separación de escalas de (1) y tratar el caso sin una fracción positiva de coste libre o excepcional.

[Revisión independiente](REVISION_PICOS_Y_PARES.md).
