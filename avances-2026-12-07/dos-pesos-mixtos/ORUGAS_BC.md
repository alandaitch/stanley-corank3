# Orugas con la clase pesada impar y más numerosa

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado parcial

Tomamos el marco de [Orugas impares](ORUGAS_IMPARES.md), salvo que ahora $b>c=2n$ con $b$ impar, $n\ge1$. Los centros pesan al menos $\beta\ge\gamma$. Toda componente con aristas se presenta como un camino dirigido con hojas adicionales, siendo de una sola marca todas las aristas que salen de un mismo vértice. Como en [Orugas con mínimo impar](ORUGAS_MINIMO_IMPAR.md), el último vértice del camino se cuenta como hoja si no tiene hijos. Se llama progenitor a un vértice con hijos.

Usamos la terminología de [Caminos con la clase pesada impar y más numerosa](CAMINOS_BC.md), en adelante BC. El índice $j$ cuenta las ternas del centro con una letra de cada clase. Es saturado si $j=2n$.

**Teorema.** Basta poder presentar las componentes de modo que a lo sumo una cumpla simultáneamente las tres condiciones siguientes.

1. La raíz es saturada.
2. El último progenitor del camino dirigido emite aristas de marca $C$.
3. Todas sus hojas tienen índice impar a lo sumo $2n-3$.

Entonces el vector $h$ del dual de la expansión es una O-sucesión pura. En particular, si $c=2$ no queda ninguna restricción. No se requiere ordenar los pesos de los centros.

Llamamos excepcionales a las componentes que cumplen las tres condiciones. La restricción concierne al enlace entre componentes. Dentro de una sola componente se admiten todas las configuraciones.

## 2. Patrones

Cuando el índice es cero en todas las filas superiores se usa la frontera de Orugas con mínimo impar, §1. Para los demás casos conservamos la entrada inferior de BC, la cola fija y sus patrones $f,g$. En la parte activa quedan $2n+1,2n$ letras $B,C$. Los patrones se leen en los cortes, incluso con las puras abiertas. En $0\le m\le4n$ sus valores son
$$
\begin{array}{c|rrrr}
 m\bmod4&0&1&2&3\\\hline
 f&0&-1&-2&-1\\
 g&0&1&0&-1
\end{array}
$$
En $4n+1$ ambos valen 1. Usamos $E=X^{2n}B$ de patrón $g$. Si cada corte de una palabra vieja sigue $f$ o $g$, se admite $-$ hacia toda palabra de patrón $f$ y $+$ hacia toda palabra de patrón $g$. Esto se comprueba corte por corte con las diferencias de BC, §3. Por el mismo motivo desde $f$ se llega con $+$ a toda palabra cuyos cortes estén en $f$ o $g$, y desde $g$ se llega a ella con $-$.

Para $j<2n$ conservamos las abreviaturas
$$
 h=n-1-\lfloor j/2\rfloor,\quad W=X^j,\quad T=(SL)^h,\quad U=(LS)^h .
$$

Las raíces no saturadas usan el patrón $f$ de BC. Las saturadas usan $E$. Las reglas de §3 determinan inductivamente las palabras de cada hijo interior según la palabra de su progenitor y las hojas que los acompañan. Un interior tiene disponibles dos letras libres por sus aristas entrante y saliente, incluso si las marcas coinciden. En un interior saturado se usa $E$ para el pago entrante. La segunda letra libre se obtiene al abrir una pareja $L$ de la cola, que necesariamente existe.

Los hijos se recorren en orden de hojas y luego hijo interior si lo hay. Durante los hijos de un mismo progenitor se conserva el mismo lado de reserva. La llegada al primero exige $-$ para reserva inicial y $+$ para reserva final. Los pasos siguientes admiten cualquier signo compatible con las palabras locales por [Estrellas, §2](ESTRELLAS.md). Los pasos entre componentes no tienen cierre nuevo.

## 3. Elección de las palabras

En lo que sigue se dan todas las listas de hijos con la reserva de su marca. Una palabra listada para una paridad solo se usa en esa paridad. Poner un grupo de hojas en orden creciente permite empates y omitirlo si es vacío.

### Marca $C$

La reserva es inicial. El hijo interior, sea $CC$ o $CB$ según su propia salida, usa la tabla de patrón $f$ de BC, §3. Las hojas de índice par usan $CWCLTB$, también de patrón $f$.

- Desde un progenitor de patrón $f$ ponemos primero las hojas impares en orden creciente con $CWTL$. Se llega con $-$ desde $f$ y se vuelve a $f$ con $+$ por BC, §3. Entre estas hojas funciona $+$ porque se sustituyen copias de $SL$ por $XX$.
- Desde un progenitor de patrón $g$ ponemos primero las hojas impares en orden creciente con $CWLT=CWUL$. Sus cortes siguen $f$ o $g$ por BC, §4. Desde $g$ se llega con $-$ y se continúa con $-$ hacia $f$. Entre estas hojas vale $-$ por los cambios de $LS$ a $XX$.

A continuación se colocan las hojas pares y se termina en el hijo interior si existe. Se puede comenzar directamente con los hijos de patrón $f$, usando $-$.

### Marca $B$ con progenitor de patrón $f$

Usamos reserva derecha. El hijo interior $BC$ conserva su fila de patrón $f$ de BC, §3. El hijo interior $BB$ usa el patrón $g$ de BC, §4. Colocamos primero las hojas impares con $CWBTB$ de patrón $f$. Siguen las pares en orden creciente con $X^j(SL)^{n-j/2}B$, incluida $E$ para las saturadas.

Se llega con $+$ y se mantiene $+$ entre las hojas pares por cambios de $SL$ a $XX$. Los cortes de las hojas pares están en $f$ o $g$. Por tanto se continúa con $-$ hacia el eventual hijo interior $BC$ o con $+$ hacia el $BB$. Si el hijo interior es el único hijo, se llega con $+$.

### Marca $B$ con progenitor de patrón $g$

**Si hay hijo interior $BB$ o alguna hoja saturada**, usamos reserva derecha. El hijo interior $BB$ usa su palabra de patrón $g$ de BC, §4. Un hijo interior $BC$ en este caso usa el patrón $f$ de BC, §3. Colocamos primero las hojas impares con $WCUBB$ de patrón $g$. Siguen las pares en orden creciente con
$$
 X^j (LS)^{n-j/2} B,
$$
incluida $E$ para las saturadas. En estas hojas, en residuo 2, el exceso puede ser 2 en vez de 0 y en residuo 3 puede ser 1 en vez de $-1$. En ambos casos de discrepancia el valor de $g$ anterior es una unidad menor. Por tanto se llega desde $g$ con $+$ y se vuelve con $-$. Entre las pares se usa $-$ al sustituir $LS$ por $XX$.

Si se necesita continuar con un hijo interior $BC$, hay por hipótesis una hoja saturada, y la última tiene palabra $E$ de patrón $g$. Así se llega al hijo interior con $-$. En un $BB$ se puede llegar directamente con $+$ si es el único hijo y con $-$ tras las hojas.

**En los demás casos**, usamos reserva izquierda. Si hay hijo interior es $BC$ y se usa su palabra de patrón $g$ de BC, §4, obtenida moviendo la $B$ final al comienzo. Las hojas tienen índice menor que $2n$. Colocamos primero las impares con $BTCWB$ de patrón $g$. Siguen las pares en orden creciente con $BTSWL=BSUWL$. Todos sus cortes están en $f$ o $g$ por BC, §4. Se llega desde $g$ con $-$. Entre las pares vale $-$ al reemplazar $LS$ por $XX$. Al hijo interior se llega con $+$ tras las hojas o con $-$ si no las hay.

### Cierres e inventarios

En los casos de llegada inicial por la derecha el último bloque del progenitor pesa al menos $\beta$, pues sus palabras terminan en $L,B$ o $X$. Para insertar a la izquierda con reserva $B$ el progenitor sigue $g$, por lo que comienza en $B$ o $X$. Con reserva $C$ la cota $\gamma$ es automática. Así se cierran las parejas como en BC. Se ha pagado cada arista en la fila de su hijo.

En todas las hojas hay a lo sumo una suelta de cada color fuera de la reserva. Esto incluye la palabra $WCUBB$ de índice impar con dos $B$ finales, pues solo una de ellas queda fuera de la reserva. En raíces e interiores rigen los inventarios de BC. Se abren las puras sobrantes de cada perfil, incluida la cola cuando corresponde.

## 4. Enlace entre componentes

Primero van las componentes de raíz saturada, dejando la excepcional para el final de estas si existe. Siguen las restantes en cualquier orden. Solo se requiere la entrada de BC a $E$ o a una raíz ordinaria.

En el último progenitor de marca $B$ las reglas de §3 siempre terminan en una hoja con cortes en $f$ o $g$. En efecto el caso de reserva derecha con progenitor de patrón $g$ y sin hijo interior obliga a una hoja saturada final. Si la marca es $C$ solo puede quedar fuera de esos patrones el final con $CWTL$ de índice impar. Si hay una hoja par, va después. Si el mayor índice impar es $2n-1$, se termina con $CW L$, que sigue $f$. Un aislado sigue $f$ o $g$.

Así toda componente de raíz saturada que deba pasar a otra de raíz saturada puede llegar a $E$ con $+$. Para pasar a una raíz ordinaria se usa $-$ desde las palabras con cortes en $f$ o $g$, y $+$ desde $CWTL$. La proyección y el descenso de la entrada, la cuenta de serie y la pureza se concluyen como en BC. $\square$

El [control de prefijos](control_orugas_bc.py) complementa las tablas con comprobaciones locales para $n=1,2$.

[Revisión independiente](REVISION_ORUGAS_BC.md) y [registro del control del autor](control_orugas_bc.log).
