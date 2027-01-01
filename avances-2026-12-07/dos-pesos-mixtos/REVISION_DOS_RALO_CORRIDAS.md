# Revisión de las corridas y las rebajas para dos centros

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [DOS_RALO](DOS_RALO.md), §§5 a 8, frente al criterio de §4. Tomo como datos las filas reservadas, el desplazamiento $C$ y sus cotas de §§2 y 3. El argumento es asintótico y no requiere cálculo finito.

## 1. Unidades marcadas

En cada transición de la pila, una parte afectada salvo la última se sustituye por su residual y una unidad a la derecha. Esto no mueve ninguna unidad anterior. La última afectada pierde una unidad de masa y desplaza un lugar a la izquierda las unidades posteriores. Si no hubo afectadas, se elimina una unidad. Se puede elegir entre las no marcadas o en un extremo de una corrida. Una parte viva sigue junto a su corrida. Cuando muere, su residual se incorpora en ese borde. En particular las corridas pueden tocarse pero no tienen que mezclarse. Las altas y bajas ocurren en los bordes. Cada corrida gana a lo sumo dos unidades en un paso, incluida la muerte de la parte.

Para cada $s<k$ hay un lugar en la lista de enteros de largo $s$. Con $r_s$ pedidos nuevos y $b_s$ pendientes, pasan $(b_s+r_s-1)^+$ al siguiente largo. Esto cuenta exactamente los pedidos de longitud a lo sumo $s$ asignados por encima de $s$. La suma sobre $s<k$ cuenta cada unidad de desplazamiento. Truncar en $k$ conserva la identidad, porque allí terminan todos los pendientes.

La pérdida en longitud ocupada por una cadena cuenta dos veces la primera etiqueta, pues al pasar de dos a uno se deja de contar como parte de cadena. Para la cadena ordinaria, los pagos de $k$ no producen pérdidas antes del final. Si salen todos los niveles en la primera ronda, la primera etiqueta está efectivamente duplicada en la lista. Para cada pared la discrepancia frente a los pedidos originales suprime a lo sumo una ocurrencia y puede añadir otra. Por la monotonía de la recurrencia y porque su parte positiva cambia a lo sumo en una unidad por supresión, el número marcado en cada piso es al menos $b_s-2$. En la suma se pierden a lo sumo $2k=o(e)$. Para emparejar por separado cada corrida se pierden además a lo sumo $3k$ unidades por paridad. Los emparejamientos independientes están justificados por [PAREJAS_TARDIAS, §2](PAREJAS_TARDIAS.md#2-formar-parejas-en-una-pila-fina).

## 2. Incidencias

Si $z\ge1$, al menos dos de $a,b,c$ son positivos. El segundo tamaño es entonces de orden $x$, y de la cota de secantes se sigue $K=O(x)$. Las tres familias y la final no repiten ninguna recta de tamaño macroscópico. La común, en particular, solo aparece una vez. Al quitar las intersecciones se pierden $O(x)$ pares. Para cada par de grupos, cada centro cuesta a lo sumo $O(x)$ uniones. Si contiene a uno de los grupos, no une ninguno de sus puntos con otro grupo después de quitar las intersecciones. En otro caso sus rayos inducen un emparejamiento entre ambos.

Si $a$ es el mayor de los tres límites, $a(a+b+c)-\sigma=a^2-bc\ge0$. Lo mismo vale al permutar. Por tanto hay al menos $(2\sigma-o(1))e$ pares en restantes. Una restante que contribuye toca a lo sumo una vez cada grupo. Cubre hasta seis pares y, si tiene tamaño dos, hasta uno. Cambiar de restantes a ordinarias altera el conteo de rectas en una cantidad acotada. Resulta $2\sigma e-o(e)\le e+5\beta_1+O(1)$. Cuando $z=3$, también $\sigma=3$. Cualquier restante que no cubra seis pares pierde al menos uno. Solo puede haber $o(e)$ de ellas, y una que cubre seis tiene al menos cuatro puntos. Esto da también $\beta_2/e\to1$.

## 3. Criterio después de las rebajas

Para $z<1$ basta el margen sin cambios. Para $1\le z<3$ hay una separación $(3-z)/10$ entre $(2z-1)/5$ y $(z-1)/2$. La otra cota superior, $z/2$, deja medio punto. Elegir $\lambda$ en el intervalo abierto garantiza simultáneamente un primer salto de orden $e$, un margen de orden $e$ y capacidad para las parejas. Solo cambia el testigo del nivel dos de (N3).

Para $z=3$ se tiene $r^2/e\to10^{-4}$. Los saltos modificados divididos por $e$ tienden a $5\cdot10^{-4}/4$ y $1-10^{-4}$, respectivamente. El margen de §4 dividido por $e$ tiende a $10^{-4}/2$. Los dos niveles pagaban $k$ y siguen pagando $k$, ya que $k=o(e)$. No se alteran los pedidos ni el desplazamiento. Para los testigos de niveles dos y tres, $v=\lceil\sqrt{2D_i}\rceil+8$ da $v(v-1-2i)/2\ge D_i$ y $v=O(x^{3/2})=o(e)$. El testigo con seis en vez de ocho también alcanza para el nivel dos del caso anterior. Los otros testigos permanecen válidos. Por ello el criterio de §4 se aplica a las demandas modificadas.

## 4. Ternas y último piso del tramo

Todo $s$ con $b_s>0$ recibe al menos una asignación de longitud $s$, incluso en el largo máximo. Solo hay $(3+o(1))x$ pedidos como cota superior. Como $\sum b_s=C$ y $C/e\to3$, en algún piso hay al menos $(1-o(1))x$ unidades marcadas. Una corrida alcanza $x/4$. Partió vacía y creció en a lo sumo dos por paso. Tiene al menos $r$ pasos de historia. Al quitar las unidades nacidas en esos pasos quedan al menos $x/4-2r>3r$. Se mantienen contiguas al retroceder porque las altas y bajas son de borde. Las mismas $3r$ unidades se trasladan juntas en cada paso.

Una terna en $(a,a+3]$ suprime los testigos $a+1,a+2$. El único corte siguiente que podría depender de ambos es $a+1$. Las ternas adyacentes conservan su extremo común. Las parejas fuera del tramo tampoco pueden borrarlo. Para cualquier otro corte que pierda un testigo interior de terna queda el extremo vecino. Los testigos de un corte propio son índices interiores de la composición previa.

En el siguiente piso, la terna trasladada por cero o por menos uno siempre suprime $a+1$. Al terminar el tramo, emparejar las dos primeras unidades con traslación cero y las dos últimas con traslación menos uno suprime ese mismo corte. Al paso posterior solo hay que comprobar parejas, como en PAREJAS_TARDIAS. Quedan cubiertas las dos transiciones de borde del tramo.

Las $r^2$ ternas pagan esa cantidad en ambos niveles. El último piso paga otros $r$ en el primero. Excluir $3r(r+1)$ unidades deja más de $2e$ unidades marcadas para las parejas restantes, aun descontando $O(k)=o(e)$ por paridad. Así se pagan las dos rebajas completas.

Las sustituciones solo fusionan unidades. No alteran una parte extrema de tamaño al menos dos que cubra una esquina deficiente. Ninguna fusión puede agotar el piso porque $K\to\infty$. Se conservan la proyección y la arista para el pegado. La hipótesis $n=o(e)$ sigue siendo necesaria en esta deducción para absorber las pérdidas por piso. La revisión no trata el caso de densidad complementaria.
