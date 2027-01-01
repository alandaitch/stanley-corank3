# Tres letras consecutivas junto a las mixtas con paridades distintas

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Contacto simultáneo

Mantenemos las hipótesis y notaciones de [Entrada desigual](ENTRADA_DESIGUAL.md). En particular $b,c$ tienen paridades distintas, $Z=\#ABC>0$, los pesos cumplen $\alpha\ge\beta\ge\gamma>0$ y $1\le s\le\min(b,c)$. Sea
$$
 p=b-s,\qquad q=c-s,\qquad t=\min(2,s),\qquad Y=X^t,\qquad X=[BC],\quad L=[BB],\quad S=[CC].
$$
Usamos $k$ mínimo con $bk-k(k+1)/2\ge H=\#BBC$, incluyendo $k=0$ si $H=0$. Tenemos $k\le\min(b-1,c)$ por [Dos primeras, §1](DOS_PRIMERAS.md).

**Lema.** Si $p$ es impar y $p\ge3$, se puede pedir la subpalabra
$$
 L\,B\,Y\,S
$$
en la primera fila de $A$, omitiendo $S$ si $q=0$. Se mantienen las $s$ mixtas de esa fila, todas las parejas puras posibles y las aperturas arbitrarias de estas últimas. Se conservan las cuentas de las filas de $B$ y el empalme desde $C$.

En particular, la suelta $B$ toca a la vez una pareja $L$ y las mixtas distinguidas. La variación respecto de Entrada desigual está en la palabra inferior. Permitiremos una o dos letras $B$ intercaladas y, en un caso extremo, dos grupos impares de $C$.

## 2. Construcción

Para $k<s$ basta [Entrada desigual, §3](ENTRADA_DESIGUAL.md), columnas $(3,0)$ y $(3,2)$. Las cuatro filas dan el contacto simultáneo. En la última se refleja la pila completa.

Si $k\ge s$, sea $l=k-s$. Ponemos $j=0$ para $l=0$, $j=1$ para $l$ impar, $j=2$ para $l>0$ par. Anteponemos $s-t$ copias de $X/X$ y $(l-j)/2$ copias de $LS/XX$. Cada par de palabras se escribe con la de $A$ primero. Tras los prefijos quedan $p'=p-l+j$ y $q'=q-l+j$ letras puras arriba, con $p'$ impar, $q'$ par, $p'\ge j+1$, $q'\ge j$.

Usamos la tabla siguiente. La notación $v^{[r]}$ en la columna derecha significa $r$ avances sucesivos iguales a $v$. Ponemos $D=\beta-\gamma$, $E=\beta-2\gamma$.

| Caso | Arriba | Abajo | Avances desde los cortes inferiores en orden |
|---|---|---|---|
| $j=0$ | $LBY$ | $BBY$ | $\beta,0,\beta^{[t]}$ |
| $j=1$ | $LBYS$ | $XBYC$ | $D^{[t+2]},\beta$ |
| $j=2,\ p'\ge5$ | $LBYSL$ | $XBBYX$ | $D,D,\beta^{[t]},\gamma,\beta$ |
| $j=2,\ p'=3,\ \beta\ge2\gamma$ | $LBYS$ | $YXX$ | $D,E^{[t]},\beta$ |
| $j=2,\ p'=3,\ \beta<2\gamma$ | $LBYSS$ | $XCYXC$ | $D,(2D)^{[t+1]},D,\beta$ |

Los avances se verifican sumando las masas de los bloques. Por ejemplo, en la tercera fila los cortes tras $X$ y $XB$ llegan a $L$ y $LB$. El corte tras $XBB$ y los de las primeras $t-1$ mixtas de $Y$ llegan a los sucesivos finales de $Y$ arriba. El corte tras la última de $Y$ llega al final de $S$ con avance $\gamma$, y el final inferior usa la última $L$. En la cuarta fila los $t$ cortes tras dos hasta $t+1$ mixtas inferiores llegan a $LB$ y los primeros $t-1$ finales de $Y$. En la quinta, $XC$ llega a $LB$ y las $t$ mixtas de $Y$ llegan a los $t$ finales de $Y$ arriba. Las desigualdades de la tabla implican $0\le E\le\beta$ en la cuarta fila y $0\le2D\le\beta$ en la quinta.

En $j=0$ se añade primero $S/CC$ si $q\ge2$. En las demás filas se tiene $p'\ge3$ y $q'\ge2$. Para la última se requiere $q'\ge4$. En efecto, $p'=3$ y $j=2$ implican $p=l+1$, de donde $k=b-1$. La minimalidad obliga a $H=\binom b2$, pues el valor para $k=b-2$ es $\binom b2-1$. Por $2H+Z\le bc$ y $Z>0$ se tiene $c\ge b$, luego $q\ge p+1=l+2$ por paridad. Así $q'\ge4$.

En todos los casos las cantidades sobrantes de ambos colores son pares. Se completan al final por parejas $L/BB$ o $S/CC$. La ventaja total de la palabra superior antes de esos añadidos es $\beta$, así que cada corte inferior añadido alcanza el corte superior local correspondiente o el inicio de la pareja que lo cubre. Los prefijos usados al principio tienen ventaja total cero. En $LS/XX$ el primer corte inferior tiene avance $\beta-\gamma$. Todas las ventanas valen con las parejas puras superiores cerradas y las inferiores abiertas.

## 3. Los pagos de las filas de B

Sea $r$ el número de letras $B$ que quedan en la fila correspondiente, desde $b-1$ hasta cero en orden de borrado. Si $k>0$ se usa
$$
 h_r=\min(r,k-1)+\mathbf1_{r\ge b-u},
 \qquad u=H-b(k-1)+\binom{k}{2}.
$$
Las sumas de capacidades normales para $BB$ y $CC$ son las de [Cinco tipos en tres colores, §2](CINCO_TIPOS_TRES_COLORES.md). Al conservarse $h_r$ retiramos una $B$ exterior a las mixtas. Si hay una suelta de $B$ en el reparto en parejas, se retira primero esa. En su ausencia se retira una de una pareja, dejando la otra suelta. Si $h_r$ baja se quita la $B$ de una mixta. Solo en la primera bajada puede haber otras $B$ fuera de las mixtas.

En las primeras cuatro filas de la tabla, las $B$ fuera de mixtas se pueden emparejar por adyacencia salvo a lo sumo una suelta. La posible $B$ intercalada en $XBYC$ es esa suelta, y tanto $BBY$ como $XBBYX$ mantienen juntas las dos $B$ escritas. La primera bajada puede tomar la última mixta, que está después de esas $B$ intercaladas. En $XBYC$ su $C$ encuentra la $C$ suelta que sigue al bloque $Y$. En los demás casos todas las $C$ externas estaban emparejadas. Desde la segunda bajada quedan solo mixtas y la cola de $C$. Se mantienen las capacidades normales, incluso cuando antes de la primera bajada se hayan retirado una o ambas $B$ intercaladas. Los bloques puros de la cola nunca necesitan moverse.

En la quinta fila $k=b-1$, así que $h_r=r$ y no hay ninguna $B$ exterior. La disposición inferior es un prefijo de mixtas seguido por $X C Y X C$ y luego un número par de $C$. Solo se pierde una oportunidad de $CC$ en esta primera disposición. En el primer paso quitamos la $B$ de la $X$ justo anterior a la $C$ intercalada. Queda allí un grupo par de dos letras y la cola final es impar, con toda su capacidad normal. En el segundo quitamos la $B$ de la última $X$ que sigue a $Y$. La cola final pasa a ser par. A continuación podemos ir quitando las $B$ de las mixtas contiguas al grupo interior hasta agotar las mixtas. Mientras los dos grupos estén separados, la cola final permanece par. Cuando se unen, todas las $C$ quedan juntas. Esto conserva la capacidad normal en todas las filas posteriores a la inicial.

La unidad perdida es admisible. Sea $V=\#BCC$. Para $c$ par la capacidad normal es al menos $bc/2-H\ge V+1$ por $2(H+V)+Z\le bc$ e integridad. Para $c$ impar, $b$ es par y $b\ge4$. Aquí $H=\binom b2>b-1$ y la capacidad normal es al menos
$$
 b\lfloor c/2\rfloor-H+b-1=bc/2-H+b/2-1\ge V+1.
$$
Se usó $\sum_r\lfloor h_r/2\rfloor\le H-(b-1)$ por los $b-1$ valores positivos. El cupo de $BB$ no pierde nada.

En todos los pasos el orden de las letras se conserva salvo por un borrado de peso $\beta$. La regla del orden maestro permite elegir los cierres puros disjuntos necesarios hasta alcanzar las cuentas exactas. El último piso tras los borrados conserva unos y doses en unidades de $\gamma$ y admite la misma base dilatada que en Dos primeras. Esto prueba el lema. $\square$

[Revisión independiente](REVISION_TRIPLE_DESIGUAL.md).
