# Centros de pesos propios sobre una clase y aristas sin restricción de grafo

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema

Sea $N$ simple de rango tres con pesos enteros positivos en dos conjuntos no vacíos $Q,T$. En $Q$ hay $n$ puntos de peso $w$ y se permiten rectas de cualquier tamaño. Los puntos de $T$ se llaman centros. Ninguna recta contiene tres centros. Todas las rectas de al menos tres puntos que tocan ambos conjuntos son ternas.

Las ternas de dos centros definen un grafo simple sobre $T$, con aristas marcadas por su punto de $Q$. Puede ser cualquier grafo compatible con la geometría. En particular se admiten ciclos, grados arbitrarios y repeticiones de una marca en aristas sin extremos comunes. Se admiten todas las ternas de un centro compatibles con las demás.

Ordenemos los centros por peso no decreciente, salvo el último que es libre. Para cada $a$ sea $F_a$ el conjunto de sus vecinos anteriores. Sean $h$ el máximo de $|F_a|$ y $d$ la mayor cantidad de conjuntos $F_a$ a los que pertenece un mismo centro, contando las filas por separado. Tenemos $h,d\le n$ porque todas las marcas incidentes en un centro son distintas.

**Teorema.** Si $h\ge1$, basta para Stanley que todos los centros salvo el último pesen al menos $w$ por la menor de las dos cantidades
$$
 \max(2,h),\qquad
 4+\sqrt{2h\log\!\big(8(h+1)(1+h(d-1))\big)} . \tag{1}
$$
El logaritmo es natural. Si $h=0$ basta el umbral $2w$. La primera cota se prueba directamente. La segunda es de existencia, con el lema local de Lovász. No interviene el número total de centros. En particular hay un umbral de orden $w\sqrt{n\log(n+1)}$ que admite **simultáneamente** todas las aristas de dos centros y todas las parejas de un solo centro sin condición adicional en sus cantidades.

Este es el vector $h$ del dual de la expansión de $N$. Usamos la letra $h$ como parámetro entero solo en las cotas. El último peso no interviene en las ventanas. Si se designa ese último centro antes de ordenar, los parámetros se calculan con él al final.

Para $h\le2$ el [criterio de extremos](G2_CON_PESOS.md) ya trata las dos parejas pesadas en el contexto de ternas. [Sitios superiores](SITIOS_SUPERIORES.md) permite un lugar por superior que deba usarse más adelante, con condiciones sobre la capacidad de la base. [Intercalar marcas](INTERCALAR_MARCAS.md) permite pesos libres en un régimen asintótico con condiciones sobre el número de centros y la geometría de la base. [Bloques móviles](BLOQUES_MOVILES.md) trata también ternas de tres centros. Aquí se conservan los centros en un mismo orden y se controla el número de letras de $Q$ que quedan antes de cada uno. Para otras formas de discrepancia en este problema véanse [T3, §7](../../avances-2026-11-29/t3/RESULTADO.md) y [Discrepancia](../../continuacion-ponderada/geometry/DISCREPANCIA.md).

## 2. Dónde puede fallar una ventana

Trabajamos en unidades de $w$, sin suponer enteros los pesos normalizados de los centros. En la fila de $a$ las letras son los centros anteriores y $n$ unidades. Cada $p\in F_a$ lleva adherida una unidad formando un bloque indivisible. Los demás centros van individuales. Quedan $n-|F_a|$ unidades, algunas reunidas de a dos según las ternas de un centro de esa fila. Esto describe las masas de los rayos reales por $a$. Podemos cambiar el orden de las unidades en cada fila.

Fijamos un orden auxiliar de **todos** los centros, independiente del orden de las filas. Los centros presentes en cada fila se colocan siempre en el orden auxiliar inducido. Las unidades y las parejas de unidades que no van adheridas pueden ir en cualquier parte.

En un paso de una fila a la siguiente, $g$ es el centro anterior, de peso normalizado $W$. Aparece en la nueva palabra. Suponemos $W\ge2$. Las unidades sueltas o emparejadas y los centros sin unidad adjunta de la fila nueva pesan a lo sumo $W$. Por el [lema de zonas](G2_CON_PESOS.md) solo hay que mirar los bloques de un centro $p$ de peso $b$ con unidad adjunta. Si el comienzo del bloque queda en $s$, sus únicos cortes antiguos prohibidos son los de
$$
 (s,\ s+b+1-W). \tag{2}
$$
Como $b\le W$, este intervalo abierto tiene longitud a lo sumo uno, o es vacío.

En el orden auxiliar supongamos primero que $g$ no está antes de $p$. Esto permite $g=p$. Sea $P$ la suma de pesos de los centros anteriores a $p$ presentes en la fila nueva, y $c$ el número de unidades antes del bloque de $p$. Así $s=P+c$. Un corte antiguo tiene masa $P'+c'$ con la misma convención de separar centros y unidades. Contamos también las unidades adheridas al final de su bloque.

- Cuando $P'=P$ el corte no cae en (2), pues $c'-c$ es entero.
- Si $P'<P$ se ha omitido al menos un centro anterior. Con pesos normalizados de centros al menos $L$ se tiene $P'\le P-L$. Basta $c'-c\le L$.
- Si $P'>P$ y $p\ne g$, el corte ya incluye a $p$ y $P'\ge P+b$. Basta $c+1-c'\le W$.
- Si $P'>P$ y $p=g$, la letra aún no estaba en la palabra antigua. El corte incluye algún centro posterior a su posición auxiliar, con $P'\ge P+L$. Como $b=W$, basta $c+1-c'\le L$.

Esto usa que los dos prefijos de centros son comparables por inclusión hasta la posición de $p$, porque la única letra entrante no está antes de él. Si $g$ está antes de $p$ podemos invertir ambas palabras y aplicar las mismas reglas. La compatibilidad se conserva al invertir, pues el incremento de un corte pasa de $v$ a $W-v$.

**Primera cota.** Usamos el orden cronológico como orden auxiliar y ponemos todas las unidades no adheridas después del último centro de cada fila. No hace falta invertir. Si $P'<P$ el corte antiguo aún no ha llegado al final de sus centros y $c'\le h$. Si $P'>P$ basta $c+1\le h$ y en este caso $g=p$ es imposible por el orden cronológico. Se aplica lo anterior tomando $L=\max(2,h)$. Para $h=0$ ni siquiera hay que considerar (2).

## 3. Una distribución a lo largo de las filas

Damos a cada centro una posición real distinta en $(0,1)$, común a todas las filas. Se usa el orden creciente de posiciones. En una fila, las unidades adheridas ocupan la posición de su centro y los bloques restantes de una o dos unidades se colocan en posiciones distintas libres. Sea $U_a(x)$ la cantidad de unidades en posiciones a lo sumo $x$ en esa fila.

**Lema.** Si para todas las filas y $0\le x\le1$ se tiene
$$
 |U_a(x)-nx|\le E, \tag{3}
$$
basta que los pesos normalizados de centros salvo el último sean al menos $\max(2,2E)$.

**Prueba.** Vale la misma desigualdad para el límite izquierdo, por continuidad de $nx$. Al invertir las palabras mediante $x\mapsto1-x$ se conserva (3), contando complementos. Aplicamos §2. Si la posición de $p$ es $x$, se tiene $c\ge nx-E$ y $c+1\le nx+E$ en la fila nueva.

Cuando $P'<P$ el corte viejo queda antes de $x$ porque le falta al menos un centro anterior. Así $c'\le nx+E$. Cuando $P'>P$ ya pasó la posición de $p$ y $c'\ge nx-E$. Esto da las desigualdades pedidas con $L=2E$ o mayor. $\square$

## 4. Elección de posiciones sin depender del número de centros

Ponemos $D=h(d-1)$, $h\ge1$. Elegimos las posiciones de los centros con variables independientes uniformes en $(0,1)$. No hay empates con probabilidad uno. Para una fila de $k=|F_a|$ adherencias, escribimos $A_a(x)$ para el número de esas $k$ posiciones que no superan $x$. Pondremos
$$
 t=\sqrt{\tfrac h2\log(8(h+1)(D+1))}.
$$
El suceso malo de la fila es que en algún $x=j/h$, $0\le j\le h$, se tenga $|A_a(x)-kx|>t$.

Para $k>0$ y $x$ fijo, la suma es de $k$ indicadores independientes de media $x$. La probabilidad de desviación en valor absoluto mayor que $t$ es a lo sumo $2\exp(-2t^2/k)$. En efecto el logaritmo de la función generadora exponencial de un indicador centrado se anula junto con su derivada en cero y tiene segunda derivada a lo sumo $1/4$, pues es la varianza de otro indicador con las probabilidades modificadas por el factor exponencial. El logaritmo para la suma queda a lo sumo en $k\lambda^2/8$. Se usa Markov con $\lambda=4t/k$ para la cola superior y el opuesto para la inferior. Por unión, cada suceso malo tiene probabilidad a lo sumo
$$
 2(h+1)\exp(-2t^2/h)=1/(4(D+1)).
$$
Para $k=0$ es imposible. Como la fila solo depende de sus $k$ centros adheridos y cada uno interviene en a lo sumo $d$ de esos conjuntos, cada suceso es independiente conjuntamente de todos los demás salvo a lo sumo $D$ vecinos.

Recordamos la prueba elemental del lema local en esta cota. Sea $z=1/(2(D+1))$. La probabilidad de un suceso malo condicionada a evitar cualquier colección de los demás sigue siendo a lo sumo $z$. Por inducción en el tamaño de esa colección, condicionamos primero a evitar los no vecinos, lo que no cambia la probabilidad del suceso. Si hay vecinos, evitar además a todos ellos tiene probabilidad condicional al menos $(1-z)^D\ge1-Dz\ge1/2$, multiplicando las probabilidades sucesivas por la hipótesis para colecciones menores. Dividir por esta cota da la afirmación. Los condicionamientos se definen porque evitar cada colección menor tiene probabilidad positiva y la cota anterior permite agregar un suceso más. Por tanto hay probabilidad positiva de evitar todos los sucesos malos.

Con una elección así, entre dos puntos de la malla la monotonía de $A_a$ y $k/h\le1$ dan
$$
 |A_a(x)-kx|\le t+1 .
$$
Las $n-k$ unidades restantes se ordenan por bloques como se quiera. En la escala de longitud $n-k$ se coloca cada bloque en el punto medio de su intervalo de masa, dividiendo después todas esas posiciones por $n-k$ para volver a $(0,1)$. Si $k=n$ no hay que colocar nada. Al contar las unidades acumuladas el error respecto de $(n-k)x$ no supera la mitad del mayor tamaño de bloque, a lo sumo uno. Las posiciones de centros se pueden escoger distintas de todos estos puntos medios fijos, porque la condición extra excluye solo un suceso de probabilidad cero.

Sumando, obtenemos (3) con $E=t+2$. El lema de §3 da precisamente la segunda cota de (1).

## 5. Entrada y conclusión

La primera fila solo tiene unidades y parejas de unidades. La base de $Q$ es el certificado monocromo de [D′](../../continuacion-2026-11-27/informe.md) dilatado por $w$ o el vacío en rango menor que tres. Por el argumento de [Extremos](EXTREMOS_TIPOS.md), su proyección entra en esa escalera en cualquier orden. En efecto, en unidades antes de dilatar, cualquier punto de la proyección tiene suma de exponentes a lo sumo $n-3$. El siguiente corte después de la abscisa está como máximo dos unidades más adelante, con altura suficiente para la ordenada. La dilatación conserva la inclusión.

Las ventanas dan ahora las losas sucesivas con su pureza y serie por el [Teorema 1 de la raíz](../../RESULTADO.md). Al usar exactamente las masas reales en cada palabra no se necesita cambiar las cantidades de ternas. Esto demuestra el teorema. $\square$

[Revisión independiente](REVISION_MARCAS_POR_DISCREPANCIA.md). Se precisó la desigualdad del corte cuando el centro con unidad adherida es el entrante.
