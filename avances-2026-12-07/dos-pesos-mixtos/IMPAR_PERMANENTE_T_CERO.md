# Pareja permanente en el color impar y ningún par puro libre en el par

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Usamos las hipótesis y la notación de [Permanente impar](PERMANENTE_IMPAR.md), §1. En particular $Z>0$, $2\le s\le\min(b,c)$ y $b,c$ tienen paridades opuestas. Sea $T$ el color con $b_T-s$ par y $J$ el de $b_J-s$ impar. Usamos
$$
 P_i=aq_i+m_i,\quad 0\le m_i<a,\quad R_i=b_i-s-2q_i,\quad
 D=a-1-2(q_T+q_J),\quad \Delta=as-Z=2d+\epsilon,\quad \epsilon\in\{0,1\}.
$$

**Proposición.** Si $q_J>0$, $R_J\ge1$, $R_T=0$ y $0\le\Delta\le2a-2$, se obtiene una O-sucesión pura para el vector $h$ del dual de la expansión. No se restringe $D$.

Ponemos $p=(R_J-1)/2$, $h=\lfloor a/2\rfloor$, $m=\max(m_T,m_J)$, $n=\min(m_T,m_J)$ y $E=m+n$. Por las incidencias de pares tenemos
$$
 U_T+m_T\le d,\qquad
 U_J+m_J\le ap+d+\lfloor(a+\epsilon)/2\rfloor,\qquad
 F\le f=\left\lfloor\frac{Da/2-E}{3}\right\rfloor. \tag{1}
$$
En particular $m_T\le d$, $n\le d$, $D\ge0$ y $a\ge D+3$ por $q_J>0$.

## 2. Entrada, conversión y un permanente distinguido

Usamos [Entrada desigual](ENTRADA_DESIGUAL.md) para $J=C$ y [Triple desigual](TRIPLE_DESIGUAL.md) para $J=B$. Como $b_J-s=2q_J+2p+1\ge3$, en ambos casos se puede pedir en la primera fila de $A$ el contacto
$$
 J_1 J_2\ J_3\mid XX\mid TT
$$
leído desde el exterior de $J$ hacia $T$. En la palabra efectiva el lado $B$ queda a la izquierda y el $C$ a la derecha. $X$ denota una mixta cerrada $BC$. El par exterior $TT$ se omite si $q_T=0$. En los dos huecos indicados por las barras se insertan los dos tramos de $A$, omitiendo los que no se usen. Todos los $q_T$ pares puros de $T$ se destinan a permanentes, incluidos los contiguos al hueco cuando existen. De los de $J$ destinamos $q_J$ a permanentes, incluido $J_1J_2$, y mantenemos los otros $p$ pares. Se pueden usar las oportunidades puras de estos últimos en las $a$ filas.

Numeramos las filas desde el final. La capacidad $w$ está presente en $[1,w]$. Los permanentes son los de [Cuatro capacidades](CUATRO_CAPACIDADES.md), §1. Los de suma $a$ pagan siempre. Los de suma $a+1,a+2$ ceden respectivamente uno o dos pagos en la última fila, consiguiendo en el segundo caso un $AA$. Los préstamos permiten absorber además un residuo de su color.

**Regla ordinaria de liberación.** Se cambia $XX$ por $BBCC$ en las últimas $d$ filas, con una fila $BXC$ inmediatamente antes si $\epsilon=1$. La mixta intermedia se orienta como haga falta, sin alterar sus cortes. No contamos esa fila intermedia para parejas puras. Más generalmente, podremos usar $y=d-r$ filas $BBCC$ y $z=2r+\epsilon$ filas $BXC$ entre las últimas $H=d+r+\epsilon\le a-1$. Si $z>0$, pedimos $BXC$ en la primera de esas filas, la $H$. Las demás se disponen libremente entre las últimas $H$ filas, salvo condiciones explícitas de calendario. Siempre se quitan $\Delta$ mixtas. Los pasos por $BXC$ son de orden maestro, primero sobre $BCBC$ y luego sobre $BBCC$, con la orientación interna apropiada. El caso sin cambio usa $d=\epsilon=0$.

**Conversión directa.** Si $z=0$ y $d>0$, el corte central antiguo alcanza el final de $BB$ con avance $\beta-\gamma$ cuando la llegada es por la derecha. Cuando es por la izquierda se necesita el corte tras la primera $B$, con avance $\alpha-\gamma$. Se puede pagar sobre esa letra o abrir el $BB$ en esa fila.

Si $J=B$ justificaremos una unidad adicional de cupo para abrir el $BB$ aun sin pago. Si $T=B$ y llega una letra de su tramo, exigimos el pago sobre la primera $B$ en la fila $d$, salvo las instrucciones expresas de las construcciones con auxiliar. Si la llegada pertenece a un permanente de $T=B$, se puede abrir el $BB$ liberado aun sin pago. Se recupera esa unidad cerrando el par de ese permanente en la fila inicial, donde no hay letras $A$. No habíamos contado esa oportunidad. Si $J=C$ y $d$ pertenece a un permanente de $J$, asignamos ese par de capacidades precisamente a $J_1J_2$. La llegada queda así a la derecha del corte. Los tramos de $C$ están también a la derecha. Las letras libres sin función en los tramos pueden ir al extremo derecho.

Estas reglas son compatibles con elegir libremente las capacidades permanentes de un color. Cuando haya un préstamo de $J$ y $d$ pertenezca a otro permanente de $J=C$, se deja el préstamo en otro par puro y se coloca junto al tramo el permanente que contiene $d$. Hay suficientes parejas porque en ese caso se están usando dos permanentes de $J$.

**Cuenta del lado impar.** Sean $w>v$ las capacidades del permanente distinguido. En el orden desde el exterior usamos
$$
 J_1,A_w,A_v,J_2,J_3\mid\text{tramo de }J\mid\text{letras liberadas}.
$$
Antes de llegar $A_w$ se puede cerrar $J_1J_2$. Entre las llegadas se puede cerrar $J_2J_3$, salvo si $J_3$ hace un pago. Sean $b_0$ los pagos del tramo de $J$ hechos con $J_3$, $c_0$ los hechos en las filas $BXC$ sobre la letra liberada, $l_0$ los de las filas $BBCC$ sobre las liberadas y $P$ los residuales absorbidos en un préstamo de $J$. Así $b_0+c_0+l_0+P=m_J$. Se recuperan al menos $a-v-b_0$ parejas puras en el triple. Podemos añadir una unidad $e=1$ si alguno de los $b_0$ pagos cae en $[1,v]$, porque ya se descontó y no está entre las llegadas. También podemos añadir una unidad si en la última fila quedan $J_2,J_3$ libres, usando $J_2J_3$ allí. En los demás casos tomamos $e=0$.

Cuando los pagos sobre $BBCC$ cuestan a lo sumo un lugar puro por pago, la oferta en $J$ antes de la posible apertura especial de la conversión directa es al menos
$$
 ap+y-l_0+a-v-b_0+e
 =ap+d-m_J+(a-v+P+c_0-r+e). \tag{2}
$$
En particular, si $c_0\ge r$ y $w,v$ son complementarias, se tiene $a-v=w\ge h+1$. Esto alcanza para (1), incluso si hay que abrir una pareja en la conversión directa. En efecto en la conversión directa $\epsilon=0$ y el término de (1) es $h$. Con $\epsilon=1$ no hay apertura especial. Si hay al menos $r$ pagos de $T$ sobre $BXC$ y los demás sobre $BBCC$, quedan en $T$ al menos $d-m_T$ lugares puros.

## 3. Dos maneras de elegir las filas

En las construcciones con un pago por tramo y fila, si $r=0$ basta que $T$ pague dentro de $[1,d]$. El otro tramo puede usar siempre $J_3$ salvo indicación contraria. Si la demanda de $T$ es cero se deja ese tramo vacío, moviendo sus letras libres a la derecha. Si $T=B$ y una llegada de su tramo coincide con el salto directo, se pide un pago en esa fila.

Para los calendarios de tres y cuatro capacidades con dos tramos activos usaremos también [Cuatro capacidades](CUATRO_CAPACIDADES.md), §2. Tomamos
$$
 r=\min(n,a-1-d-\epsilon),\quad
 H=d+r+\epsilon=\min(a-1,d+n+\epsilon).
$$
Entonces $H\ge\min(a-1,2n)$. Los calendarios allí indicados permiten al menos $r$ pagos en $[1,H]$ en ambos tramos y todos los de $T$ en ese intervalo. Cuando $r>0$ se eligen $r$ de cada lado con una fila en común. En su unión y en la fila $H$ se pide $BXC$. Son a lo sumo $2r$ filas y se completa hasta $2r+\epsilon$. En las elegidas ambos lados usan la liberada para sus pagos. Los otros pagos de $J$ pueden hacerse con $J_3$. De este modo $c_0\ge r$ y el cómputo de (2) es aplicable. Con ambos tramos activos, si $z=0$ se tiene $d=a-1$, y se cumplen las indicaciones de Cuatro capacidades sobre el pago en la llegada izquierda.

El uso de estos calendarios solo requiere sus asignaciones de capacidades, la selección de las filas y los recuentos de $AA$. La suelta $J_3$ cumple la función del extremo temprano de $J$ y está libre para pagar en cualquier fila. No aplicamos su teorema de paridades iguales a datos de distinta paridad.

## 4. Cero, una y dos capacidades

Con $D=0$ se tiene $m=n=f=0$. Usamos las complementarias y $r=0$.

Con $D=1$ sea $a=2h$. Hay al menos un permanente de $J$. Aplicamos el préstamo de Cuatro capacidades, §3, **eligiendo como prestamista a $J$**. Escribimos $p_0=m_J$. Si $0<p_0+2f<h$ se prestan $h+p_0+2f,h$ y se deja $h-p_0-2f\ge m_T$ para el tramo de $T$. El préstamo usa $f$ parejas internas y da $a+p_0$ pagos. Si $p_0+2f=0$ o $h$, se usa la capacidad $h$ para el único residuo posible y no hay préstamo. En todos estos casos $r=0$ y el pago de $T$ puede incluir su llegada si es necesario.

Si el préstamo está en el triple, $v=h$ y $P=p_0$. Si $p_0>0$, $a-v+P\ge h+1$. Si $p_0=0$ y hay préstamo, $f>0$. Elegimos una activación interna en la última fila. Ahí quedan libres $J_2,J_3$, lo que da $e=1$. En todos los casos se obtiene el término $h+1$ de (2). Si el triple usa otra pareja de capacidades, es complementaria y ya basta.

Con $D=2$ sea $a=2h+1$. Si $m=n=0$ las centrales $h,h+1$ van juntas a la cola y todas las demás capacidades son complementarias. Si $m>0$ usamos las dos capacidades para los tramos y los permanentes con excesos de [Dos ceros](DOS_CEROS.md), §3. Damos a cada color su capacidad correspondiente. El de $T$ paga en las últimas $m_T$ filas, sustituyendo una por $d$ si la conversión directa coincide con la llegada de ese lado y se necesita el pago. El de $J$ paga siempre con $J_3$ en sus últimas $m_J$ filas. Se usa $r=0$.

Las parejas permanentes tienen suma $a,a+1$ o $a+2$. Siempre $v\le h+1$. Si $v\le h$ se tiene $a-v\ge h+1$. Con $v=h+1$ necesariamente $w=h+2$ y la suma es $a+2$. Si $m_J>0$, el pago de $J_3$ de la última fila da $e=1$. Si $m_J=0$, las dos letras del permanente se emparejan entre sí en esa fila y se dispone de $J_2J_3$, también con $e=1$. Así se alcanza $h+1$ incluso si el par que contiene $d$ tuvo que colocarse en el triple.

## 5. Tres capacidades

Ahora $a=2h$, $h\ge3$. Distinguimos las dos ramas de [Cuatro capacidades](CUATRO_CAPACIDADES.md), §§4 y 5.

### Si $n<h$

Aplicamos los calendarios de su §4. Para dos tramos que pagan usamos la segunda regla de §3. En particular, si $m_T=m$ entonces $m\le d$ y los $m$ pagos se pueden hacer en $[1,H]$. Si $m_T=n$ solo este segundo color necesita que todos sus pagos caigan allí. Cuando la intersección de los dos calendarios se da en la fila 2 en lugar de la 1, se conserva esa elección. En la conversión directa no hace falta intersección. Si solo paga un tramo se usa la primera regla de §3. Con $m_J=0$ y un único tramo de $T$ con pagos, este recibe una sola capacidad para su demanda. Las capacidades usadas únicamente para $AA$ pueden apartarse a la derecha.

**Permanentes de suma hasta $a+2$.** Para $m\ge2n$ y $m<h$, para las excepciones con $h=3$ y $m=n=2$, y para $m\ge h>n$, las sumas de los permanentes pueden tomarse entre $a$ y $a+2$. En el primer caso son complementarias. En el caso excepcional basta elegir la capacidad 3 para $T$, las capacidades 4 y 2 para $J$ y el par 5 y 1 para el permanente. Se paga en 1 y 2 por $T$ y en 2 y 3 por $J$ y se usa la pareja interna en 1. Así se obtiene la intersección en 2 y en una eventual caída directa $d=a-1$ entra una capacidad permanente.

Para $m\ge h>n$ se incluyen tanto las transposiciones de los pares de exceso uno como los ajustes de $m=h$ y de $S_0=3$ de la nota citada, con $S_0=3h-E$. Para comprobar la recuperación observamos los siguientes detalles de esos calendarios.

- Cuando $n\ge2$, cada lado con pagos incluye la fila 1 o la 2. En los repartos ordinarios se paga en las últimas filas. Si la capacidad uno forma pareja con la del lado mayor en la última, este paga desde la 2 y el menor también tiene pago en 2.
- Cuando $n=1$, el menor puede pagar en la fila 2 y el mayor en $[1,m]$. La intersección en 2 es posible porque $m\ge h\ge3$. Si $n=0$ solo el mayor tiene pagos.
- Si $n>0$ y $z=0$, el tramo de $T$ puede pagar al entrar si lo hace en $d=a-1$. En los calendarios con la capacidad uno dedicada a $AA$ y un pago desplazado al comienzo del tramo mayor, ese pago inicial ya está previsto. Si $n=0$, el tramo único de $T$, cuando corresponda, puede cambiar una fila por la de su llegada.

La suma del permanente distinguido da $v\le h$. Con $v<h$ basta (2). Si $v=h$ y no hay conversión directa, $a-v=h$ ya alcanza porque $a$ es par y $c_0\ge r$. Si hay conversión directa, $r=0$. Cuando $m_J>0$, elegimos los pagos de $J$ en su suelta, sin cambiar las filas del calendario. Al menos uno está en $[1,h]$ por las observaciones anteriores. Así $e=1$. Cuando $m_J=0$, el exceso del permanente es positivo pues $w>h=v$. Con exceso uno omitimos precisamente el pago de $A_v$ en la última fila y con exceso dos activamos allí la pareja interna. En ambos casos se puede activar $J_2J_3$ y $e=1$. Esto cubre la posible apertura adicional de $BB$.

**Préstamo cuando $m<2n$ y $m<h$.** Elegimos como prestamista a $J$, con $P=m_J>0$. Según Cuatro capacidades se usan
$$
 w=2h-f,\qquad v=P+f
$$
en el préstamo si $P+f\ne h$. El tramo de $T$ usa $h$ y las otras dos capacidades complementarias del préstamo hacen las $f$ parejas internas. Se aplica la primera regla de §3 con $r=0$. Si el préstamo ocupa el triple, $a-v+P=2h-f\ge h+1$. Si no, el triple recibe un par complementario.

Para $P+f=h$ y $f\ge2$ el préstamo usa en cambio $2h-f+1,h+1$ y se hace una pareja interna en la última fila. Las dos capacidades complementarias producen las otras $f-1$. Si el préstamo ocupa el triple se tiene $a-v+P=h-1+P$. Podemos añadir $e=1$ activando $J_2J_3$ en la última fila, sin ningún pago residual en el tramo de $J$. Se llega a $h+1$ porque $P\ge1$. El caso $P+f=h$, $f=1$ es precisamente el excepcional de $h=3,m=n=2$ ya comprobado.

### Si $n\ge h$

**Si $d\ge m$**, usamos la construcción de [Tres ceros](TRES_CEROS.md), §§2 y 3, con la regla ordinaria de liberación $r=0$. La capacidad $x=\max(m,h+1)$ se coloca al exterior de la pareja liberada del color de $m$. Las otras dos $h,2h-x$ van por dentro de la pareja liberada del otro color. En el empate se toma $B$ para el primero. El segundo color no necesita usar su pareja pura desde la llegada de $h$, lo que cuesta $h\le n$ lugares. Se mantienen así al menos $d-m_i$ activaciones puras en los lugares liberados de cada color. No hay pago en $J_3$ y el permanente del triple recupera al menos $a-v\ge h+1$ lugares por ser complementario. En la conversión directa una llegada interior solo puede coincidir con $d=h$ y entonces es interior a $CC$ por el desempate. El pago exigido en la llegada exterior de $B$ se conserva. La posible llegada de un permanente se trata según §2 de esta nota.

**Si $d<m$**, necesariamente $m_J=m$, $m_T=n$ y $n\le d<m$. Usamos el reparto final de Cuatro capacidades, §5, con $n$ para $T$ y
$$
 (V,U)=
 \begin{cases}
 (h,2h-n)&n>h,\\
 (h+1,h-1)&n=h
 \end{cases}
$$
para $J$. Se tiene $U\le d$, $f<U$ y $V+U\ge m+3f$. Las dos letras del tramo de $J$ quedan entre $J_3$ y las liberadas. En las primeras $f$ filas cronológicas de las $U$ comunes se activan las parejas internas. Quedan $V-f$ oportunidades sobre $J_3$ y $U-f$ sobre la liberada, que alcanzan para $m$. Se reserva un pago en la liberada en la última fila. El lado de $T$ paga en todas las últimas $n$ filas.

Con $\epsilon=1$ tomamos $r=0$ y con $\epsilon=0$ tomamos $r=1$, haciendo $BXC$ en $d+1$ y 1. Es posible porque $d<a-1$. En este último caso cada color paga en la liberada en la fila 1. Se cumple (2) porque el préstamo no es necesario, el permanente es complementario y los pagos simultáneos de $J$ tocan como máximo una letra liberada. En $T$ se conservan al menos $d-n$ parejas puras.

## 6. Cuatro capacidades

Para $n\le a-2$ aplicamos [Cuatro capacidades](CUATRO_CAPACIDADES.md), §6. Con dos tramos activos usamos la segunda regla de §3. El lado menor puede cobrar en $[1,H]$ sus $n$ pagos porque el horizonte cumple $H\ge\min(2n,a-1)$. Esa es la elección $b_0=n$ de la referencia. Si $m_T=m$, el lado mayor paga en $[1,m]\subseteq[1,H]$. Si $m_J=m$, el lado mayor puede cobrar fuera del horizonte con $J_3$. En ambos casos se reserva la intersección en la última fila cuando haga falta. La eventual sustitución de la primera llegada con pago en la caída directa es la del calendario citado. Si $n=0$ usamos $r=0$ y el único lado activo recibe una sola capacidad para sus pagos. Las otras tres se pueden llevar a la derecha. Los permanentes son complementarios y (2) cubre todos los casos.

Para $m=n=a-1$ usamos la construcción de §8 de esta nota con cero capacidades centrales.

## 7. Cinco capacidades

Fuera de la rama con auxiliar de [Cinco finales](CINCO_FINALES.md), §3, usamos sus calendarios de §2 con $r=0$. Los pagos de $J$ se hacen en $J_3$ y los de $T$ en las últimas $m_T\le d$ filas. Si entra una letra de su tramo en la caída directa y $T=B$, se exige un pago en esa fila, trasladando uno de los posteriores si es necesario. Todos los permanentes son complementarios.

En la rama con auxiliar asignamos **siempre a $T$** la capacidad $h$ y el auxiliar de capacidades $H_0=2h-v_0,v_0$ con $v_0=\max(2,f)$. El lado de $J$ recibe $\pm1$ y cobra en su suelta. No importa cuál es el mayor de los dos residuos. En efecto, en el caso $2n-m\ge h+3$ se tiene
$$
 h<H_0<n,\qquad m+2f\le3h,
$$
la última desigualdad por $h+m\le2n$ y $3f\le5h-m-n$. Se tiene $v_0=f$ en ese caso. Luego $m_T-h\le H_0-f$ incluso con $m_T=m$. La excepción de Cinco finales para $h=3$ queda excluida aquí porque $a\ge D+3$.

Como $d\ge m_T>H_0>h$, la conversión ya se ha hecho al entrar todas las letras de $T$. Su capacidad $h$ paga con la letra exterior de las dos liberadas. El auxiliar se inserta entre ambas parejas liberadas, junto a la letra interior de $T$. Hace $f$ parejas internas en las últimas $f$ filas y los $m_T-h$ pagos del color en $[f+1,H_0]$. Aun descartando todas las oportunidades puras de $T$ en las últimas $H_0$ filas quedan $d-H_0\ge d-m_T$. Usamos $r=0$ y los permanentes complementarios dan (2) con el margen requerido.

## 8. Seis o más y las dos demandas máximas

Si $D\ge6$ y $n\le a-2$, tomamos [Seis finales](SEIS_FINALES.md) o [Dos tramos finales](DOS_TRAMOS_FINALES.md) con $r=0$. Los $m_T$ pagos de $T$ caben en las últimas $d$ filas y si el turno $d$ corresponde a su tramo puede pedirse el pago en esa fila. Los $m_J$ pagos se hacen con $J_3$. Con demanda cero un lado puede quedar vacío y si ambos son cero se pone todo a la derecha. El permanente distinguido es complementario, por lo que se cumple (2).

Para $m=n=a-1$ con $D=4$ o $D\ge6$ se fuerza $d=a-1$ y $\epsilon=0$. Tomamos las capacidades $1,2,a-2,a-1$ y las $k=D-4$ consecutivas centradas en $a/2$. El tramo de $J$ recibe $a-1$ y las $k$ centrales. Paga en $J_3$ en todas las filas posibles. Tras quitar el extremo queda un segmento de longitud igual a la cantidad de capacidades centrales presentes. Su oferta alcanza $\lfloor(ka/2+2)/3\rfloor=f$ por Dos tramos finales, §6, y para $k=0$ la demanda interna es cero. La capacidad $a-2$ paga en $T$ en todas sus filas y la capacidad 1 paga una vez en la última, en la otra mitad de la pareja liberada de $T$, insertándose entre las dos parejas liberadas. La capacidad 2 se deja a la derecha. No se exigen activaciones puras en $T$ porque $d=m_T$. La primera llegada es del lado de $J$. Si $J=B$, se abre el $BB$ de la conversión usando el margen de (2). Si $J=C$, la llegada ya es por la derecha.

## 9. Cierre

Los usos de las oportunidades adicionales del triple nunca cambian la posición de una letra. En los permanentes de suma superior a $a$, cuando se necesita reservar una pareja interna para liberar $J_2$, se mantiene la omisión de los dos pagos aunque después se abra esa pareja interna por exceso de oferta. Los cierres puros se escogen entre los disponibles y los internos hasta $F$. No se modifica ninguna de las ventanas especiales. La cuenta exacta de $P_i$ y $Z$ y la identidad de la pila virtual citada en Paridad inferior dan la serie y la pureza. $\square$

Este argumento se limita a $R_T=0$, $R_J\ge1$, $q_J>0$ y $\Delta\le2a-2$. La entrada de contacto simultáneo y la calibración de los calendarios de paridad igual son las dependencias externas principales.

[Primera revisión](REVISION_IMPAR_PERMANENTE_T_CERO.md) y [segunda revisión](REVISION_IMPAR_PERMANENTE_T_CERO_B.md). Para una sola mixta inicial véase [Una mixta](UNA_MIXTA_J.md).
