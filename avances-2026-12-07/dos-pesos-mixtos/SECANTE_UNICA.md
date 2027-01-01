# Una secante larga y cuatro marcas de pesos arbitrarios

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

En un matroide simple de rango tres hay cuatro marcas de pesos enteros positivos arbitrarios. Los otros $n$ puntos son ordinarios, todos de un mismo peso entero positivo $w$. Una secante contiene al menos dos marcas y al menos un ordinario. Llamamos $K$ al máximo número de ordinarios en una recta.

**Teorema.** En toda sucesión con $n\to\infty$ y $K=o(n)$, si hay a lo sumo una secante, el vector $h$ del dual de la expansión es una O-sucesión pura desde cierto índice. Se permite cualquier número $g$ de ordinarios en la secante, hasta $K$. La prueba es a mano.

Si las marcas están alineadas basta [CENTROS_FIJOS](CENTROS_FIJOS.md). Sin secantes, para cuatro marcas de rango tres sirve [SECANTES_LOCALES](SECANTES_LOCALES.md). Queda el caso de una secante $F$ y marcas de rango tres.

El punto nuevo respecto de [SECANTE_FINAL](SECANTE_FINAL.md) es que $gK$ puede ser de orden $n$ o mayor. Las torres de algunas marcas pueden no alcanzar su valor cero antes del comienzo de los $g$ pisos finales. Dejaremos hasta una unidad adicional a cada lado de $F$.

## 2. Versión con un número fijo de marcas

Sean $T$ las $r$ marcas de rango tres y $C=T\cap F$. Suponemos que $r$ es fijo y que la única secante es $F$, con $g$ ordinarios. Escribimos $a_v$ para los pesos propios y $A$ para su suma. Usamos un orden de $T$ formado por las tres listas
$$
 L,\quad C,\quad R ,
$$
donde las dos exteriores pueden ser vacías. Pedimos una realización pura del vector $h$ del dual de la expansión de $T$ con proyección contenida en la escalera de ese orden al reunir $C$ en una sola parte.

Ponemos $k=n-g\sim n$. Los grupos de una marca $v$ son los conjuntos de ordinarios sobre las rectas por $v$ sin otras marcas, de tamaños positivos $h$. Definimos las etiquetas
$$
 z_i(v)=\sum_h(h-i)^+,\qquad i\ge1 .
$$
Se asignan las etiquetas positivas de todas las marcas en orden creciente amplio a las menores filas libres suficientes de un tablero con una fila de cada largo $1,\ldots,k-1$ y $g$ filas de largo $k$. Una fila es suficiente si su largo alcanza al menos la etiqueta. Permitimos elegir el desempate.

**Lema.** Con $K=o(n)$ la asignación existe desde cierto índice. Las torres que reciban filas de largo $k$ corresponden a marcas de fuera de $C$, a lo sumo una fila por torre. Si el orden elegido deja **a lo sumo una de esas filas en cada lista exterior**, se obtiene la conclusión del teorema para estas $r$ marcas.

La condición basta a lo largo de toda la sucesión desde cierto índice. Las listas y los pesos pueden variar.

### El comienzo y el final de cada torre

Para cada $v\notin C$, los $g$ ordinarios de $F$ pertenecen a $g$ grupos distintos de $v$. En efecto, cada recta por $v$ corta a $F$ en a lo sumo un punto y no hay otra secante. Para $v\in C$ los grupos tienen masa ordinaria total $k$. Para $v\notin C$ la tienen $n$ y podemos quitar $g$ ceros de la lista de incrementos $0,\ldots,h-1$ de sus grupos. Los usaremos en los $g$ pisos finales. En ambos casos quedan $k$ valores. Los ordenamos de mayor a menor. En el piso $s$ la altura $j_s(v)$ cuenta las etiquetas $z_i(v)\ge s$. Si $z_i(v)=k$ queda un incremento de esa torre hasta el último piso de este tablero.

En particular, escribiendo $m_v$ para el número de grupos,
$$
 k-z_1(v)=
 \begin{cases}
 m_v\ge k/K&v\in C,\\
 m_v-g\ge0&v\notin C .
 \end{cases}
 \tag{1}
$$
Hay $O_r(K)$ pedidos en total. Hacemos provisionalmente la asignación en todos los largos enteros positivos, una fila de cada largo. En cualquier región $k-O(K)\le s\le k$ las etiquetas de una misma torre tienen separaciones que tienden a infinito, por $z_i-z_{i+1}\ge z_i/K$. Los bloques de filas asignadas consecutivas que tocan esa región, o que pasan de $k$, empiezan en $k-O_r(K)$, pues ningún pedido supera $k$ y solo se asignan $O_r(K)$ filas. En cada bloque todos los pedidos asignados allí tienen valor dentro del bloque, pues la fila anterior está libre. Si el largo es $u$, resulta $u\le r+o(u)$ con el último sumando acotado por $ru$ dividido por la separación mínima en esa región ampliada. En particular $u\le2r$.

Por (1) una fila asignada de largo al menos $k$ solo puede proceder de una marca exterior. Es su primera etiqueta, o sea $z_1(v)$, y hay a lo sumo una por torre. Si se asigna alguna, entonces $g\ge n/K-2r\to\infty$ por (1). Por tanto hay suficientes copias de $k$. Basta truncar a $k$ los largos mayores, conservando la elección de las menores filas suficientes. Esto prueba las primeras afirmaciones del lema.

## 3. Las rondas del tablero

Usamos el balance de [MARCAS_LIVIANAS](MARCAS_LIVIANAS.md), §2. El piso $s=1,\ldots,k$ tiene masa ordinaria $(g+k-s)w$. Después hay $g$ pisos con la parte de $F$ de incrementos $g-1,\ldots,0$ y las demás marcas sin incrementos. Solo se usan en esos pisos los ceros retirados en §2 y la lista completa de $F$. No hay prefijo inicial.

Sea $e$ la cantidad de rectas restantes, las que evitan todas las marcas. Escribimos
$$
 D_i=\sum_{M\text{ restante}} (|M|-1-i)^+,\qquad
 \beta_i=D_i-D_{i+1},\qquad i\ge1 .
$$
Pedimos $D_i$ partes ordinarias de largo al menos $i+1$, en unidades de $w$. El margen de los $k$ pisos antes de los desplazamientos es
$$
 gk+\binom k2-\sum_{v,i}z_i(v)-2D_1-\sum_{i\ge2}D_i=e .
$$
Cada restante usa una unidad menos que su número de pares en partes no unitarias. Las demás rectas gastan todos sus pares de ordinarios en incrementos, incluidos $\binom g2$ para $F$ en los pisos finales.

Siempre tenemos
$$
 D_i-k\le\binom{\beta_i}2-i\beta_i .\tag{2}
$$
En efecto, cada restante toca a lo sumo un ordinario de $F$. Fuera de $F$ hay a lo sumo $k+\binom{\beta_i}2$ incidencias en las restantes que contribuyen al nivel $i$, pues las repeticiones se cargan a pares de ellas.

Llamamos $f_0,f_1,\ldots$ a las filas libres en orden decreciente amplio. Hasta el último nivel de demanda, de índice a lo sumo $K-2$ cuando existe, hay filas suficientes. Los bloques acotados de §2 dan
$$
 k-f_i=O_r(i+1),\qquad f_{i-1}-f_i=O_r(1)\quad(i\ge1).
$$
En efecto, aun descontando todos los pedidos de las torres, esos largos están en $k-O_r(K)$. Las copias de $k$ ocupadas por torres no crean huecos adicionales debajo de ese largo.

Aplicamos las rondas de [TORRES_DISPERSAS](TORRES_DISPERSAS.md), §§3 y 4, con $d=g$. Solo cambian las atribuciones de algunas copias del largo máximo a las torres. Detallamos las condiciones para las dos escalas de $e$. Si todas las demandas son cero bastan las torres.

### Primera ronda y vida

El mayor índice con $D_i\ge f_i$ determina el prefijo regular de pagos $f_i$. Si no existe, el prefijo es vacío. Las diferencias de demanda hasta ese índice dominan los saltos porque $\beta_i\ge f_i/K\to\infty$ en el último índice regular y las $\beta_i$ son no crecientes. Los demás niveles pagan su demanda en las menores filas suficientes. La primera etiqueta de la cadena necesita dos filas. El desplazamiento conjunto $C_0$ de las torres y de estas salidas es $O_r(K^2)$, por el número de pedidos y el máximo de posiciones que avanza uno. Los pagos regulares no alteran esta cuenta porque retiran las filas superiores y quedan las ofertas por índice para las salidas.

Para los pagos posteriores valen los créditos $i-1$ de TORRES_DISPERSAS. Para un nivel $i\ge2$ aún vivo, con $v=\beta_i$, la cota relevante es
$$
 D_i-f_i\le v^2/2-iv+O_r(i+1).
$$
Sale de (2). Aquí $v\ge f_i/K\to\infty$. Por tanto se obtiene la misma cota de vida de aquella nota. En detalle, si hubo $l$ pagos posteriores menores que $k$ antes del examen actual, se tiene $l+(i+1)\binom l2<D_i-f_i$. Así $i\le v/2+O_r(1)$ y $l\le v/\sqrt{i+1}+O_r(1)$. La diferencia de restos hacia el nivel anterior es al menos $v-O_r(1)-l-(i-1)+d_i$, donde $d_i$ es el crédito no gastado. Supera $1+d_i$ para $i$ acotado y es al menos $v/2-o(v)+d_i$ si $i\to\infty$. Los empates en $k$ no descuentan diferencia.

### Muchas restantes

Si $e=\Theta(n^2)$, el coste completo antes de cualquier primer fallo es $o(e)$. Hay $O_r(K)$ salidas y, para cada una, el desplazamiento es a lo sumo $k$. El coste regular de [DOS_ASINTOTICO](DOS_ASINTOTICO.md), §3, también basta. En efecto, los saltos en exceso de uno entre filas retiradas juntas suman $O_r(K)$ en todas las rondas. Cada largo omitido corresponde a una torre o salida y solo se cuenta una vez. El descuento $f_i-u_i$ de un pago regular es a lo sumo la suma de esos excesos entre el índice $i$ y el final del prefijo de la ronda. Se cuenta cada exceso a lo sumo $O(K)$ veces. El coste de las diferencias entre las dos filas mayores añade a lo sumo uno por ronda además de esos excesos. Hay a lo sumo $n$ rondas. Con $C_0$ incluido basta $O_r(nK+K^2+n)=o(n^2)$.

En un primer fallo quedarían a lo sumo $K$ filas, de área a lo sumo $Kk=o(n^2)$, insuficiente incluso para el margen restante. Esto resuelve la rama sin ninguna rebaja de demandas.

### Pocas restantes

Si $e=o(n^2)$, ponemos $x=\sqrt e$. Por los recuentos de [SECANTE_FINAL](SECANTE_FINAL.md), §5, que solo requieren $K=o(n)$ para estas cotas, tenemos $K=O(x)$, $x=o(k)$ y $k=O(e)$. En particular, desde los $n-K$ ordinarios fuera de una recta máxima se cuentan al menos $(n-K)(K-r)$ pares hacia ella en restantes distintas de la máxima. Cauchy da la primera cota, y los pares totales están acotados por $e\binom K2+O_r(nK)$.

Se aplica la continuación de TORRES_DISPERSAS, §§3 y 4. Verificamos los puntos que podrían depender de una cota sobre $gK$.

- Solo se usan $O_r(K)$ reservas, huecos y copias del largo máximo. Las diferencias de restos de índices al menos $\epsilon x$, para $\epsilon>0$ fijo, son de orden al menos $x$ por la cuenta de vida. La dispersión de las salidas posteriores utiliza la convexidad de las $D_i$ para esos índices y $O(x^2)$ filas. Para un nivel, el error por empates en $k$ es a lo sumo $g=O(x)$, aunque se hayan retirado copias para las torres. Así el coste posterior sigue siendo $o(e)$ y alcanza un margen positivo proporcional a $e$.
- Pasamos a $C_0/e\to z$. Si $z<1$ tenemos ese margen. Si $z\ge1$, entonces $K=\Theta(x)$ y el argumento de cuadrados de TORRES_DISPERSAS, §2, da $\beta_i\ge\alpha e$ para cada índice fijo desde cierto término, con $\alpha>0$ común. En efecto, los pares hacia la máxima cuentan $\Omega(nx)$ enlaces. Las cantidades de puntos exteriores en las restantes que la tocan tienen suma de cuadrados $O(n^2)$. Al excluir las de tamaño hasta cualquier constante se pierden $O(e)=o(nx)$ enlaces. Por Cauchy quedan $\Omega(e)$ restantes, con una constante común. Así $D_i/e\to\infty$ para cada $i$ fijo.
- Usamos la rebaja de TORRES_DISPERSAS, §7, en una cantidad fija de niveles iniciales, con ahorro ponderado $(z-1/2+o(1))e$. Se conservan diferencias de al menos $\alpha e/2$ en las fronteras modificadas. La cota de $O(\sqrt{D_1})=O(x^{3/2})$ pagos menores que $k$ basta allí para la vida. No cambian la primera ronda ni $C_0$. Hay margen de orden $e$ para la continuación. Las partes descontadas se repondrán en la pila de §4.

En consecuencia disponemos de todas las torres y cadenas, con una asignación de filas a sus etiquetas, antes de la eventual reposición. Una cadena ordinaria activa mide uno más la cantidad de sus etiquetas que alcanzan el piso. La primera etiqueta se sostiene en dos filas. Los empates solo pueden ocurrir en $k$, por lo que las partes bajan a lo sumo en una unidad hasta la desaparición de una pareja.

## 4. Tres zonas

En lugar de las dos zonas de SECANTE_FINAL, §5.2, usamos tres. De izquierda a derecha las marcas siguen el orden de §2.

- La primera zona recibe las torres de $L$ con todas sus filas asignadas.
- La última recibe las torres de $R$ con todas sus filas asignadas.
- La central recibe las torres de $C$, todas las cadenas ordinarias y las demás filas. Aquí se incluyen todas las filas sin asignación.

La masa de una zona en el piso $s$ es la de sus marcas más $w$ por cada una de sus filas que llega a $s$. Se omite una zona exterior vacía. Las etiquetas que alcanzan el piso encuentran capacidad en su propia zona. Completamos con unidades. En cada transición hasta el piso $k$ una sola zona pierde $w$ de masa, al terminar la única fila del largo correspondiente. Todas las demás conservan su masa.

La zona que pierde masa tiene origen fijo. Usamos allí la regla de MT. Cada parte que baja libera una unidad por su derecha salvo la última afectada. Si ninguna baja se borra una unidad libre, disponible por la capacidad siguiente. Al desaparecer una parte de dos su unidad residual también queda libre.

Las zonas anteriores a la que pierde masa mantienen el origen. Cada parte que baja suelta una unidad por su derecha. Las posteriores trasladan el origen $w$ a la izquierda. Cada parte que baja suelta una unidad por su **izquierda**. En este caso, si la parte anterior iba de $u$ a $v$, ahora ocupa de $u$ a $v-w$ y se suelta el tramo de $u-w$ a $u$. La misma descripción vale con la unidad residual cuando desaparece una pareja. Así cada corte nuevo, incluidas las fronteras de zonas, tiene un corte anterior en su misma posición o $w$ más adelante.

Para la reposición en la rama con pocas restantes, marcamos las unidades liberadas por las torres y la primera cadena ordinaria. Conservamos una corrida a cada lado de cada una según el lado de la liberación. Cuando desaparece la cadena puede quedar un separador de ancho cero. Se marca también la unidad residual. En un paso sin bajas en la zona que pierde masa, si se borra una unidad marcada se toma de un extremo de su corrida. Cada corrida gana a lo sumo dos unidades por paso. Se pierde a lo sumo una en total. Las unidades persistentes de cada corrida permanecen juntas y o bien quedan fijas o bien se trasladan en bloque $w$ a la izquierda.

Si $r_s$ cuenta los pedidos de valor $s$ usados en $C_0$, conservamos la cota inferior de unidades marcadas
$$
 b'_1=0,\qquad b'_{s+1}=(b'_s+r_s-1)^+,\qquad 1\le s<k .
$$
Cada pedido contado hasta $k-1$ da una liberación, con dos para el final de una cadena cuya primera etiqueta sea una salida. La asignación creciente da $\sum_{s=1}^k b'_s=C_0$. Hasta $k-1$ hay una fila de cada largo y en $k$ todos los pedidos pendientes se atienden a la vez. Esto incluye las copias asignadas a torres. Hay $O_r(x)$ pisos de atraso positivo y $b'_s=O_r(x)$.

Con una cantidad acotada de corridas se aplican los rectángulos de TORRES_DISPERSAS, §§5 y 6. Se omite el último piso para no alterar la salida. Con bloques de $\lfloor\sqrt x\rfloor$ pisos el coste de los fragmentos y de esa omisión es $O_r(x\sqrt x)=o(e)$. Se dispone de área $C_0-o(e)$ para las reposiciones. Los movimientos exactos de las corridas son los usados allí para conservar la ventana. Esto concluye la construcción de los primeros $k$ pisos.

## 5. Transición al tramo final

En el piso $k$ cada zona exterior tiene los pesos de sus marcas y **a lo sumo una unidad más en total**. Es su número de filas asignadas de largo $k$, por la hipótesis de §2. La unidad adicional puede ser un incremento de torre o quedar libre.

En el piso $k+1$ dejamos las marcas de $L$ y $R$ con sus pesos propios. En el medio ponemos la parte única de masa
$$
 \sum_{v\in C}a_v+(g-1)w .
$$
Cada corte propio nuevo está tras un prefijo no vacío de $L$ o antes de un sufijo no vacío de $R$, incluidas las fronteras con la parte central. Tras ese mismo prefijo de $L$ el corte anterior está en la posición pedida o $w$ más adelante, por la cota de una unidad. Para un sufijo de $R$, la distancia al extremo derecho era igual a la nueva o $w$ mayor. Como la masa total era $w$ mayor, su inicio anterior también sirve. No se exige ningún corte dentro de la parte central.

Después solo disminuye la parte de $F$ en una unidad por piso, hasta quedar sin incrementos. Se conservan los cortes anteriores a esa parte y se trasladan $w$ a la izquierda los posteriores. Esto prueba la ventana para todo el tramo. La composición final reúne $C$ en una sola parte. El pegado de la pieza de las marcas por la hipótesis de proyección y el balance de MARCAS_LIVIANAS, §2, prueban el lema. $\square$

## 6. El orden para cuatro marcas

Para una pareja $C$ tomamos una marca a cada lado. Para una terna dejamos la única marca exterior a la izquierda. La condición sobre las filas de largo $k$ es automática. Verificamos el encaje de la proyección.

- Si las cuatro marcas son uniformes, usamos el ideal de [REDUCCION_PESOS](REDUCCION_PESOS.md), §5, con la palabra elegida. Cada caja tiene dos cortes propios distintos en la palabra y solo se ha eliminado el corte entre las dos letras de $C$. El otro da la inclusión de la proyección.
- Si hay una terna $x,y,z$ y una exterior $p$, usamos el producto del intervalo de longitud $a_p$ por la escalera de los pesos de la terna. Es el ideal puro pedido por borrado y contracción en $p$. Si $C$ es la terna, proyectamos sobre el eje de $p$ y un eje de la escalera. El rectángulo de lados $a_p$ y $a_x+a_y+a_z$ basta.
- Si en ese mismo caso $C$ tiene dos marcas, son $p$ y una de la terna, digamos $x$. Tomamos el orden $y,p,x,z$. Proyectamos **sobre los dos ejes de la escalera** de la terna, con palabra $y,x,z$. Reemplazar la letra central $a_x$ por $a_p+a_x$ no acorta ningún lado de los rectángulos de sus dos cortes. Es la inclusión requerida.

Esto agota las posibilidades y prueba el teorema. $\square$

## 7. Qué falla al dejar todas las marcas al mismo lado

La cota de intersección para una marca fuera de $C$ da $m_v\ge g$. La igualdad puede ocurrir para dos marcas. Tomemos cuatro marcas uniformes $p,q,y,z$ y $g$ ordinarios en $F=pq$. Agreguemos un ordinario por cada casilla fuera de la diagonal de una tabla de $g$ filas y $g$ columnas. Por $y$ reunimos en una línea cada fila con el ordinario de $F$ de igual índice. Por $z$ hacemos lo mismo con las columnas. Dos de estas líneas de familias distintas se cortan en una casilla o en el ordinario de la diagonal, nunca en ambos. Completamos por pares. Se tiene $n=g^2$, $K=g$ y $m_y=m_z=g$.

Si dejamos ambas torres antes de la parte central, con sus etiquetas no crecientes, en el piso $k$ llevan todavía un incremento cada una. El corte inmediatamente después de ambas queda al menos $2w$ a la derecha del que pedirá el tramo final. Con $a_y,a_z>w$, en el orden $y,z,p,q$ y con las dos torres juntas desde el inicio de ese piso, el corte tras $y$ tampoco alcanza el nuevo. Esta obstrucción a la transición desaparece al separar las torres. Con más marcas, la condición de una fila de largo $k$ por lado del lema no es automática. El argumento no resuelve por sí mismo varias secantes de pesos arbitrarios.

[Revisión independiente](REVISION_SECANTE_UNICA.md).
