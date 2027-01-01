# Revisión de las parejas posteriores al primer piso

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [PAREJAS_TARDIAS](PAREJAS_TARDIAS.md) con los casos de rayos de tamaño uno y dos. La deducción es a mano. Para $H\le4$ se usa [CUATRO_BORDES](CUATRO_BORDES.md), incluido su §7. De [DOS_BORDES](DOS_BORDES.md) hacen falta las construcciones de §§2 a 4, independientes de su comprobación finita.

## 1. Extremos y parejas

Un corte propio nuevo $l$ tiene como candidatos $l,l+1$, ambos interiores a la composición antigua. Un candidato que desaparece por fusionar dos unidades tenía cortes vecinos a ambos lados. Por disjunción de las parejas no se borran dos consecutivos. En el piso nuevo la fusión solo quita cortes. Cada pareja añade una parte que alcanza el nivel uno y no llega al segundo.

Las dos caras solo pueden achicarse. En las posiciones de esquina deficiente la parte extrema ya mide al menos dos. No participa de una fusión y el piso conserva esa misma parte en el mismo extremo. La masa del piso es al menos cinco y antes de fusionar ninguna parte la agotaba. Después tampoco puede agotarla una parte nueva de tamaño dos. Así se conserva la igualdad de alturas cuando la necesita cada pared.

Si ambas cadenas tienen las etiquetas de uno a $m<k$, en los primeros $m$ pasos se acortan las dos. La primera parte inserta una unidad a su derecha y la última se acorta sin añadir otra. No se retiran las unidades consecutivas ya insertadas al comienzo. Al construir las composiciones antes de fusionar, las reservas de parejas de los distintos pisos son independientes. En total dan todos los enteros hasta $\lfloor m^2/4\rfloor$.

## 2. Familias y coste de reserva

Para $L>H$, el rayo final de tamaño $K$ deja una familia de suma $k$. Si el otro final es menor que $K$, sus grupos separan los $K$ puntos de la recta opuesta. Esto da $z_1\le k$. La unión de $L_0$ con los mayores grupos de $F,G$ da $h+j\le k$. Los dos primeros grupos del mismo centro son disjuntos y el del otro centro pierde a lo sumo dos puntos por intersecciones. La cuenta admite tamaños uno. El argumento de DOS_BORDES, §4, permite truncar las asignaciones en $k$ con a lo sumo dos copias de $k$. Con una lista vacía no hay desplazamiento. La cota $c\le hj$ vale también allí.

La cota $e\ge(K-1)h$ usa que hacia el mayor grupo de $F$ cada punto de éste pierde a lo sumo un vecino de $L_0$ por el otro centro. Si el grupo es el común no pierde ninguno. Para $G$ basta quitar la posible intersección con $L_0$. Cada par restante de esa cuenta determina una recta distinta fuera de ambos centros. De $h,j\le K-1$ se obtiene $h,j\le\sqrt e$.

Para $L\le H$ la máxima restante elegida corta al grupo común en a lo sumo un punto. Esto da al menos $H-1$ grupos por familia, o $H$ con $d=0$. Aquí sí se usan ambas cotas sobre las cantidades de grupos. El grupo común se cuenta una sola vez en la lista ordinaria si tiene al menos dos puntos. Cada familia de máximo menor que tres carece de cadena. No reservar filas para ella solo disminuye $c$, que se sigue midiendo contra la suma original. En las demás familias duplicar $z_2$ en lugar de $z_1$ deja dos filas para la primera etiqueta y no cambia la cadena.

Hay menos de $2H$ pedidos modificados. Si la asignación alcanzara $k$, el bloque ocupado que lo contiene empezaría en $a\ge k-2H$. Todos los pedidos asignados en ese bloque serían al menos $a$. En cada lista original, un pedido en ese tramo dista más de veinte del siguiente por $a/H>20$. Como se omitió $z_1$, incluso $z_2$ queda a más de veinte posiciones de $k$ si llega al tramo. Para llenar $l=k-a+1$ lugares harían falta $l\ge21$ y $l\le4+2l/20$. Es imposible. Quedan todas las copias de $k$ y $c\le4H^2$.

Las sumas originales de $z_i$ cuentan exactamente los pares sobre los grupos. El resto del área corresponde a las rectas ordinarias, con una unidad de margen por recta. Por tanto el margen después de reservar vale $e'-c$, incluso si $c<0$. Las paredes de final común llegan ambas a la arista cuando $d>0$. Con el otro final de tamaño $K$ basta la igualdad de la pared de final común. Para $d=0$ se admite una columna formal vacía al final, como en DOS_BORDES. No se requiere una esquina deficiente para un rayo de tamaño uno o dos.

## 3. Huecos y posible fallo del algoritmo

La prueba de vida del Lema 8 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md) usa la oferta inicial $u_i\ge k-i$ y los testigos de (N3). No necesita $k\ge g+J+1$ una vez garantizadas las ofertas. En una ronda con término $u_0-u_1=1$ y prefijo no vacío se paga el nivel uno. Si faltan $b$ de estas rondas, hacen falta al menos $2b$ filas y hay a lo sumo $1+u_1$. Se obtiene la suma de impares de §3. La cuenta de cargos por filas retiradas del Lema 7 solo requiere que la ronda de fallo tenga a lo sumo tantos libres como niveles activos. Si aún queda alguna copia de $k$, toda longitud inferior que falta es hueco o reserva. Si no, ocurre lo mismo por debajo de la mayor libre. En ambos casos el área residual es a lo sumo $J(g+J)$.

Para $x=\sqrt e\ge100H$ y $H\ge5$, el lado derecho de (1) dividido por $e$ es a lo sumo
$$
 1/(100\sqrt H)+4/100+3/(2\cdot100^2)<1/16.
$$
En $L\le H$ basta $e-1-4H^2>e/16$. En $L>H$ solo queda el caso de coste $c>15e/16$.

## 4. Coste grande

En una componente consecutiva de filas ocupadas el desplazamiento es $uv-S_F-S_G$. Ningún pedido asignado allí es menor que el primer entero del bloque. La asignación infinita tiene coste al menos el truncado. Así $hj-c_\infty$ controla las sumas $S$ y los productos entre componentes. El bloque de mayor $u$ tiene $u>15x/16$ y $v>(15/16-1/15)x$. Cada salto de dos o más incrementa el exceso acumulado de la lista en ese punto y en todos los posteriores del bloque. De ahí que haya menos de $x/\sqrt8$ de tales saltos en cada lista.

En la lista completa creciente, los saltos de uno forman un tramo inicial desde uno si existe alguno. La presencia de un salto unitario significa que solo queda un grupo activo. Cada familia dispone por tanto de más de $(15/16-1/15-1/\sqrt8)x-1>x/2$ saltos iniciales de uno. Quitar el pedido mayor $z_1$ deja todas las etiquetas requeridas.

De los tres grupos grandes se quitan a lo sumo dos intersecciones por grupo. En cada par de grupos se descartan a lo sumo $K$ uniones por centros. En particular, cuando comparten centro, los rayos del otro emparejan a lo sumo una vez cada punto. Con $K<1+16x/15$ se obtiene $3(9x/10)^2-3K>2e$. Cada restante de tamaño dos cubre a lo sumo un par y cualquier otra a lo sumo tres. Así $\beta_1>e/2$.

Restar $\delta=\lceil e/30\rceil$ deja el salto de las primeras demandas mayor que $e/3$. Para el nivel dos, $v_2=\lceil3\sqrt{eH}\rceil+6$ satisface $v_2<e/3$ y $v_2(v_2-5)/2\ge eH$. Los demás testigos se conservan. El margen gana $2\delta>e/16$ y $e-c\ge0$. La reserva de parejas alcanza porque $\lfloor\lfloor x/2\rfloor^2/4\rfloor\ge (x/2-1)^2/4-1\ge e/30+1$ desde $x=500$. Se restituye el único nivel modificado y se conservan las dos paredes. La condición numérica del teorema sigue siendo suficiente, sin conclusión sobre su necesidad.
