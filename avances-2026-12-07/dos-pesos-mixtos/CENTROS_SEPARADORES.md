# Separadores de peso común y colores elegidos por incidencias

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

En un matroide simple de rango tres hay $m\ge2$ centros de peso entero positivo común $A$. Su geometría interna es arbitraria. Los demás puntos forman un conjunto $Q$ con pesos enteros positivos arbitrarios, posiblemente todos distintos. Cada recta de al menos tres puntos que toca $Q$ es una terna con un centro y dos puntos de $Q$.

Ordenamos $Q$ como $q_1,\ldots,q_n$ por pesos $b_1\le\cdots\le b_n$. Sea $N_i$ el conjunto de puntos anteriores a $q_i$ unidos con él en alguna de las ternas. Pintamos los puntos de $Q$ con colores de $1$ a $m-1$, sin relación con los pesos.

**Teorema.** Basta que en cada $N_i$ con $i\ge2$ ningún color se repita, salvo que el color de $q_{i-1}$ puede aparecer dos veces. Entonces el vector $h$ del dual de la expansión se realiza por un ideal puro en tres variables.

En particular, basta cualquiera de estas condiciones.

1. Cada $N_i$ tiene a lo sumo dos puntos. Se da a todos el mismo color.
2. $m\ge n$. Basta pintar distinto a los primeros $n-1$ puntos.
3. El grafo sobre $Q$ que une dos puntos si están juntos en algún $N_i$ admite una coloración propia con $m-1$ colores. Por ejemplo, si cada punto de $Q$ está en a lo sumo $d$ ternas, basta $m\ge d(d-1)+2$. En efecto, cada punto pertenece a lo sumo a $d$ de los $N_i$ y estos tienen tamaño a lo sumo $d$. El grado del grafo es a lo sumo $d(d-1)$ y basta el algoritmo voraz.

No hay condición sobre la razón entre $A$ y los $b_i$, ni sobre la longitud de una recta entre los centros. La prueba es a mano. En §4 damos una variante con pesos de centros distintos y otras incidencias.

## 2. Las composiciones entre separadores

Para la contracción de $q_i$ sobre los centros y $q_1,\ldots,q_{i-1}$ tenemos $m$ letras de peso $A$. Cada punto de $N_i$ se fusiona con una de ellas. Los demás puntos anteriores quedan individuales. En efecto, dos parejas que pidieran el mismo centro por $q_i$ darían una recta de al menos cuatro puntos. Como los pesos de los centros son iguales, se puede elegir de nuevo en cada contracción qué letra de peso $A$ se usa para cada fusión. Las masas de las partes siguen siendo las reales.

Escribimos cada fila $i$, antes de fusionar, como
$$
 A,\ G_1,\ A,\ G_2,\ A,\ldots,\ G_{m-1},\ A .
$$
En $G_j$ están los puntos de color $j$ anteriores a $q_i$. Se admiten grupos vacíos. En la fila uno solo hay separadores. Para $i\ge2$ ponemos $c$ igual al color de $q_{i-1}$. Hacemos las siguientes fusiones.

- Si $j<c$, el posible punto de $N_i$ en $G_j$ se coloca primero y se fusiona con el separador izquierdo.
- Si $j>c$, ese punto se coloca último y se fusiona con el separador derecho.
- En $G_c$ pueden aparecer dos. En ese caso ponemos uno primero y otro último, fusionados con los separadores izquierdo y derecho respectivamente. Si hay uno solo elegimos cualquiera de los lados.

Los separadores usados son distintos, incluso con grupos vacíos. Los usados para $j<c$ tienen índices menores que $c$. Los de $G_c$ tienen índices $c,c+1$. Los usados para $j>c$ tienen índices mayores que $c+1$.

## 3. La ventana

Escribimos $F_i$ para la composición de la fila $i$ después de fusionar. Un corte de $F_{i-1}$ de posición $l$ debe encontrar un corte de $F_i$ en $[l,l+b]$, con $b=b_{i-1}$. Los extremos globales siempre cumplen la condición. Todo corte interior de la fila anterior es una posición dentro del intervalo de algún grupo anterior, incluidos sus dos extremos. Cuando el grupo estaba vacío esos dos extremos coinciden.

Para uno de esos intervalos anteriores $[u,v]$, los cortes nuevos dentro del grupo se entienden después de las fusiones. Si se fusiona la letra inicial con el separador de la izquierda, se pierde el extremo izquierdo. El primer corte disponible queda a distancia igual al peso fusionado. Lo mismo ocurre en el otro extremo para la fusión derecha. Cada uno de esos pesos es a lo sumo $b$. Entre cortes disponibles consecutivos dentro del grupo las distancias son a lo sumo $b$. Los tres casos son los siguientes.

- Para $j<c$ el intervalo nuevo es $[u,v]$. El primer corte está a lo sumo en $u+b$ y el último en $v$.
- Para $j>c$ es $[u+b,v+b]$. El primer corte está en $u+b$ y el último está al menos en $v$.
- Para $j=c$ es $[u,v+b]$. El primer corte está a lo sumo en $u+b$ y el último al menos en $v$. Si el grupo solo tiene las dos letras fusionadas en extremos opuestos, queda el corte entre ellas.

En todos los casos hay algún corte disponible para el grupo. Para un corte viejo $l\in[u,v]$ basta el menor disponible que alcance $l$. La primera posición y los saltos muestran que no supera $l+b$. Si $l$ era un corte propio, su testigo también es propio porque la masa total crece en $b$.

### Base y pegado

Empezamos con la restricción a los centros. En rango dos tomamos la pieza vacía. En rango tres usamos [D′](../../continuacion-2026-11-27/informe.md) dilatado por $A$. Su proyección cabe en la escalera $E(F_1)$ con todas las letras de masa $A$. En efecto, si las dos coordenadas son $z,y$, se tiene $\lfloor z/A\rfloor+\lfloor y/A\rfloor\le m-3$. Sirve el corte $A(\lfloor z/A\rfloor+1)$, mayor que $z$ y con complemento mayor que $y$.

Al añadir $q_i$ ponemos una losa de espesor $b_i$ con la escalera $E(F_i)$ en las otras dos coordenadas. Trasladamos la pieza anterior en $b_i$ en el eje del espesor. La proyección anterior cabe en esa escalera por la base o por la ventana probada. La proyección nueva es la escalera entera. Cada esquina de los rectángulos al final del espesor tiene grado igual a la masa total actual menos tres. Las esquinas trasladadas también. Así hay cierre por divisores y pureza. La serie es la de borrado y contracción pues cada fila usa las masas reales. Véase también [CENTROS_ALTERNADOS, §3](CENTROS_ALTERNADOS.md). Si $Q$ es vacío basta la base. Esto prueba el teorema.

## 4. Variante por masas de separadores

Sean ahora los centros un conjunto ordenado $T$ con pesos $A_1,\ldots,A_m$ enteros positivos arbitrarios. Pedimos un ideal puro de la serie del dual de su expansión, proyectado dentro de la escalera de ese orden. Se usa la pieza vacía en rango dos. Mantenemos $Q$ en orden no decreciente y los colores anteriores. Permitimos otras rectas bajo las siguientes condiciones sobre cada contracción de $q_i$ en los puntos anteriores y $T$.

1. Cada parte real contiene a lo sumo un centro.
2. Los puntos de $Q$ de una parte no vacía en $Q$ son de un mismo color. Si esa parte contiene un centro, la masa de sus puntos de $Q$ es a lo sumo $b_{i-1}$. Si no contiene centro puede ser de hasta $b_{i-1}+1$. En la fila uno no hay tales condiciones de masa.
3. Cada parte que contiene un centro y puntos de $Q$ puede asignarse a un separador de ese mismo peso de centro. Para un color $j<c$ se exige el separador $j$. Para $j>c$ se exige $j+1$. Para $j=c$ se permite cualquiera de $c,c+1$. Las asignaciones de una misma fila deben ser disjuntas.

Entonces vale la misma conclusión. En efecto, una parte de puntos de $Q$ de un solo color se prepara como una letra indivisa de ese color. Si contiene centro, la letra representa solo sus puntos de $Q$ antes de fusionar con el separador. Las masas en cada grupo siguen siendo las mismas porque solo se combinan puntos dentro de él. Las masas de separadores libres coinciden por multiplicidad con los centros que faltan por colocar. Los cortes disponibles de §3 pueden tener ahora saltos de $b+1$. Los extremos conservan las mismas cotas. Un corte entero anterior entre dos cortes separados por $b+1$ alcanza el de la derecha con un aumento de a lo sumo $b$. Toda la prueba sigue válida.

Por ejemplo, se pueden tomar dos centros de pesos cualesquiera que formen una recta de dos puntos. Hay un único color. Si todas las rectas que tocan algún centro tienen a lo sumo tres puntos, las partes que lo acompañan cumplen las cotas automáticamente. Solo falta controlar en cada contracción la masa de cada grupo enteramente en $Q$, que debe ser a lo sumo $b_{i-1}+1$.

## 5. Intentos y límites

Orientar todos los grupos hacia la izquierda pierde la ventana para un grupo situado después del que creció. Si el grupo anterior empezaba en $u$ y tenía allí un corte, su nuevo comienzo está en $u+b$. Fusionar la primera letra con el separador anterior elimina ese corte y el siguiente queda demasiado lejos. Por ejemplo, con $b=3$, separadores de peso diez y una nueva letra fusionada de peso dos, los cortes contiguos quedan en $u-7$ y $u+5$.

La condición de colores tampoco es automática. Tomemos tres centros y dos listas de siete puntos $x_j,y_j$ con índices módulo siete. Usamos pesos estrictamente crecientes, primero los $x$ y después los $y$. Para cada $j$ hacemos las ternas
$$
 \{y_j,x_j,v_1\},\quad
 \{y_j,x_{j+1},v_2\},\quad
 \{y_j,x_{j+3},v_3\},
$$
donde $v_1,v_2,v_3$ son los centros. No se repite ningún par. Podemos completar por pares todas las rectas restantes.

Los conjuntos de vecinos anteriores de los $y$ contienen cada par de los $x$ exactamente una vez, porque las seis diferencias orientadas entre $0,1,3$ son los seis residuos no nulos. Al pintar los $x$ con dos colores hay al menos nueve pares monocromáticos, pues $\binom32+\binom42=9$ es el mínimo. Si ningún conjunto de tres vecinos fuera monocromático habría exactamente siete pares monocromáticos. Algún conjunto tiene por tanto tres vecinos del mismo color. La excepción de §1 solo admite dos. Es una obstrucción al criterio y no decide el vector de ese ejemplo.

[Revisión independiente](REVISION_CENTROS_SEPARADORES.md).
