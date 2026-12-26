# Parejas que se forman después del primer piso

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Dos centros y cualquier tamaño de las rectas restantes

Sea $N$ simple de rango tres. Dos puntos $p,q$ tienen pesos enteros positivos propios. Los $n$ puntos de $Q=N-\{p,q\}$ tienen peso entero positivo común $w$. Llamamos restantes a las rectas de $N$ que evitan ambos centros. Sean $e$ su cantidad y $H$ su tamaño máximo. Si no hay ninguna, usamos $H=0$.

**Teorema.** Vale Stanley para el dual de la expansión si
$$
 e\ge 10^4 H^2.
$$
No se acotan las rectas por los centros. La prueba admite, por ejemplo, toda sucesión con $e\to\infty$ y $H=o(\sqrt e)$ desde cierto índice. No hace falta acotar los productos de los tamaños de los rayos como en [MT_RALO](../h-salto/MT_RALO.md).

Si $H\le4$ usamos [CUATRO_BORDES](CUATRO_BORDES.md). Si $Q$ es colineal usamos [CUBO](../h-salto/CUBO.md). La prueba es a mano. En adelante
$$
 x=\sqrt e\ge100H\ge500.
$$

## 2. Formar parejas en una pila fina

Usaremos los pisos de masa $n-s$ de [RY](../../avances-2026-11-29/rayos/RESULTADO.md). Un corte propio $l$ del piso $s+1$ necesita en el piso $s$ un corte en $\{l,l+1\}$.

**Lema.** En cada piso podemos elegir, independientemente, pares disjuntos de unidades consecutivas. Al sustituir cada par por una parte de tamaño dos se conserva la ventana.

*Prueba.* Si un corte testigo desaparece, era el centro de dos unidades. El otro testigo posible era también un corte, pues ambos índices posibles son interiores a la composición anterior. No se pueden eliminar dos cortes consecutivos con pares disjuntos. En el piso nuevo solo quitamos exigencias. $\square$

Este paso aumenta en uno la demanda realizada de nivel uno por cada pareja. No cambia los demás niveles. Si la pila sostiene dos paredes como en [DOS_BORDES, §3](DOS_BORDES.md), las proyecciones solo pueden achicarse. Un maximal bajo de una pared estaba cubierto con coincidencia en una parte extrema de tamaño al menos dos. Esa parte no cambia. En la aplicación todas las masas son al menos cinco. No queda un piso de una sola parte por esta operación.

**Reserva concreta.** Supongamos que hay dos cadenas extremas y que ambas tienen las etiquetas $1,\ldots,m$ entre las suyas. En cada paso $s\to s+1$ para $1\le s\le m$ ambas pierden una unidad. La primera se cambia de $v$ a $(v-1,1)$ porque la última también pierde. Durante esos pasos se acumulan a su derecha unidades consecutivas. Las acumuladas no se quitan, pues el borrado cae en el extremo opuesto. Si la primera parte llega a tamaño uno se conserva igualmente la corrida de unidades en ese piso. Una vez construida la pila se pueden realizar a voluntad entre cero y
$$
 \sum_{s=1}^m\lfloor s/2\rfloor=\lfloor m^2/4\rfloor
$$
parejas. Se requiere $m<k$, donde $k$ es la cantidad de pisos.

## 3. Una cota de desperdicio para filas con huecos

Usamos el algoritmo T de [RY, §§6 a 8](../../avances-2026-11-29/rayos/RESULTADO.md), con $k$ como largo máximo, al menos una copia de $k$, y filas de $1$ a $k-1$ salvo $g$ huecos. Sean $\nu_1>\cdots>\nu_J>0$ las demandas. Sea $M$ el área menos $2\nu_1+\nu_2+\cdots+\nu_J$. Si no hay demandas, no se necesita el lema.

**Lema.** Supongamos (N2) y (N3) del Lema 23 de RY. Es decir, $f_i\ge k-i$ en las filas iniciales ordenadas de mayor a menor desde cero hasta $J$. Además, para cada $2\le i\le J$ existe un entero $1\le v_i\le\nu_{i-1}-\nu_i$ con
$$
 \nu_i-k\le\binom{v_i}2-i v_i.
$$
Entonces T termina si
$$
 M\ge\sqrt{\nu_1}+Jg+\binom J2+J(g+J). \tag{1}
$$

*Prueba.* Las ofertas iniciales están disponibles por (N2). La prueba de vida del Lema 8 usa después solo (N3). Supongamos un primer fallo con $a$ niveles activos y a lo sumo $a$ filas. Por los cargos del Lema 7 hay desperdicio de a lo sumo $Jg+\binom J2$ además de los términos $u_0-u_1$. En efecto, cada hueco admite $J$ cargos y la reserva número $l$ admite $J-l$. Esta cuenta para los retiros no usa que al fallar se hayan agotado las copias de $k$.

Los términos $u_0-u_1$ valen cero o uno. Si valen uno, $u_1<k$ y al inicio de la ronda había a lo sumo $u_1+1$ filas. Si quedaban $b$ rondas de este tipo, incluida la presente, requieren al menos $2b$ filas. Se pagó $u_1\ge2b-1$. Sumando los impares se cuentan a lo sumo $\sqrt{\nu_1}$ rondas de ese tipo.

Si al fallar queda una copia de $k$, no se retiró regularmente ninguna longitud menor. Como hubo a lo sumo $J-a$ reservas, quedan al menos $k-g-(J-a)$ filas. Así $k\le g+J$. Si no queda ninguna copia, la mayor longitud libre, de existir, también es a lo sumo $g+J$. Debajo de ella solo hay filas libres, huecos y reservas. El área libre no supera $J(g+J)$ en ambos casos. Por (1) y la identidad de desperdicio no quedaría demanda positiva. Esto prueba el lema sin (N1). $\square$

## 4. Recta final y familias

Sea $d=|Q\cap pq|$. Sean $A\ge B\ge1$ los mayores tamaños de los grupos de $p,q$ fuera de $pq$, respectivamente. Sea $L=\max(A,d)$. Usamos una recta máxima $L_0$ de $Q$, con $K$ puntos y $k=n-K$. El tablero tiene $K$ filas de longitud $k$ y una de cada longitud menor positiva. Hay dos casos.

**Si $L>H$**, elegimos $K=L$ y las dos familias $F,G$ de [DOS_BORDES, §2](DOS_BORDES.md). Para $A\ge d$ quitamos de los rayos de $p$ el de tamaño $A$ y de los de $q$ el común. Para $d>A$ quitamos el común en ambos. La lista de demandas ordinarias la forman las $e$ restantes.

**Si $L\le H$**, usamos una restante máxima como $L_0$, con $K=H$. Ambas paredes eligen el común como final. Las familias $F,G$ son todos los rayos fuera del común de $p,q$, respectivamente. La lista ordinaria contiene las restantes salvo $L_0$ y también el grupo común si $d\ge2$. Tiene $e'$ entradas con $e-1\le e'\le e$. En el caso anterior ponemos $e'=e$.

Con $h=\max F-1$, $j=\max G-1$, las dos listas de pedidos son
$$
 z_i(F)=\sum_{t\in F}(t-i)^+,\quad 1\le i\le h ,
 \qquad z_i(G),\quad 1\le i\le j.
$$
Cada lista decrece estrictamente con $i$. Empieza a lo sumo en $k$. En el primer caso la familia del rayo final de tamaño $K$ suma $k$. La otra, si su final es de tamaño $d<K$, tiene al menos $K$ grupos al separar los puntos del rayo mayor opuesto. En el segundo caso hay al menos $H-1$ grupos por familia, ya que $L_0$ corta al común en a lo sumo un punto. Si además $d=0$ hay al menos $H$ grupos.

Reservamos filas suficientes para esos pedidos como se precisa abajo. Con cada familia se forma la cadena $z_2,z_3,\ldots$ de DOS_BORDES. El primer pago usa las dos primeras filas reservadas de la familia. Los demás pagos usan sus propias filas. Si solo hay $z_1$ no se forma cadena. Las demandas ordinarias son
$$
 D_i=\sum_{M\text{ de la lista ordinaria}}(|M|-1-i)^+ .
$$
Sea $J$ el último nivel positivo, o cero. Se tiene $J\le H-2$. Para el tablero que queda, el margen sobre esas demandas es $e'-c$, donde $c$ es la suma de las longitudes reservadas menos la suma de todos los pedidos originales. En efecto, la suma de los pedidos de una familia cuenta los pares de sus grupos. La suma del área ordinaria se obtiene contando pares en las demás rectas de $Q$ salvo $L_0$.

## 5. Filas superiores y coste

El argumento de DOS_BORDES para reservar filas e instalar paredes usa solo los pedidos positivos. También vale para $h=0$ o $j=0$, sin cadena en ese extremo. Se tiene $h+j\le k$ si $L>H$ por la unión de los dos grupos máximos y $L_0$ como en esa nota. En el caso $L>H$ se cumple
$$
 e\ge(K-1)h,\qquad e\ge(K-1)j,\qquad h,j\le x .
$$
Para la primera cuenta, el grupo de $F$ de tamaño $h+1$ y $L_0$ son rayos disjuntos del mismo centro en $Q$. De los $K(h+1)$ pares se pierden a lo sumo $h+1$ por el otro centro. Para la segunda, si $L_0$ es el común, todos los pares entre él y el grupo máximo de $G$ dan restantes distintas. Si no, quitamos la posible intersección de ambos grupos. Quedan al menos $(K-1)j$ pares que dan restantes distintas. Usamos también $h,j\le K-1$.

Ordenamos los pedidos en sentido creciente amplio y asignamos la menor fila suficiente en cada paso. Por [DOS_BORDES, §4](DOS_BORDES.md), $c\le hj$ y se usan a lo sumo dos copias de $k$. Quedan al menos $K-2\ge J+1$ copias de $k$.

En el caso $L\le H$ tenemos $h,j\le H-1$ y $k\ge\sqrt{2e}-H>100H$, pues $e\le\binom n2$. Para cada familia que tenga al menos dos pedidos positivos sustituimos su primer pedido $z_1$ por $z_2$ y conservamos el segundo. Si no alcanza dos pedidos, no reservamos ninguna fila para esa familia. Así se piden dos filas para $z_2$. Se mantienen las cadenas. Seguimos midiendo $c$ respecto de los pedidos originales. Al asignar en orden creciente amplio en los enteros positivos, cada pedido se desplaza en menos de $2H$ lugares. Por tanto $c\le4H^2$.

En este caso no se toca ninguna fila de largo $k$. Supongamos que se llega a $k$. El bloque de filas consecutivas ocupadas que lo contiene empieza en $a\ge k-2H$. Todos sus pedidos son al menos $a$, porque $a-1$ está libre. En cada lista original, para $z_i\ge a$, la diferencia $z_i-z_{i+1}$ es al menos $z_i/H>20$. En efecto cada grupo aporta a lo sumo $H$ y cada uno que aporta baja en uno. En particular $z_2\le k-20$ si pertenece al bloque. Todos los pedidos del bloque son entonces a lo sumo $k-20$. Escribiendo $l=k-a+1$, habría que llenar $l\ge21$ lugares. Las dos listas juntas aportan a lo sumo $4+2l/20$ pedidos en ese intervalo, contando las duplicaciones. Es imposible.

En ambos casos se cumple (N2) en el tablero restante. Hay a lo sumo $g\le h+j\le2x$ huecos. Si $J>0$, el lado derecho de (1) con $\nu_i=D_i$ es menor que $e/16$. En efecto, $D_1\le eH$ y
$$
 \sqrt{eH}+4Hx+3H^2/2< e/16
$$
por $x\ge100H$. La misma cota vale si reducimos $D_1$. Se cumple (N3) para las demandas originales por el conteo de incidencias de RY, Lema 5(c). Cada recta ordinaria de tamaño al menos $i+2$ tiene al menos $|M|-1$ puntos fuera de $L_0$. Para $v_i$ de esas rectas, tomando todas las de ese tamaño o mayores, se pierden a lo sumo $\binom{v_i}2$ por repeticiones.

Así basta el lema de §3 si $e'-c\ge e/16$. Esto incluye todo el caso $L\le H$. Falta tratar $L>H$ con $c>15e/16$.

## 6. Si los pedidos se estorban mucho, ambos extremos bajan juntos

Tomamos la asignación creciente de §5 en la lista infinita de enteros positivos, antes de truncar en $k$. El desplazamiento total $c_\infty$ es al menos $c$. Descomponemos las filas ocupadas en bloques consecutivos maximales.

En un bloque que empieza en $a$ hay $u$ pedidos de $F$ y $v$ de $G$. Los pedidos de una misma familia en el bloque son distintos. El primero vale al menos $a$ porque $a-1$ no está disponible como entero positivo o quedó libre. Restamos de los pedidos ordenados de $F$ los valores $a,\ldots,a+u-1$ término a término. Sea $S_F$ la suma no negativa de esas diferencias. Definimos $S_G$ igual. El desplazamiento del bloque es
$$
 uv-S_F-S_G .
$$
Esto resulta de sumar las posiciones ocupadas desde $a$ hasta $a+u+v-1$. Así el déficit $hj-c_\infty<e/16$ cuenta todos los productos entre bloques distintos más todas las sumas $S_F,S_G$.

Elegimos el bloque con mayor $u$. Como $c_\infty\le uj\le ux$, tenemos $u>15x/16$. También $j>15x/16$ y $u(j-v)<e/16$. Por tanto
$$
 v>(15/16-1/15)x .
$$
Si dentro de una de las listas de ese bloque hay $l$ saltos de dos o más, su suma $S$ es al menos $l(l+1)/2$. Luego $l<x/\sqrt8$. Las separaciones de los pedidos crecientes de una familia son no decrecientes. Las separaciones de uno solo ocurren en el tramo inicial que comienza en uno, por la fórmula de $z_i$. Así ambas listas completas contienen al menos
$$
 (15/16-1/15-1/\sqrt8)x-1>x/2
$$
separaciones consecutivas de uno, desde el comienzo. Incluso al omitir $z_1$ en cada cadena quedan todas las etiquetas desde uno hasta $m=\lfloor x/2\rfloor$. Además $m<k$ por $k\ge h+j$.

## 7. Reducir la demanda y restituir las parejas

Sea $\beta_1=D_1-D_2$ el número de restantes de tamaño al menos tres. Afirmamos que $\beta_1>e/2$. Usamos los tres grupos $L_0$ y los mayores de $F,G$. Sus tamaños son al menos $15x/16$, pues $hj\ge c>15e/16$ y $h,j\le x$. Además $K-1\le e/h<16x/15$. Quitamos las posibles intersecciones entre los tres grupos, de a lo sumo dos puntos por grupo. Quedan más de $9x/10$ puntos en cada uno.

Para dos de esos grupos, una recta por un centro que contiene a uno de los grupos no puede unir un punto de cada uno. La intersección ya se quitó. Si los dos son rayos del mismo centro, a lo sumo $K$ pares pueden unirse por el otro centro, pues cada rayo de éste corta a cada grupo en a lo sumo un punto, salvo el común que ya es disjunto del otro grupo. De este modo al menos
$$
 3(9x/10)^2-3K>2e
$$
pares entre grupos están en restantes. Una restante contiene a lo sumo un punto de cada grupo. Aporta a lo sumo tres pares y, si tiene tamaño dos, a lo sumo uno. Esto da $e+2\beta_1>2e$.

Bajamos $D_1$ en $\delta=\lceil e/30\rceil$ y mantenemos los demás niveles. El margen pasa a ser $e-c+2\delta>e/16$. El primer salto sigue siendo mayor que $e/3$. Para (N3) solo cambia el salto que permite elegir $v_2$. Si hay segundo nivel usamos
$$
 v_2=\lceil3\sqrt{eH}\rceil+6<e/3 .
$$
Se cumple $\binom{v_2}2-2v_2\ge eH\ge D_2-k$. Luego la prueba del lema de §3 sigue siendo válida. Los números $v_i$ en ese lema son testigos numéricos. No hace falta que el vector reducido provenga de un matroide.

Las cadenas obtenidas, junto con las dos reservadas en extremos opuestos, caben por las filas distintas. Cada parte de una cadena mide a lo sumo $K-1$ y cada piso tiene masa al menos $K$. Formamos las composiciones por la regla de [DOS_BORDES, §2](DOS_BORDES.md). Por §6 se aplica la reserva de §2. Podemos formar las $\delta$ parejas porque $\lfloor m^2/4\rfloor\ge\lceil e/30\rceil$ para $x\ge500$.

Así quedan pagados todos los niveles originales. El Lema 0 de RY da la serie de $Q$. La torre mixta de umbral dos en cada pared, la arista de longitud $n-d$ y la dilatación son las de [DOS_BORDES, §3](DOS_BORDES.md). En la orientación con $L_0$ restante las dos paredes tienen final común y $K\ge d$, de modo que la misma prueba se aplica. Al formar las parejas se conservan las dos condiciones de proyección de §2. Esto termina el pegado. $\square$

## 8. Qué se pierde con las cadenas solas

Reservar por adelantado ambas familias y usar siempre $c\le hj$ deja margen garantizado $e-hj$. Si $h,j$ son ambos cercanos a $\sqrt e$, esa cota no da un margen de orden $e$. Este es el punto en el que falla la estimación directa. La cadena que vive desde el primer piso tampoco aprovecha las unidades que se acumulan después. El cambio de §2 sí las usa. Con $H$ comparable a $\sqrt e$ no está justificada la comparación de (1) con $e/16$. Además la disminución de $D_1$ necesita un salto grande. No se obtiene aquí el caso de dos centros sin restricciones.

[Revisión independiente](REVISION_PAREJAS_TARDIAS.md).
