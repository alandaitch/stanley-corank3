# Tres parejas grandes en dos contracciones consecutivas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con pesos enteros positivos. Cada recta tiene a lo sumo tres puntos. Elegimos un primer punto de peso arbitrario. Los demás tienen pesos $a_1\ge\cdots\ge a_m$. Prolongamos con ceros.

**Teorema.** Si
$$
 a_i\ge a_{i+2}+a_{i+4} \qquad(1\le i\le m), \tag{1}
$$
hay una pila de contracciones reales en un eje. Se borra primero el punto elegido y luego en el orden indicado hasta quedar una recta. En particular el vector $h$ del dual de la expansión es una O-sucesión pura.

Así pueden repetirse dos veces los términos de una sucesión de Fibonacci. Para una razón uniforme entre pesos consecutivos basta $\sqrt{(1+\sqrt5)/2}$, pues la suma de sus potencias de exponentes $-2,-4$ es uno. La prueba es a mano.

La idea es mantener los dos extremos de [DOS_RAYOS](DOS_RAYOS.md) y permitir un tercer salto grande. La posición de ese salto queda fijada para poder seguir al piso siguiente.

## 2. Orden de cada piso

En la transición que borra a continuación un punto $q$ de peso $b$, la lista actual $P$ consiste en las partes de la contracción por el punto previo $p$. Son puntos individuales y parejas. Incluye a $q$. La nueva lista $R$ es la contracción por $q$ y ya no lo incluye. El paso solo hace falta si el conjunto de puntos de $P$ tiene rango tres. Las dos listas tienen al menos dos partes. Cada una tiene su propio orden.

En cada lista llamamos grandes a las partes que superan el peso del siguiente punto que se borrará. Si ya no hay borrado siguiente podemos usar el mayor peso que quede para definir la regla. Indicamos por $P_1,P_2,\ldots$ las partes por orden no creciente de masa. Usamos la misma convención para $R$. Queremos las dos mayores partes en los extremos. Cuando hay tres grandes, pedimos además que la tercera esté pegada **a la segunda**. El resto del orden es libre. Podemos reflejar la lista completa.

Recordemos el test. Con masa $W$ en $P$, un corte propio $l$ de $R$ necesita un corte de $P$ en $[l,l+b]$. Por eso cada parte de $P$ de masa $h>b$ con comienzo en $s$ prohíbe los cortes de $R$ en
$$
 (s,s+h-b).
$$
En efecto, si falla la ventana, queda estrictamente dentro de una parte. Si se evita todo intervalo prohibido, los testigos son propios porque $0<l\le l+b<W$.

Los dos extremos siempre se pueden cubrir en alguna orientación de $R$. Para una pareja de $P$ de masa $h>b$, cada miembro pesa al menos $h-b$. Al menos uno sigue en $R$. **Si hay dos de esas parejas**, para la mayor de ellas queda un miembro de peso al menos $P_1-b$. Para las dos juntas quedan al menos tres miembros de peso al menos $P_2-b$. Por tanto $R_1\ge P_1-b$ y $R_2\ge P_2-b$. Esto garantiza la orientación que enfrenta los extremos del mismo índice. La orientación cruzada requiere además $R_2\ge P_1-b$. Verificaremos esta última condición cuando se use. Si hay hasta dos grandes en $P$ basta la orientación del mismo índice. Queda libertad para imponer en $R$ la regla sobre su tercera parte.

## 3. La única forma de tres parejas grandes

Medimos en unidades de $b$ en toda esta transición. Los puntos de $P$ pesan
$$
 1,\ x,\ y,\ z,\ t,\ldots
$$
en orden no creciente. Por (1) se tiene $y+t\le1$.

Toda pareja grande que evita al punto de peso uno debe tocar a $x$ o a $y$. Si hay dos, la que toca a $y$ debe ser la de $y,z$, pues su compañero no puede ser $x$ ni pesar a lo sumo $t$. Queda para $x$ un compañero de peso $v\le t$. Así hay a lo sumo tres parejas grandes y si hay tres sus masas son
$$
 1+u,\quad x+v,\quad y+z,\qquad u,v\le t.
$$
Las letras nombran puntos distintos, incluso en empates. Se tiene $z>t$ y $x>y$ por $y+z>1$, $x+v>1$ y $y+t\le1$.

En $R$ el punto de peso $u$ queda individual. En efecto, $p,q$ y ese punto ya forman una recta de tamaño tres. Los de pesos $y,z$ no pueden estar emparejados entre sí, pues ya lo estaban por $p$.

En este caso se puede usar cualquiera de las dos orientaciones de $R$. En efecto
$$
 P_1-1\le\max(u,v,z)=z .
$$
Entre los tres puntos de pesos $x,y,z$ hay al menos dos partes de $R$ y por tanto $R_2\ge z$.

## 4. Evitar el tercer intervalo

Por reflexión tomamos $P_2$ al principio y $P_3$ inmediatamente después. Sea
$$
 L=P_2,\qquad U=P_2+P_3-1 .
$$
Hay que evitar el intervalo abierto $(L,U)$ con los cortes de $R$. La suma de las dos menores parejas grandes no supera la de las otras dos que se elijan. En particular,
$$
 1<L<U\le x+v+y+z-1\le x+z,\qquad U\le y+z+u . \tag{2}
$$

Si $R_1\ge U$, ponemos esa parte primera. Todos los cortes posteriores sirven. Podemos respetar la posición de $R_3$ junto a $R_2$ si hace falta.

En adelante $R_1<U$. Entonces los tres puntos de pesos $x,y,z$ están en partes distintas, pues una pareja de $x$ con $y$ o $z$ alcanzaría $U$ y ya excluimos la otra. De aquí $R_1\ge x$, $R_2\ge y$, $R_3\ge z$. Además $R_2\le1$ porque toda pareja que no use $x$ tiene masa a lo sumo $y+t$ salvo la pareja prohibida de $y,z$.

- Si $R_2+R_3\ge U$, empezamos por $R_2,R_3$ y terminamos por $R_1$. Se pasa de un corte a lo sumo uno a otro de al menos $U$. Sirve también cuando $R$ tiene tres partes grandes respecto del peso siguiente $x$.
- Si $R_2+R_3<U$, ya no hay tres grandes en $R$, pues $U\le x+z\le2x$. Si $R_1\le L$, comenzamos por $R_1,R_3$ y terminamos por $R_2$. Basta $R_1+R_3\ge x+z\ge U$.

Resta $R_2+R_3<U$ y $L<R_1<U$. Usaremos al principio
$$
 R_2,\ u,\ R_3,
$$
y dejaremos $R_1$ al final. La parte individual $u$ es distinta de esas tres por $u\le t<z\le R_3$. Por (2), $R_2+u+R_3\ge y+u+z\ge U$. Falta comprobar $R_2+u\le L$.

Si $1+u\le L$, sirve $R_2\le1$. En el otro caso $P_1=1+u$. Escribimos $\delta=x+v-1$. Entonces $U=y+z+\delta$ y $L\ge1+\delta$. De $R_2+R_3<U$ y $R_3\ge z$ sale $R_2<y+\delta$. Así
$$
 R_2+u<y+u+\delta\le1+\delta\le L .
$$
Esto resuelve todas las transiciones. En la lista siguiente se mantiene la regla de §2, aun cuando haya nuevamente tres parejas grandes. Las ventanas y el balance de contracciones de [DOS_RAYOS, §3](DOS_RAYOS.md) concluyen la prueba. $\square$

## 5. Intentos y límites

Con dos extremos solos falta controlar $(L,U)$. Tampoco se puede fijar una de las dos listas en un orden arbitrario.

- Con $b=30$, si fijamos $P=(4,60,14)$ donde la pareja de 60 incluye a $q$, los otros dos puntos pueden emparejarse en $R$. Quedan las masas 18 y 30. Ninguna es un corte admisible entre los dos cortes de $P$, que son 4 y 64.
- Si fijamos $R=(4,29,26)$ y $b=30$, las parejas de $P$ pueden sumar 30 y 59, con pesos $4+26$ y $29+30$. El único corte tendría que estar en $[4,34]\cap[33,63]=[33,34]$. No hay ninguno.

Ambos datos se realizan tomando solo las ternas indicadas por los dos centros y completando con rectas de dos puntos. Son obstrucciones al orden fijo. El argumento positivo necesita $y+t\le1$. Si se elimina esa condición pueden existir cuatro parejas grandes y dos intervalos interiores a evitar a la vez.

[Revisión independiente](REVISION_TRES_PAREJAS.md).

**Continuación del 19 de diciembre.** [Paso doble](TRES_PAREJAS_DESPLAZADAS.md) admite otra condición local junto a la de este teorema y resuelve un caso en que la mayor parte no puede quedar en las puntas.
