# Anteponer centros a la pila exterior

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Lema para cualquier cantidad de exteriores

Mantenemos las hipótesis de [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md), con $n\ge4$ exteriores. Usamos $(t,b)$ para indicar la cantidad de ternas y pares de un centro, sin contar rayos de un punto. Elegimos centros con un solo rayo no unitario de tamaño dos o tres, o sin ninguno. Los borramos ordenados por tipos $(0,0),(0,1),(1,0)$, dejando al menos dos centros en la recta. La masa de los que quedan es $D$. Llamamos núcleo a esa restricción, con todos los exteriores.

**Lema.** Supongamos que el núcleo tiene un ideal puro de la serie pedida y que su cara de entrada es una escalera de masa $D+(n-1)w$. Si la primera parte mide al menos $2w$ y la última al menos $D-w$, se pueden reinsertar todos los centros borrados.

*Prueba.* En la contracción por cada centro elegido usamos la composición
$$
 (sw,\underbrace{w,\ldots,w}_{n-s},D_i).
$$
Aquí $s$ vale uno, dos o tres según su tipo y $D_i$ es la masa que queda en la recta en ese paso. Los cortes propios son $sw,(s+1)w,\ldots,nw$. De un borrado al siguiente se conservan o se pierden cortes y la masa total baja. Así cada escalera contiene la siguiente.

Queda la unión con el núcleo. Una esquina de corte $b$ de su escalera entra si hay un corte del último borrado entre $b$ y $b+w$. En efecto, las masas de las dos escaleras difieren en $w$. Los intervalos $[jw-w,jw]$ para $3\le j\le n$ cubren $[2w,nw]$. Los dos extremos garantizan que todos los cortes del núcleo están allí. Al reinsertar en orden inverso se aplica [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md) en cada paso, con el peso propio del centro. Si no se borró nada basta el núcleo. $\square$

**Columnas de base nula.** En la tabla del núcleo se pueden redistribuir las entradas positivas de las columnas de base cero, incluso cambiando el número de esas columnas. Se requiere conservar su multiconjunto total, las sumas de fila y (P). Las partes nulas se omiten. El argumento de [COLUMNAS_RAYOS, §2](COLUMNAS_RAYOS.md) solo usa las partes positivas, y los dos centros que quedan garantizan al menos dos por piso.

## 2. Una geometría que impide las dos recetas anteriores

Con nueve exteriores de peso nueve, sean los siguientes los rayos no unitarios en ocho puntos de la recta. Numeramos los exteriores de uno a nueve.

| Centro | Peso | Rayos |
|---|---:|---|
| $A$ | 1 | $12,34,56,78$ |
| $B$ | 2 | $146,25,38$ |
| $C$ | 3 | $135,247$ |
| $D_1$ | 4 | $179$ |
| $D_2$ | 5 | $239$ |
| $D_3$ | 6 | $268$ |
| $D_4$ | 7 | $367$ |
| $D_5$ | 8 | $458$ |

Completamos los rayos unitarios y los pares que faltan. Los 30 pares exteriores usados son distintos. Quedan $18,49,57,59,69,89$. Esto da un espacio lineal de rango tres.

- Los tres primeros perfiles $(0,4),(1,3),(2,2)$ son incomparables dos a dos. Todos los centros son livianos. Falla el método de dos listas de [RECTA_PERFILES](RECTA_PERFILES.md).
- En (P) con las columnas originales, restar dos prefijos consecutivos da $|k_{rj}-k_{r-1,j}|\le1$. La fila cero es nula. Una columna con un único dos y un único uno debe ponerlos en las filas ocho y siete respectivamente. Si el dos fuera anterior necesitaría un uno a cada lado. Las cinco últimas columnas de centros sumarían diez en la fila de suma ocho.

La [revisión de la obstrucción](REVISION_OCHO.md) incluye la incidencia. La dificultad persiste aunque se reagrupen solo las columnas nulas. Se trata de cinco columnas positivas de centros distintos.

## 3. Una familia con pesos arbitrarios

**Proposición.** Con $n=9$, supongamos que hay tres centros $A,B,C$ con tipos $(0,4),(1,2),(2,0)$, respectivamente. Los demás centros tienen tipos $(0,0),(0,1)$ o $(1,0)$. Al restringir a los tres centros y $Q$ quedan, además de los rayos y de la recta, cinco ternas y seis pares enteramente exteriores. Entonces vale Stanley para cualesquiera pesos positivos enteros en los centros y peso común $w$ fuera.

*Primer caso.* Si $a_A+a_B\le3w$, aplicamos el lema de §1 dejando los tres centros. En el núcleo usamos estas columnas en el orden escrito. Cada palabra da las entradas en las filas $1,\ldots,8$. La fila cero es nula.

| Base | Entradas |
|---|---|
| $a_B$ | 00001112 |
| 0 | 00121221 |
| 0 | 00001122 |
| $a_A$ | 01111000 |
| 0, seis columnas | 00000100, 10000000, 01000000, 00100000, 00010000, 00000001 |
| $a_C$ | 00001122 |

Las columnas nulas reúnen cinco doses y once unos. Las otras tienen los datos de sus rayos. Las diferencias de prefijos de cada fila respecto de la anterior son las siguientes.

    00000111111
    00011011111
    01111101111
    01111110111
    10111111001
    01101111111
    00110000001
    10000000011

Todas terminan en uno, luego las sumas de fila son las correctas. La primera fila de la pila, $r=8$, tiene extremos $2w+a_B$ y $2w+a_C$. El segundo mide al menos $D-w$ porque $D=a_A+a_B+a_C$. El lema concluye.

*Segundo caso.* Si $a_A+a_B>3w$, usamos el pegado de [RECTA_PERFILES, §§2 y 3](RECTA_PERFILES.md). La primera lista lleva los centros adicionales por tipos $(0,0),(0,1),(1,0)$ y después $C$. Es una cadena de perfiles. Ponemos los treses de $C$ al principio y refinamos hacia atrás.

Si $a_B\ge w$, la segunda lista es $A,B$. Los saltos de extremos cuestan a lo sumo $w$ porque la composición de salida solo tiene unos y doses. La terna final puede ir al principio o después de un tramo de suma dos. Si $a_B<w$, entonces $a_A>2w$. Usamos $B,A$. Aun el salto máximo cuesta a lo sumo $2w$.

Las cantidades finales de ternas son $q_1=2$ y $q_2=1$ o cero. La restricción a $Q$ tiene ocho ternas. Se cumplen las condiciones del Lema de Dos Caras de [TRES_MAS_UNO](TRES_MAS_UNO.md), incluido el posible desplazamiento dos. Así se aplica el pegado. $\square$

**Alcance.** La proposición resuelve el ejemplo de §2 para todos los pesos. No cubre todos los casos de nueve exteriores.

**Revisiones y controles.** La [verificación del lema y de la tabla](REVISION_REPARACION_NUEVE.md) controló los 120 órdenes de los cinco centros del ejemplo. El [programa](segmentos/revision_reparacion_nueve.py) armó además un ideal completo de 194.724 monomios. [Registro](segmentos/revision_reparacion_nueve.log). La [segunda revisión](REVISION_NUEVE_PIVOTES.md) cubre la familia de §3, incluso cuando no queda ningún centro de tipo $(1,0)$. Incluye otro control de ocho ideales completos. La prueba de la proposición es a mano.
