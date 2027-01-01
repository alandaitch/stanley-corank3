# La mezcla con rectas monocromas arbitrarias

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Las dos condiciones de borde

**Lema.** En el marco de [MEZCLA, §1](MEZCLA.md), para cualquier $n,m$ basta una cuadrícula única con el conteo, las alturas y las reglas (R1) a (R5).
Se permiten los sucesores (R3′) y (R3″) por su posición.
No hay que verificar aparte la existencia de los ideales con las unidades pedidas.
Se admiten rectas monocromas de cualquier tamaño.

*Prueba.* En este marco $H_3,C\ge1$ y $w\ge a\ge1$.
Por MEZCLA, Lema 2, $Q$ tiene rango tres y $T$ también si $m\ge3$.
Sea $S$ el conjunto de columnas con $2w$ en la última fila.
Todo $j\in S$ cumple $j\le n-3$ por la altura.
Si $j<n-3$, la altura es positiva y se necesita $w$ a la derecha.
Por tanto $S$ no tiene índices consecutivos.
Además $|S|\le H_3$.
Cada una de esas $H_3$ rectas mixtas induce una terna distinta en $Q$.

Aplicamos el [corolario del patrón](CARA_RESERVADA.md) con [la cara completa](CARA_COMPLETA.md) en el espacio que resulta de disolver $|S|$ ternas.
Así $G_Q^0$ omite las unidades de $S$ y conserva todas las demás.
Esto satisface (R5) y (R3′) a la vez.
Si $m\ge3$, el mismo teorema de la cara completa en $T$, con una permutación de ejes, da todas las unidades de (R3″).
Si $m=2$, se usa el ideal vacío en $T$ y no hay fila elegible para (R3″).

Los Lemas 1 y 2 de [TRES_MAS_UNO, §1](TRES_MAS_UNO.md) dan el conteo y el cierre del pegado.
Para (R3′) se usa la esquina de [BANDAS, §1](BANDAS.md).
En (R3″), la esquina de una celda con $a$ en la última columna y fila $i\le m-3$ es
$$
 (nw-1,(m-2-i)a-1,(i+1)a-1).
$$
Su sucesor en $x$ pertenece al bloque dilatado de la unidad $(0,m-3-i,i)$ de $T$.
Así queda la pureza en los dos bordes. $\square$

El lema solo resuelve la existencia simultánea de las piezas laterales.
Falta construir la cuadrícula para $m$ arbitrario.

## 2. Aplicación a la base ya publicada en la rama

**Corolario, asistido por cómputo.** Sea $N$ simple de rango tres con $n$ puntos de peso $w$ y $2\le m\le12$ puntos de peso $a$, enteros $w\ge a\ge1$.
Supongamos que las rectas mixtas de tamaño al menos tres tienen tipos $(3,1)$, $(2,2)$, $(2,1)$ o $(1,2)$ y que $H_3,C\ge1$.
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.
Se admiten rectas largas tanto en $Q$ como en $T$.

*Prueba.* Usamos la parte numérica del [Teorema 4 de INDUCCION, §4](INDUCCION.md).
Para ver que todo vector requerido sigue cubierto, reemplacemos cada recta monocroma larga de $Q$ por sus pares.
Es un espacio simple de rango tres con el mismo vector de la mezcla.
En él, $Q$ es pavimento porque las rectas mixtas tienen a lo sumo tres puntos de $Q$.
Tomamos de esa prueba únicamente la cuadrícula.
La serie de la restricción puede cambiar al disolver rectas. Para el pegado usamos siempre la restricción original.

La pertenencia a $R_m(n)$ del Lema 1 cuenta pares y no restringe las rectas monocromas.
Las exclusiones por los Lemas 5, 6 y 7 y el conjunto $X$ tampoco.
En particular, los pares libres del Lema 5 son pares de $Q$ sin recta mixta que los contenga.
Pueden pertenecer a rectas monocromas largas.
La inducción por los Lemas 2, 3 y 8 solo opera sobre vectores.
Por tanto la misma base y el mismo paso dan una cuadrícula única relajada, salvo en los dos vectores $v_A,v_B$.
Para una cuadrícula única aplicamos la §1.

Los dos vectores restantes son $(12,11,12,24,0,0)$ y $(12,11,10,25,0,1)$.
Sus [testigos partidos](segmentos/cuadriculas_z3.txt) tienen tres filas en la primera pieza y ocho en la segunda.
En ambos, la primera termina en `420420420420`.
La segunda termina en `202020202020`.
Los símbolos $4,2,0$ representan $2w,w,0$.
Las dos cuadrículas son estándar. No usan (R3′) ni (R3″).
La segunda no requiere omisiones.
Solo hay que omitir en la primera las columnas $0,3,6,9$.
El corolario del patrón y la cara completa dan ese ideal.
También basta el Lema 3 de TRES_MAS_UNO con $q_1=4$ y $q_2=0$, como ya observó INDUCCION, §4.
El Lema 2 de TRES_MAS_UNO permite el pegado. $\square$

**[Revisión independiente por otra instancia de Codex](REVISION_CARA_COMPLETA_Y_MEZCLA.md).** Incluye las condiciones (M) y (T) de F′ y el control de las 264 celdas de los dos ejes partidos.

**Respaldo.** El corolario usa el cubrimiento computacional ya revisado de [INDUCCION](REVISION_INDUCCION.md) y el de F′.
Esta deducción no repite el recorrido de la base.
Deja intacto el enunciado original del Teorema 4. El caso $m=13$ sigue reservado a la decisión de Alan.
La conjetura general sigue abierta.
