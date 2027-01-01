# Segunda revisión del permanente impar sin pareja libre en el color par

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Ronda 1.** Revisé el argumento en papel sin consultar programas del autor ni otra revisión de la nota. Busqué fallos en la ubicación de los pagos, en los préstamos y en el caso de una conversión directa sin parejas puras sobrantes. No encontré objeciones pendientes.

## 1. Hipótesis y espacios de las filas

El recuento de pares entre clases da $U_i+m_i\le\lfloor(aR_i+\Delta)/2\rfloor$. Sustituyendo $R_T=0$ y $R_J=2p+1$ salen las dos primeras cotas de (1). La cuenta de pares internos de $A$ da $E+3F\le Da/2$, luego $D\ge0$. Como $q_J\ge1$, se cumple $a\ge D+3$. En especial hay al menos tres letras puras de $J$ además de las mixtas de la primera fila. Entrada desigual y Triple desigual ubican la suelta con sus dos contactos. Cuando $q_T=0$ no hay extremo temprano de $T$, pero tampoco lo requiere el argumento.

La transformación $XX$ a $BXC$ puede usar las letras en orden $B,C,B,C$. La mixta central admite reorientación y permite pasar en ambos sentidos entre $BXC$ y $BBCC$ sobre $B,B,C,C$. Con $r$ elegido por §3 se cumplen $0\le r\le n\le d$ y $d+r+\epsilon\le a-1$. La regla de la fila común pide a lo sumo $2r$ filas determinadas para $BXC$ incluyendo la primera del descenso. Si $r=0$ y $\epsilon=1$ basta esta última. Si hay dos tramos activos con la segunda regla, $z=0$ exige $d=a-1$. Cuando se usa la primera regla sí puede darse una conversión directa más tarde.

En el cambio directo, el corte interno especial tiene avance $\beta-\gamma$ al ingresar por la derecha y $\alpha-\gamma$ al ingresar por la izquierda con corte tras la primera $B$. En $T=B$ el pago sobre esa letra basta. Si entra un permanente de $T$ por la izquierda, la apertura del $BB$ se puede compensar en la fila inicial, pues no se había atribuido a ese permanente ninguna pareja pura. Si $J=C$ se puede poner en el triple el permanente que contiene la capacidad $d$. En los casos con préstamo se fija primero la ubicación de ese permanente. Si el préstamo de $J$ es otro, hay otra pareja para él. El análisis de los dos tamaños del triple se necesita precisamente porque no se puede contar siempre con colocar allí un par complementario. Para $J=B$ se puede abrir el lugar liberado aunque no cobre, gracias al margen que se comprueba abajo.

## 2. Lugar distinguido en el lado impar

Con letras $J_1,A_w,A_v,J_2,J_3$ y $w>v$, antes de las llegadas quedan $a-w$ ocasiones de $J_1J_2$. En $(v,w]$ hay $w-v$ de $J_2J_3$, salvo pagos sobre $J_3$. Un pago de este último tipo en $[1,v]$ no elimina ninguna de las $a-v$ ocasiones, aunque se lo haya restado con los demás. Así se puede sumar una unidad $e$ si existe tal pago. También se puede sumar una unidad si en la última fila quedan $J_2,J_3$ libres. Esta fila no estaba en las dos ventanas anteriores. Para hacer simultáneamente un $AA$ allí, las dos letras superiores son contiguas, y las dos inferiores $J_2,J_3$ también.

Con las cantidades $b,c,l,P$ que aquí abrevian $b_0,c_0,l_0,P$ de la nota, la oferta inferior es
$$
 ap+d-r-l+a-v-b+e=ap+d-m_J+(a-v+P+c-r+e).
$$
Aquí los cobros sobre la letra liberada en $BXC$ no cuestan pareja pura. Los de $BBCC$ cuestan como máximo una. Cuando $c\ge r$, una garantía de $a-v+P+e\ge h+1$ basta siempre. En efecto, con $\epsilon=1$ no hay apertura especial y $\lfloor(a+1)/2\rfloor\le h+1$. En el paso directo $\epsilon=0$ el fondo exigido es $h$ y queda una unidad para abrir. Si $a$ es par sin paso directo, basta ya $h$. Un par complementario distinto da $a-v=w\ge h+1$.

Del lado de $T$ se cuentan $d-r$ oportunidades de las liberadas antes de los pagos. En las ramas que usan $r>0$, al menos $r$ pagos de $T$ van a $BXC$. Quedan $d-m_T$ oportunidades. Cuando se coloca una letra entre las dos $T$ liberadas, el texto descuenta por separado todas las filas con esa separación.

## 3. Préstamos y sumas no complementarias

**Una capacidad.** En el préstamo a $J$, $w=h+P+2f$ y $v=h$. Los $f$ cierres internos restan $2f$ a la suma y dan $a+P$ pagos. Si $P>0$ se tiene $a-v+P\ge h+1$. Si $P=0$ y hay préstamo, $f>0$. Hacer un cierre en la fila 1 deja libres $J_2,J_3$ y aporta la unidad. Cuando $P+2f=h$ se tiene $f=m_T=0$ y el centro puede pagar el único residuo. Cuando $P+2f=0$ tampoco se necesita préstamo.

**Dos capacidades.** Aquí $a=2h+1$. El exceso sobre $a$ en cada permanente está entre cero y dos, así que $v\le h+1$. El único tamaño que exige atención es $v=h+1$. Entonces $w=h+2$, la suma es $a+2$ y corresponde un $AA$ en la fila 1. Si $m_J>0$ se cobra en la fila 1 con $J_3$. Ese pago está entre los $b$ descontados pese a que cae fuera de $(v,w]$, dando $e=1$. Si $m_J=0$ el cierre interno deja disponibles $J_2,J_3$, también con $e=1$. En ambos casos $a-v+e=h+1$. La posición de la capacidad $d$ no impide la elección.

**Tres capacidades con $n<h$, sumas de hasta $a+2$.** Ahora $a=2h$, de modo que $v\le h$. Solo falta una unidad cuando $v=h$ y hay conversión directa. Si hay cobros de $J$ basta localizar uno con índice a lo sumo $h$. Los calendarios ordinarios usan la fila 1. Cuando el lado mayor reserva 1 para $AA$ cobra ya en 2. También se puede usar la fila 2 para el lado menor de demanda uno. Las sustituciones exigidas por una llegada del lado de $T$ no modifican los cobros en $J_3$. El caso $h=3,m=n=2$ admite los pagos en $1,2$ de $T$ y $2,3$ de $J$ con $AA$ en 1. Si no hay cobros en $J_3$, la igualdad $v=h$ exige exceso uno o dos. En el primer caso se omite el pago del miembro menor en 1, quedando $J_2,J_3$ libres. En el segundo los deja libres el $AA$. Estas cuentas permanecen válidas si se abre después un $AA$ excedente sin reponer los pagos omitidos.

**Tres capacidades con préstamo.** Sea $P=m_J$ y $m<2n$, $m<h$. En el préstamo sin coincidencia central, $w=2h-f$ y $v=P+f$ son distintos, con $w>v$ por $P<2m_T$ y $3f\le3h-P-m_T$. Las capacidades complementarias ofrecen $f$ cierres. Se tiene $a-v+P=2h-f\ge h+1$ porque ambos residuos son positivos. Si $P+f=h$ y $f\ge2$ se suman dos unidades a la suma prestada, aumentando cada miembro en uno. Las complementarias hacen $f-1$ cierres y se usa uno en el préstamo en la fila 1. La menor ahora es $h+1$, por lo que $a-v+P=h-1+P$. El $J_2J_3$ libre en esa fila da $e=1$, suficiente incluso si $P=1$. Si $P+f=h$ y $f=1$, $3h-m-n\le5$ y $m+n\le2h-2$ obligan a $h=3,m=n=2$, ya separado. En las ramas con préstamo solo queda un tramo con cobros, de una sola capacidad, por lo que el de $T$ puede hacer el cambio de fila pedido al convertir directamente.

## 4. Restantes calendarios

Con $D=3,n\ge h$ y $d\ge m$ se puede usar el apéndice de tres capacidades sin cobrar en $J_3$. Se descuentan $h$ lugares del segundo color aunque algunas filas den dos pagos, lo que basta por $h\le n$. La única entrada interior durante la conversión puede darse en $d=h$ y entonces el desempate la sitúa entre las dos $C$. Si $d<m$, el color de $m$ es $J$. Las dos capacidades de ese tramo dan $V-f$ lugares en $J_3$ y $U-f$ en la liberada, sin conflicto con los $f$ cierres interiores del principio de la superposición. La última fila queda libre de esos cierres por $f<U$. Con $\epsilon=0$ sirve ahí el cobro interior de ambos lados para recuperar la pérdida provocada por $r=1$.

Con $D=4$ el horizonte $H=\min(a-1,d+n+\epsilon)$ cubre al menos $\min(a-1,2n)$. Por ello la fórmula del tramo de tres capacidades de Cuatro capacidades se aplica con $b_0=n$. Si existe obligación de intersección, la fila 1 es impar en la terna y puede elegirse primero. Si el cambio directo exige la primera llegada del lado izquierdo, ya no se impone la intersección.

Con $D=5$ y auxiliar la orientación puede fijarse a favor de $T$, aunque su demanda sea la mayor. De $2n-m\ge h+3$ se sigue $h+m\le2n$, luego $m+2f\le3h$. Esto asegura lugar para $m_T-h$ pagos auxiliares en $[f+1,H_0]$. Como $H_0<n\le m_T\le d$, la llegada auxiliar queda después de la conversión. El caso de $h=3$ citado como excepción de Cinco finales no es necesario aquí, pues $a\ge D+3=8$.

Con $D\ge6$ los calendarios finales permiten todos los $m_T$ pagos en $[1,d]$ y la sustitución en la fila $d$ cuando se exige. Para dos máximos con $D=4$ o $D\ge6$, $d=a-1$ y $\epsilon=0$. La capacidad uno entra al final entre las parejas liberadas, preservando la otra pareja. Como $U_T=0$, los dos cobros simultáneos no perjudican el presupuesto. La primera llegada del lado de $J$ puede requerir abrir $BB$ si $J=B$, lo que permite el margen del triple complementario aun con todos los cobros en $J_3$.

En todas estas ramas la elección del permanente junto a la suelta conserva la cuenta. El resultado se limita al caso $R_T=0,R_J\ge1,q_J>0$, $s\ge2$, $0\le\Delta\le2a-2$ de la nota. La identidad para la serie y la pureza dependen de los resultados de pila virtual y de entrada allí citados.
