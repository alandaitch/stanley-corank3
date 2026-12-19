# Dos paridades inferiores sin permanentes, de tres a doce puntos en la clase superior

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado y reducción

Adoptamos los tres pesos y las hipótesis sobre rectas de [Desigual sin permanentes](DESIGUAL_SIN_PERMANENTES.md). Las clases inferiores tienen tamaños de distinta paridad.

**Proposición asistida por cómputo.** Si $3\le a\le12$ y $P_B,P_C<a$, el vector $h$ del dual de la expansión es una O-sucesión pura.

Para $Z=0$ sirve [Mixtas constantes](MIXTAS_CONSTANTES.md). Con $Z>0$ usamos el equilibrio de [Pares inferiores, §2](TRES_COLORES_PARES_INFERIORES.md) y las cuentas de [Desigual sin permanentes, §1](DESIGUAL_SIN_PERMANENTES.md). Llamamos $s$ al máximo de mixtas por fila y $x,y,z$ a las cantidades de filas de los niveles I, II, III, con $s,s-1,s-2$ mixtas respectivamente. Tenemos $x>0$, $x+y+z=a$. El color $T$ tiene $b_T-s$ par y el color $J$ lo tiene impar. Ponemos
$$
 m=P_T,\qquad n=P_J,\qquad p_i=\lfloor(b_i-s)/2\rfloor .
$$
Aquí $m,n$ no se ordenan por magnitud. Se tiene
$$
 0\le m,n\le a-1,\qquad 3F\le\binom a2-m-n .
$$
Los recuentos puros y de pares de clases distintas dan
$$
\begin{aligned}
 U_T &\le ap_T+z, & U_T+m&\le ap_T+z+\lfloor y/2\rfloor,\\
 U_J &\le ap_J+y+z, & U_J+n&\le ap_J+y+z+\lfloor(x+z)/2\rfloor .
\end{aligned}
$$

Usamos el primer núcleo de [Entrada desigual](ENTRADA_DESIGUAL.md). En la pila virtual las letras $A$ se insertan en dos tramos, con la palabra
$$
 BB\mid W_T\mid XX\,C\mid W_J\qquad(T=B),\qquad
 W_J\mid B\,XX\mid W_T\mid CC\qquad(T=C),
$$
donde $X=[BC]$. Se omite la pareja exterior de $T$ si no existe y se deja una sola $X$ para $s=1$. En este último caso no hay nivel III. Las otras mixtas permanecen fuera del núcleo. Las inserciones se hacen en un orden fijo dentro de cada tramo, omitiendo las letras ausentes.

## 2. Calendarios ordinarios

Numeramos desde el final. La capacidad $w$ identifica a la letra $A$ presente en las filas $1,\ldots,w$. Los niveles I, II, III aparecen en ese orden cronológico, de modo que las filas de nivel II tienen índices $z+1,\ldots,z+y$. En II usamos $B,X,C$ y en III $B,B,C,C$. Para $s=1$ en II se usa $B,C$. Si se pasa de un nivel a otro contiguo rige el orden maestro cambiando la orientación interna de la mixta cerrada, como en [Desigual sin permanentes, §2](DESIGUAL_SIN_PERMANENTES.md).

Los pagos ordinarios de cada color se hacen a lo sumo una vez por fila en su propio tramo. Se quita una de las letras exteriores presentes. Las restantes siguen consecutivas y si quedan $k$ letras aportan $\lfloor k/2\rfloor$ posibles cierres internos. Cada pago cuesta a lo sumo una pareja pura del propio color. Para $T$ no cuesta nada usar la letra liberada en II. Para $J$ no cuesta nada usar la suelta en I o III, pues en III quedan dos letras consecutivas del mismo color. Basta pedir que los pagos sin coste alcancen respectivamente
$$
 g_T=\min(m,\lfloor y/2\rfloor),\qquad
 g_J=\min(n,\lfloor(x+z)/2\rfloor).
$$
En efecto, al restar los pagos restantes de las dos capacidades puras se conservan los cupos requeridos por las cotas de §1.

Si $m\le z+\lfloor y/2\rfloor$ exigimos que los pagos ordinarios de $T$ ocurran solo en II o III. En caso contrario sabemos que $p_T\ge1$ y permitimos usar la pareja exterior en I. En II y III siempre podemos cobrar sobre la letra liberada, en el extremo interior del tramo. Los pagos de $J$ usan en cualquier fila la suelta contigua.

**Auxiliar.** Si $a\ge4$ y $m=a-1$, reservamos la capacidad 1 para un pago adicional de $T$ en la última fila. El tramo ordinario paga $m-1$ veces y sigue obligado a dar al menos $g_T$ pagos sin coste. Si se cuenta con la pareja exterior, el auxiliar cobra por su lado exterior, sin impedir el cobro ordinario por el otro lado o sobre la letra liberada. Cuando $m\le z+\lfloor y/2\rfloor$ en este caso, forzosamente $x=1,y=0,z=a-1$. Entonces el auxiliar entra en la última fila entre las dos parejas liberadas y cobra con la letra interior de $T$, mientras el tramo usa la exterior. Es un ingreso posterior a la conversión. En los demás calendarios no se reserva ninguna capacidad.

**Conversión directa.** Si $y=0,z>0$, la fila $z$ recibe directamente $BBCC$ en lugar de $XX$. Si el ingreso es por la derecha del bloque, se conserva el corte tras $BB$ con avance $\beta-\gamma$. Si es por la izquierda se exige el corte tras la primera $B$ liberada, con avance $\alpha-\gamma$.

- Para $B=T$ y un ingreso por la izquierda, incluso el de un auxiliar exterior, exigimos un pago del tramo ordinario en esa fila. Se cobra con la primera $B$ liberada.
- Para $B=J$ y un ingreso por la izquierda, si $n\le\lfloor a/2\rfloor$ prohibimos pagar en $W_J$ en esa fila. Se cierra la antigua suelta con la primera $B$ liberada y queda el corte necesario. Si $n>\lfloor a/2\rfloor$ se permite cobrar con la antigua suelta y dejar las dos $B$ liberadas sin emparejar. Los pagos de $J$ están todos en I o III. La posible pérdida de una pareja pura en la conversión está cubierta porque $U_J\le ap_J+z-1$.

El resto de los cortes se comprueba por la regla de orden maestro fuera del bloque de masa conservada. En particular, los extremos de ese bloque pueden caer dentro de una nueva pareja y admiten el ajuste habitual.

## 3. Dos casos a mano para tres puntos

En ambos $a=3,x=2,m=2,n=1$. Se tiene $F=0$ y $p_T\ge1$.

**Si $y=1,z=0$**, usamos los niveles I, II, I en ese orden. La capacidad 2 entra en $W_T$. Paga primero en la letra liberada y después en la pareja exterior. La capacidad 1 entra en $W_J$ y paga sobre la suelta del último nivel I. Se conserva así en II la posibilidad de una pareja pura adicional de $J$. Las transiciones de I a II y de II a I se comprueban en el mismo orden de letras, $B,C,B,C$ con dos mixtas y $B,C$ con una. La vuelta a I cambia los cierres sin permutar letras.

**Si $y=0,z=1$ y $J=B$**, reflejamos toda la entrada de modo que el núcleo sea $CC\,XX\,B$. La capacidad 2 se inserta al exterior de $CC$, por la izquierda. Cobra las dos veces sobre esa pareja. La de capacidad 1 se inserta a la derecha de la $B$ suelta en la última fila y paga con ella. En la conversión directa el ingreso es por la derecha y la pareja $BB$ liberada se puede conservar entera. También queda disponible el nuevo $CC$. Se perdieron dos activaciones exteriores de $C$ y ninguna de $B$, lo permitido por §1.

Estas correcciones evitan dos obstrucciones a un calendario más rígido. En la primera, la única fila de nivel I con letra superior tendría que pagar los dos colores si se mantuviera el orden I, I, II con un pago de cada lado por fila. En la segunda, en la orientación original y con la primera capacidad ocupada por $T$, el único pago de $J$ caería justamente en el ingreso izquierdo de la conversión, prohibido en §2.

## 4. Comprobación finita y cierre

El programa [control_desigual_doce.py](control_desigual_doce.py) recorre todos los parámetros de §1 con $x+y+z=a$, $x>0$, $y,z\ge0$, $0\le m,n<a$ y $m+n\le\binom a2$. Prueba las dos elecciones de $B$ cuando hay conversión directa. En los demás casos las restricciones numéricas son idénticas para ambas elecciones y basta una. La lista contiene incluso datos que no proceden de un matroide. No se recorre ningún sistema de ternas.

Salvo los dos casos de §3, se prueba una bipartición tras otra de las capacidades que no son auxiliares. El bit $w-1$ denota la capacidad $w$. El número de letras presentes en la fila $j$ se obtiene contando los bits de capacidades al menos $j$. En cada tramo se descartan las filas prohibidas o sin letras, se incluye el pago obligatorio si existe y se eligen los pagos sin coste necesarios antes de completar la demanda. Se da prioridad a filas de tamaño impar para conservar las parejas internas. Basta el éxito de esta regla, sin usar ninguna hipótesis de optimalidad.

El programa controla la cantidad exacta de pagos elegidos, las filas permitidas y los mínimos sin coste. Luego cuenta directamente las parejas internas disponibles tras restar los pagos de cada fila. Acepta solo si se alcanzan al menos $\lfloor(\binom a2-m-n)/3\rfloor$. Se puede ejecutar con Python 3.10 o posterior, sin bibliotecas externas.

| $a$ | Calendarios ordinarios | Casos a mano |
|---|---:|---:|
| 3 | 62 | 2 |
| 4 | 208 | 0 |
| 5 | 475 | 0 |
| 6 | 936 | 0 |
| 7 | 1 666 | 0 |
| 8 | 2 752 | 0 |
| 9 | 4 293 | 0 |
| 10 | 6 400 | 0 |
| 11 | 9 196 | 0 |
| 12 | 12 816 | 0 |
| Total | 38 804 | 2 |

El [registro](control_desigual_doce.log) da además una columna por cada corrección manual. Se eligen exactamente $F$ parejas internas y $U_i$ parejas puras entre las disponibles. Abrir las sobrantes mantiene los cortes requeridos. La cantidad de mixtas es $as-y-2z$ incluso en el orden excepcional. El argumento de la pila virtual y la pureza se aplican como en Desigual sin permanentes. $\square$

[Revisión independiente](REVISION_DESIGUAL_DOCE.md), con una segunda implementación y su registro.

**Resultado conjunto.** Para tres clases de pesos enteros positivos $\alpha\ge\beta\ge\gamma$, rectas arbitrarias en $C$ y las demás de tamaño hasta tres, basta que $P_B,P_C<a$. No se imponen paridades ni tamaños mínimos. Para igual paridad vale [el resultado anterior](TRES_PESOS_IGUAL_PARIDAD.md). Para paridades distintas, con $a=1$ se aplica [Dos primeras, §1](DOS_PRIMERAS.md) a la única fila y con $a=2$ se usa [Dos arriba](DOS_ARRIBA.md). De 3 a 12 se usa esta nota. Desde 13 vale [Sin permanentes](DESIGUAL_SIN_PERMANENTES.md).
