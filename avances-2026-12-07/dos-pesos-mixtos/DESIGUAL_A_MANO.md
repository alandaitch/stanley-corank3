# Dos repartos a mano para las paridades distintas sin permanentes

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

**Proposición.** Con las hipótesis geométricas, las paridades distintas de $b,c$ y la notación de [Desigual sin permanentes](DESIGUAL_SIN_PERMANENTES.md), para todo $a\ge3$ con $P_B,P_C<a$, el vector $h$ del dual de la expansión es una O-sucesión pura.

La prueba se hace a mano. Cubre el intervalo tratado por cómputo en [Desigual doce](DESIGUAL_DOCE.md) y el intervalo superior. Usaremos las dos correcciones manuales de tamaño tres y las reglas geométricas de esas notas. Recordamos lo necesario.

Si $Z=0$ basta [Mixtas constantes](MIXTAS_CONSTANTES.md). Para $Z>0$, tras el equilibrio de [Desigual sin permanentes, §1](DESIGUAL_SIN_PERMANENTES.md), hay $x>0$, $y\ge0$, $z\ge0$ filas con $s,s-1,s-2$ mixtas. Sus niveles se llaman I, II, III. Se tiene $x+y+z=a$. Para $s=1$ se tiene $z=0$. Usamos los colores inferiores $T,J$ con $b_T-s$ par y $b_J-s$ impar, y ponemos
$$
 p=P_T,\quad n=P_J,\quad K=\binom a2,\quad
 0\le p,n\le a-1,\quad F\le\lfloor(K-p-n)/3\rfloor.
$$
Los símbolos $p,n$ no están ordenados por magnitud. Se usa el contacto de [Entrada desigual](ENTRADA_DESIGUAL.md) con la suelta de $J$ junto a las mixtas. Los tramos $W_T,W_J$ son los del §2 de Desigual sin permanentes. Numeramos las filas desde el final. La capacidad $w$ representa una letra de $A$ disponible en $[1,w]$.

El tramo de $T$ puede pagar en las filas II y III y, si tiene pareja exterior, también en las I. Cuando falta esa pareja se tiene $p\le z+\lfloor y/2\rfloor$. El de $J$ puede pagar en todos los niveles. Para cubrir las parejas puras basta que los mínimos de pagos sin coste sean
$$
 g_T=\min(p,\lfloor y/2\rfloor)\quad\text{en II},\qquad
 g_J=\min(n,\lfloor(x+z)/2\rfloor)\quad\text{en I o III}.
$$
Cada pago ordinario retira una letra exterior de su propio tramo, conservando las restantes consecutivas. Con $k$ letras presentes se ofrecen $\lfloor k/2\rfloor$ cierres internos antes del pago. Solo se pierde uno al pagar cuando $k$ es par. Llamaremos fila impar de un tramo a la que tiene $k$ impar antes de pagar.

Se usan los niveles en orden I, II, III. Si hay II y III, después de la primera II podemos intercalar libremente los dos niveles. Los saltos entre ellos son de orden maestro sobre $B,B,C,C$ con el bloque central cerrado en II. En el paso directo con $y=0,z>0$ aplicamos las reglas de [Desigual sin permanentes, §4](DESIGUAL_SIN_PERMANENTES.md). Si entra una capacidad a la izquierda en la fila $z$ y $B=T$, exigimos pagar en esa fila en la primera $B$ liberada. Si $B=J$ y $n\le\lfloor a/2\rfloor$ evitamos el pago de $J$ en esa fila. Se empareja la antigua suelta con la primera $B$ liberada. Para $n>\lfloor a/2\rfloor$ hay margen para dejar abierto el $BB$ incluso con pago. Estos requisitos solo se aplican cuando la llegada correspondiente es por la izquierda. En particular la omisión en $J$ con demanda baja vale aunque la llegada sea la segunda de ese tramo o una posterior. Sus letras consecutivas siguen admitiendo todos los cierres internos al no haber pago en la conversión.

Si ofrecemos $G$ cierres $AA$, basta
$$
 3G+p+n\ge K-2. \tag{1}
$$

## 2. Una demanda nula y tamaño tres

Si hay un solo tramo que paga, se le dan las $a-1$ capacidades. Las filas II están todas disponibles, y las I o III suman $x+z-1\ge\lfloor(x+z)/2\rfloor$ filas con letras. Si falta el exterior de $T$ basta la cuenta de §1. En el cambio directo podemos incluir el pago de $T$ en $z$ si se pide. Para $J$ podemos omitir $z$ cuando corresponde, pues $\lfloor a/2\rfloor\le a-2$. Si ambas demandas son nulas se ponen todas las letras juntas a la derecha.

Sea $k=p+n$. Los tamaños del tramo van de uno a $a-1$. Antes de los pagos hay $\lfloor(a-1)^2/4\rfloor$ cierres internos y se pierden a lo sumo $\min(k,\lfloor(a-1)/2\rfloor)$. Para esta cota el peor $k$ en (1) es $\lfloor(a-1)/2\rfloor$. Si $a-1=2t$ el margen en (1) es $(t-1)(t-2)$. Si $a-1=2t+1$ es $(t-1)^2$. Ambos son no negativos.

En adelante $p,n>0$. Si $a=3$ entonces $F=0$. Con $p=1$ damos 1 a $T$ y 2 a $J$. La última fila permite el pago de $T$. En efecto, si falta su pareja exterior hay una liberación y si $g_T=1$ entonces $y=2$. El tramo de $J$ tiene las dos filas y puede omitir el cobro en la conversión si se exige. Con $p=2$ se tiene $n=1$. Damos 2 a $T$ y 1 a $J$. El primero paga en ambas filas y el segundo en la última. Si falta la pareja exterior de $T$ se tiene $z=2$. La última fila sirve al pago de $J$ salvo en las siguientes dos situaciones de [Desigual doce, §3](DESIGUAL_DOCE.md).

- $x=2,y=1,z=0$. Usamos I, II, I. El único pago de $J$ cae en la última I y la pareja exterior de $T$ permite el pago de esa fila.
- $x=2,y=0,z=1$ y $J=B$. Reflejamos la entrada para tener $CC\,XX\,B$. La capacidad 2 cobra por fuera de $CC$ en sus dos filas y la 1 cobra por fuera de la suelta $B$. La llegada en la conversión es por la derecha.

En las dos excepciones la pareja exterior de $T$ existe porque $p=2>z+\lfloor y/2\rfloor$.

## 3. Repartos para $a\ge4$

Sea $L=a-2\ge2$. Si $p=L+1$ reservamos la capacidad 1 para el auxiliar de $T$ de [Desigual sin permanentes, §3](DESIGUAL_SIN_PERMANENTES.md). Cobra en la última fila por fuera de la pareja exterior. Si esta falta se tiene $x=1,y=0,z=a-1$ y el auxiliar se inserta entre las dos parejas liberadas para pagar con la letra interior de $T$. En cualquiera de los casos el tramo de $T$ con $p=L+1$ paga en todas las filas $1,\ldots,L$.

Usaremos dos repartos de capacidades. En el primero damos a $W_J$ solo $L+1$. En el segundo le damos $L+1,L-1$. En cada uno todo lo demás, salvo el auxiliar si lo hay, se da a $W_T$. Para $L=2,p=3$ se usa únicamente el primer reparto, que ya alcanza porque $K-p-n\le2$.

En ambos repartos $W_T$ está presente en $[1,L]$ y $W_J$ en $[1,L+1]$. De las $y$ filas II, a lo sumo la primera puede faltar en $W_T$. Quedan suficientes para $g_T$, incluso si $p=L+1$. Si falta la pareja exterior, las filas disponibles de II y III bastan para $\min(p,L)$ por $p\le z+\lfloor y/2\rfloor$. En el cambio directo se puede exigir el pago de $T$ en la fila de ingreso izquierdo, incluso si ese ingreso corresponde al auxiliar exterior. El tramo de $J$ tiene suficientes filas para $g_J$ y admite la omisión de la conversión cuando se exige, por $\lfloor a/2\rfloor\le L$.

### Primer reparto

Sea $A_p$ la cota de la oferta de $W_T$. Si $1\le p\le L$, el tramo tiene capacidades $1,\ldots,L$. Las filas impares alternan desde la fila $L$, que es impar en el tramo. Se pueden colocar al menos $\lfloor p/2\rfloor$ pagos en filas impares.

En efecto, si hay pareja exterior el intervalo de filas posibles es $[1,L]$ y, si falta, es $[1,\min(L,y+z)]$. En ambos contiene al menos $p$ filas. Si $y>0$ hay por lo menos $\lfloor y/2\rfloor$ impares de II. Esto vale aun si II incluye la fila $L+1$ ausente, porque la $L$ es impar. Se eligen primero $g_T$ impares de II y se completa dando prioridad a las impares. Si $y=0$ y es obligatorio el pago en $z$, se elige esa fila. Cuando el intervalo posible tiene longitud $p$ se ocupan todas y la cota es automática. Cuando tiene longitud mayor, se dispone de al menos $\lfloor p/2\rfloor$ impares en total y, si la obligatoria es par, quedan $p-1\ge\lfloor p/2\rfloor$ pagos para elegirlas.

Antes de pagar hay $\lfloor L^2/4\rfloor$ parejas internas. Las filas pares de tamaño positivo son $\lfloor L/2\rfloor$. Si $p=L+1$ se retira la capacidad 1 del tramo y se paga en todas sus filas. Por tanto se puede tomar
$$
 A_p=
 \begin{cases}
 \lfloor L^2/4\rfloor-\min(\lceil p/2\rceil,\lfloor L/2\rfloor),&p\le L,\\
 \lfloor(L-1)^2/4\rfloor-\mathbf1_{L\text{ impar}},&p=L+1.
 \end{cases} \tag{2}
$$
Para la segunda línea, al pagar en todas las filas del tramo completo quedarían tamaños de cero a $L-1$. Quitar la capacidad 1 resta una pareja solo si $L-1$ es par.

### Segundo reparto

En $W_T$, sin auxiliar, los tamaños positivos van de $L-1$ a 1 con una segunda fila de tamaño uno. Con auxiliar se retira además la capacidad 1 y se paga en todas las filas. Por la misma suma de partes enteras, incluso sin elegir las filas para favorecer a $T$, el tramo ofrece al menos
$$
 B_p=
 \begin{cases}
 \lfloor(L-1)^2/4\rfloor-\min(p,\lfloor(L-1)/2\rfloor),&p\le L,\\
 \lfloor(L-2)^2/4\rfloor-\mathbf1_{L\text{ par}},&p=L+1.
 \end{cases} \tag{3}
$$

En $W_J$ las filas $L+1,L$ son impares, de tamaño uno. Las otras $L-1$ tienen tamaño dos. Podemos asegurar al menos un pago en una de las dos impares.

- Si $x\ge2$, la fila $L+1$ es de I y se puede usar.
- Si $x=1,z=0$, se tiene $g_J=0$. Se puede usar cualquier impar.
- Si $x=1,z>0,y>0$, ponemos una III inmediatamente después de la primera II, en la fila $L$. Así esta fila es gratuita para $J$. Se mantienen para $T$ las $y-1$ filas disponibles de II y las $z$ de III.
- Si $x=1,z>0,y=0$, la fila $L$ es de III y no es la del cambio directo.

En todos los casos las filas libres restantes alcanzan para completar las exigencias de §1. Si $y=0$ y hay que omitir un cobro en $z$ se conservan $L$ filas posibles y la impar indicada no es la prohibida. Esto da al menos $L-n$ parejas internas en $W_J$, por lo que los dos repartos ofrecen en conjunto la cota
$$
 G\ge\max(A_p,B_p+L-n). \tag{4}
$$
Aquí $G$ es la mejor oferta de los dos. Para $x\ge3$ y $n\ge2$, se pueden usar **ambas** filas impares de $W_J$, pues las dos son de I y no coinciden con la conversión. Entonces se suma una unidad a $B_p+L-n$.

## 4. Verificación de las cotas

Con $L\ge6$, de (4) se deduce
$$
 3G+p+n\ge2A_p+B_p+L+p.
$$
Para $L=2t$ el lado derecho es al menos $3t^2$ y para $L=2t+1$ es al menos $3t^2+3t$. Basta sustituir (2) y (3), usando $2\lceil p/2\rceil\le p+1$ para $p\le L$. En la rama $p=L+1$ se obtiene una unidad más en ambos casos. Los márgenes respectivos sobre $K-2$ son $t^2-3t+1$ y $t^2-2t-1$, no negativos desde $t=3$.

Para $2\le L\le5$ damos los valores de (2) y (3) por orden de $p=1,\ldots,L+1$. La última columna son los pares $(p,n)$ que todavía necesitan comprobación. Para reproducirla basta conservar los enteros $1\le n\le L+1$ que satisfacen simultáneamente
$$
 3A_p+p+n\le K-3,\qquad
 3(B_p+L)+p-2n\le K-3.
$$

| $a$ | $A_p$ | $B_p$ | $(p,n)$ restantes |
|---|---|---|---|
| 4 | 0,0,0 | 0,0,– | $(1,2)$ |
| 5 | 1,1,1,0 | 0,0,0,0 | $(1,2),(1,3),(2,2),(4,3)$ |
| 6 | 3,3,2,2,2 | 1,1,1,1,0 | $(1,2),(3,3)$ |
| 7 | 5,5,4,4,4,3 | 3,2,2,2,2,2 | $(3,3)$ |

### Resolución de los ocho pares

**$a=7,(3,3)$.** El primer reparto tiene filas impares $1,3,5$ en $W_T$. Usamos dos de ellas. Si $y>0$, el intervalo posible tiene longitud al menos cuatro, pues cuando falta la pareja exterior $y+z\ge p+1$. Se mantiene la prioridad de $g_T$ en II. Si $y=0$, el intervalo tiene longitud al menos tres y por tanto dos impares. Aun si se obliga a pagar en una par queda lugar para las dos impares. Se alcanza $G\ge5$.

**$a=5,(4,3)$.** En el segundo reparto se pueden usar las dos impares de $W_J$. En efecto $g_J\le2$ y se hacen tres pagos. Si $g_J>0$, la regla del segundo reparto ya asegura una impar gratuita. Si se necesita una segunda gratuita y la otra impar no lo es, queda una gratuita distinta para el tercer pago, pues $x+z-1\ge g_J$. Con $y=0$ nunca hay prohibición en $z$ dado que $3>\lfloor 5/2\rfloor$. Se alcanza $G\ge1$.

**Los otros seis pares.** El primer reparto basta si se usan en $W_T$ las siguientes cantidades de impares.

- Para $p=1$, una.
- Para $a=5,p=2$, las dos filas $1,3$.
- Para $a=6,p=3$, las dos filas $2,4$.

Si $y>0$ el intervalo de filas posibles tiene longitud al menos $p+1$ porque $L\ge p+1$ y, cuando falta el exterior, $y+z\ge p+1$. Contiene por tanto las impares requeridas, eligiendo primero las de II para cumplir $g_T$ como en §3. Si $y=0$ y $z\ge L$, está disponible todo $[1,L]$ y la única posible fila obligatoria es la impar $L$. Si $y=z=0$ está disponible la pareja exterior y no hay fila obligatoria.

Resta $y=0$ y $1\le z<L$. Entonces $x\ge3$. En el segundo reparto las dos impares de $W_J$ pueden cobrar y se suma una unidad a la oferta $B_p+L-n$. En los seis pares eso basta salvo en $a=5,(1,3)$. En este último, si $z=1$ usamos el primer reparto con el pago de $T$ en 1, que es impar en ese tramo. Si $z=2$ usamos el segundo reparto. Las capacidades de $W_T$ son $1,3$. Se cobra en la fila 2, de tamaño uno, dejando una pareja interna en la fila 1. El tramo de $J$ deja otra. Se alcanza $G=2$.

Se satisface (1) en todas las ramas. Se escogen exactamente $F$ parejas internas y los cierres puros requeridos de cada color. La serie y la pureza siguen de la pila virtual citada en Desigual sin permanentes. $\square$

[Revisión independiente en tres rondas](REVISION_DESIGUAL_A_MANO.md).
