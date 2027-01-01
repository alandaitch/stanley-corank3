# Orugas con tamaños pares y exceso de la clase liviana

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Resultado

**Teorema.** En [Orugas pares](ORUGAS_PARES.md), para $b<c$ pares positivos se admite cualquier cantidad de mixtas en cada fila, sin excluir las saturadas.

Retenemos las hipótesis sobre el matroide, los pesos y las componentes. Sea $b=2n=M$. Dejamos en una cola fija a la derecha las $(c-b-2)/2$ parejas $S$ de exceso. La parte activa usa $M,M+2$ letras de $B,C$. El parámetro $k$ de la última fila inferior, calculado antes de apartar la cola, satisface $k\le M-1$ porque $\#BBC\le\binom b2$. Por tanto no hay excepción inferior ni hace falta suponer alguna mixta superior.

La idea es reservar las dos marcas a la derecha mientras se pueda. Si un centro paga su arista entrante por $C$ y debe después pagar por $B$ a sus hijos, hace falta que el último bloque antiguo alcance el peso $\beta$. En esa fila ponemos la reserva entrante $C$ a la **izquierda**. Sus hermanos la usan también a la izquierda y se eligen sus palabras según la marca anterior y la presencia de hojas saturadas.

## 2. Palabras

Usamos $L=[BB],S=[CC],X=[BC]$. El índice $j$ cuenta las mixtas. Escribimos $u=n-1-\lfloor j/2\rfloor$ y $v=n-\lceil j/2\rceil$. La palabra inferior y las dos con reserva a la derecha son

$$
\begin{aligned}
 P_j &=(SL)^u\begin{cases}SB&j\text{ par},\\C&j\text{ impar}\end{cases} X^j S &&(0\le j<M),\\
 D_j &=P_j B &&(0\le j<M),\\
 R_j &=(SL)^v\begin{cases}C&j\text{ par},\\ SB&j\text{ impar}\end{cases} X^j C &&(0\le j\le M).
\end{aligned}
$$

También ponemos $N_j=X^j(SL)^{n-j/2}S$ para $0\le j\le M$ par. Las palabras con reserva $C$ a la izquierda son

$$
\begin{aligned}
 A_j &= C X^j\begin{cases} C&j\text{ par},\\ BS&j\text{ impar}\end{cases}(LS)^v &&(0\le j\le M),\\
 H_j &= C X^j\begin{cases} C(LS)^u BSB &j\text{ par},\\ (SL)^u SB&j\text{ impar}\end{cases} &&(0\le j<M),\\
 Z &=CCX^M .
\end{aligned}
$$

Para $0\le j\le M-2$ definimos $E_j$ reemplazando solo la copia final $LS$ de $A_j$ por $SL$. Esa copia existe porque $v\ge1$. Finalmente $E_{M-1}=CX^{M-1}SB$.

Cada palabra superior tiene $M,M+2$ letras y las mixtas indicadas. En $Z$ el índice es $M$. En $P_k$ hay una $B$ menos y, cuando queda una $C$ suelta, está junto a $X^k$ con $k$ impar. En $N_j$ no hay sueltas. Para las demás palabras, retirada la reserva, hay una individual y todas las puras posibles, **salvo** en $H_j$ con $j$ par. Allí hay una $C$ y dos $B$ individuales. La usamos solo si el centro tiene además una arista saliente de marca $B$. En ese caso las $M-j$ letras $B$ fuera de las mixtas no pueden emparejarse todas, y como son pares en número quedan al menos dos sin pareja. Por tanto la capacidad alcanza también allí. La misma arista saliente de marca $B$ impide que el índice sea $M$ en ese centro.

## 3. Orden y elección de las reservas

En una transición de base el signo positivo permite insertar el centro anterior por la derecha y el negativo por la izquierda, según [Estrellas, §2](ESTRELLAS.md). La tabla siguiente da todas las comparaciones necesarias entre listas activas. Cada letra representa cualquiera de sus índices permitidos. Las letras dentro de una celda son alternativas.

| Origen | Destino | Signo |
|---|---|---|
| $P$ | $N,D,R$ | $+$ |
| $N$ | $N$ de índice no decreciente | $+$ |
| $N$ | $D,R$ | $-$ |
| $D,R$ | $R$ | $+$ |
| $R$ | $D$ | $-$ |
| $D,E,H$ | $D$ | $+$ |
| $R,A$ | $A,H$ | $-$ |
| $D$ | $Z,E$ | $-$ |
| $Z$ | $A,H$ | $+$ |
| $E$ | $E_j$ con $j<M-1$ | $-$ |
| $E$ | $E_{M-1}$ | $+$ |

Comenzamos con los aislados de índice par en palabras $N$, en orden de índice no decreciente. Los aislados impares se ponen a continuación con $R$, pues les queda una $C$ suelta. Las raíces de las componentes usan $D$ si salen por $B$ y $R$ si salen por $C$. Todas las aristas se dirigen desde un vértice del camino hacia sus hojas o su sucesor. Un vértice del camino sin aristas salientes es terminal y se trata como otra hoja. Se puede entrar a una raíz desde $P,N,D,R$ por la tabla. Al terminar una componente la última fila es $D$ o $R$ y se libera al progenitor anterior.

Después de cada vértice con hijos colocamos todas sus hojas y luego el sucesor del camino si tiene a su vez hijos. Llamamos a esa lista la de sus hijos. Se procede así.

- **Salidas por $B$.** Todos los hijos usan $D$. El progenitor es de tipo $D,E,H$ y el signo es positivo. En efecto, si tiene una arista entrante de marca $C$, se habrá usado la regla de cambio que sigue.
- **Salidas por $C$ sin cambio inmediato a $B$.** Si no hay sucesor con hijos, o este saldrá por $C$, todos los hijos usan $R$ con signo positivo. El progenitor es de tipo $D$ o $R$.
- **Salidas por $C$ con sucesor que saldrá por $B$.** Todos los hijos reservan $C$ a la izquierda. El último, que es el sucesor, tiene índice menor que $M$ y debe terminar en $B$ o $L$ para el paso siguiente. Se distinguen tres casos.
  1. Si el progenitor es $R$, sus hojas usan $A$ y el sucesor usa $H$. Todos estos pasos tienen signo negativo.
  2. Si es $D$ y no hay hojas de índice $M$, se usa $E$ en todos los hijos. La llegada al primero es negativa. En los siguientes se usa el signo de la tabla según el destino.
  3. Si es $D$ y hay alguna hoja de índice $M$, se coloca una de ellas primera con $Z$, entrando con signo negativo. Las demás hojas, incluidas las de índice $M$, usan $A$ y el sucesor usa $H$. El primer paso desde $Z$ es positivo y los demás son negativos.

Si el sucesor es el único hijo se aplica el caso 1 o 2 directamente a él. El orden se puede elegir hacia adelante porque se conocen de antemano los índices, la presencia de hojas saturadas y la marca de salida del sucesor. La selección no afecta la geometría de las aristas.

## 4. Prueba de las comparaciones

Medimos el exceso $z$ de cantidad de $B$ sobre cantidad de $C$ en un corte de longitud $m$. Para signo positivo, a igual longitud se permite aumento de $z$ en 0 o 2 y al avanzar una letra cambio de valor absoluto uno. Para negativo, a igual longitud se permite cambio de 0 o $-2$ y al retroceder una letra cambio de valor absoluto uno. Están abiertas las puras de origen y cerradas las de destino. Cuando falta una longitud interior en el destino, están ambas vecinas. Si dos palabras siguen un patrón común de $z$ en sus cortes y sus valores a longitudes vecinas difieren en uno, sirven ambos signos entre ellas a igual longitud total. Es el criterio de [Marcas impares, §3](MARCAS_IMPARES.md).

Sea $d=4n$. Tomamos el patrón $f$ por residuos $0,1,2,3$ módulo cuatro con valores $0,-1,-2,-1$, respectivamente. Las palabras $R,A$ siguen $f$. En efecto, las rachas $X$ se leen en longitudes impares con valor $-1$. Las copias de $SL$ desde un múltiplo de cuatro y las de $LS$ desde el residuo dos recorren los valores de $f$. Los bloques que las unen conservan el patrón según las paridades en las fórmulas.

Las palabras $D,P,E_{M-1}$ siguen el patrón $g$ de la tabla hasta su final. Las $E_j$ con $j<M-1$ siguen $e$. Los tres patrones coinciden con $f$ hasta la longitud $d-2$.

$$
\begin{array}{c|rrrrr}
 m &d-2&d-1&d&d+1&d+2\\\hline
 f &-2&-1&0&-1&-2\\
 g &-2&-1&-2&-3&-2\\
 e &-2&-3&-4&-3&-2
\end{array}
$$

La diferencia se obtiene de los finales $SB$ para $g$ o $S$ para $P$, y del final $SL$ para $e$. Los pasos $e\to g$ y $g\to f$ aceptan signo positivo. Los inversos aceptan negativo. Vale también la versión positiva con origen $P$ una letra más corto. En efecto las diferencias a igual longitud son cero o dos en el sentido ascendente, y al comparar cada valor del patrón menor con el inmediato siguiente del mayor la diferencia tiene valor absoluto uno. No usamos un paso directo entre $e$ y $f$.

En $N$ cerrado se tienen todos los cortes pares. Su valor vale cero en los múltiplos de cuatro y cero o $-2$ en los de residuo dos, con $-2$ en la longitud final. Abriendo puras se agregan cortes impares de valor $-1$. Al entrar desde $P$ se copian las longitudes pares y se aumenta una unidad en las impares, incluida $d+1$ cuyo valor $-3$ pasa a $-2$. Al salir hacia $R,D$ se usa la misma longitud o la anterior. En la misma longitud $f$ y $g$ conservan el exceso o lo reducen en dos. Cuando falta la longitud de llegada, $f(m-1)$ difiere en uno del valor antiguo. Lo mismo vale para $g(m-1)$, pues la única excepción potencial sería $m=d+2$, longitud que nunca falta. Dentro de $N$ se sustituyen copias $SL$ por $XX$ en sentido creciente, con signo positivo.

Los $H_j$ de índice par siguen $g$. Para los de índice impar, antes del final $SB$ comienzan como $g$ y a partir de $CX^j$, de longitud $3\bmod 4$, repiten $SL$. Cada copia en este tramo tiene valores abiertos $-2,-3,-2,-1$ en los residuos $0,1,2,3$, respectivamente. En el tramo anterior al final $SB$ estos valores coinciden con $f$ o están dos por debajo. Cuando falta una longitud de este tramo en el destino $H$, se trata de un residuo 0 o 2 interior a $S$ o $L$. El corte anterior da $-1$ o $-3$, respectivamente. Esto prueba $f\to H$ con signo negativo. Para $H\to g$ con signo positivo la longitud igual aumenta en cero o dos, y si falta se usa la siguiente. En los cuatro residuos del tramo, los valores siguientes de $g$ son $-1,-2,-1,0$ o el valor de la cola de la tabla. Difieren en uno del exceso antiguo. El final $SB$ es común al patrón $g$.

Finalmente $Z$ tiene cortes de longitudes 1 y todas las pares positivas, de valores $-1$ y $-2$ respectivamente. Para entrar desde $D$ con signo negativo se conserva la longitud en los pares y se retrocede uno en los impares mayores que uno. Para salir de $Z$ hacia $A,H$ con signo positivo, la longitud uno conserva su valor. En cada longitud par positiva el destino tiene valor cero o $-2$ si hay corte, y si falta la longitud la siguiente tiene valor $-1$ o $-3$. Esto termina la verificación de la tabla.

## 5. Cierres de borde

En las filas de los hijos se mantiene al progenitor tocando la reserva. Solo el paso al primer hijo necesita un signo fijado por el lado elegido. Para los demás se puede insertar por fuera del progenitor sin separar su pago, por [Estrellas, §2](ESTRELLAS.md). Al cambiar de progenitor se puede abrir en el origen el pago anterior, lo que solo añade cortes a comprobar. Para cerrar por $C$ a izquierda o derecha basta que el primer o último bloque antiguo pese al menos $\gamma$, siempre cierto. Para cerrar por $B$ a la derecha el último bloque antiguo pesa al menos $\beta$ porque en $D,E,H$ se termina en $B$ o $L$, incluso contando las aperturas. Por tanto se aplica el argumento de [Orugas impares, §4](ORUGAS_IMPARES.md). El signo negativo de $R$ a $D$ se usa solo en entradas sin obligación de cerrar una arista.

La cola admite las aperturas de puras necesarias y permanece fuera de las listas de centros. El descenso de $P_k$, la proyección de la base y la realización de los perfiles dan el resultado como en Orugas pares. $\square$

[Control complementario](control_orugas_pares_c.py) y [registro](control_orugas_pares_c.log) para las 434 comparaciones de $n=1,2$. La prueba por residuos se aplica a todo $n$.


[Revisión independiente](REVISION_ORUGAS_DESIGUALES.md).
