# Eliminación del último cambio excepcional en orugas

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado y regla de masa

**Teorema.** En [Dos tramos para orugas](ORUGAS_CB_TRAMOS.md), en adelante DT, se retira la condición sobre los interiores $BC$ de índice $2n-1$. En consecuencia para $b=2n$, $c>b$ impar y $\beta\ge\gamma$ sirven todas las orugas del marco de [Orugas impares](ORUGAS_IMPARES.md), con marcas salientes constantes en cada progenitor.

Por [Pesos separados](ORUGAS_CB_SEPARADAS.md) basta tratar $\gamma\le\beta\le2\gamma$. Se mantienen las hipótesis de DT y toda su notación. A la regla de DT, §2, se añade que para la misma longitud se permite aumentar el exceso $z$ en 4 con $+$ y disminuirlo en 4 con $-$. La diferencia de masa absoluta es $2(\beta-\gamma)\le\beta$.

Consideremos un interior $BC$ con $j=2n-1$ y sin ninguna pareja real $S$. En su parte activa dispone de una $B$, dos $C$ y $2n-1$ mixtas. La reserva entrante es la primera $B$.

Si viene de $Z_a$ usamos $B X^{2n-1} C C$ con signo $+$. Hasta la longitud $4n-1$ hay cortes en todas las longitudes impares con valor $1$. Todos los cortes internos de $Z_a$ tienen longitud impar y valor $1,-1$ o $-3$. Así sirve la comparación a igual longitud y se obtiene $P_n$. Se continúa por DT, §3.

Si viene de $R_t$ usamos
$$
 D=B C C X^{2n-1}
$$
con signo $-$. Desde la longitud 1 se puede usar el origen. Desde la longitud 2 de valor 0 o $-2$ se puede usar la longitud 1 de valor $1$. Desde la 3 se conserva el corte, de valor nuevo $-1$. Después solo hay cortes impares de valor $-1$ en el destino. Conservamos las longitudes impares y retrocedemos una desde las pares. Así se cubren las posibilidades de $R_t$.

En lo que sigue el progenitor tiene palabra $D$. Todas sus aristas salientes son de marca $C$. Conservamos el lado que se elige para sus hijos durante toda la lista. Las inversiones indicadas solo cambian la lectura en las comparaciones, con el intercambio correspondiente de los signos.

## 2. Índices positivos y cambios de marca

Si hay una hoja de índice positivo, ponemos primero las hojas por índice **no creciente**, con las palabras $A_{\lceil j/2\rceil}$ de DT, §3. Entramos a derecha con $+$. La primera hoja tiene corte de longitud 2 y valor 0. Usamos ese corte para las longitudes 1 y 2 de $D$. Desde las impares internas posteriores usamos la siguiente par de valor 0 o $-2$. Entre hojas usamos $-$ por DT, §2. Una vez pasada la última hoja se continúa como en DT, §§3.1–3.2, incluso para una salida de componente.

Si no hay hojas y el hijo interior es $CC$, se llega a izquierda con $-$ a las palabras $q$ de DT, §3.1, que empiezan por $C$. Si es saturado se usa $CX^{2n}$, también de tipo $P_0$. En efecto en longitud 1 el destino tiene valor $-1$. Desde la longitud 2 de valor 0 usamos la 1. Para las demás impares internas conservamos la longitud o usamos la anterior, de valor 0 o $-2$. Al emitir el nuevo progenitor se vuelve a las reglas de $P_0$.

Definimos la palabra con reserva derecha
$$
 V=LS(SL)^{n-1}C.
$$
Esta palabra de índice cero recibe de $D$ con $+$. Desde las longitudes 1 y 2 se usa el primer corte par, de valor 2. En las impares internas posteriores se usa la siguiente par, como antes. Entre copias de $V$ se admiten ambos signos, incluso abriendo todas las puras en el origen y cerrándolas en el destino.

Si las hojas son todas de índice cero, o no las hay, y el hijo interior es $CB$, usamos reserva derecha en toda la lista. Las hojas usan $V$. El interior usa
$$
 B S W B T C\quad(j\text{ par}),\qquad
 X C X^{j-1} B T C\quad(j\text{ impar}).
$$
En la primera palabra se puede abrir la $S$ si no es real. Las capacidades son las de las palabras $CB$ de DT. La nueva palabra es $R_1$. En el primer grupo el corte de longitud 1, si está, vale $1$, el de longitud 2 si está vale 0 y el de longitud 3 está siempre y vale $-1$. En lo sucesivo se sigue $q$. Desde $D$ se llega con $+$. Para sus dos primeros cortes se usan respectivamente la longitud 1 o 2 y la longitud 3. Se mantienen las demás longitudes impares o se usa la siguiente par. Desde $V$ se llega con $-$. En longitud 1 se conserva el corte si existe y en otro caso se usa el origen. La longitud 2 de valor 2 usa la 2 o la 1. La longitud 3 de valor $1$ usa la 3. Desde la longitud 4 se sigue la comparación con $q$, usando la longitud anterior cuando falta la misma. El nuevo centro puede emitir $B$ por DT, §4, pues el primer bloque es $B$ o $X$.

## 3. Hojas de índice cero antes de un CC o al final

Solo quedan listas con una o más hojas, todas de índice cero, y a lo sumo un interior $CC$ después.

**Si cada hoja tiene al menos tres $C$ libres**, las tres $C$ individuales están disponibles y usamos para todas $CCL(SL)^{n-1}C$ con reserva izquierda. Es $q$. Se llega igual que en §2 para un único hijo $CC$. Las siguientes hojas y el eventual hijo $CC$ reciben con $-$ por la misma regla, incluida la palabra $CX^{2n}$ de un saturado. Una salida por la última hoja es $R_0$.

**Si alguna hoja solo tiene la $C$ de reserva libre en ese color y hay al menos dos hojas**, empezamos por esa hoja con $V$ a derecha, manteniendo cerrada su primera $S$. Las demás usan la palabra ordinaria $(SL)^n C$ a derecha. La comparación de $V$ a la segunda hoja admite $-$. Desde la longitud 1 usamos el origen. Desde la 2 se pasa de valor $2$ a $-2$ por §1. La longitud 3 no es corte antiguo porque la primera $S$ está cerrada. Desde la 4 los tramos coinciden. Se continúa según DT, §3.

**Si hay una única hoja, solo tiene una $C$ libre y puede abrirse alguna $L$**, usamos $BSB(SL)^{n-1}C$ a derecha. Conservamos la primera $S$ cerrada. Recibe desde $D$ con $+$ como la palabra $CB$ par de §2 con $j=0$. Esta palabra es $P_1$ y $R_1$. Si sigue un hijo $CC$, hacemos la comparación positiva desde $P_1$ como si se tratara del primer hijo, conservando en realidad al progenitor ya insertado. Si termina la componente se sale con $R_1$.

**Si hay una única hoja y solo tiene una $C$ libre, con todas las $L$ reales**, podemos usar $V$ a derecha o bien
$$
 Y=C(SL)^n
$$
a izquierda. Para $Y$ se llega desde $D$ con $-$. Las longitudes impares pasan a $-1$ o $-3$ y la 2 usa la 1. Conservamos cerradas todas las puras de la hoja, pues son reales. Para las siguientes comparaciones al usar $Y$ podemos invertir la orientación. Así la reserva queda a derecha y se sale desde
$$
 Y^{\rm rev}=(LS)^n C .
$$
Esta última palabra llega con $-$ a cualquier $A_t$. Los únicos cortes internos antiguos están en las longitudes pares, con valor 2 en residuo 2 y 0 en residuo 0. Se conserva la longitud en todos ellos por la nueva regla de §1.

## 4. Continuación tras la hoja con todas las puras cerradas

### Si sigue un interior CC

Si $j<2n$ y $h\ge1$, usamos $V$ y entramos al interior con $-$ en la palabra $q$ de DT, §3.1, modificada moviendo al comienzo una de las copias de $SL$ que contiene $T$. Así la longitud 2 está disponible y la longitud 3 no existía en el origen. La longitud 2 pasa de 2 a $-2$. Desde la 4 usamos la regla dentro de $q$. La reserva sigue a derecha.

Si $j=2n$ o $h=0$ usamos $Y$ y su lectura invertida. Para $j=2n$ usamos el destino $X^{2n} C$ y para $j=2n-1$ el destino $X^{j-1}BCXC$. Para $j=2n-2$ con la única $L$ real usamos $X^j CCLC$. Todos son $A_t$ y al invertir la orientación dan los tipos $P$ de DT, §3.1. Si $j=2n-2$ y la $L$ no es real, usamos $CBBC X^j C$. Es $A_n$, con las dos $B$ libres y tres $C$ libres, y al invertir se obtiene $CX^j C B B C$, de tipo $q$. Esto incluye $n=1$.

### Si termina la componente

Para toda raíz de tipo $A_u$ de DT, §6, usamos la lectura invertida de $Y$ y el signo $-$. En el único caso en que puede faltar la longitud $4n$, se usa la longitud $4n-1$ de valor $-1$.

Si la nueva raíz usa el cambio $BC$ de DT, §5.2, salimos de $Y$ sin invertir con signo $-$. En $Y$ las únicas longitudes internas son impares, con valor $-1$ en residuo 1 y $-3$ en residuo 3. Las palabras de §5.2 tienen todos los cortes pares y sus valores son 0 o $-2$. Usamos en cada caso el corte anterior, con variación de exceso en $\{-1,1,3\}$.

Si la raíz usa DT, §5.1, tomamos $V$ y usamos $u=0$ en el destino. Se llega con $-$. Desde la longitud 2 de valor 2 usamos la 1 de valor $1$. A partir de la 4 estamos en el patrón $q$ por ambos lados y se usa la longitud anterior cuando falta la misma.

Así se obtienen todos los enlaces. No hace falta una nueva entrada inferior porque $D$ solo se usa en un interior. El cambio de lado en la primera comparación con un hijo de $D$ es libre, pues la marca $C$ pesa a lo sumo cualquier bloque del origen. Mientras el progenitor sigue en la reserva no se lo traslada. En todas las inversiones se refleja la comparación completa con la regla de DT, §2. El inventario de las ternas, el argumento de ventanas y la cuenta de serie y pureza se mantienen como allí. Esto prueba el teorema. $\square$

El [control de las ventanas del apéndice](control_orugas_cb_completo.py) reutiliza las funciones del control de DT. Añade 112 comparaciones de prefijos para $n=1,2$ con la regla ampliada del §1.

[Revisión](REVISION_ORUGAS_CB_COMPLETO.md) y [registro](control_orugas_cb_completo.log).
