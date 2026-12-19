# Un lugar permanente que usa una letra todavía ocupada por una mixta

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Adoptamos las hipótesis de [Permanente impar, §1](PERMANENTE_IMPAR.md). En particular, $Z>0$, los tamaños $b,c$ tienen paridad opuesta y $2\le s\le\min(b,c)$. El color $T$ tiene $b_T-s$ par, el color $J$ lo tiene impar. Las rectas contenidas en la clase más liviana $C$ son arbitrarias, las demás tienen a lo sumo tres puntos. Ponemos
$$
 P_i=aq_i+m_i,\qquad 0\le m_i<a,\qquad R_i=b_i-s-2q_i,\qquad
 D=a-1-2(q_T+q_J).
$$

**Teorema.** Supongamos $R_J=-1$ y $0\le\Delta=as-Z\le2a-2$. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

Esta vez faltaría una letra si se reservaran $q_J$ parejas del color $J$ desde la primera fila. Guardaremos una de las letras liberadas por las mixtas para un pago permanente. Sean
$$
 h=\lfloor a/2\rfloor,\quad d=\lfloor\Delta/2\rfloor,\quad
 \epsilon=\Delta-2d,\quad g=\lfloor(\Delta-a)/2\rfloor,\quad
 \eta=d-h-g .
$$
Tenemos $q_J\ge1$, $R_T\ge0$, $D\ge0$, $a\ge D+3$. Escribimos $p=m_J$, $t=m_T$, y $m\ge n$ para esos dos residuos ordenados. Por los pares reales,
$$
 U_J+p\le g,\qquad U_T+t\le aR_T/2+d,\qquad
 F\le f=\left\lfloor\frac{Da/2-m-n}{3}\right\rfloor. \tag{1}
$$
En particular $\Delta\ge a$, $0\le p\le g\le h-1$, $d=h+g+\eta\ge h+p$ y $1\le d\le a-1$. Vale $\eta=1$ cuando $a$ es impar y $\epsilon=0$, y cero en los demás casos.

## 2. Colocación de la pareja incompleta

Usamos la entrada de [Entrada desigual](ENTRADA_DESIGUAL.md), que da el contacto entre una suelta $J_3$, dos $X=[BC]$ y una pareja exterior de $T$ cuando hay letras puras de ese color. El lado de $B$ queda a la izquierda y el de $C$ a la derecha. Conservamos $s-2$ mixtas fijas en el resto de la palabra. Reservamos $q_J-1$ parejas de $J$ y $q_T$ de $T$ para los permanentes ordinarios, en orden $i,A,A,i$. Si $R_T\ge2$, dejamos la pareja de $T$ del contacto para los pagos exteriores. En las últimas $d$ filas liberamos $BBCC$ de las dos $X$, con una fila $BXC$ inmediatamente anterior si $\epsilon=1$. Esta fila existe después de la inicial pues entonces $\Delta\le2a-3$.

Llamemos $J_1$ a la letra de $J$ liberada más cercana a $J_3$, y $J_2$ a la otra. Numeramos las filas en orden inverso, con la última de índice 1. La llegada de capacidad $w$ está presente en $[1,w]$. Los tramos $W_T,W_J$ admiten pagos con una letra exterior por fila en cada uno, quedando las demás consecutivas para los $AA$. Si un tramo solo necesita hacer $AA$ puede ir a una cola a la derecha.

El tramo $W_T$ se coloca entre el lugar de las dos mixtas y la pareja exterior, que se omite si falta. Desde la liberación hacemos sus pagos en la letra de $T$ recién disponible del lado del tramo. Antes, solo cuando $R_T\ge2$, usamos la pareja exterior. Cuestan a lo sumo $t$ cierres puros, dentro de la oferta de (1).

Para el permanente que falta usamos dos capacidades $w>v$ y dos disposiciones posibles. Las escribimos desde el exterior del lado $J$ hacia el centro de las letras liberadas. Se omiten las ausentes. Mientras están las mixtas cerradas, toda inserción que se haga debe quedar a su exterior.

**Disposición I, par complementario.** Usamos
$$
 A_w,\ J_3,\ W_J,\ J_1,\ A_v,\ J_2 .
$$
Aquí $w+v=a$ y $v\le\lfloor(a-1)/2\rfloor$. La letra de capacidad $w$ cobra en $J_3$ desde su llegada. La de capacidad $v$ se inserta entre $J_1,J_2$ en la fila $v\le d$ y cobra desde entonces en $J_2$. En total son $a$ pagos. El tramo $W_J$ cobra $p$ veces en $J_1$ en las últimas $d$ filas. Se cuentan al menos $d-v-p\ge g-p$ cierres posibles de $J_1J_2$. Si la conversión es directa, $\epsilon=0$, se cumple $v\le h+\eta-1$ y sobra un lugar puro más. En particular $v<d$ en ese caso.

**Disposición II, dos superiores adyacentes.** Se usa con los repartos de hasta tres capacidades en los que puede haber excesos. El orden es
$$
 J_3,\ A_w,\ A_v,\ J_1,\ W_J,\ J_2 .
$$
En una pareja de suma $a+e$ con $e=0,1,2$ cobramos desde cada llegada sobre el extremo correspondiente, $J_3$ para $w$ y $J_1$ para $v$. Si $e=1$ omitimos el cobro de $v$ en la última fila, si $e=2$ emparejamos las dos $A$ allí. Se obtienen $a$ pagos y en el segundo caso una pareja interna. Los permanentes ordinarios con exceso se tratan igual. Las excepciones con préstamo, donde se cobra más de $a$ en total, se indican en §§4 y 5.

En el uso de II para suma $a+e$ se tendrá $v\le h$ si $a$ es par y $v\le h+1$ si es impar, por $w>v$ y $w+v\le a+2$. Si $p>0$, el tramo $W_J$ tendrá capacidad máxima $u\le p+1$, cobrará en $J_2$ y solo se insertará desde su primera llegada $u\le d$. Si $p=0$ tomamos $u=0$. En estos usos $h\ge2$, luego $u<d$. La de capacidad $v$ necesita $J_1$ al llegar. Si $v>d$ solo puede darse $a$ impar, $\epsilon=1$, $p=g=0$, $v=h+1=d+1$. En esa fila $BXC$ ya deja $J_1$ disponible y el cobro se puede realizar. No se inserta ninguna letra en el interior de una mixta cerrada.

El coste en las $d$ parejas $J_1J_2$ es a lo sumo $\max(v,u)$, contando perder todas desde la primera de esas dos llegadas. Para cubrir (1) basta que la pérdida sea a lo sumo $h+\eta+p$. Con $p\ge1$ se cumple incluso dejando una apertura adicional en la conversión directa. En efecto $u\le h$ y para $a$ impar la conversión directa da $\eta=1$. Con $p=0$ se tiene $u=0$. Si $a$ es impar y $v=h+1$, o si $a$ es par y $v=h$, el exceso es positivo. Se recupera la pareja $J_1J_2$ en la última fila porque la de capacidad $v$ no cobra allí. Queda de nuevo margen para una apertura adicional en la conversión directa. Para $v$ menor esas cotas son inmediatas.

## 3. Cómo pasar la conversión

En las transiciones por $BXC$ se usa el orden maestro de [Paridad inferior, §4](PARIDAD_INFERIOR.md). Incluso si una llegada se inserta dentro de una pareja recién liberada, la orientación interna anterior se puede elegir antes de la inserción. En el paso directo la masa de las cuatro letras inferiores se conserva. El corte entre las dos antiguas $X$ requiere un testigo propio.

- Si la llegada queda por la derecha, el corte tras $BB$ sirve con avance $\beta-\gamma$.
- Si queda por la izquierda, usamos el corte tras la primera $B$ liberada, con avance $\alpha-\gamma$. Con $J=B$ se puede abrir la pareja liberada sin pagar, por la holgura de §2 o por las cuentas de los préstamos. Con $T=B$ y llegada al tramo de $T$ exigimos un pago en esa fila $d$, salvo si el tramo se ha trasladado a la cola por no tener pagos. Si la llegada es a un permanente de $T$, se puede abrir el $BB$ liberado. Se recupera un cierre en ese permanente de $T$ en la fila inicial, que no tiene llegadas.

Cuando $T=B$ y $d$ es una de las capacidades destinadas a permanentes de $J=C$, elegimos **su par** para la pareja incompleta. Así su llegada está a la derecha. La elección se hace después de formar los pares, admitiendo cualquier exceso o préstamo indicado. El pago de una letra insertada entre $J_1,J_2$ nunca causa un problema en la conversión directa. En la disposición I se inserta después de ella. En II, el tramo interior empieza también después.

## 4. Cero, una y dos capacidades

Las capacidades que no se dan a tramos se usan en los $q_J+q_T$ permanentes, incluido el incompleto. Por (1), con $D=0$ solo se necesitan estos pagos permanentes. Todos los pares son complementarios y usamos I.

**$D=1$.** Tenemos $a=2h$ y $p+t+3f\le h$. Si $p+2f=0$ usamos la capacidad $h$ para los $t$ pagos y los pares complementarios restantes, con I. Si $p+2f>0$, necesariamente $p+2f<h$ por $p<h$. Elegimos como prestamista un permanente de $J$. Le damos
$$
 w=h+p+2f,\qquad v=h .
$$
El tramo de $T$ usa $h-p-2f\ge t$, quedan pares complementarios y no se necesita tramo de $J$. Se hacen $f$ parejas internas del préstamo en las últimas $f$ filas y se cobra en todas las demás oportunidades. Se obtienen $a+p$ pagos. El prestamista, si coincide con la pareja incompleta, usa II. Quedan al menos $d-h+f$ cierres puros en las letras liberadas, suficientes para $U_J\le g-p$. Hay margen para abrir una cuando hace falta pues $p+f>0$. Si la pareja incompleta recibe otro par complementario usamos I sin tramo $W_J$. El tramo de $T$ paga en sus últimas $t$ filas y puede incluir la fila $d$ si su capacidad coincide con ella.

**$D=2$.** Aplicamos [Cuatro capacidades, §3](CUATRO_CAPACIDADES.md), con $a=2h+1$. Cuando $m=n=0$ se usan $h+1,h$ para parejas internas en una cola y los demás pares son complementarios. Si no, los máximos de los dos tramos son
$$
 (m,n)\ (m>n>0),\qquad (m+1,m)\ (m=n>0),\qquad
 (\max(2,m),1)\ (n=0)
$$
en orden de las demandas. En el empate la mayor se asigna a $T$. Cada tramo paga en tantas filas finales como su demanda. Se admite sustituir una por la de llegada para $T$ en la conversión directa. Si $R_T=0$ se tiene $t\le d$, luego no se necesita un pago temprano. Para $J$ la capacidad es a lo sumo $p+1$ si paga. Los pares restantes tienen excesos de cero a dos por la transposición de [Dos ceros, §3](DOS_CEROS.md), con suficientes doses para $f$ parejas internas. Usamos II.

## 5. Tres capacidades

Aquí $a=2h$, con $h\ge3$ y $n\le p<h$. Usamos los repartos de [Cuatro capacidades, §4](CUATRO_CAPACIDADES.md), que detallamos para comprobar los tiempos.

**Si $m<h$ y $m\ge2n$**, salvo el caso nulo, se asigna $m$ al mayor y $h,a-m$ al menor. Al mayor se le paga en sus $m$ filas y al menor en $n$ de las últimas $h$. Como $n+f\le h$, caben $f$ parejas internas entre las dos letras del menor. Si $T$ es el menor y necesita una sustitución en la llegada $a-m>h$, puede cambiarse uno de sus pagos por esa fila sin perder parejas internas. Si la llegada es $h$ se incluye entre los pagos y se ubican los cierres internos en las restantes. Los permanentes son complementarios y se usa I. Con $m=n=0$ usamos $h+1,h,h-1$ en la cola, con oferta $h$.

**Si $m<h$ y $m<2n$**, prestamos a un permanente de $J$ las capacidades
$$
 w=2h-f,\qquad v=p+f
$$
salvo la coincidencia $v=h$. El tramo de $T$ recibe $h$ y las dos complementarias del préstamo hacen $f$ parejas internas en una cola. Se tiene $1\le f<h$, $w>v$ por $p<2t$, y las prestadas suman $a+p$. Si $v=h$ y $f\ge2$, aumentamos $w,v$ en una unidad cada una. El permanente hace una pareja interna en la última fila y las dos complementarias hacen $f-1$. Se conservan $a+p$ pagos. En ambos casos las cinco capacidades son distintas, el resto son complementarias.

Si el préstamo ocupa la pareja incompleta usamos II con $W_J$ vacío. En el primer caso $v\le p+h-1<d$. En el segundo $v=h+1\le d$, y hay un cierre puro recuperado en la última fila. En ambos la pérdida en los lugares liberados es como máximo $p+h-1$. Si el préstamo es de una pareja ordinaria, usamos I para la incompleta sin pagos en su tramo. Todos los pagos de $T$ se hacen en filas finales. Como $d\ge h+p>h$, no hay conversión en la llegada de $T$.

La coincidencia $v=h,f=1$ exige $h=3,p=t=2$ como en la referencia. Usamos $3$ para $T$, $4,2$ para $J$, con pagos en 1 y 2 para $T$ y en 2 y 3 para $J$. Las dos de $J$ hacen un $AA$ en la fila 1. Queda el par $5,1$ para I. La conversión directa, si la hay, es en $d\ge5$.

**Si $m\ge h$**, entonces $t=m$, $p=n$. Se aplican las transposiciones y elecciones de [Cuatro capacidades, §4](CUATRO_CAPACIDADES.md) en su apartado del mayor que alcanza o supera $h$. Los excesos de todos los permanentes son cero, uno o dos. Usamos II. Para $p\ge2$, el tramo de $J$ es la capacidad $p$ con cobros en todas sus filas. Si $p=1$ usa $2,1$, paga en la fila 2 y hace una pareja interna en la última. Si $p=0$, los cierres de las capacidades 2 y 1 van a la cola. Así se respetan los máximos $u\le p+1$ de §2.

El tramo de $T$ usa la capacidad $t$ y cobra en todas sus filas, con estas excepciones.

- Para $p\ge2$ y $t=h$ o para la rama $p=h-1,t=a-2$ con $p\ge2$ y $3h-t-p=3$, se le dan $t+1,1$. Cobra en $2,\ldots,t+1$ y hace un $AA$ en 1. Se cumple $d\ge t+1$ en ambas ramas por $d\ge h+p$.
- Para $p\le1$, $t=h$, se le da $h+1$ y cobra en sus últimas $h$ filas. Si $d=h+1$ y hay conversión directa puede usar la propia llegada en lugar de otro pago.

Se incluyen así las llegadas de $T$ que requieran pagar en la conversión. Si $t>d$ se dispone de pareja temprana. En toda la sección la cantidad de $AA$ es la de la referencia, de al menos $f$.

## 6. Cuatro capacidades o más

Desde aquí los permanentes son complementarios y usamos I. Basta que los pagos de $J$ estén en las últimas $d$ filas. Los de $T$ pueden estar fuera de estas solo si $R_T\ge2$. Cuando corresponda pedimos el pago de $T$ en la fila $d$.

**$D=4$.** Aquí $a=2h+1$ y $n\le p<h$, $d\ge h+p$. Para $m\ge h$ el mayor es $T$. Usamos el tramo individual de capacidad $m$ para él y el triple para el menor como en [Cuatro capacidades, §6](CUATRO_CAPACIDADES.md), con $b_0=n$, $H=d\ge2n$. Su fórmula (3) garantiza todos los pagos del menor en las últimas $d$ filas, además de $f$ activaciones internas. El mayor paga en todas sus filas. Si no hay pagos en el triple se puede pasar a la cola.

Para $0<m<h$ tomamos el tramo individual de capacidad $m$ y la terna $a-m,a-m-1,m+1$ para el menor. El primero paga siempre. En la terna las últimas $m+1$ filas son impares, de modo que se puede pagar en las últimas $n$ sin coste interno. La oferta de parejas es $a-m-1$. Si $T$ es el menor y llega una de las tres capacidades justo en la conversión directa, con $t>0$, sustituimos un pago por esa fila si es necesario. Se puede perder una pareja, pues
$$
 a-m-1-\left\lfloor\frac{2a-m-n}{3}\right\rfloor
 =\left\lceil\frac{a-2m+n-3}{3}\right\rceil\ge1\qquad(n>0).
$$
El tramo individual empieza en $m<d$. Con dos demandas cero se pueden usar las capacidades $1,2,a-2,a-1$ en la cola, con $a-1$ cierres posibles.

**$D\ge5$.** Usamos los calendarios de [Cinco finales](CINCO_FINALES.md), [Seis finales](SEIS_FINALES.md) y [Dos tramos finales](DOS_TRAMOS_FINALES.md). Como $n\le p<h$, no aparecen los casos auxiliares ni el doble máximo. Estos repartos ofrecen $f$ cierres internos y $\min(d,m_i)$ pagos por tramo entre las últimas $d$ filas, con la sustitución exigible en la fila $d$ del tramo de $T$ si esa capacidad le pertenece y $t>0$. Los $\min(d,p)=p$ pagos de $J$ son tardíos. Si $R_T=0$ también los de $T$ lo son. Las pruebas aritméticas de estos calendarios solo usan las capacidades y las demandas, con independencia de la paridad de $b,c$.

## 7. Conclusión

Se eligen exactamente $U_J,U_T$ parejas puras y $F$ parejas internas entre las ofrecidas. Los $P_J,P_T$ y $Z$ se pagaron exactamente. Abrir un cierre interno sobrante no requiere reponer pagos, ni altera el orden maestro. Las ventanas, la serie y la pureza siguen de [Todos los tipos](TODOS_LOS_TIPOS.md) y [Dos primeras](DOS_PRIMERAS.md). $\square$

[Primera revisión](REVISION_RESIDUO_NEGATIVO.md) y [segunda revisión](REVISION_RESIDUO_NEGATIVO_B.md), independientes.
