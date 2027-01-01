# Un paso doble para tres parejas grandes

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Usamos las convenciones de [Tres parejas](TRES_PAREJAS.md) del 13 de diciembre. Las rectas tienen a lo sumo tres puntos. Se borra primero un punto arbitrario y luego los demás en orden de pesos no creciente $a_1,\ldots,a_m$, completados con ceros. Por lo tanto el orden de inserción es por peso creciente con último punto libre.

**Proposición.** Hay pila anidada en ese orden si para cada $i\ge1$, escribiendo
$$
 (b,x,y,z,t,f)=(a_i,a_{i+1},a_{i+2},a_{i+3},a_{i+4},a_{i+5}),
$$
vale al menos una de las dos opciones
$$
 \begin{array}{ll}
 \text{A.}&y+t\le b,\\
 \text{B.}&z+t\le b,\quad x+f\le b,\quad
 f\le\max(x-y,y-z).
 \end{array}
$$

Para pesos enteros positivos esto implica la conjetura de Stanley en esta familia por el Teorema 1 de la raíz. La opción A sola era el teorema de TRES_PAREJAS. La opción B admite algunas transiciones que obligan a abandonar los dos bloques mayores en los extremos. TRES_PAREJAS_LIMITE.md muestra por qué no se puede insistir en esa regla al debilitar A. Esta proposición no cubre todos los casos de $z+t\le b$.

## 2. La regla que se conserva

Sea $P$ la palabra antes de borrar el punto de peso $b$, y $R$ la del centro de peso $b$. En cada palabra nombramos sus bloques en orden de masa no creciente, $P_1,P_2,\ldots$ o $R_1,R_2,\ldots$. Usamos sus nombres para las masas y distinguimos puntos incluso con pesos iguales. Un bloque grande en $P$ supera $b$. En $R$ el umbral es $x$. Un bloque de $P$ que empieza en $d$ y pesa $h>b$ prohíbe a los cortes de $R$ el intervalo abierto $(d,d+h-b)$. Los demás bloques no restringen los cortes.

Al comenzar una etapa podemos elegir $P$ con sus dos mayores bloques en las puntas. Si hay tres grandes pedimos algo adicional. La dupla $P_2,P_3$ ocupa la punta opuesta a $P_1$ y se puede elegir cualquiera de sus dos órdenes sin perder los pasos previos. En la variante que empieza con $P_3$, el bloque $P_2$ queda en la segunda posición. La primera palabra puede elegirse así. Se puede reflejar toda la pila parcial, pues un intervalo $[l,l+b]$ pasa a $[W-b-l,W-l]$ si $W$ es la masa de la fila anterior. La cota de tres grandes vale en cada fila por la opción A o B de su propio índice. Para A usamos directamente TRES_PAREJAS, §§2–4. Allí la prueba de la transición solo requiere $y+t\le b$ en el índice actual y conserva esta regla reforzada. En efecto, si $R$ tiene tres grandes, las únicas ramas posibles de aquel §4 son $R_1\ge U$ o $R_2+R_3\ge U$ con $R_2\le 1$. En la primera la dupla está en la punta libre. En la segunda, tanto $R_2$ como $R_3$ quedan por debajo de $L$ y se puede empezar por cualquiera, con la misma suma al completarla. El argumento para los extremos usa que las tres puntas candidatas superan $x$, y todo exceso en $P$ es a lo sumo $x$. Si $P$ tiene hasta dos grandes, incluso bajo B, se aplica la misma cuenta de los extremos del §2 de aquella nota. Si en este paso $R$ tiene tres grandes, también se puede intercambiar su segunda y tercera parte por la cota de los excesos. Terminamos en cuanto el resto es colineal.

## 3. Tres grandes bajo B cuando falla A

Normalizamos $b=1$. Entonces $y+t>1$, $z+t\le1$, $x+f\le1$, y en particular $t>f$. Cada pareja grande que evita el punto de peso uno toca a $x$ o $y$, y usa solamente puntos entre $x,y,z,t$. Hay a lo sumo tres grandes. Si hay tres, son
$$
 1+u,\quad x+v,\quad y+w,\qquad \{v,w\}=\{z,t\},\qquad 0<u\le f.
$$
En $R$ queda suelta $u$. No se repiten las parejas $x,v$ ni $y,w$ por unicidad de la recta de cada par.

Por inversión escribimos $P_2,P_3$ al principio y $P_1$ al final. Para los dos intervalos extremos sirve cualquier orientación de los dos mayores de $R$, pues $P_1-1\le z$ y $R_2\ge z$ por los tres puntos $x,y,z$. Si $R$ tiene tres grandes, también $R_3>x$ permite intercambiar $R_2,R_3$ en la punta sin perder el control de los extremos.

Queda evitar el intervalo central $(L,U)$, donde
$$
 L=P_2,\qquad U=P_2+P_3-1.
$$
Se tiene $U-L\le u$, y
$$
 U\le\min(x+v+u,\ y+w+u,\ x+v+y+w-1)\le x+y .
$$

Si $R_1\ge U$ empezamos con $R_1$, respetando la regla. En adelante $R_1<U$, por lo que $x,y$ están en bloques distintos. Hay al menos tres bloques en $R$, pues $u$ va suelta.

Si $R_2\le L$ y $R_2+R_3\ge U$, empezamos con $R_2,R_3$ y terminamos con $R_1$. En caso de tres grandes sirve también $R_3,R_2$, pues $R_3\le R_2\le L$. Si $R_2+R_3<U$, se tiene $R_3<x$ por $U\le x+y$. En ese caso, si $R_1\le L$ y $R_1+R_3\ge U$, empezamos con $R_1,R_3$ y terminamos con $R_2$. Ninguno de estos pasos altera la regla.

## 4. Cuando la suma de la primera y la tercera no alcanza

Supongamos $R_1+R_3<U$. No puede haber bloque $x+w$, pues $R_3\ge u$ y $x+w+u\ge U$. Tampoco $y+v$, porque entonces $x,y,w$ están en tres bloques distintos, de modo que $R_3\ge w$ y $R_1+R_3\ge y+v+w\ge U$. Si $z,t$ están juntos, los tres bloques de $x,y,z+t$ dan $R_3\ge t$ y $R_1+R_3\ge x+t$. Más precisamente, si $z+t\ge y$, entonces $R_3\ge y$ y $R_1+R_3\ge z+t+y\ge U$. Si $z+t<y$, entonces $R_3\ge z+t$ y $R_1+R_3\ge x+v+u\ge U$. Ambas alternativas contradicen la hipótesis.

Por tanto $x,y,z,t$ ocupan bloques distintos, $R_1\le1$, $R_2\ge y$, $R_3\ge z>u$. Usamos el comienzo $R_2,u,R_3$ y el final $R_1$. Podemos hacerlo porque $R_3<x$. La suma de los tres primeros alcanza $y+w+u\ge U$. Veamos que $R_2+u\le L$. Si $1+u\le L$ ya está. En otro caso $P_1=1+u$, luego $P_3\le y+w$. Como $R_2+R_3<U=L+P_3-1$ y $R_3\ge w$, resulta $R_2<L+y-1$. Usamos $y+u\le1$.

## 5. El paso doble

Solo resta $L<R_1<U$. Todo bloque que supera uno tiene la forma $x+w$ o $y+v$, pues $x+y$ quedó excluido. En particular $R_1$ tiene una de esas formas.

Si $x-y\ge f$, la primera forma alcanzaría $U$ por $x+w\ge y+w+u$. En la segunda, $x,w$ están en bloques distintos y ambos fuera de $R_1$. Por tanto $R_2+R_3\ge x+w\ge U$ y $R_2\le1$, caso ya cubierto.

En adelante $y-z\ge f$. Fuera de los bloques de $x,y$ queda como máximo uno de $z,t$, pues el otro está en $R_1$. Por tanto $R_3\le z+f\le y\le x$.

**Cambiamos la dupla en $P$** para empezar con $P_3,P_2$ y dejamos $P_1$ al final. El intervalo central ahora es $(P_3,U)$. Usamos en $R$ el comienzo $u,R_1$ y el final $R_2$. El primer corte $u$ alcanza el exceso $P_3-1$ y no supera $P_3$. El segundo alcanza $U$ porque $R_1>L$ y $u\ge U-L$. El extremo final queda servido por $R_2\ge z$. Esto prueba la primera transición.

Sea $S$ la palabra del centro de peso $x$. El paso existe porque quedan por lo menos cinco puntos al quitar $b$ y cuatro al quitar $x$, sin posibilidad de colinealidad total. En ella podemos poner las dos mayores partes en los extremos, con $S_1$ al principio, y conservar toda la flexibilidad de la regla. En efecto, los únicos bloques posiblemente grandes de $R$ son $R_1,R_2$. El intervalo de $R_1$ termina en
$$
 u+R_1-x\le f+z\le y\le S_1.
$$
El exceso de $R_2$ es a lo sumo $z$. Si supera $t$, ese bloque incluye a $z$ emparejada con $x$ o con $y$. Si está con $y$, esos dos puntos no pueden estar juntos de nuevo en $S$. Si está con $x$, en $P$ estaba la pareja $y,z$, igualmente prohibida en $S$. Así $S_2\ge z$ en ambos casos. Cuando el exceso no supera $t$ basta $S_2\ge t$, que se sigue de los tres puntos $y,z,t$. Si hay tres grandes en $S$, se puede poner igualmente $S_3$ al final porque supera a $y$. Se recuperó la regla. Esto termina la prueba por inducción. $\square$

## 6. Ejemplo

Sean los seis pesos $100,80,69,47,42,15$ después del primer centro arbitrario $p$. Escribimos las ternas por pesos
$$
 (p,100,15),\ (p,80,42),\ (p,69,47),\ (100,80,47),\ (100,69,42).
$$
No hay más ternas. En el primer índice falla A por $69+42>100$ y vale B por $47+42\le100$, $80+15\le100$, $15\le69-47$. En los siguientes vale A. La elección
$$
 P=(115,116,122),\qquad R=(15,127,111),\qquad S=(69,42,15,47)
$$
da los dos pasos. Los cortes de $R$ son $15,142$ y usan $115,231$ de $P$. Los de $S$ son $69,111,126$ y usan $142$ de $R$. Si $127$ estuviera en una punta de $R$, por inversión podría ir primera. Su ventana $[127,227]$ no contiene ningún corte de $P$ en ningún orden, pues un solo bloque llega a $122$ y dos suman al menos $231$. Así, en esta transición no se pueden dejar los dos bloques mayores de $R$ en los extremos.

La [revisión independiente por IA](REVISION_TRES_DESPLAZADAS.md) verificó la inducción y el ejemplo. Se precisaron la reflexión de la pila parcial y la existencia de los dos pasos.
