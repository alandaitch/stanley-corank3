# Orugas sobre dos clases de tamaños impares

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Usamos la geometría y los pesos de [Estrellas, §1](ESTRELLAS.md). En particular los centros pesan al menos $\beta\ge\gamma$, no hay ternas de tres centros y toda recta de al menos cuatro puntos está en $C$. Suponemos impares los dos tamaños $b,c$.

**Teorema.** Se permiten componentes aisladas y árboles con esta descripción. Se elige un camino dirigido $v_1,\ldots,v_t$, con $t\ge1$. Los demás vértices son hojas adyacentes a vértices del camino. Se orientan sus aristas hacia las hojas. Todas las aristas salientes de cada $v_i$ tienen la misma marca, que se puede elegir independientemente para cada $i$ y cada componente. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

En particular se admiten caminos con cambios arbitrarios de marca. Se retiran en estos tamaños las restricciones sobre las frecuencias de [Caminos con dos colores](CAMINOS_RANURAS.md). Se admiten también todas las estrellas de [Marcas impares](MARCAS_IMPARES.md).

## 2. Un patrón común

Tomamos de Marcas impares la notación, la cola fija, la tabla de palabras y los patrones $f,G$. El único cambio de palabra se hace cuando $b<c$. En ese caso para una reserva inicial $C$ usamos
$$
 A_s=\begin{cases}
 CSQ_s & 0\le s\le 2n,\\
 CCX^{2n+1} & s=2n+1.
 \end{cases}
$$
Estas palabras tienen $2n+1$ letras $B$, $2n+3$ letras $C$, las mixtas indicadas, la reserva y las máximas puras fuera de la reserva. Para $s\le 2n$ el prefijo $CS$ termina con valor $z=-3$ en longitud 3. Al continuar con $Q_s$ se obtiene exactamente el patrón $G$, pues $CQ_s$ seguía $f$ y se han agregado dos $C$ tras la primera letra. Para $s=2n+1$ los dos primeros cortes no vacíos dan $-1,-2$ en las longitudes 1, 2 y los demás tienen valor $-2$ en longitud par. También se cumple $G$.

Así en los tres casos de tamaños se admiten **ambos signos entre todas las filas con reserva**, cualesquiera sean sus índices y los colores reservados. El patrón es $f$ si $b\ge c$ y $G$ si $b<c$. La fila inferior sigue el mismo patrón y puede entrar con $+$ a cualquier fila con reserva.

La tabla inferior sirve incluso si no hay mixtas superiores. En efecto para $b\le c$ se tiene $k\le b-1$. Para $b>c\ge3$ la hipótesis $k=c$ exigiría $H=\#BBC\ge(c-1)(b-c/2)+1$ por [EC, §5](MATCHING_EXTERIORES.md). Pero $H\le bc/2$ y
$$
 bc/2-(c-1)(b-c/2)
 \le \big[c(c-1)-(c-2)(c+2)\big]/2
 =(4-c)/2<1.
$$
Cuando $c=1<b$ la tabla ya incluye la posibilidad $k=1$.

## 3. Orden y reservas

Se comienza con los aislados sin letra libre, por $s$ no decreciente. Se usa su palabra del grupo 2 de Marcas impares. La primera de ellas recibe la palabra inferior con $+$ por el argumento de entrada al grupo 2 para el caso de igualdad o exceso de $B$. En efecto la palabra inferior sigue el mismo patrón $f$ hasta una longitud antes del final, y los cortes de longitud impar se pueden aumentar en uno. Para exceso de $C$ se antepone la pareja $S$ tanto al origen como al destino y se usa el caso de igualdad. Se sigue con signo $-$ dentro del grupo y también al salir a cualquier palabra con reserva, por el mismo argumento de Marcas impares. En exceso de $C$ las palabras de destino siguen $G$, de modo que para longitud $m\ge2$ se compara con $f(m-2)-2$ en la misma longitud o en la anterior si falta la misma longitud. En el segundo caso, si $m=2$, hay corte de longitud 1 con valor $-1$ en $A_s$, y el destino con reserva $B$ conserva la longitud 2. El corte abierto de longitud 1 de la pareja inicial $S$ usa la longitud 1 o el inicio del destino. Así queda incluido el caso de una reserva $C$ con $s\le2n$ en que se corta entre las dos primeras $C$ y se tapa el corte de longitud 2.

Los demás aislados reciben una reserva cualquiera de una letra libre. Las componentes con aristas se recorren en cualquier orden, después de los aislados. En cada componente ponemos $v_1$, sus hojas, $v_2$, sus hojas y así sucesivamente. La raíz $v_1$ usa una reserva de su marca saliente. Cada otro vértice usa la de la marca entrante. Dispone de esa letra porque el punto de la arista no puede estar emparejado con otra letra inferior en una recta distinta por el mismo centro.

Después de $v_i$ vienen consecutivamente todos sus hijos, incluido $v_{i+1}$ cuando existe, que en tal caso es el último de la lista. En todas esas filas se mantiene a $v_i$ tocando la reserva de sus hijos. Se inserta a la izquierda para $C$ con signo $-$ y a la derecha para $B$ con signo $+$ en la transición al primero. Para los restantes se conserva la pareja de $v_i$ con la reserva, insertando por fuera si se usa ese mismo lado. Es exactamente el paso entre hojas de Estrellas, §2.

## 4. Cambio de progenitor

En el paso desde $v_i$ hasta su primer hijo puede cambiar el color de la reserva. En la fila de $v_i$ abrimos la pareja de su progenitor con la letra inferior reservada, si había progenitor. Esto solo agrega exigencias. Para cerrar la pareja nueva se aplica el argumento de EC, §2, con la siguiente verificación de los bordes.

- Al insertar a $v_i$ por la izquierda, la letra nueva reservada pesa $\gamma$. Todo corte antiguo positivo local tiene masa al menos $\gamma$.
- Al insertar a $v_i$ por la derecha, la letra nueva reservada pesa $\beta$. El último bloque de la parte activa antigua, aun con las puras abiertas, pesa al menos $\beta$. En una palabra con reserva derecha termina en $B$. Con reserva izquierda termina en $B$ o $X$ para igualdad y para exceso de $C$, y en $L$ abierto para exceso de $B$.

Por ello un corte interior antiguo que usaba como testigo el extremo local perdido puede usar el extremo interior de la nueva letra reservada. El extremo antiguo mismo usa el extremo exterior de la pareja nueva. Los centros anteriores quedan detrás del nuevo en ese lado si se inserta junto a ellos, y la cola fija sigue por fuera. Al terminar una componente se libera el progenitor anterior y se vuelve a una fila sin pago de arista entrante.

Cada arista se ha pagado una sola vez. La realización de los perfiles, la proyección y la cuenta final se mantienen como en Marcas impares. $\square$

[Revisión independiente](REVISION_ORUGAS_IMPARES.md). Se precisó el cambio de progenitor al pasar de una arista a otra.
