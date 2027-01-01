# Un peso excepcional en cualquier geometría suficientemente grande

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Existe una constante absoluta $W_0$ con la siguiente propiedad. Sea N un matroide simple de rango tres con un punto p y con $W\ge W_0$ puntos distintos de p. Sean a y w dos enteros positivos arbitrarios. Reemplazá p por a copias paralelas y cada otro punto por w copias paralelas. El vector h del dual de ese matroide es una O-sucesión pura.

No se pide posición general ni representabilidad. En particular queda probado **H para todo tamaño suficientemente grande**. La prueba no calcula $W_0$. Sigue abierto el enunciado sin la condición de tamaño. Este resultado concierne a Stanley. Las pilas y los pegados usados aquí pueden tener filas virtuales.

## 1. Fondo unitario

Primero tomamos $w=1$. Escribí $Q=N-p$. Si Q es colineal, basta el producto de la escalera triangular de grado $W-2$ por un intervalo de longitud a, por [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md). En adelante Q tiene rango tres.

Supongamos que hay contraejemplos con W arbitrariamente grande. Tomemos una sucesión con $W\to\infty$. Para cada Q sean $b+1$ su cantidad de rectas y K su mayor tamaño de recta. Se tiene $b+1\ge W$ por el argumento de rango del [lema 1 de D′](../../continuacion-2026-11-27/informe.md). Poné $u=\sqrt b$.

* Si $K/u$ no está acotado, pasamos a una subsucesión con $K/u\to\infty$. La [prueba de recta dominante](LAPIZ.md) excluye esa subsucesión.
* En caso contrario $K=O(u)$. Pasando a una subsucesión podemos suponer que $W/b$ converge a un valor $\gamma\in[0,1]$. Si $\gamma=0$, la [prueba para muchas rectas](RALO_GENERAL.md) da una contradicción.
* Para $\gamma>0$ se aplica la [prueba de densidad positiva](DENSO_GENERAL.md). Allí se usa el [salto intermedio de una cadena y el presupuesto tras varias rondas](RESULTADO.md). Se elige entre dos rayos finales. El margen estricto del último cálculo es uniforme en los parámetros normalizados.

Las tres contradicciones prueban la existencia de un umbral absoluto para el fondo unitario. En realidad se obtiene, salvo para tamaños acotados, una de las construcciones indicadas que funciona simultáneamente para todo a. En efecto, el mismo argumento por subsucesiones se aplica a una supuesta sucesión sin esas construcciones. Todas las elecciones y presupuestos dependen de la geometría sin pesos.

## 2. Dilatación independiente de los otros puntos

Sea P la contracción $N/p$, de rango dos. Cuando Q tiene rango tres, en la prueba anterior hay ideales B en dos variables y G en tres variables de funciones de Hilbert $H_P$ y $H_Q$ del dual respectivo. G es puro de grado $W-3$. Su cara $C$ de primera coordenada cero cabe en B y cada maximal de B de grado menor que $W-2$ pertenece a C. Estos son los datos del [lema 14 de RY](../../avances-2026-11-29/rayos/RESULTADO.md).

En el caso denso se construyen precisamente esos datos. En los otros dos casos se usa la torre no creciente de RY y una pared de un lado. Para ver los datos directamente, escribí las composiciones con la parte $a+j_s$ al final. En el piso s cada corte l da el rectángulo con lados $W+a-s-l$ y l. Los cortes son los extremos de la pared, hasta $W-s-j_s$. En la franja de primera coordenada menor que a se obtiene exactamente $[0,a)\times B$, donde B tiene columnas de alturas $W-s-j_s$. Esta torre termina en cero y B realiza $H_P$ por el lema 15 de RY. Las cajas del resto, trasladadas a la izquierda en a, forman G. Una caja de ancho cero se omite. Las dimensiones obtenidas son independientes de a.

G es un ideal por cierre del original sobre la franja, y todo maximal de G viene de un maximal del original. Por tanto es puro de grado $W-3$. La identidad de borrado y contracción $H_{N(a)}=[a]_yH_P+y^aH_Q$ da su serie. El cierre en la unión de las franjas da $C\subseteq B$. Si una esquina de B de grado menor que $W-2$ no estuviera en C, en el extremo de la primera franja produciría un maximal de grado menor que $W+a-3$. Esto es imposible por pureza. Para Q colineal se usa B triangular y G vacío.

Dilatá cada celda de B a un cuadrado de lado w y cada celda de G a un cubo de lado w. Precisamente, un vector entero e se reemplaza por todos los $we+v$ con $0\le v_i<w$. Los nuevos ideales $B_w,G_w$ tienen series $[w]_y^2H_P(y^w)$ y $[w]_y^3H_Q(y^w)$, donde $[w]_y=1+\cdots+y^{w-1}$. Coinciden con las series de los duales de P y Q expandidos uniformemente por w. En efecto, para un matroide X de rango r y masa n la serie del dual es
$$H_X(y)=\frac{y^n}{(1-y)^r}\sum_{S\text{ genera X}}(1/y-1)^{|S|}.$$
Escoger un conjunto no vacío de copias por punto de S cambia el factor $1/y-1$ por $y^{-w}-1$. Resulta $[w]_y^r H_X(y^w)$. Para Q colineal se usa solo la fórmula de rango dos para P.

Los maximales de una dilatación en r variables son $we+(w-1)\mathbf1$ para los maximales e originales. La cara de $G_w$ es la dilatación de C. Por eso se conservan ambas inclusiones del pegado y los grados puros requeridos cambian a $wW-3$ y $wW-2$. La identidad de borrado y contracción para la clase de p permite pegar
$$
\big([0,a)\times B_w\big)\ \cup\ \big(G_w+a e_1\big).
$$
Se obtiene un ideal puro de grado $wW+a-3$ con la serie requerida. La construcción admite incluso $a<w$. Esto prueba el teorema. $\square$

## 3. Respaldo y alcance

El antecedente de [escala crítica](../../continuacion-ponderada/geometry/ESCALA_CRITICA.md) planteaba una condición sobre la cantidad de pares en una franja de longitudes. La prueba presente usa presupuestos del tablero de rayos y conteo de incidencias. Abarca también los espacios que concentran pares en esa franja.

Las revisiones son de otras instancias de IA. [Salto y presupuesto](REVISION.md), [recta dominante, caso denso y dilatación](REVISION_GENERAL.md) y [caso ralo](REVISION_RALO_GENERAL.md). La prueba es teórica. El argumento por sucesiones no certifica por sí solo un intervalo finito concreto de tamaños.
