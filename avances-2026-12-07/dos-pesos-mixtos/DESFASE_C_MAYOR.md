# Dos marcas con la clase liviana impar y de mayor tamaño

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado y parámetros

**Teorema.** Bajo las hipótesis de [Dos marcas](DOS_MARCAS.md) salvo la igualdad de tamaños, se admite $b<c$ con $b$ par y $c$ impar.

Tomamos los dos grupos de estrellas de [Desfase de una letra pesada](DESFASE_B.md), con los aislados repartidos según la letra disponible para reserva. La paridad impar de $b+c$ garantiza esa disponibilidad. Suponemos que hay estrellas de ambas marcas. En el primer grupo se reserva una $C$ al comienzo y en el segundo una $B$ al final.

Sea $b=2n$, $h=n-1$. Separamos como cola fija las $(c-b-1)/2$ parejas $S$ sobrantes de acuerdo con [Marcas pares, §1](MARCAS_PARES.md). La parte activa tiene $2n,2n+1$ letras de $B,C$. El entero $k$ que determina la entrada desde las filas de $B$ está entre cero y $2n-1$. Usamos los órdenes de centros, las filas de cambio y los signos de Dos marcas. El parámetro de una fila es $s=\#aBC$.

## 2. Primer grupo

Tomamos un terminal izquierdo de dos $B$ y tres $C$ y después $h$ ordinarios. La diferencia con Dos marcas es que gastamos dos mixtas en el terminal para **cada** $s$ par positivo. Ponemos
$$
 i=\begin{cases}0&s=0,\\1&s\text{ impar},\\2&s>0\text{ par},\end{cases}
 \qquad t=(s-i)/2.
$$
Así $t$ no disminuye al crecer $s$ y no supera $h$. Usamos $t$ ordinarios activos $XX$ en las primeras posiciones. Hasta $T=\max t$ los demás son $LS$ antes del cambio y $SL$ después. Los posteriores a $T$ son siempre $SL$.

El terminal se toma de estas dos listas.
$$
 (A_0,A_1,A_2)=(CLS,CBXC,CXX),\qquad
 (D_0,D_1,D_2)=(CSL,CCXB,CXX).
$$
Toda comparación entre índices contiguos en una misma lista admite ambos signos en cualquier sentido. El índice 1 puede por tanto alternarse con el 2 aunque crezca $s$. De 0 a 2 se usa $-$ en la primera lista y $+$ en la segunda, invirtiendo el signo para volver. Es suficiente porque 0 corresponde solo a $s=0$.

Antes del máximo elegido se usa $A$ y después $D$. En la fila de cambio se usa $CXX$ si el máximo es par positivo. Si es impar se usa $Y=CXCB$. Este último admite $-$ al llegar desde cualquier $A_i$ y al salir hacia cualquier $D_j$. Si el máximo es cero usamos solo $CLS$ en todo el primer grupo. Se han conservado exactamente las mixtas y las máximas puras después de reservar una $C$.

### Entrada

Para $k=0,1$ las palabras inferiores debajo del primer terminal son las de esta tabla.

| Terminal | 0 | 1 |
|---|---|---|
| CLS | CBS | XS |
| CBXC | SBC | XS |
| CXX | SBC | XS |
| CXCB | SBC | XS |

Queda ventaja $\beta$. En cada ordinario se pone $LS$ debajo de $LS$ o $XX$, y $SL$ debajo de $SL$.

Para $k\ge2$ elegimos $j=2$ o 3 de la paridad de $k$ y $u=(k-j)/2\le h-1$. Debajo de cualquiera de los cuatro terminales de la tabla se admite $XXC$ con $j=2$ y $XX$ con $j=3$. La ventaja respectiva es cero o $\gamma$. Añadimos $v=\min(u,T)$ ordinarios con $XX$ abajo y sus estados reales arriba, $LS$ o $XX$.

En el ordinario siguiente, si arriba hay $LS$ o $XX$, usamos $BS$ para $j=2$ y $XS$ para $j=3$. Si arriba hay $SL$, usamos $SB$ y $SX$, respectivamente. Queda ventaja $\beta$. Añadimos $u-v$ ordinarios más con $XX$ abajo si se necesitan, en cuyo caso arriba ya hay $SL$. Terminamos como en la entrada corta. El caso par tiene una $C$ suelta tocando la segunda $X$ del terminal y una $B$ suelta en el especial. El impar no tiene sueltas. La cuenta de mixtas es $j+2u=k$ y se conservan todas las puras solicitadas.

## 3. Segundo grupo y transición

Con $n=1$ se usa solo el terminal derecho $(CBSB,XSB)$ por la paridad de $s$, pues $s\le1$ con la reserva $B$. Ambas direcciones admiten ambos signos. Cada terminal de salida del primer grupo llega a cualquiera de esos dos con algún signo, suficiente en ausencia de ordinarios.

En adelante $n\ge2$. Escribimos $t'=\lfloor s/2\rfloor$ en el segundo grupo, con $t'\le h$. Sean $a$ el valor de $t$ al final del primer grupo y $d$ el de $t'$ al comenzar el segundo. El segundo grupo tiene ahora **dos** terminales con $h-1$ ordinarios entre ellos. De esos ordinarios activamos $\min(t',h-1)$, numerados de izquierda a derecha. Hasta el máximo de esa cantidad se usan $SL$ para los inactivos antes del cambio y $LS$ después. Los posteriores se mantienen en $SL$.

### Caso $a\le d$

El terminal izquierdo tiene una $B$ y tres $C$, sin reserva. Si el máximo del primer grupo fue cero usamos $(BSC,XS)$ según la paridad de $s$. En los demás casos usamos $(SBC,SX)$. Ambas listas admiten ambos signos entre sus términos.

El terminal derecho tiene tres $B$ y dos $C$, con la reserva $B$ al final. Se usa $XXB$ cuando $t'=h$. En otro caso se usa $SLB$ antes del cambio y $LSB$ después. Si nunca hay $t'=h$ se conserva $SLB$ todo el tiempo. Así se dispone como un último paquete de $XX$ o puras seguido de la reserva. El total de mixtas es $2t'+(s\bmod2)$.

Para el enlace se usa el signo global $-$. El terminal antiguo $CLS$ del caso de máximo cero alcanza $BSC$ o $XS$. Los posibles terminales antiguos $CSL,CCXB,CXX,CXCB$ en los demás casos alcanzan $SBC$ o $SX$. Se ha perdido una $B$ en la nueva palabra. Por tanto, en los pasos locales siguientes necesitamos $+$, ya que se resta $(1,1)$ al par de incrementos.

En el medio solo se gana actividad. El último ordinario antiguo, si es $SL$, alcanza $SLB$ o $XXB$ con signo local $+$. Si es $XX$ necesariamente $a=h=d$ y sirve el paso a $XXB$.

### Caso $a>d$

El terminal izquierdo tiene tres letras de cada color, sin reserva. Su índice es $j=s-2\min(t',h-1)$. Se usan las listas
$$
 (SBCL,SXL,XXCB,XXX),\qquad (LSBC,LSX,XXCB,XXX).
$$
Entre 0 y 1 valen ambos signos en ambos sentidos. Si el mayor índice es al menos 2 se admite el signo $+$ al subir en la primera lista y $-$ al subir en la segunda, con los signos opuestos al bajar. En los índices 2 y 3 coinciden las dos listas. Si el máximo es menor se mantiene la primera. El terminal derecho es siempre $SB$ y reserva su última letra.

El enlace tiene signo global $+$. Como $d<a\le h$, el terminal izquierdo de llegada es $SBCL$ o $SXL$. Cualquiera de los terminales de salida $CSL,CCXB,CXX,CXCB$ los alcanza con signo positivo. El máximo cero no ocurre en esta rama. Se ha ganado una $B$. En lo restante se necesita por tanto el signo local $-$. Lo admite el medio, donde solo se pierde actividad, y el último ordinario antiguo, pues $SL$ y $XX$ llegan a $SB$ con signo negativo.

### Inventarios

En ambas ramas los dos terminales combinados dan los máximos de puras permitidos después de reservar la última $B$. En la primera rama el derecho sin la reserva utiliza solo parejas. En la segunda el derecho sin la reserva consta de una pareja $S$. Por tanto, las sueltas que quedan aparte de la reserva están concentradas en el terminal izquierdo. Se aplican el descenso, la proyección y la cuenta de las referencias. $\square$

El [control de prefijos](control_desfase_c.py) comprueba los signos e inventarios de las tablas.

[Registro](control_desfase_c.log) y [revisión con 199 comparaciones](REVISION_DESFASE_C_MAYOR.md). El [otro sentido de la desigualdad](DESFASE_C_MENOR.md) también está cubierto.
