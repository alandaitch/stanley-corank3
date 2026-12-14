# Dejar una secante de pesos arbitrarios para el final

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres. Hay $r$ marcas de pesos enteros positivos $a_v$, de masa $A$, y $n$ ordinarios de peso entero positivo común $w$. El conjunto $T$ de las marcas tiene rango tres. Usamos los parámetros de [SECANTES_LOCALES](SECANTES_LOCALES.md). Una secante contiene al menos dos marcas y un ordinario. Escribimos $K$ para el máximo número de ordinarios sobre una recta y $S$ para la suma de sus cantidades sobre las secantes, contando con repetición.

Elegimos una familia no vacía de secantes finales. Sus conjuntos de marcas son disjuntos dos a dos. Una de ellas, $F$, tiene $g\ge1$ ordinarios. Cada otra secante final tiene un solo ordinario. No pedimos que los ordinarios sean distintos. En las demás secantes se exige que la suma de los pesos de sus marcas salvo una máxima sea a lo sumo $w$.

Sea $\pi$ un orden de $T$ en el cual las marcas de cada secante final forman un intervalo y las de $F$ forman el último intervalo. Escribimos $\bar\pi$ para la composición de pesos obtenida al reunir en una sola parte cada intervalo de secante final.

**Teorema.** Suponemos que el dual de la expansión de $T$ tiene un ideal puro de la serie pedida con proyección en dos ejes contenida en la escalera de $\bar\pi$. Para $r$ fijo en una sucesión con $n\to\infty$, basta
$$
 K=o(n),\qquad SK=o(n)
 \tag{1}
$$
para que valga Stanley para el dual de la expansión de $N$ desde cierto índice. La prueba es a mano. No hay límite de pesos en las secantes finales.

**En particular**, con cuatro marcas de rango tres, la condición sobre el ideal de $T$ se puede cumplir siempre para alguna elección del orden compatible con esas secantes. Con (1) se admite una secante de pesos arbitrarios. También dos con pares disjuntos de marcas si al menos una de las dos contiene un solo ordinario. Las secantes no elegidas deben cumplir la cota local. Para $K=o(\sqrt n)$ vale (1) por $S\le\binom r2 K$. El caso colineal se trata en [CENTROS_FIJOS](CENTROS_FIJOS.md).

## 2. Las frecuencias y los pisos finales

Seguimos el balance de [MARCAS_LIVIANAS, §2](MARCAS_LIVIANAS.md). Un piso de masa $M$ es la escalera de una composición de $M$ con espesor $w$. Un corte propio nuevo $l$ necesita un corte anterior en $[l,l+w]$. Los $n$ pisos tienen masas $A+(n-s)w$, $1\le s\le n$. Las frecuencias de las partes se suman sobre todos los pisos.

En los **últimos $g$ pisos** ponemos las marcas en orden $\pi$. Las de $F$ forman una sola parte con su masa más $jw$, para $j=g-1,\ldots,0$. Las otras marcas van sin incrementos. Solo en el último de esos pisos reunimos también las marcas de cada otra secante final. Este tramo usa todas las partes de las secantes finales y ninguna unidad ordinaria suelta. Las transiciones internas conservan o suprimen cortes porque solo disminuye la última parte. La composición final es $\bar\pi$.

Basta llegar al piso inmediatamente anterior a este tramo con las marcas individuales en el orden $\pi$ y **toda** la masa ordinaria, de $g$ unidades, después de la última marca. No importa cómo esté dividida. Al entrar en el tramo final los cortes que se piden ya estaban entre las marcas. Así se consigue la ventana incluso si $g=1$.

## 3. Preparación y tablero intermedio

Las secantes no finales se preparan al principio como en [SECANTES_LOCALES, §§3 y 4](SECANTES_LOCALES.md). El orden de salida será $\pi$. Para las reservas finales de aquel prefijo usamos los incrementos máximos de las rectas con una única marca. El prefijo no consume ninguna entrada positiva de estas últimas. No se necesita aún el encaje de la pieza de $T$.

Sea $e$ la cantidad de rectas restantes, las que evitan todas las marcas. Trabajamos con subsucesiones. Si no hay secantes iniciales usamos el prefijo vacío. Si lo hay, en la construcción citada se cuenta solo la suma inicial de tamaños para la longitud del recorrido y las reservas de sus tramos. Sigue acotada por $S$. Los recuentos de incidencias siguen descontando todas las rectas con marcas. Escribimos $t$ para la cantidad de pisos del prefijo y $U$ para sus unidades sueltas. Ponemos
$$
 k=n-g-t,\qquad k\sim n,\qquad t+g=o(n/K).
$$
La última relación vale por (1) y la cota del prefijo. Para cada marca $v$, si $S_v$ cuenta los ordinarios en sus secantes, tenemos $n-S_v$ entradas dadas por sus grupos de ordinarios sobre rectas con una sola marca. Se usaron en los dos extremos $t+g-S_v$ ceros de esas entradas. La fórmula sigue valiendo cuando $v$ pertenece a una de las secantes finales de un ordinario, pues solo se reunió en el piso final. Hay al menos $(n-S_v)/K$ ceros y por tanto quedan suficientes.

En los $k$ pisos intermedios, numerados por $s=1,\ldots,k$, la masa ordinaria será $(g+k-s)w$. Por cada marca hacemos la torre no creciente de sus incrementos pendientes. Escribimos
$$
 z_i(v)=\sum_h(h-i)^+ \qquad (i\ge1)
$$
sobre los tamaños $h$ de sus grupos de una sola marca. Las etiquetas positivas $z_i(v)$ señalan las pérdidas de una unidad de la torre. Se tiene
$$
 k-z_1(v)\ge (n-S_v)/K+S_v-t-g\longrightarrow\infty .
 \tag{2}
$$
Sea $c_j$ el número de partes ordinarias de ancho $jw$ ya puestas, para $j\ge2$. Las demandas de la continuación son
$$
 D_i=\sum_{M\text{ restante}} (|M|-1-i)^+,\quad
 E_i=D_i-\sum_{j>i}c_j,\quad
 \beta_i=D_i-D_{i+1}.
$$
Por el balance en pares, al restar de $gk+\binom k2$ los incrementos pendientes de las torres y la demanda $2E_1+E_2+\cdots$, quedan $e-U$ unidades. En efecto, el tramo final pagó toda su masa ordinaria en incrementos sobre $F$, en total $\binom g2$. Las otras secantes finales no piden incremento positivo.

## 4. Cuando hay muchas restantes

Si $e=\Theta(n^2)$ el prefijo solo usó unidades entre sus partes puramente ordinarias, con $U=o(n^2)$. Hacemos primero los $k$ pisos con masa ordinaria reducida a $(k-s)w$. El margen es ahora $e-U-gk=\Theta(n^2)$, porque $g=o(n)$. Se aplica la construcción de [CONTINUACION_CADENAS, §§2 a 4](CONTINUACION_CADENAS.md). Para explicitar la adaptación, todas las demandas $D_i$ están intactas. La cota de incidencias usa los $n$ ordinarios originales. Se forman las sublistas y sus cadenas con el mismo $k\sim n$. El orden de los $z_1(v)$ cumple la cota necesaria por (2). El cálculo de espacio de §3 de esa nota solo usa esas cotas y las alturas de las torres. Para el relleno por franjas alcanza el margen reducido, pues las pérdidas son $o(n^2)$. El primer piso empieza con las torres en el orden $\pi$ y el último solo tiene las marcas.

Añadimos ahora $g$ unidades al final de cada composición. Los cortes antiguos mantienen los testigos. El extremo de la lista sin añadir y los cortes nuevos posteriores tienen testigo a distancia $w$ por la misma cola de unidades en la composición anterior. Se obtiene el piso pedido en §2.

## 5. Cuando hay pocas restantes

Supongamos $e=o(n^2)$. Sea $x=\sqrt e$. Como en MARCAS_LIVIANAS tenemos $K=O(x)$, $x=o(n)$ y $n=O(e)$. Por la construcción del prefijo, para cierto $\eta>0$ se cumple
$$
 U\le(1-\eta)e,\qquad E_i-E_{i+1}\ge\eta\beta_i.
$$
Si $c_{i+1}>0$, entonces $i=o(x)$ y $\beta_i/K\to\infty$ uniformemente en esos índices. Estas propiedades también valen con prefijo vacío.

Usamos el tablero de [TORRES_DISPERSAS, §§3 a 7](TORRES_DISPERSAS.md) con $d=g$. Hay $g$ filas de largo $k$ y una de cada largo $1,\ldots,k-1$. La novedad geométrica es que los $g$ puntos de $F$ ya no se cuentan en $k$. Para $v=\beta_i$, a cada una de las $v$ restantes activas le quitamos su posible punto en $F$. Sobre los otros $n-g$ puntos hay a lo sumo $\binom v2$ repeticiones. Así
$$
 D_i-k\le\binom v2-iv+t. \tag{3}
$$
En efecto, si las incidencias originales suman $I$, entonces $I-v\le n-g+\binom v2$ y $D_i=I-(i+1)v$.

### 5.1. Controles de las rondas

Indicamos las modificaciones al tablero, incluidas las relativas a la demanda recortada como en [TRIANGULO_DISPERSO, §§4 y 5](TRIANGULO_DISPERSO.md).

- Las etiquetas positivas de las torres son $O_r(K)$ en cantidad. En los $O(x)$ lugares cerca del tope tienen separaciones que tienden a infinito dentro de cada torre por $z_i-z_{i+1}\ge z_i/K$. Se asignan las menores filas suficientes en orden creciente de pedidos. Los bloques de asignaciones consecutivas cerca del tope tienen longitud acotada por el argumento de TORRES_DISPERSAS, §3. Por (2) las torres no tocan las filas de largo $k$. Las mayores filas libres $f_0,f_1,\ldots$ cumplen $k-f_i=O_r(i+1)$ y saltos acotados hasta el último nivel.
- Se usa el último $i$ con $E_i\ge f_i$ como fin del prefijo regular inicial, o cero si no existe. Hasta ese índice las diferencias de demandas dominan los saltos, pues $\beta_i\ge f_i/K\to\infty$ en el extremo. Las salidas de esta ronda se asignan a las menores filas suficientes, con primera etiqueta duplicada si vence el primer nivel. La primera etiqueta de una cadena ordinaria siempre ocupa dos filas. El desplazamiento conjunto $C$ de las torres y de estas salidas es $O_r(K^2)$.
- Para la vida de un nivel que sigue después del primer pago regular se tiene $v\ge f_i/K$, así que $t=o(v)$ por §3. En las diferencias sin rebaja se puede usar (3) en lugar de (4) de TRIANGULO_DISPERSO, con término de error $o(v)$. En las rebajadas se usa la cota de $O(\sqrt{Kv})=o(v)$ pagos menores que $k$ porque $v/K\to\infty$. Los empates en $k$ se tratan como en TORRES_DISPERSAS. No gastan diferencia si ambos pagos son de largo $k$.
- La cuenta de crédito y dispersión de salidas posteriores de TORRES_DISPERSAS, §4, admite $g=O(x)$ copias de la fila máxima. Los niveles de índice al menos $\epsilon x$, para $\epsilon>0$ fijo, siguen usando las demandas originales. Los cambios en índices menores no afectan la convexidad en esos niveles. El coste posterior es $o(e)$ como allí.
- Pasamos a $C/e\to z$. Si $z<\eta/2$ el margen basta. De lo contrario $K$ es de orden $x$. Los enlaces desde los ordinarios exteriores hacia una máxima pierden a lo sumo $r$ por exterior al exigir que se cuenten en restantes distintas de la máxima. Descartar las de tamaño acotado cuesta $O(e)=o(nK)$ enlaces. La cuenta de cuadrados de TORRES_DISPERSAS, §2, da $\beta_i\ge\alpha e$ para todo $i$ fijo desde cierto índice, con la misma $\alpha>0$. Se pueden usar las rebajas de TRIANGULO_DISPERSO, §5, de ahorro $(z-\eta/4+o(1))e$. Dejan al menos la mitad de la cota de diferencias en los niveles afectados y no cambian la primera ronda. El margen pasa a ser de orden $e$. La recuperación por rectángulos se verifica a continuación.

Se obtienen así las etiquetas de las cadenas y su asignación a filas. Falta cuidar **dónde** quedan las últimas $g$ unidades de masa. La regla usual de MT no obliga a que queden después de todas las marcas.

### 5.2. Dos zonas con frontera móvil

En cada piso intermedio separamos las torres de todas las cadenas ordinarias. La zona izquierda tiene las marcas en orden $\pi$. Su masa ordinaria en unidades es la cantidad de filas **asignadas a las torres** que alcanzan el piso. La zona derecha recibe el resto de las filas. Ambas capacidades alcanzan por la asignación de etiquetas. En cada transición una sola zona pierde una unidad, pues se acaba exactamente una fila de longitud menor que $k$. La otra conserva su masa.

En cada zona ponemos primero las partes activas en el orden elegido y completamos con unidades en su primer piso. Las torres empiezan seguidas, antes de todas las demás partes. Usamos esta regla de transición.

- En la zona que pierde una unidad, aplicamos MT. Cada parte que baja se acorta en una unidad y libera esa unidad por la derecha, salvo la última afectada que solo se acorta. Si no hay disminuciones se quita una unidad libre de un extremo de su tramo. Al desaparecer una parte de dos, su unidad residual también queda libre.
- Si la izquierda conserva su masa, todas sus partes que bajan liberan su unidad por la derecha. Si la derecha conserva su masa, su origen retrocede $w$. Todas sus partes que bajan liberan la unidad por la **izquierda**, o sea que la parte acortada comienza en su antiguo inicio absoluto. Así su nuevo extremo derecho queda $w$ antes del viejo. Las partes intactas se trasladan $w$ a la izquierda.

En ambos casos cada corte nuevo tiene testigo en él mismo o $w$ más adelante, incluida la frontera común. La regla sigue funcionando al desaparecer una parte de dos porque se dejan dos unidades en su lugar antes de una posible pérdida. Aunque en el último piso de la zona derecha haya etiquetas iguales a $k$ en una misma cadena, nunca se las elimina dentro de estos $k$ pisos.

Para reponer las rebajas de §5.1 se marcan las unidades liberadas por las torres y la primera cadena ordinaria. Las torres tienen una corrida a su derecha. La cadena ordinaria puede tener una de cada lado. Se conserva un separador de ancho cero al desaparecer. Toda unidad residual de la parte de dos se marca junto con las demás de esa cadena. Cuando haya que quitar una unidad libre marcada se quita de un extremo de su corrida. Las persistentes de cada corrida siguen juntas y se trasladan en bloque cero o $w$ a la izquierda. En cada paso se agregan a lo sumo dos por corrida y se pierde a lo sumo una en total.

Si $r_s$ cuenta los pedidos de valor $s$ incluidos en $C$, el atraso $b'_1=0$, $b'_{s+1}=(b'_s+r_s-1)^+$ sigue dando una cota inferior para el número de unidades marcadas. En efecto, se liberan al menos $r_s$ antes de descontar la única pérdida. Vale $\sum_{s=1}^k b'_s=C$ por la asignación inicial. Hay $O_r(x)$ índices con atraso positivo y el máximo es $O_r(x)$. Por [TORRES_DISPERSAS, §§5 y 6](TORRES_DISPERSAS.md), tomando bloques de $\lfloor\sqrt x\rfloor$ pisos y un ancho fijo suficientemente grande, se dispone de área $C-o(e)$ para las reposiciones. El número de corridas especiales sigue acotado. Se puede omitir el primer piso y el último, a coste $O_r(x)$ en la cuenta de atraso. Las fusiones de unidades persistentes cumplen la misma ventana porque los testigos siguen siendo exactos o desplazados en $w$.

En el último piso intermedio ninguna fila de las torres llega a $k$. Por eso la zona izquierda se reduce a los pesos individuales y las $g$ unidades de masa restantes están **todas a la derecha**, como exigía §2.

## 6. Encaje final y ejemplos

La entrada desde el prefijo se hace como en SECANTES_LOCALES. Se fusionan las unidades reservadas después de cada marca con esa marca y se usan las unidades y parejas de la parte posterior. El primer piso intermedio empieza con las torres juntas. Los pasos de §2 dan el último piso y se pega la pieza de $T$ por la proyección supuesta. La cuenta de soportes de MARCAS_LIVIANAS concluye la prueba. $\square$

**Base uniforme.** Si $T$ no tiene tres puntos colineales, cada intervalo a reunir contiene solo dos marcas. El ideal de [REDUCCION_PESOS, §5](REDUCCION_PESOS.md) para la palabra $\pi$ cabe en la escalera que reúne las parejas disjuntas, pues no se quitan dos cortes consecutivos. No hay condición adicional sobre los pesos.

**Cuatro marcas y una terna.** Queda el caso de una terna colineal $x,y,z$ y un punto $p$ exterior. Tomamos el producto del intervalo de ancho $a_p$ por la escalera de $x,y,z$ en algún orden. Es el ideal requerido por borrado y contracción de $p$. Si la secante final usa la terna, elegimos la composición $(a_p,a_x+a_y+a_z)$. La proyección sobre el eje de $p$ y uno de la escalera cabe en su único rectángulo. Si la secante final usa $p,x$, no cabe otra final disjunta porque la recta de $y,z$ contiene a $x$. Usamos la composición $(a_y,a_z,a_p+a_x)$. Orientamos la escalera de la terna con cortes medidos en el primer eje según $y,z,x$. La proyección en ese eje y en el de $p$ tiene longitudes a lo sumo $a_y+a_z$ y $a_p$ respectivamente. Sirve el segundo corte. Se comprueban así todas las posibilidades.

## 7. Límites

Si se reservan $g$ unidades sueltas en cada piso intermedio, se pierden $gk$ unidades. En la rama con pocas restantes esto puede superar el margen $e-U$. Por eso se asignan las filas a las dos zonas y se permite que la frontera se mueva. Por otro lado, dos secantes finales disjuntas que tengan ambas dos o más ordinarios no admiten simultáneamente la receta de §2. En el penúltimo piso pedirían dos unidades cuando queda una sola. Esto descarta esa receta y deja abierta la posibilidad de otros órdenes.

[Revisión independiente](REVISION_SECANTE_FINAL.md).
