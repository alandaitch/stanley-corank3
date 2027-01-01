# Tres pesos y dos clases inferiores de igual paridad

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Tomamos el matroide simple de rango tres, sus clases $A,B,C$ de tamaños positivos $a,b,c$, sus pesos enteros $\alpha\ge\beta\ge\gamma>0$ y las cuentas $Z,U_i,P_i,F$ de [Mixtas constantes](MIXTAS_CONSTANTES.md). Se permiten rectas de tamaño arbitrario dentro de $C$. Las demás tienen hasta tres puntos. Ponemos
$$
 P_i=aq_i+m_i,\quad 0\le m_i<a,\qquad
 D=a-1-2(q_B+q_C).
$$

**Teorema.** Si $b\equiv c\bmod 2$ y $D\ge5$, el vector $h$ del dual de la expansión es una O-sucesión pura. Se permiten todas las frecuencias compatibles con estas dos condiciones.

No hay exigencia sobre $Z=\#ABC$. Por ejemplo, para $a\ge6$ sirven $P_B,P_C<a$ simultáneamente, aunque su suma supere $a$ y haya ternas internas de $A$. [Un pago por fila](UN_PAGO_POR_FILA.md) trataba ciertas sumas menores que $a$ sin la condición de paridad. [Dos primeras](DOS_PRIMERAS.md) admite $a$ suficientemente grande, sin controlar su umbral. Aquí se dan construcciones explícitas.

Suponemos $Z>0$, pues en caso contrario basta [Mixtas constantes](MIXTAS_CONSTANTES.md) con $s=0$, usando $U_i\le a\lfloor b_i/2\rfloor$ por los emparejamientos de los centros. Elegimos $s$ mínimo con
$$
 as\ge Z,\qquad s\equiv b\equiv c\bmod 2 .
$$
Se tiene $1\le s\le\min(b,c)$ pues $Z\le a\min(b,c)$. Escribimos
$$
 \Delta=as-Z<2a,\qquad R_i=b_i-s-2q_i,\qquad b_B=b,\quad b_C=c .
$$
Por los recuentos de pares $2U_i+2P_i+Z\le ab_i$ y $P_B+P_C+3F\le\binom a2$,
$$
 U_i+m_i\le aR_i/2+\lfloor\Delta/2\rfloor,\qquad
 F\le f=\left\lfloor\frac{Da/2-m_B-m_C}{3}\right\rfloor. \tag{1}
$$
En particular $R_i$ es par no negativo.

## 2. La palabra de entrada y los tramos

Usamos las filas virtuales de [Todos los tipos, §2](TODOS_LOS_TIPOS.md). Numeramos las $a$ filas de $A$ desde el final. La letra $A$ de capacidad $w$ está en las filas $1,\ldots,w$. Las capacidades son $1,\ldots,a-1$. La fila $a$ recibe de $B$ la disposición de [Dos lados](DOS_LADOS.md) con la subpalabra
$$
 L\, X^{\min(2,s)}\, S,\qquad L=[BB],\quad S=[CC],\quad X=[BC].
$$
Se omite la pareja pura de un lado cuando $b_i=s$. Hay $s$ mixtas en total. Se pueden abrir las parejas puras a voluntad. La única excepción de entrada será $\Delta=2a-1$, en §5.

Reservamos $q_i$ parejas puras de cada color para los pagos permanentes. Cada una recibe dos capacidades complementarias en orden $i,A,A,i$, emparejando las $A$ desde su llegada con las letras de los extremos respectivos. Son $a$ pagos por pareja. No contamos sus activaciones puras, salvo cuando se indique lo contrario. Quedan $R_i$ letras puras de cada color. Si $R_i\ge2$ dejamos normalmente entre ellas la pareja que toca las mixtas.

Colocamos dos tramos de letras $A$ entre las mixtas distinguidas y sus parejas puras exteriores, aun si alguna de estas últimas falta. Desde el extremo de cada tramo que mira hacia fuera se paga con la pareja exterior si está disponible. Desde el que mira hacia dentro se paga con las letras que liberaremos de las mixtas. Se usa a lo sumo un extremo del tramo por fila. El resto de sus letras sigue consecutivo y ofrece todas las parejas $AA$ que quepan.

Los calendarios de [cinco](CINCO_FINALES.md), [seis](SEIS_FINALES.md) y [siete o más](DOS_TRAMOS_FINALES.md) capacidades eligen las $D$ capacidades de los tramos y los eventuales auxiliares, dejando los pares complementarios para los permanentes. Ofrecen $m_i$ pagos por color y al menos $f$ parejas internas. Si un lado tiene demanda cero se puede dejar vacío, y si ambas son cero ponemos el tramo completo a la derecha. Las excepciones con un auxiliar se explicitan a continuación. En cada tramo se mantiene un orden fijo de letras, omitiendo las ausentes.

Entre filas de $A$ se aplica la regla de orden maestro de [Mixtas constantes, §2](MIXTAS_CONSTANTES.md). Si solo se inserta una letra, cada corte viejo se traslada en cero o $\alpha$. Si cae dentro de una pareja nueva se toma su final o su principio, respectivamente. Así la diferencia queda en $[0,\alpha]$. Se permite cambiar la orientación interna de un bloque cerrado al comprobar el paso siguiente.

## 3. Una sola mixta distinguida

Si $s=1$, ponemos $d=\Delta=a-Z<a$. Abrimos $X$ en $B,C$ en las últimas $d$ filas. Se cumple el orden maestro. Escribimos
$$
 G_i=\max(0,U_i+m_i-aR_i/2)\le\lfloor d/2\rfloor,\qquad
 g_i=\min(m_i,G_i).
$$
Pedimos $g_i$ pagos sobre la letra liberada, sin coste en parejas puras. Los demás usan la pareja exterior y cuestan a lo sumo uno cada uno. Si $R_i=0$ se tiene $g_i=m_i$. La elección es posible por [Dos tramos](DOS_TRAMOS.md) para $D\ge6$ o [Cinco finales](CINCO_FINALES.md) para $D=5$. El posible auxiliar exterior usa la otra mitad de la pareja exterior. El color con auxiliar tiene $m_i\ge a/2$, luego $R_i\ge2$. La cuenta basta si $G_i\le m_i$.

Si $G_i>m_i$, entonces $U_i>aR_i/2$. Por $U_i\le a\lfloor b_i/2\rfloor$ se tiene $q_i>0$. No hay auxiliar de ese color y todos sus pagos residuales son tardíos. Dedicamos a una pareja permanente junto al tramo dos capacidades $w>v$ complementarias. Desde fuera hacia dentro el orden es
$$
 A_v,\ i_1,\ i_2,\ A_w,\ W_i,\ i_3 ,
$$
donde $W_i$ es el tramo e $i_3$ la letra de la mixta. Se usan los pagos habituales de $A_v,A_w$ con $i_1,i_2$ desde sus llegadas, y los residuales de $W_i$ con $i_3$, salvo el cambio siguiente.

En cada fila con $i_3$ liberada, $A_w$ presente, $A_v$ ausente y sin pago residual, pagamos con $i_3$ usando la última letra del tramo aumentado $A_w W_i$. Quedan tantas letras seguidas para los $AA$ como antes. Podemos activar $i_1i_2$ ahí y también en las $v$ filas anteriores a la entrada de $A_w$. Son al menos
$$
 v+\max(0,\min(w,d)-v)-m_i\ge\lfloor d/2\rfloor-m_i
$$
lugares puros adicionales. Alcanzan por (1). El cambio funciona aun con $W_i$ vacío y se puede hacer a los dos lados a la vez.

## 4. Dos mixtas distinguidas

Supongamos ahora $s\ge2$ y $\Delta=2d+\epsilon\le2a-2$, con $\epsilon=0,1$. Reemplazamos $XX$ por $B,B,C,C$ en las últimas $d$ filas. Si $\epsilon=1$, en la fila inmediatamente anterior usamos $B,X,C$. El total de parejas $BC$ es $Z$. Para el paso $XX$ a $B,X,C$ usamos el orden $B,C,B,C$. Para el siguiente, $B,B,C,C$. No contamos las letras exteriores del paso intermedio para pagos ni parejas puras.

La oferta inicial de parejas puras fuera de los permanentes es ahora $aR_i/2+d$. Cada pago residual usa una de sus dos letras y cuesta a lo sumo una activación. En el caso ordinario asignamos $\min(d,m_i)$ pagos en las últimas $d$ filas sobre la pareja recién liberada. Los demás, todos anteriores, los hacemos sobre la exterior. Para $R_i=0$ se tiene $m_i\le d$. Si $D=5$ valen las mismas reglas para los tramos ordinarios, sustituyendo $m_i$ por la demanda del tramo cuando hay auxiliar, salvo el ajuste de la fila $h$ con llegada auxiliar de $B$ en la conversión directa que se precisa abajo.

**La conversión directa.** Si $\epsilon=0$ y $d>0$, el único corte especial es el de en medio de $XX$. Todos los demás se conservan como en el orden maestro, pues la masa total del bloque no cambia. Si la llegada es por la derecha, el corte tras $BB$ tiene avance $\beta-\gamma$. Si es por la izquierda usamos el corte tras la primera $B$, con avance $\alpha-\gamma$. En este caso necesitamos que la pareja $BB$ liberada esté abierta.

- Si entra una letra en el tramo $B$, se exige el pago sobre esa pareja en la fila $d$. Lo permiten los calendarios. Si $m_B=0$ no hay llegada en ese tramo.
- Si entra una capacidad permanente de $B$ se puede abrir el $BB$ aun sin pago. Recuperamos una pareja pura en la fila inicial de ese permanente, sin ninguna $A$ presente.
- Si la capacidad $d$ pertenece a un permanente de $C$, ponemos ese permanente inmediatamente a la derecha del tramo $C$, en el lugar de $S$. Usamos el orden $C_1,A_d,A_{a-d},C_2$ desde el tramo hacia fuera. Antes de la conversión, $C_1$ puede atender cualquier pago temprano del tramo. Desde la conversión todos los pagos ordinarios del tramo $C$ usan la pareja liberada. Así la llegada es por la derecha. No hemos contado parejas puras de ese permanente. Si había un auxiliar exterior de $C$ lo movemos a una de las parejas de $C$ no elegidas para permanentes. Hay una pues ese auxiliar exige $R_C\ge2$. No llega en la fila de conversión.

**Auxiliar para $D=5$.** Usamos [Cinco finales, §3](CINCO_FINALES.md). Con $R_i\ge2$ se paga desde el exterior de la pareja temprana, salvo el traslado ya explicado. En la conversión directa con llegada auxiliar del lado de $B$ puede ser necesario abrir $BB$ sin cobrar. Se compensa pagando ambos extremos de la pareja temprana en la fila $h=a/2$, según ese lema. Con $R_i=0$ la llegada del auxiliar es posterior a la conversión. La letra interior de la pareja liberada atiende todos sus pagos sin afectar la otra pareja.

**Dos máximos para $D\ge6$.** Si $m_B=m_C=a-1$, damos al tramo $C$ la capacidad $a-1$ y las centrales de [Dos tramos finales, §6](DOS_TRAMOS_FINALES.md). El tramo $B$ recibe $a-2$. Cada tramo paga desde la primera llegada, usando la pareja liberada durante las últimas $d$ filas en que esté presente. Si $d\le a-2$, ambos $R_i$ son positivos y la capacidad uno paga como auxiliar al exterior del $BB$ temprano en la última fila. Si $d=1$ el pago del tramo $B$ abre el $BB$ liberado en esa fila. Si $d=a-1$, la primera llegada es del lado $C$ y se inserta la capacidad uno en la última fila entre las parejas liberadas, para cobrar con la segunda $B$. Hay dos pagos simultáneos sobre $BB$ y el recuento de pérdidas sigue siendo válido. La capacidad dos puede quedar a la derecha del todo.

## 5. La última unidad de déficit

Si $\Delta=2a-1$, ponemos $d=a-1$ y entramos con $s-2$ parejas mixtas usando [Dos arriba](DOS_ARRIBA.md) y su [revisión, ronda 2](REVISION_DOS_ARRIBA.md). Las cantidades puras son pares y positivas. Elegimos dos parejas contiguas $BB,CC$, reflejando toda la entrada si es necesario. Reservamos esos lugares para la liberación. En la última fila cerramos las dos letras centrales en $X$, dejando las dos exteriores para pagos. Así el total es $a(s-2)+1=Z$. Los tramos van al exterior de esas parejas y todas las llegadas respetan el orden maestro.

Aun sin contar parejas puras en esos dos lugares en la última fila hay $d$ oportunidades de cada color. Los pagos ordinarios se hacen sobre sus letras exteriores y cada uno cuesta a lo sumo una activación. Si $D=5$ y hay auxiliar con $R_i\ge2$, se elige cualquier pareja pura no permanente del color fuera de los lugares reservados para la liberación. Con $R_i=0$ se coloca el auxiliar de [Cinco finales, §3](CINCO_FINALES.md) **entre las dos letras del propio color**, junto a la letra que mira hacia el centro. Los pagos se hacen antes de la última fila, en que las dos letras del auxiliar se emparejan entre sí. No se interrumpe el cierre de $X$. Desde la llegada auxiliar se descartan todas las activaciones puras en ese lugar, como permite la cuenta de ese lema.

Con dos máximos y $D\ge6$ se conserva el reparto de §4 salvo que se usa la capacidad dos como auxiliar entre las dos $B$. Cobra con la segunda $B$ en la penúltima fila y queda suelta en la última. En ambas filas la primera $B$ está dedicada al tramo de su color. La capacidad uno va a la cola.

## 6. Cierre

Se eligen exactamente los $U_i$ y $F$ cierres entre los disponibles, abriendo los demás. Los pagos $P_i$ y $Z$ ya son exactos. Las aperturas conservan las reglas de cada paso, incluido el corte especial. La identidad para los seis tipos y el pegado con las clases inferiores siguen de [Mixtas constantes](MIXTAS_CONSTANTES.md) y [Extremos](EXTREMOS_TIPOS.md). $\square$

[Primera revisión](REVISION_PARIDAD_INFERIOR.md) y [segunda revisión](REVISION_PARIDAD_INFERIOR_B.md), ambas independientes del autor del ensamble. Se explicitó la excepción en la fila $h$ para un auxiliar del lado de $B$. Los calendarios tienen sus propias revisiones.
