# Revisión de la pareja permanente impar cuando el lado par está agotado

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

Revisión independiente de [Impar permanente con lado par agotado](IMPAR_PERMANENTE_T_CERO.md), sin consultar código del autor.

## Ronda 1. Hipótesis y entrada

Probé los extremos $R_J=1$, $q_T=0$, $d=0$, $d=a-1$ y las dos asignaciones de colores. De $2(U_i+P_i)+Z\le ab_i$ y $R_T=0$ se sigue $U_T+m_T\le d$. La sustitución $R_J=2p+1$ da $U_J+m_J\le ap+d+\lfloor(a+\epsilon)/2\rfloor$. La cota de pares internos de $A$ implica $D\ge0$ y $F\le f$. Además $a=D+1+2(q_J+q_T)\ge D+3$. Esto excluye las combinaciones de $D$ con tamaños demasiado pequeños para los préstamos.

Con $J=C$, la letra pura de $C$ junto a $XX$ y la pareja contigua de $C$ proceden de [Entrada desigual](ENTRADA_DESIGUAL.md) porque $b_J-s\ge3$. Para $J=B$ se necesita que la suelta toque a la vez la pareja de $B$ y la mixta. Aquí se usa efectivamente el refuerzo [Triple desigual](TRIPLE_DESIGUAL.md). En particular $p=0$ no suprime esa pareja, que se elige como permanente. Con $q_T=0$ se omite la pareja exterior de $T$ y se mantiene el hueco para insertar el tramo. Con $q_T>0$ la pareja de $T$ que toca el tramo puede emplearse como permanente sin que los pagos del tramo usen esas mismas letras.

## Ronda 2. Conversión y cuenta de activaciones

En la regla general con $r$ se retiran $2(d-r)+2r+\epsilon=\Delta$ mixtas. El intervalo de uso tiene longitud $H=d+r+\epsilon$. Para $r=\min(n,a-1-d-\epsilon)$ se tiene $0\le r\le n\le d$, $H\le a-1$ y $H\ge\min(a-1,2n)$. Las $r$ filas de cada lado con una común ocupan a lo sumo $2r-1$ posiciones y se puede añadir la fila $H$. Al completar la lista de $2r+\epsilon$ filas $BXC$ solo se necesita que esta cifra no supere $H$, lo cual equivale a $r\le d$. Los pasos entre ambas palabras inferiores que sustituyen $XX$ son de orden maestro usando la orientación interna correspondiente. En la primera fila de cambio también se puede partir de $XX$ mediante $BXC$ si esta fila es obligatoria.

Cuando la conversión es directa, el corte tras $BB$ da avance $\beta-\gamma$ al ingresar por la derecha. Para el ingreso izquierdo hay que dejar un corte tras la primera $B$ y el avance es $\alpha-\gamma$. Si $B=T$ y la nueva letra es de un permanente de $T$, recuperar en la fila inicial una activación pura del mismo permanente es suficiente para abrir la pareja liberada. No se contaba entre los $d-m_T$ lugares. Si $J=C$ y la llegada pertenece a sus permanentes, el par que contiene la nueva capacidad puede situarse en $J_1J_2$. Si hay además otro permanente prestado se usan dos parejas distintas. Cuando $J=B$ la posible apertura necesita la unidad de margen que se verifica por casos.

Reconstruí (2) sin contar dos veces los mismos lugares. En las $a-w$ filas previas a ambas llegadas cabe $J_1J_2$. En las $w-v$ siguientes cabe $J_2J_3$ salvo si paga $J_3$. Si hay un pago de $J_3$ en $[1,v]$, se lo había descontado aunque no estaba en estas filas. Si quedan libres $J_2,J_3$ en la última fila, esa activación tampoco se había contado. Basta una unidad de mejora en cualquiera de las dos situaciones. Los $p$ pares no seleccionados y las $y$ parejas recién liberadas se ubican en letras disjuntas de ese triple. Al restar los $l$ usos de las recién liberadas se obtiene
$$
 ap+y-l+a-v-b+e=ap+d-m_J+a-v+P+c-r+e.
$$
Los pagos en $BXC$ no usan ninguna pareja de este inventario. En particular con $w+v=a$ y $w>v$ se tiene $a-v\ge h+1$. Para $\epsilon=1$ basta esa cifra y no hay paso directo. Para $\epsilon=0$ basta $h$ después de la posible apertura especial. Los $r$ pagos de $T$ en $BXC$ garantizan a su vez $d-m_T$ oportunidades.

## Ronda 3. Hasta dos capacidades

Con $D=0$ se tiene $E=F=0$ y el margen de las complementarias alcanza incluso para $a$ impar y $\epsilon=1$. Con $D=1$, $a=2h$ y $p_0=m_J$, la desigualdad $p_0+m_T+3f\le h$ controla todos los extremos. Si $p_0+2f=h$ obliga a $m_T=f=0$, mientras que si $p_0+2f=0$ obliga a $p_0=f=0$. Basta en cada caso la capacidad $h$ para la única demanda posible.

En el préstamo estricto la tercera capacidad es $h-p_0-2f\ge m_T$. La suma de las dos prestadas es $a+p_0+2f$ y $f$ cierres internos restan exactamente $2f$ pagos a esa suma. Si el préstamo se hace en el triple, el término $a-v+P$ es $h+p_0$. Si $p_0=0$ se tiene $f>0$, por lo cual se puede programar un $AA$ en la última fila y recuperar $J_2J_3$. La eventual apertura posterior de ese $AA$ sobrante no repone pagos.

Con $D=2$ la elección de [Dos ceros, §3](DOS_CEROS.md) da una capacidad por extremo y excesos cero, uno o dos en los permanentes. Para $a=2h+1$, $v=h+1$ solo es posible con $w=h+2$ y exceso dos. Si hay demanda en $J$ incluye la última fila y se recupera la unidad del descuento excesivo. Si no la hay, el $AA$ del permanente en la última fila deja ambas letras disponibles. Para $T=B$, cambiar una fila por la conversión cuando la llegada coincide con ella respeta los pagos dentro de $[1,d]$. Un tramo sin demanda se puede trasladar al extremo derecho para evitar esa obligación.

## Ronda 4. Tres capacidades, residuo menor inferior a la mitad

Se tiene $a=2h$ con $h\ge3$. Volví a cotejar los calendarios de [Cuatro capacidades, §4](CUATRO_CAPACIDADES.md) con el uso que se les da aquí. Al menos uno de los dos lados paga en la fila 1 o 2 cuando hay demanda en ambos, y se puede escoger una de esas dos filas común cuando $r>0$. En los casos ordinarios ambos incluyen la última. En los siguientes casos hay que conservar específicamente la segunda.

* Para $m=h$ y $2\le n<h$, la capacidad $h+1$ del mayor hace $AA$ con la de capacidad uno en la última fila. El pago de la fila 2 sigue disponible. Si el mayor es $T$, $H\ge h+1$ porque $d\ge h$ y $n\ge2$. Si es $J$, hay al menos $r$ cobros en $[1,H]$ por $H\ge2n$.
* Si $3h-E=3$, $m=a-2$ y $n=h-1\ge2$, se usa igualmente la capacidad uno en el último $AA$. La fila 2 es común y si el mayor es $T$ entonces $H=a-1$.
* Si $m\ge h$ y $n=1$, el menor paga en la fila 2 y la capacidad 2 se empareja con la de capacidad uno en la última. El mayor también paga en 2. Basta $H\ge2$, aun si solo hay una fila de disponibilidad ordinaria en $[1,d]$.
* Para $h=3,m=n=2$ el único permanente recibe $5,1$, el lado $T$ la capacidad 3 y el de $J$ las otras dos. Hay intersección en 2 y $H\ge4$. En la conversión directa con dos tramos activos, $d=5$ es una llegada permanente.

En las ramas sin préstamo, $w+v\le2h+2$ y $w>v$ implican $v\le h$. Si $v=h$ solo hace falta recuperar una unidad para la apertura especial de una conversión directa. En ese supuesto $r=0$, por lo que los pagos de $J$ pueden usar $J_3$ sin consumir la reserva de filas $BXC$. Un pago en 1 o 2 es un pago en $[1,v]$. Si $m_J=0$, el permanente tiene suma mayor que $a$. Con exceso uno se omite precisamente el pago a $J_2$. Con exceso dos se hace $AA$. En ambos quedan libres $J_2,J_3$ en la última fila.

En el préstamo estricto $m<2n$, $m<h$, el residuo $P=m_J$ cumple $P+2f<a$. Por tanto $2h-f>P+f$ y los dos complementos dan las $f$ parejas internas. Si $P+f\ne h$ queda $a-v+P=2h-f\ge h+1$. Para $P+f=h$ y $f\ge2$ el préstamo corregido tiene $v=h+1$ y suma $a+P+2$. El $AA$ final de ese permanente deja disponible $J_2J_3$ y da $a-v+P+1=h+P\ge h+1$. Si el par distinguido debe ser otro por la posición de la llegada, recibe capacidades complementarias y no se necesita esta recuperación adicional. El borde $f=1,P+f=h$ fuerza $h=3,m=n=2$.

## Ronda 5. Tres capacidades, ambos residuos grandes

Si $n\ge h$ y $d\ge m$, verifiqué la aplicación de [Tres ceros](TRES_CEROS.md). Las dos letras que van dentro de la pareja liberada ocupan ese lugar a partir de la llegada de $h$. El descuento de todas sus últimas $h$ filas es admisible porque $h\le n$. En particular no se está contando una oportunidad pura en una fila en que las dos letras insertadas se emparejan entre sí. El contacto con el triple no cambia, pues $J_3$ no se usa para cobrar. Si la llegada interior coincide con la conversión directa, $d=h$ y por tanto $m=n=h$. El desempate convierte esa llegada en interior a $CC$ y conserva el corte tras $BB$. La llegada exterior por la izquierda puede usar el pago de $B$ en esa misma fila.

En $n\le d<m$, el residuo mayor es necesariamente el de $J$. Las dos letras del tramo de $J$ con capacidades $V,U$ satisfacen $U\le d$, $V+U=3h-n$ y $f<U$. Si $n>h$ se tiene $3f\le 2h-n=U$. Si $n=h$, $U=h-1$ y $3f\le h$. Se pueden hacer los $f$ cierres internos en las primeras filas cronológicas comunes sin ocupar la última. Las oportunidades de cobro de $J$ suman $V+U-2f\ge m$. Se puede imponer al menos un pago en la liberada en la última fila y se conserva el pago de $T$ en ella. Si $\epsilon=0$, $r=1$ y $d+1\le a-1$, las dos filas $BXC$ en $d+1$ y 1 evitan la caída directa y dan $c\ge1$. Si $\epsilon=1$ se usa solo la intermedia en $d+1$ y no se pierde ninguna oportunidad por reducir las filas $BBCC$.

## Ronda 6. Cuatro y cinco capacidades

Para $D=4$ el menor puede pagar sus $n$ veces en $[1,H]$ por la cuenta de las filas impares truncadas de Cuatro capacidades, §6. La cota $H\ge\min(a-1,2n)$ es la que se necesita, incluso en la rama que modifica la segunda capacidad baja. Los pagos del mayor usan la suelta temprana si son de $J$ y, si son de $T$, caben en $[1,H]$ por $m_T\le d$. La elección de la última fila común y la elección de la primera llegada para el salto directo no se exigen simultáneamente. Si $n=0$ se puede llevar la terna sin demanda a la cola.

En $D=5$ verifiqué las condiciones de [Cinco finales](CINCO_FINALES.md) para los tramos ordinarios. La única obligación temporal adicional es incluir la fila $d$ si en el tramo de $T=B$ entra una letra en la conversión directa. La sustitución de una de las filas $[1,m_T]$ por $d>m_T$, cuando se necesita, es la admitida en ese calendario. Como $m_T\le d$ no se pierde el acceso tardío.

En la rama con auxiliar, aun si $m_T=m$, se cumple
$$
 3(m+2f)\le10h+m-2n\le9h,
$$
pues $2n-m\ge h+3$. También $n+f\ge2h+1$, $2\le f<h$. Así, con $H_0=2h-f$, se tiene $h<H_0<n$ y $m_T-h\le H_0-f$. Todas las llegadas auxiliares son posteriores a la conversión porque $d\ge m_T>H_0$. Su posición junto a la letra interior de la pareja de $T$ es accesible sin cambiar órdenes. El coste de descartar todas las últimas $H_0$ activaciones puras de $T$ es menor que el permitido por $m_T$. La rama mencionada de $h=3,m=n=5$ es innecesaria aquí, dado que $a\ge D+3$ para $q_J>0$. Sus cuentas también son correctas.

## Ronda 7. Seis o más, dobles máximos y cierre

Para los repartos de [Seis finales](SEIS_FINALES.md) y [Dos tramos finales](DOS_TRAMOS_FINALES.md) se satisfacen $a-1-D$ par, $D\le a-1$ y $n\le a-2$ en la rama ordinaria. Solo se usa un extremo por fila y tramo. El extremo de $J_3$ está disponible siempre, y el de $T$ durante las últimas $d$ filas, suficientes por (1). Los resultados citados admiten que el pago forzado del lado $T=B$ coincida con la fila $d$ cuando sea necesario, sin disminuir la oferta requerida de parejas internas.

Para $m=n=a-1$ y $D=4$ o $D\ge6$, $m_T\le d<a$ y $\Delta\le2a-2$ implican $d=a-1,\epsilon=0$. Las $k=D-4$ capacidades centrales están entre 3 y $a-3$, sin duplicar las cuatro exteriores. Si $k=2l$, su oferta de internas es $l(a-1)/2$, que alcanza $\lfloor(ka/2+2)/3\rfloor$ por $l(a-3)\ge4$ para $l\ge1$. Si $k=2l+1\ge3$ es $la/2$. Para $l=1$ alcanza por redondeo y para $l\ge2$ basta $(l-1)a\ge4$. Con $k=0$ no hay demanda interna. El auxiliar de la última fila puede ir entre ambas parejas liberadas y usar la segunda letra de $T$, pues la conversión ya ocurrió y $U_T=0$. En $J=B$ queda el margen para abrir una pareja aun cuando la primera llegada pague con $J_3$.

En todas las ramas las elecciones de activaciones cumplen las cuentas de manera simultánea. La omisión de pagos en un permanente que se usó para liberar $J_2$ se mantiene al abrir un $AA$ sobrante. Abrir un cierre puro no suprime el corte que sirvió en una conversión. La identidad de la serie y la pureza dependen de las mismas filas virtuales de las referencias del borrador.

**Dictamen.** No encontré una laguna en las nueve secciones bajo las hipótesis $q_J>0$, $R_J\ge1$, $R_T=0$, $2\le s\le\min(b,c)$ y $0\le\Delta\le2a-2$. El argumento del contacto simultáneo usa específicamente el nuevo lema de Triple desigual para $J=B$. Esta revisión no extiende el resultado a $R_J=-1$ ni a $q_J=0$.
