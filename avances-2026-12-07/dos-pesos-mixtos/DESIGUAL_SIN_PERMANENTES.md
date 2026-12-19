# Tres pesos de paridades inferiores distintas sin pagos permanentes

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado y filas equilibradas

Adoptamos el matroide simple de rango tres, los seis tipos de ternas y las clases de [Paridad inferior](PARIDAD_INFERIOR.md), con $b,c$ de **distinta** paridad. Solo se permiten rectas de cuatro o más puntos dentro de la clase más liviana $C$.

**Teorema.** Si $a\ge13$ y $P_B,P_C<a$, el vector $h$ del dual de la expansión es una O-sucesión pura. Se admite cualquier número de ternas de cada uno de los otros tipos. Los dos pagos sobre los que se pone cota pueden sumar hasta $2a-2$.

Si $Z=0$ sirve [Mixtas constantes](MIXTAS_CONSTANTES.md). Supongamos $Z>0$. Escribimos $m_i=P_i$ para $i=B,C$. En las $a$ filas superiores equilibramos la cantidad de mixtas como en [Pares inferiores, §2](TRES_COLORES_PARES_INFERIORES.md). Partimos de sus números en los emparejamientos de los centros reales. Si dos cantidades difieren en al menos tres, pasamos dos de la mayor a la menor. Se conservan las paridades por fila, la suma $Z$ y los cupos puros totales $\sum_j\lfloor(b_i-s_j)/2\rfloor$, donde $s_j$ es la cuenta de mixtas de la fila y $b_B=b,b_C=c$. La suma de cuadrados baja. Al terminar, sea $s$ el máximo y sean $x,y,z$ las cantidades de filas con $s,s-1,s-2$ mixtas. Tenemos
$$
 1\le s\le\min(b,c),\quad x>0,\quad x+y+z=a,\quad
 Z=as-y-2z.
$$
Si $s=1$, entonces $z=0$. Llamemos $T$ al color inferior con $b_T-s$ par, $J$ al otro y $p_i=\lfloor(b_i-s)/2\rfloor$. Por los cupos conservados y por el recuento de pares entre clases,
$$
\begin{aligned}
 U_T&\le ap_T+z, & U_T+m_T&\le ap_T+z+\lfloor y/2\rfloor,\\
 U_J&\le ap_J+y+z, & U_J+m_J&\le ap_J+y+z+\lfloor(x+z)/2\rfloor.
\end{aligned} \tag{1}
$$
También $3F\le\binom a2-m_T-m_J$.

## 2. Dos tramos

Pedimos la primera opción de [Entrada desigual](ENTRADA_DESIGUAL.md), con los $X=[BC]$ distinguidos entre las letras de ambos colores. Por ejemplo, para $T=B$ insertamos las letras $A$ en los tramos $W_T,W_J$ así
$$
 BB\ \mid W_T\mid\ XX\ C\ \mid W_J .
$$
Si $T=C$ el orden es $W_J\mid B\ XX\mid W_T\mid CC$. La pareja de $T$ se omite cuando $p_T=0$. Con $s=1$ hay una sola $X$ en lugar de dos. La suelta de $J$ está entre las mixtas y su tramo.

Usamos por orden las $x$ filas iniciales, las $y$ intermedias y las $z$ finales. En las intermedias cambiamos $XX$ por $B,X,C$ y en las finales por $B,B,C,C$. Con una sola $X$ la abrimos en $B,C$ en las intermedias. Si $y>0$ todas las transiciones siguen el orden maestro de [Paridad inferior, §2](PARIDAD_INFERIOR.md). Al pasar de $XX$ a $B,X,C$ se usa $B,C,B,C$. Al pasar de ahí a $B,B,C,C$ se usa $B,B,C,C$. La conversión directa para $y=0,z>0$ se precisa en §4.

Un pago de un tramo usa una de sus letras exteriores $A$. Las demás quedan consecutivas. Calculamos el coste en parejas puras que podrían activarse en esas filas.

- El tramo $W_T$ paga sobre la pareja exterior si existe o sobre la letra de $T$ liberada cuando está disponible. En las filas intermedias pagar en la liberada no cuesta nada. En las restantes se pierde a lo sumo un cierre puro por pago.
- El tramo $W_J$ usa la suelta contigua. Al principio no se pierde ningún cierre puro. En las filas intermedias esa suelta y la letra liberada del mismo color admiten un cierre puro si no hay pago. En las filas finales hay tres letras seguidas del color $J$. Siempre puede quedar una pareja incluso si la tercera letra paga.

Por (1) basta que al menos $\min(m_T,\lfloor y/2\rfloor)$ pagos de $T$ sean gratuitos y que lo sean al menos $\min(m_J,\lfloor(x+z)/2\rfloor)$ pagos de $J$.

## 3. Reparto de las llegadas

La primera letra que entra, con capacidad $a-1$, va a $W_J$. En las $x-1+z$ filas iniciales o finales en que está presente hay suficientes pagos gratuitos porque $x+z\ge1$. Completamos hasta $m_J$ en cualquiera de las filas restantes con esa letra.

El resto de las capacidades va a $W_T$ salvo un auxiliar de capacidad uno si $m_T=a-1$. Si un tramo no tiene pagos se puede situar en una cola a la derecha de todo. El tramo $W_T$ está presente desde la tercera fila de la pila superior. Pedimos $m'_T=\min(m_T,a-2)$ pagos en filas distintas. Elegimos primero las intermedias disponibles, usando la letra liberada. Hay al menos $\max(0,y-1)\ge\lfloor y/2\rfloor$ de esas filas. Si $p_T>0$ se puede completar de cualquier modo. Si $p_T=0$ se tiene $m_T\le z+\lfloor y/2\rfloor$. Con $y>0$ todas las finales están disponibles. Con $y=0$ hay $\min(z,a-2)$ finales disponibles, suficientes para $m'_T$.

Si se necesita el auxiliar y $p_T>0$, lo insertamos al lado exterior de la pareja de $T$, cobrando una vez en la última fila. El tramo ordinario puede cobrar en la otra mitad de esa misma pareja o en la letra liberada. Si se necesita el auxiliar y $p_T=0$, entonces $a-1=m_T\le z+\lfloor y/2\rfloor\le a-1$, lo que obliga a $x=1,y=0,z=a-1$. Insertamos el auxiliar en la última fila entre las parejas liberadas, cobrando con la letra interior de $T$. La exterior atiende al tramo ordinario. Esta llegada es posterior a la conversión directa.

## 4. La conversión directa

Cuando $y=0,z>0$ se pasa de $XX$ a $B,B,C,C$. Si la llegada queda a la derecha del bloque, el corte viejo tras la primera mixta usa el corte tras $BB$ con avance $\beta-\gamma$. Si llega a la izquierda necesitamos el corte tras la primera $B$ liberada, de avance $\alpha-\gamma$. Los demás cortes siguen la regla de orden maestro, incluyendo los bordes del bloque con su masa total conservada.

- Si $T=B$ y la llegada está a la izquierda, se dispone del tramo ordinario $W_T$ con demanda positiva. Pedimos un pago en esa fila sobre la primera $B$ liberada, en sustitución de otro si hace falta. Incluso si entra el auxiliar exterior, $W_T$ ya está presente. No hay en este caso ninguna exigencia de pagos gratuitos de $T$.
- Si $J=B$ y la llegada está a la izquierda, es la primera letra de $W_J$. Si $m_J\le\lfloor a/2\rfloor$, se omite el pago esa vez. Caben los $m_J$ pagos en las $a-2$ filas restantes. Se puede emparejar la antigua suelta con la primera $B$ liberada. Queda el corte requerido y se mantiene la pareja pura. Si $m_J>\lfloor a/2\rfloor$, podemos abrir el $BB$ liberado incluso con pago de la antigua suelta. En efecto $U_J\le ap_J+z-1$ por (1). Se conserva el corte sin afectar el número de activaciones exigibles.

## 5. Parejas internas

Después de los pagos quedan $S_0=\binom a2-m_T-m_J$ disponibilidades de letras $A$. El auxiliar usa la única suya. El tramo de $J$ tiene $a-1-m_J$ disponibilidades que pueden quedar sueltas. En el de $T$ sobra a lo sumo una en cada una de sus $a-2$ filas. Si el sobrante total es $L_0$, basta
$$
 3L_0\le S_0+4
$$
para ofrecer $(S_0-L_0)/2\ge\lfloor S_0/3\rfloor$ parejas internas. Por $L_0\le2a-3-m_J$ y $m_T\le a-1$, basta $\binom a2\ge7a-14$, cierta desde $a=13$.

Elegimos exactamente $F$ parejas internas y $U_i$ parejas puras de cada color. Ya se pagaron las $Z$ mixtas y los $m_i$ pagos residuales. El empalme de entrada y la cuenta de [Todos los tipos, §2](TODOS_LOS_TIPOS.md) dan la serie y la pureza. $\square$

[Revisión independiente](REVISION_DESIGUAL_SIN_PERMANENTES.md). El §5 de la revisión da una variante para $a\ge10$. Al cotejarla se verifica que el número de filas que cambian de paridad coincide con el de pagos ordinarios y que al mover la capacidad $a-3$ se conserva la primera llegada en cada tramo. En particular $a=10,m_J=3$ da igualdad en la cota de esa variante. Para $m_J\le2$ siguen quedando al menos $a-2$ filas de $J$ al excluir una posible llegada de conversión.
