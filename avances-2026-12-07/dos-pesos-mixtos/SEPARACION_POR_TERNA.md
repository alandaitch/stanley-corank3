# Una separación local en cada terna colineal

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Sea $N$ cualquier matroide simple de rango tres con pesos enteros positivos. Las rectas pueden tener cualquier tamaño. Consideramos todas las ternas de puntos colineales, también las contenidas en rectas mayores.

**Teorema.** Existe una constante absoluta explícita $L$ con la siguiente propiedad. Para cada terna colineal sean $x\le y\le z$ sus tres pesos. Supongamos que
$$
 L x\le y .                                                        \tag{1}
$$
Entonces el vector $h$ del dual de la expansión de $N$ es una O-sucesión pura. De hecho existe una pila con los rayos reales que inserta al final cualquier punto elegido entre los de peso máximo y tiene un bloque de masa máxima en un extremo de su última palabra.

La condición permite que los dos mayores de la terna pesen lo mismo. No pide comparación alguna entre puntos que nunca están juntos en una terna colineal. No exige un conjunto distinguido sin tres centros colineales. Admite cantidades arbitrarias de pesos y de puntos de cada peso. La constante es enorme.

Por ejemplo, en un sistema de ternas pueden elegirse varios niveles de pesos con razones sucesivas al menos $L$ y multiplicidades arbitrarias. Basta que el mínimo en cada terna aparezca una sola vez. El teorema también permite pesos intermedios sin separaciones globales cuando se cumple (1) en cada terna. Toda geometría simple de rango tres admite pesos que verifican (1), por ejemplo asignando potencias distintas de $L$.

Para otras hipótesis de separación véanse el [Teorema 3 de la raíz](../../RESULTADO.md), [SEP, §6.15](../../avances-2026-12-04/w2-fichas/RESULTADO.md) y [Base libre](BASE_LIBRE.md). SEP pide una cota sobre las masas de las rectas en un orden de puntos. Aquí basta la comparación entre los dos pesos menores de cada terna. El orden usado en la demostración puede incluir el adelanto de un punto muy pesado.

## 2. Herramientas y observaciones

Usaremos [Umbral absoluto](UMBRAL_ABSOLUTO.md), en adelante UA, con sus constantes $C,a_i,d_i,\kappa,\varepsilon,l$ y [Cociente acotado](COCIENTE_ACOTADO.md), en adelante CA. Las precisiones de salida están en [Salida máxima de NF](SALIDA_MAXIMA_NF.md) y [Salida máxima de CA](SALIDA_MAXIMA_CA.md). En concreto, en CA podemos pedir que la palabra del último libre tenga en un extremo un bloque de masa máxima, siempre que podamos ofrecer la entrada para el primer centro y el segundo que requiera la construcción. En esa entrada basta que uno de los bloques extremos de la primera palabra alcance la masa de la reserva solicitada, como en UA, §2.

Tomamos
$$
 \delta=\frac{1}{10C},\qquad L=1+10C.
$$
Si los pesos de una recta en cualquier restricción son $w_1\ge w_2\ge\cdots$, entonces para $i\ge2$ se tiene $w_{i+1}\le w_i/L$ siempre que exista el peso siguiente. Basta tomar la terna de índices $1,i,i+1$. Por suma geométrica,
$$
 \sum_{j>i} w_j\le \delta w_i\qquad(i\ge2).                        \tag{2}
$$
El carácter hereditario de (1) permite usar esto en cualquier subconjunto, sin exigir que se hayan conservado los dos mayores de la recta original.

Inducimos sobre el número de puntos con la salida máxima del enunciado. En rango menor que tres se usa el ideal vacío. La palabra de cualquier punto final en una restricción colineal con otros puntos consta de un solo bloque y satisface la salida.

Fijemos el punto final $f$ de peso máximo. Sea $W$ el mayor peso sin contar a $f$. En cualquier recta el segundo mayor peso es a lo sumo $W$. Por tanto los puntos de peso mayor que $\delta W$ no contienen tres colineales. Si una recta contiene dos de esos puntos, los otros suman a lo sumo $\delta W$. Este hecho se aplica también a las rectas por $f$, por grande que sea su peso.

## 3. Si hay un intervalo vacío

Consideremos los cuatro intervalos $[a_iW,d_iW]$ de UA, §3. Si uno de ellos carece de pesos, llamamos inferiores a los de peso menor que $a_iW$ y superiores a los de peso mayor que $d_iW$, incluyendo a $f$ entre los superiores. Hay al menos dos superiores. No hay tres superiores en una recta por (2) y $\delta<d_i$. Si no hay inferiores, el sistema es uniforme. Vale cualquier orden hasta $f$ con pesos no decrecientes y las palabras individuales en cualquier orden, pues cada bloque nuevo pesa a lo sumo la ventana. Elegimos al final un bloque máximo en el borde.

Si hay inferiores, los tomamos como base de CA. La masa de cada grupo de inferiores por un superior es a lo sumo
$$
 (1+\delta)a_i W.
$$
En efecto en la restricción de esa recta al superior y sus inferiores el segundo peso es menor que $a_iW$ y se aplica (2). Por definición de $a_i$ se cumple el umbral de CA con $B=d_iW$ y $R=1/d_i$.

Para cualquier primer superior $p$ que pida CA aplicamos la inducción a los inferiores con $p$ como último. Tiene peso máximo en esa restricción. Queda un ideal para los inferiores y, en la palabra de $p$, la proyección que sirve para su inserción. Una de las masas extremas es máxima. Por tanto alcanza la reserva de la recta por $p$ y cualquier segundo superior, porque esa reserva es precisamente uno de los bloques de la palabra de $p$ si existe. Esto también vale en rango menor que tres. La entrada requerida existe. Como hay al menos dos superiores, la inducción usó menos puntos. Aplicamos CA con salida máxima y último $f$. Esta palabra es ya la de $f$ en toda la geometría, por lo que se obtiene la conclusión.

## 4. Si se ocupan los cuatro intervalos

Esta vez se aplica directamente la construcción de UA, §§4–7, con algunas modificaciones de escala. **No se invoca su hipótesis global de peso mínimo para la nueva base.** Dividimos las masas por $\delta W$ en la prueba de las ventanas y escribimos $M=1/\delta=10C$ para el máximo sin $f$ en estas unidades. Los parámetros $W$ y $D$ de las fórmulas de UA serán aquí $M$ y la masa normalizada de la base que sigue.

Son base los puntos de peso normalizado menor que cuatro y centros los restantes, incluido $f$. En esta parte se admite base vacía. Se usan estas cotas.

- No hay tres centros colineales. Cada aporte de base en una recta por dos centros mide a lo sumo uno por (2).
- En una recta por un centro y solo letras de la base el grupo de base pesa menos de $4(1+\delta)\le5$, por (2) en la restricción correspondiente.
- Hay centros $G,I,\Gamma,\gamma$ en los cuatro intervalos de UA con $M$ en lugar de $W$. En particular $\gamma\ge\varepsilon M>4$.

**Elección del punto adelantado.** En la palabra final de $f$ un bloque de masa máxima tiene masa al menos $M$, y por tanto contiene un centro $g$ de peso $w(g)\ge M-1$. Elegimos ese $g$, aunque el máximo de los pesos individuales lo alcance otro. Aplicamos la inducción a todos los puntos de peso menor que $M/2$ junto con $g$ como último. El peso de $g$ es máximo allí. La restricción tiene menos puntos pues no contiene a $f$. A continuación se insertan los restantes puntos de peso al menos $M/2$ salvo $f$ en orden no decreciente, y finalmente $f$.

En la fila inmediatamente posterior a la de $g$ ponemos el bloque de $g$ en el extremo donde la palabra de $g$ tenía un bloque máximo. La longitud de su zona es la masa del grupo que formaba con el siguiente punto, y queda cubierta por ese máximo. Los demás bloques con centro pesan menos de $M/2+1\le w(g)$ y los ordinarios a lo sumo cinco. No hay más zonas. En todas las filas restantes mantenemos el bloque de $g$ en el mismo extremo físico. Su zona mide a lo sumo $w(g)+1-M/2\le w(g)$, así que se cubre con su propio bloque antiguo. Ésta es la única función del máximo fijo en UA, §4, además de aportar su misma masa individual a ambos lados de las comparaciones que comienzan desde ese extremo. En la última palabra el bloque de $g$ es máximo por elección, como pide la inducción.

**Comprobación de las hipótesis internas de UA.** Todo paso después de la primera fila con $g$ incorpora un centro de peso $w\in[M/2,M]$, máximo entre los presentes como letras salvo quizá $g$. Los bloques individuales con zona, aparte de $g$, tienen letra de peso en $(w-1,w]$. Los centros de peso inferior a $M/3$ no presentan zona. Se aplica UA, §5, con los mismos dos casos.

- En el caso P se usan los paquetes de tres bloques. Los minúsculos son ahora centros de peso en $[4,\kappa M)$, todos ya presentes antes de $g$. Los medianos tienen los mismos límites y excepciones de UA en la escala $M$. La cota para sus aportes por interior sigue siendo tres. Los ordinarios de la base tienen ahora masa a lo sumo cinco. En la tabla de UA, §6, sustituimos $q=1$ por $q=5$.
- En el caso M la masa $S$ de los $t$ minúsculos cumple $S\ge4t\ge r$ cuando $2t>r$, donde $r$ cuenta los medianos. Ésta es la desigualdad necesaria para compensar los aportes a los medianos. Se conserva $q=\kappa M+1$ pues ya supera cinco.

La distribución de parámetros, el hueco distinguido, las metas de relleno y las comparaciones de rangos son idénticas a UA, §§6–7. Los valores de $D$ o de los aportes pueden ser cero. En particular, para un inicio $z$ de interior con zona, el corte antiguo $y$ al final del relleno del mismo rango y el auxiliar móvil $A$, la estimación es
$$
 |z-y-A|\le2E+12l+2q+3h+40,\qquad
 h=M/l,\quad E=(h+3)(7\sqrt l+2).
$$
En P el aumento de ocho en el segundo miembro se absorbe porque $\varepsilon M\ge10^5 l$. Por ejemplo el error queda a lo sumo $\varepsilon M/5$, frente a $\varepsilon M\le A\le\kappa M/100$ y una guardia mínima de $\kappa M$. En M no cambia la cuenta. Así todas las zonas se verifican como en UA. El bloque máximo queda expuesto incluso cuando no hay paso después de la primera fila con $g$.

Se completa la inducción con los pesos originales de las rectas. El [Teorema 1 de la raíz](../../RESULTADO.md) da el ideal puro y la serie solicitada. $\square$

[Primera revisión independiente](REVISION_SEPARACION_POR_TERNA.md) y [segunda](REVISION_SEPARACION_POR_TERNA_B.md).
