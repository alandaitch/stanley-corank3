# Estrellas de dos marcas con exceso impar de la clase pesada

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

**Teorema.** Bajo las hipótesis de [Dos marcas](DOS_MARCAS.md) salvo la igualdad de tamaños, basta que $c$ sea par y $b>c$ impar. Cada componente de centros puede ser una estrella de marca propia constante o un aislado arbitrario.

Usamos las notaciones y las comparaciones por signos de Dos marcas. El [control](control_desfase_b.py) comprueba los inventarios locales y las ventanas por sumas de prefijos. Hay dos grupos. El primero contiene las estrellas de marca $C$ y los aislados con una $C$ disponible. El segundo contiene las estrellas de marca $B$ y los demás aislados. En efecto, ningún emparejamiento cubre las $b+c$ letras porque su número es impar. Usaremos el orden y el cambio de familia de Dos marcas en cada grupo, con reserva izquierda para el primero y derecha para el segundo. Si falta una marca se aplica [Aislados y estrellas](AISLADOS_ESTRELLAS.md). Si todos los $s_a=\#aBC$ son cero se usa la frontera de [Marcas pares, §1](MARCAS_PARES.md).

Escribimos $c=2n$, $h=n-1$. Separamos como cola fija $(b-c-1)/2$ parejas $L$ según Marcas pares, §1, de modo que la parte activa usa $2n+1,2n$ letras de $B,C$. El parámetro $k$ de la última fila inferior se calcula antes de separar la cola. Como hay alguna mixta superior, $k\le2n-1$ por [EC, §5](MATCHING_EXTERIORES.md).

En ambos grupos hay $h$ ordinarios de dos letras de cada color. Ponemos
$$
 t=\min(h,\lfloor s/2\rfloor),\qquad i=s-2t.
$$
La fila usa $t$ ordinarios activos $XX$ y un terminal con $i$ parejas $X$. En el primer grupo $i\le1$. En el segundo $i\le2$, con $i=2$ solo para $s=2n$. Llamamos $T_C,T_B$ a los máximos de $t$ en los dos grupos. Los primeros $t$ ordinarios según su numeración son los activos. Los demás se disponen como en Dos marcas.

- En el primer grupo, hasta $T_C$ se usa $LS$ antes de la fila de cambio y $SL$ después. Los ordinarios por encima de $T_C$ son $SL$.
- En el segundo, hasta $T_B$ se usa $SL$ antes y $LS$ después. Los posteriores a $T_B$ son $SL$.

En §5 se modifican los ordinarios que nunca se activan en un caso de frontera. En la propia fila de cambio están activos todos los ordinarios que pueden activarse.

## 2. Segundo grupo y elección del desfase

El segundo grupo lleva a la derecha un terminal de tres $B$ y dos $C$. Las dos familias antes y después del cambio son
$$
 (F_0,F_1,F_2)=(SLB,CXBB,XXB),\qquad
 (LSB,BXCB,XXB).
$$
Si no llega a usarse el índice 2 se mantiene la primera lista. Si se usa, las dos listas coinciden en el máximo. Admiten las mismas comparaciones que en Marcas pares, §2. Entre 0 y 1 se permiten ambos signos. Hacia 2 se usa $+$ en la primera y $-$ en la segunda. Al volver se invierten.

Sean $a$ el número de ordinarios activos en la última fila del primer grupo y $d$ el de la primera del segundo. La pertenencia de cada centro a un grupo, el orden y los parámetros se fijan antes de elegir las palabras. Distinguimos dos casos.

- **Subida.** Se usa si $a<d$. Se usa también si $a=d=0$, $h>0$ y $k=2n-1$.
- **Bajada.** Se usa en todos los demás casos.

El primer grupo llevará su terminal al inicio, con tres $B$ y dos $C$ en subida, con una $B$ y dos $C$ en bajada. En bajada se pondrá además un $L$ al final de la parte activa.

En la transición entre grupos hay un desfase de una $B$ entre el terminal izquierdo y el primer ordinario nuevo. En subida la parte nueva tiene una $B$ menos. Se usa el signo global $-$. Desde ese desfase, los pasos locales deben tener signo $+$, porque al restar $(1,1)$ a incrementos en $\{0,1\}^2$ se llega a $\{0,-1\}^2$. En bajada se usa el signo global $+$ y tras ganar una $B$ se pasa al signo local $-$. Así se pueden comparar ordinarios sin desplazar físicamente ninguna letra de una fila ya construida.

## 3. Subida

Aquí $h\ge1$ y $a<h$. Numeramos los ordinarios del primer grupo en orden físico. Usamos los terminales de tres $B$ y dos $C$
$$
 (A_0,A_1)=(CLBC,CLX),\qquad (D_0,D_1)=(CBCL,CXL).
$$
Cada lista admite ambos signos en las dos direcciones. Si $k=0$ o es impar usamos solo $D$ en todo el grupo. Si la fila de cambio es la primera también se puede usar solo $D$, con los ordinarios de la segunda familia. En los demás casos usamos $A$ antes del cambio y $D$ después.

Para pasar de $A$ a $D$ usamos en la fila de cambio $Y=CLX$ si el máximo de $s$ es impar. Si es par y positivo usamos $W=CXBLCX$ en lugar del terminal y del primer ordinario juntos. En el caso de máximo cero usamos solo $D$. Los pasos siguientes admiten $-$ para $i,j\in\{0,1\}$, $Z\in\{LS,XX\}$, $Z'\in\{SL,XX\}$.
$$
 A_i\to Y\to D_j,\qquad A_i Z\to W\to D_j Z'.
$$

Para el enlace al segundo grupo, se enfrentan el terminal viejo con el primer ordinario nuevo y el último ordinario viejo con $F_i$. Quedan en medio $h-1$ ordinarios de cada lado. El último ordinario viejo es $SL$, pues $a<h$. Los $a$ activos antiguos se encuentran en el medio, contando el primer ordinario que pudiera estar incorporado a $W$. En subida estricta activamos el primer ordinario nuevo y, entre los del medio, un superconjunto de los antiguos activos con $d-1$ posiciones. Esto fija una numeración posible para el segundo grupo.

En efecto $D_i$ llega a $SL$ o $XX$ con signo $-$. Si el último terminal es $Y$ basta su paso a $XX$ con el mismo signo. Si se usa $W$, entonces $a\ge1$ y $d\ge2$, por lo que el destino empieza por $XXXX$ y el signo $-$ sirve para el paso completo. Queda el desfase de una $B$. En el medio los aumentos de actividad usan $+$ local y el último $SL$ llega a todo $F_i$ también con $+$ local. En la subida con $a=d=0$ la fila final usa $D$ porque $k$ es impar y no se activa ningún ordinario nuevo.

### Entrada en subida

La última fila inferior tiene $2n,2n$ letras en la parte activa. Para $k=0$ usamos $SL$ debajo de $D_i$. Para $k=1$ se usa $XCB$. Queda ventaja $\beta$. Aquí y en lo que sigue, con esa ventaja se completan los ordinarios sin mixtas pendientes poniendo $LS$ debajo de $LS$ o $XX$, y $SL$ debajo de $SL$.

Para $k\ge2$ par con cambio inicial o máximo cero, se usa $XX$ debajo de $D_i$ y $(k-2)/2$ ordinarios más con $XX$ abajo. En este caso todos los destinos ordinarios son $XX$ o $SL$ y se lleva ventaja $\beta$.

Para $k\ge2$ par con entrada a $A_i$, sea $u=(k-2)/2\le h-1$. Debajo del terminal se usa $XL$. Para $k\ge3$ impar con entrada a $D_i$, sea $u=(k-3)/2\le h-1$ y se usa $XXB$. Estas dos reglas se completan en §4.

## 4. Bajada y regla común de entrada

En bajada el terminal inicial tiene una sola $B$ y dos $C$. Se usa $(CCB,CX)$ en todo el primer grupo. Ambos pasos entre estos terminales admiten los dos signos. Terminamos cada fila del grupo con una pareja $L$ después de sus ordinarios. Con la reserva inicial y las $i$ mixtas queda una suelta de cada color si $i=0$ y ninguna si $i=1$, lo que conserva las puras máximas.

### Entrada en bajada

Si $k=0$, se usa $S$ debajo del terminal, ventaja $\beta$, ordinarios sin mixtas y copia final de $L$. Si $0<k<2n-1$ es par, se usa $X$ debajo del terminal y $u=(k-2)/2$. Si $0<k<2n-1$ es impar, se usa $XC$ y $u=(k-1)/2$. En ambos casos $0\le u\le h-1$ y se aplica la regla siguiente, copiando al final $L$. Para $k=2n-1$ se usa §5.

### Regla común

En las cuatro ramas con $u$ definido, el terminal inferior deja ventaja $\gamma$ para $k$ par y cero para $k$ impar. Ponemos $XX$ abajo en los primeros $v=\min(u,T_C)$ ordinarios. Se alcanza $XX$ o $LS$ arriba con la misma ventaja. En el siguiente ordinario usamos la tabla.

| Caso | Destino $LS$ o $XX$ | Destino $SL$ |
|---|---|---|
| $k$ par | XS | SX |
| $k$ impar en subida | XC | CX |
| $k$ impar en bajada | BS | SB |

El paso deja ventaja $\beta$ en todos los casos. Si $u>v$ se reponen $u-v$ ordinarios con $XX$ debajo de $SL$ y luego se completa sin mixtas pendientes. El número de mixtas es $k$. Para $k$ par ni el terminal ni el ordinario especial dejan sueltas. Para $k$ impar en subida la $B$ suelta está en el terminal y la $C$ junto a la $X$ del ordinario especial. En bajada es al revés, con la $C$ junto a la $X$ del terminal.

### Enlace en bajada fuera de la frontera alta

Si $h=0$ el enlace directo es de $CCBL$ o $CXL$ a $F_i$ y vale $+$. Si $h\ge1$, el terminal antiguo llega al primer ordinario nuevo, $SL$ o $XX$, con $+$. Numeramos los ordinarios antiguos en orden físico. Para $a<h$ el medio conserva $a$ activos y $d\le a$. Para $a=h$ el medio tiene $h-1$ activos y $d\le h$. En ambos casos se pueden elegir $d$ posiciones nuevas activas tomando un subconjunto de las activas del medio y, si hace falta, la primera posición nueva. El signo local es $-$ en el medio.

El último ordinario viejo seguido de $L$ llega a $F_i$ con $-$ local. Para $SL\,L$ se pide $i\le1$, condición automática pues entonces $d\le a<h$. Desde $XX\,L$ están permitidos los tres índices.

## 5. Frontera alta en bajada

Supongamos $k=2n-1=c-1$. Usamos abajo $XC$, luego $h$ paquetes $XX$ y una $B$ final debajo de $L$. No queda otra suelta y se tiene el contacto. El desfase es cero hasta el último bloque, de modo que todos los ordinarios de la primera fila superior deberán ser $LS$ o $XX$. Para $h=0$ esto concluye la entrada y vale el enlace directo de §4.

Para $h>0$ tenemos $a\ge1$ por la elección de subida en el empate a cero. El mínimo que define $k$ da
$$
 2\#BBC>(c-2)(2b-c+1).
$$
Como $2\#BBC+\sum_a s_a\le bc$ y las cantidades son enteras,
$$
 \sum_a s_a\le bc-(c-2)(2b-c+1)-2\le4.
$$
En efecto $c\ge4$, la expresión no aumenta con $b$ y en $b=c+1$ vale 4. Por tanto $T_B\le T_C$, pues $T_C\ge1$ y $2T_B+2T_C\le4$.

Los ordinarios del primer grupo que nunca pueden activarse se mantienen siempre en $LS$. Numeramos los ordinarios con el índice 1 al final físico, así el último es $XX$ en el enlace. Quedan en el medio $a-1$ activos, $T_C-a$ posiciones de tipo $SL$ y $h-T_C$ de tipo $LS$. Para el segundo grupo usamos como posiciones que pueden activarse la primera nueva y las $T_C-1$ del medio que podían activarse en el grupo anterior. Son suficientes para $T_B$. Se eligen las $d$ activas iniciales entre la primera y las $a-1$ que venían activas. A las demás posiciones de ese conjunto completo de $T_C$ se les permite quedar siempre en $SL$. Las $h-T_C$ exteriores a él se mantienen siempre en $LS$. La ventana local del medio es $-$ porque solo se pierde actividad o se copia exactamente el estado. Al final se usa $XX\,L\to F_i$ con $-$ local como antes.

Se recupera la cola fija en todas las filas. El descenso, las aperturas, la serie y la pureza son los de las referencias. $\square$
