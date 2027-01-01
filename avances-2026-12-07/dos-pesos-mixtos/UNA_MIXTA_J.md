# Paridades distintas con una mixta y permanentes del color con suelta

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Hipótesis y cuenta

Usamos las clases $A,B,C$, los pesos enteros $\alpha\ge\beta\ge\gamma>0$ y los tipos de [Paridad inferior](PARIDAD_INFERIOR.md). Las rectas contenidas en $C$ son arbitrarias y todas las demás tienen a lo sumo tres puntos. Ahora $b,c$ tienen paridades distintas. Suponemos $0<Z\le a$. Elegimos directamente $a-d$ filas con una mixta y $d=a-Z$ sin mixta, $0\le d<a$. Se usan en ese orden, sin exigir que las cantidades de mixtas reales por centro admitan ese reparto por equilibrio. El color $T$ tiene $b_T=2p_T+1$ letras y $J$ tiene $b_J=2p_J+2$. La suelta inicial es de $J$.

**Proposición.** Si $P_T<a$ y $P_J\ge a$, el vector $h$ del dual de la expansión es una O-sucesión pura.

Escribimos
$$
 P_T=m_T,\quad P_J=aq+m_J,\qquad 0\le m_T,m_J<a,\quad q\ge1.
$$
Tenemos $q\le p_J$ por $2P_J+Z\le ab_J$ y $Z>0$. En cada centro de $A$ hay a lo sumo $\lfloor b_T/2\rfloor=p_T$ parejas puras de $T$. Esto y los recuentos de pares entre clases y de pares internos de $A$ dan
$$
\begin{aligned}
 U_T&\le ap_T, &
 U_T+m_T&\le ap_T+\lfloor d/2\rfloor,\\
 U_J+m_J&\le a(p_J-q)+\lfloor (a+d)/2\rfloor,\\
 D&=a-1-2q\ge0,\qquad &
 0\le F&\le f=\left\lfloor\frac{Da/2-m_T-m_J}{3}\right\rfloor .
\end{aligned} \tag{1}
$$
En particular $a\ge3$. Numeramos las filas superiores desde el final. La letra de capacidad $w$ aparece en las filas $1,\ldots,w$. Las capacidades son $1,\ldots,a-1$.

## 2. Recuperación al lado de la suelta

Pedimos una pareja $JJ$, una suelta $J$, la mixta $X$ y la pareja $TT$ consecutivas en ese orden o en orden inverso, omitiendo $TT$ si $p_T=0$. Lo permite [Entrada desigual](ENTRADA_DESIGUAL.md) si $J=C$, y [Triple desigual](TRIPLE_DESIGUAL.md) si $J=B$. Hay al menos una pareja $JJ$ porque $p_J\ge q\ge1$. Se seleccionan $q$ parejas de $J$ para permanentes, incluida la contigua a la suelta. Abrimos $X$ en las últimas $d$ filas y llamamos $J_4$ a la letra liberada de $J$.

Desde el exterior de $J$ hacia el de $T$ empleamos la disposición
$$
 W_J\quad J_1\,A_v\,J_2\,A_w\,J_3\quad X\quad W_T\quad TT,\qquad w>v ,
$$
omitiendo las letras aún ausentes. $J_3$ es la suelta y $J_1,J_2$ constituyen el permanente distinguido. $W_J,W_T$ son los tramos de letras $A$ que pagarán los residuos. Cada tramo paga a lo sumo una vez por fila ordinaria, retirando una de sus letras exteriores. Las restantes quedan consecutivas y se pueden emparejar para $AA$. Si hay auxiliar, estará al exterior de $TT$. El orden maestro de [Mixtas constantes, §2](MIXTAS_CONSTANTES.md) permite abrir la mixta y hacer todas las inserciones sin permutar las letras.

El tramo de $T$ necesita
$$
 g_T=\min(m_T,\lfloor d/2\rfloor)
$$
pagos sobre la letra liberada en las últimas $d$ filas. Los otros consumen a lo sumo una pareja exterior por pago. Si $p_T=0$, por (1) todos los pagos son tardíos. Solo usaremos auxiliar si $m_T>\lfloor d/2\rfloor$, en cuyo caso $p_T\ge1$.

El tramo de $J$ puede pagar **en cualquier fila** en $J_1$. Para comprobarlo contamos primero las parejas puras del permanente distinguido sin esos pagos. Se usan $w+v=a$ o $a+1$. Si la suma es $a+1$ se omite uno de los pagos del permanente en la última fila. El recuento siguiente es válido incluso sin aprovechar esa omisión.

- Sin llegadas del permanente se puede cerrar $J_1J_2$ y, si está abierta la mixta, también $J_3J_4$.
- Con solo $A_w$ se paga en $J_3$ y queda $J_1J_2$.
- Con ambas letras y mixta abierta se paga con $A_v,A_w$ en $J_1,J_2$, respectivamente, y se cierra $J_3J_4$. Con la mixta cerrada se puede pagar en $J_2,J_3$.

Si hay pago contra $J_1$ se pierde a lo sumo una de esas parejas. Cuando las dos letras están presentes se eligen para sus pagos $J_2,J_3$. Antes de restar el coste del tramo, el número de activaciones puras obtenidas es
$$
 a-v+\min(d,v)+\max(0,d-w)\ge\lfloor(a+d)/2\rfloor. \tag{2}
$$
En efecto, si $d\le v$ usamos $v\le\lfloor a/2\rfloor$. Si $v\le d\le w$ el número es $a$. Si $d\ge w$ es $a+d-w\ge a$. Por tanto, aun con los $m_J$ pagos del tramo, las parejas no seleccionadas y (2) alcanzan para $U_J$.

En las demás parejas seleccionadas se emplea el orden $J,A_w,A_v,J$, con los pagos exteriores desde las llegadas. Con suma $a+1$ se omite uno en la última fila. Con suma $a+2$ se hace en esa fila un $AA$ en vez de ambos pagos. Así cada permanente ordinario da $a$ pagos a $J$.

**Si todos tienen suma $a+2$.** En los repartos que usaremos se conserva entonces una pareja de capacidades $a-1,3$, con $a\ge5$. La usamos en el lugar distinguido en orden
$$
 W_J\quad J_1\,J_2\,A_{a-1}\,A_3\,J_3\quad X .
$$
La disposición anterior de (2) no serviría para este $AA$, pues $J_2$ separaba las dos llegadas. En las $a-3$ filas antes de que llegue $A_3$ se puede cerrar $J_1J_2$ cobrando con $A_{a-1}$ en $J_3$ cuando esté. En las filas 3 y 2 se cobra en $J_2,J_3$. En la fila 1 se hace $AA$ y se puede cerrar $J_1J_2$ y también $J_3J_4$ si $d>0$. La oferta pura antes del coste de $W_J$ es al menos
$$
 a-2+\mathbf1_{d>0}\ge\lfloor(a+d)/2\rfloor .
$$
También aquí $W_J$ puede pagar en $J_1$ en cualquier fila perdiendo a lo sumo una pareja.

## 3. Hasta dos capacidades libres

Adaptamos los repartos de [Hasta cuatro capacidades, §§3 y 4](CUATRO_CAPACIDADES.md). Indicamos la selección del permanente distinguido de modo que su orden sea compatible con los cierres internos.

**$D=0$.** No hay residuos ni pagos internos. Todas las capacidades se emparejan por complemento $w\leftrightarrow a-w$ y se usa (2) en cualquiera de los permanentes.

**$D=1$.** Sea $a=2h$, $q=h-1\ge1$. Si $0<m_J+2f<h$ damos a un permanente las capacidades
$$
 h+m_J+2f,\quad h ,
$$
y al tramo de $T$ la capacidad $h-m_J-2f\ge m_T$. Las demás quedan en pares complementarios. El permanente prestado hace $f$ parejas internas en las últimas $h$ filas y cobra en todas las demás ocasiones. Da exactamente $a+m_J$ pagos. Si $f>0$ hay $h\ge3$, por lo que se aplica (2) en otro permanente. Si $f=0$ y no hay otro, el prestado puede usar el orden de (2) pagando las $a+m_J$ ocasiones sin omitir ninguna. La misma cuenta vale porque $v=h$.

Si $m_J+2f=0$ basta dar $h$ al tramo de $T$. Si $m_J+2f=h$, (1) obliga a $f=m_T=0$ y se da $h$ al tramo de $J$. En ambos casos todos los permanentes usan pares complementarios. Los pagos de $T$ se hacen siempre en las últimas $m_T$ filas.

**$D=2$.** Sea $a=2h+1$, $h\ge2$. Si ambos residuos son cero, las capacidades $h,h+1$ dan las parejas internas, dejando el resto en pares complementarios. En otro caso sean $m\ge n$ los residuos en orden decreciente. Para sus tramos se retiran $w>v$ según [Hasta cuatro capacidades, §3](CUATRO_CAPACIDADES.md). Si $m>n>0$ se usan $m,n$, si $m=n>0$ se usan $m+1,m$ y si $n=0$ se usan $\max(2,m),1$. Todos los pagos de los tramos se hacen en las últimas filas de la demanda respectiva.

Al emparejar extremos de la lista restante se obtienen excesos de cero a dos respecto de $a$. Tras las transposiciones de los altos de dos pares vecinos de exceso uno, hay $\lfloor(a-w-v)/2\rfloor\ge f$ pares de exceso dos. Si queda un exceso cero o uno lo usamos en (2). Si todos son dos, $a-w-v=2(h-1)=a-3$, luego $w,v=2,1$. Las capacidades $a-1,3$ están juntas en un permanente y se usa la variante final de §2.

## 4. Tres capacidades libres

Sea $a=2h$, con $h\ge3$, $q=h-2$. Escribimos $m=\max(m_T,m_J)$ y $n=\min(m_T,m_J)$.

**$m<h$.** Con ambos residuos cero se pueden hacer $h$ parejas internas con $h+1,h,h-1$. Si $m>0$ y $m\ge2n-2$, damos $m$ al tramo mayor y $h,a-m$ al menor. En las últimas $h$ filas caben los $n$ pagos del menor y $f$ cierres internos en filas distintas, pues $n+f\le h$ por redondeo. Ambos tramos pagan en las últimas filas de su demanda. El resto de las capacidades son pares complementarios. Esta rama incluye todos los casos con $h=3$ y $m<h$.

Si $m<2n-2$, se tiene $h\ge4$ y $q\ge2$. Se aplica el préstamo de [Hasta cuatro capacidades, §4](CUATRO_CAPACIDADES.md) con $p=m_J$, $r'=m_T$. Las capacidades prestadas son $a-f,p+f$ y sus complementarias dan $f$ activaciones internas. Si $p+f=h$ se aumentan ambas prestadas en uno, se hace un $AA$ en la prestada y los $f-1$ restantes con las complementarias. Aquí $f\ge2$ por $3h-m-n\ge h+2\ge6$. El centro $h$ se da al tramo de $T$. El préstamo da $a+p$ cobros de $J$. Se aplica (2) en otro permanente, disponible porque solo se ha modificado uno.

**$n<h\le m$.** Usamos los repartos de [Hasta cuatro capacidades, §4, segunda parte](CUATRO_CAPACIDADES.md), con los mismos pagos en las últimas filas o sus ajustes allí indicados para $s=1$. Solo necesitamos la exigencia tardía de $T$, y en $J$ basta (2) o su variante. Recordamos por qué siempre es posible elegir el lugar distinguido.

En todos los repartos se retira un alto $m'>h$ y dos capacidades bajas. Para $n\ge2$ las bajas son $n,1$. Para $n\le1$ son $2,1$. Con $m=h$ se usa $m'=h+1$. Con $m>h$ se usa $m'=m$ salvo la corrección a $a-1$ en $m=a-2,n=h-1$. El emparejamiento de extremos y las transposiciones dan excesos entre cero y dos. Si todos acaban en dos, no hubo transposición, pues una transposición crea un cero. Para $n\ge2$ el exceso antes de trasponer es
$$
 1+\mathbf1_{j\ge n-1}-\mathbf1_{j\ge a-m'},\qquad 1\le j\le h-2.
$$
Para $n\le1$ es $2-\mathbf1_{j\ge a-m'}$. En ambos casos, si todos son dos, se tiene $h-2<a-m'$, luego $m'=h+1$ y $a-1$ no se retiró. Su pareja de exceso dos tiene capacidad 3. Se usa por tanto la variante final de §2.

**$n=h$.** Al retirar $m',h,1$ con $m'=\max(m,h+1)$ los excesos anteriores a las transposiciones son $1-\mathbf1_{j\ge a-m'}$. Las transposiciones permiten $f$ cierres internos, incluyendo el cierre con la capacidad 1 en la última fila del tramo mayor si $m=h$, según [Hasta cuatro capacidades, §5](CUATRO_CAPACIDADES.md). Siempre queda un exceso cero o uno para (2). En efecto, si hay transposición queda un cero y si no, todos los excesos son a lo sumo uno. Si $m=h$ y el tramo mayor es el de $T$, paga en las filas $2,\ldots,h+1$, suficientes porque $d<a$.

**$n>h$.** En este caso $p_T\ge1$. Usamos un reparto que evita permanentes deficitarios. Sea
$$
 r=m_T-h>0,\qquad u=a-m_J,\qquad
 u-r=3h-m_T-m_J\ge0.
$$
Retiramos las capacidades $m_J,h,r$. El tramo de $J$ cobra en sus $m_J$ filas. El tramo de $T$ cobra en las $h$ últimas, incluyendo $g_T$ pagos en la liberada. El auxiliar exterior de $TT$ cobra los $r$ pagos adicionales en las últimas $r$ filas. Puede actuar simultáneamente con cualquiera de los dos extremos del tramo de $T$.

En los $h-2$ pares restantes los bajos y altos son
$$
 j+\mathbf1_{j\ge r},\qquad a-j-\mathbf1_{j\ge u}.
$$
Como $1\le r\le u\le h-1$, hay una sucesión de $u-r$ unos con altos consecutivos y los demás excesos son cero. Intercambiando los altos de cada dos unos vecinos disjuntos se obtienen $\lfloor(u-r)/2\rfloor\ge f$ parejas internas. Queda un exceso cero o uno para (2), por el mismo argumento que en $n=h$.

## 5. Cuatro o más capacidades libres

Los conjuntos de capacidades libres de los calendarios que siguen son simétricos bajo $w\mapsto a-w$. El punto fijo queda entre las libres cuando existe. Por ello todas las capacidades exteriores a esos conjuntos se emparejan por complemento. Se puede usar (2) en cualquier permanente de $J$.

**$D=4$.** Usamos [Hasta cuatro capacidades, §6](CUATRO_CAPACIDADES.md) con $s=1$. Sus pagos en el tramo mayor se pueden hacer en las últimas filas de la demanda. En el menor se reservan al menos $\min(n,\lfloor d/2\rfloor)$ pagos en las últimas $d$ filas. Se cumplen así los requisitos de $T$ en cualquier orden de los colores, y el de $J$ no tiene restricción temporal. Si ambos residuos son $a-1$, ponemos $a-1$ en el tramo de $J$, $a-2$ en el de $T$, 1 en el auxiliar exterior de $TT$ y 2 en la cola. El objetivo interno es cero. Hay pareja $TT$ porque $m_T=a-1$.

**$D=5$.** Usamos [Cinco finales, §2](CINCO_FINALES.md) en las ramas sin auxiliar. Para las dos demandas grandes de su §3 tomamos siempre $T$ como color del auxiliar. En efecto, sea $a=2h$ y $m\ge n$ el orden decreciente de los residuos. Con $2n-m\ge h+3$ se tiene $h+m\le2n$ y por tanto
$$
 2f\le (10h-2m-2n)/3\le3h-m .
$$
Ponemos $v=\max(2,f)$ y $H=2h-v$. Como $q\ge1$ aquí se tiene $h\ge4$, de donde $2\le f<h$ en esta rama. Así $m_T-h\le H-f$. Damos al tramo de $J$ las capacidades $1,a-1$ y allí hacemos $m_J$ pagos. Damos al tramo de $T$ la capacidad $h$ y hacemos sus $h$ pagos incluyendo $g_T$ tardíos. En el auxiliar exterior de $TT$ las capacidades $H,v$ hacen los $f$ cierres internos en $[1,f]$ y los $m_T-h$ pagos restantes en $[f+1,H]$. Hay pareja exterior disponible porque $m_T>h$.

**$D\ge6$.** Aplicamos [Dos tramos](DOS_TRAMOS.md) pidiendo $g_T$ pagos tardíos del color $T$ y cero del color $J$. El extremo de $J$ junto a $J_1$ está disponible en cualquier fila gracias a (2). Si falta el extremo temprano de $T$, por (1) todos sus pagos son tardíos. Para el doble máximo se elige $T$ como color con auxiliar, que dispone de pareja exterior porque $m_T=a-1$.

En todos los casos se alcanzan las ofertas de $U_T,U_J,F$ y se eligen exactamente las activaciones requeridas, abriendo las sobrantes. Las cuentas de los pagos de $P_T,P_J,Z$ son exactas. El empalme con la base y la pureza resultan de la pila virtual citada en Paridad inferior. $\square$

[Revisión independiente](REVISION_UNA_MIXTA_J.md).
