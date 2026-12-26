# Caminos con la clase pesada impar y más numerosa

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema

En el marco de [Caminos con dos colores](CAMINOS_RANURAS.md), con todos los centros de peso al menos $\beta$, supongamos que $b>c$ con $b$ impar y $c$ par positivo. **El vector $h$ del dual de la expansión es una O-sucesión pura.** Las marcas de cada camino son arbitrarias y no hay requisitos sobre las frecuencias de las ternas con un solo centro.

Usamos los signos, las parejas $L=[BB], S=[CC], X=[BC]$ y las comparaciones por residuos de [Marcas impares, §3](MARCAS_IMPARES.md). Para un corte de longitud $m$ con $d$ letras $B$ escribimos $z=2d-m$. En el origen se abren las puras y en el destino se cierran. Con signo $+$ se puede mantener la longitud con variación de $z$ de 0 o 2, o usar la nueva longitud $m+1$ con variación de $\pm1$. Con $-$ se mantiene la longitud con variación de 0 o $-2$, o se usa $m-1$ con variación de $\pm1$.

Cuando todos los $s_a=\#aBC$ son cero se aplica Caminos con dos colores, caso 1. Para los demás casos fijamos $c=2n$, $n\ge1$. Separamos $(b-c-1)/2$ parejas $L$ como cola fija según [Marcas pares, §1](MARCAS_PARES.md). Quedan $2n+1,2n$ letras de $B,C$ en la parte activa. El índice de cada centro es $j=s_a\le2n$. La fila inferior tiene índice $k\le 2n-1$ por [EC, §5](MATCHING_EXTERIORES.md).

Recorreremos cada camino de una punta a la otra. Una arista se paga en la fila de su hijo, cerrando el centro recién insertado con la reserva de la marca de la arista. Para una reserva inicial se necesita signo $-$ y para una final se necesita $+$. En todo vértice interior liberamos **dos letras**, una de la marca entrante y otra de la saliente. Son distintas y libres en el emparejamiento del vértice por unicidad de la recta por cada par, incluso si las dos marcas coinciden. En las puntas alcanza una letra.

## 2. Orden de los caminos

Un vértice de índice $2n$ se llamará saturado en esta nota. Tiene todas las letras $C$ en mixtas, luego todas sus aristas tienen marca $B$. Puede ser interior de camino si se han separado parejas de exceso de $B$. Usaremos la palabra $E=X^{2n}B$.

Primero ponemos todos los aislados saturados y los caminos con **ambas** puntas saturadas. Estos caminos se pueden orientar en cualquier sentido. Tanto la primera fila de este conjunto como la última de cada una de sus componentes usan $E$.

A continuación ponemos las demás componentes, orientando cada camino para comenzar en una punta de índice menor que $2n$. Las primeras filas de estos caminos, y las de los aislados restantes, se llamarán raíces. No pagan arista entrante. En este segundo conjunto puede haber caminos cuya última punta esté saturada.

## 3. Dos patrones

Los patrones $f,g$ se dan por la tabla para $0\le m\le4n$. En $m=4n+1$ ambos toman valor 1.
$$
\begin{array}{c|rrrr}
m\bmod 4&0&1&2&3\\\hline
f&0&-1&-2&-1\\
g&0&1&0&-1
\end{array}
$$
Ambos tienen pasos de tamaño uno. Seguir un patrón significa que con todas las puras abiertas el valor $z$ coincide con el patrón en cada corte que existe. Dentro de un patrón se admiten ambos signos por Marcas impares, §3. Desde $g$ a $f$ siempre se admite $-$, y desde $f$ a $g$ se admite $+$, pues $g(m)-f(m)\in\{0,2\}$ y $|g(m)-f(m-1)|=1$ para $m>0$. La palabra $E$ sigue $g$.

En las fórmulas de índice $0\le j<2n$ abreviamos
$$
 h=n-1-\lfloor j/2\rfloor,\qquad W=X^j,\qquad T=(SL)^h .
$$

### Raíces y vértices interiores de patrón $f$

Las raíces usan $TSBWL$ para índice par y $TCWL$ para impar. Siguen $f$, pues $SL$ retorna al mismo valor 0 en un múltiplo de cuatro, los bloques $W$ recorren longitudes impares de valor $-1$ y el último $L$ lleva desde $-1$ hasta 1.

En los vértices interiores con patrón $f$ usamos la tabla. Incluimos a modo de comparación la fila $BB$ para $j<2n$, que se sustituirá en §4. El par de marcas se escribe en orden de entrada y salida.

| Marcas | $j$ par | $j$ impar |
|---|---|---|
| $BB$ | $SBWBTB$ | $CWBTB$ |
| $BC$ | $CWCLTB$ | $CWBTB$ |
| $CB$ | $CWCLTB$ | $CWBTB$ |
| $CC$ | $CWCLTB$ | $CCL(SL)^{h-1}CWL$ |

La última casilla se usa con $j\le2n-3$ porque hay dos $C$ libres. Hay reserva final $B$ cuando la marca entrante es $B$ y reserva inicial $C$ cuando es $C$. Verifiquemos el patrón. En longitud múltiplo de cuatro de valor cero se pueden iniciar $SBW B$ o $CWCL$ con $j$ par, o $CWB$ con $j$ impar. Los tres recorridos llevan al mismo residuo y valor, siguiendo $f$ en cada corte. El prefijo $CCL$ hace lo mismo. El final $CWL$ en la última casilla coincide con el de la raíz de índice impar.

Por suma en las palabras de la tabla, las sueltas de cada color alcanzan las que se necesitan para las dos marcas y las exceden a lo sumo en una. Así se tiene el máximo de puras fuera de las dos letras liberadas. En las raíces se parte del máximo de puras sin reserva, pues en ellas no se paga la arista saliente. Si la arista saliente requiere un color sin suelta inicial, en el perfil real al menos una pura de ese color se abre. Cada palabra tiene el índice y el inventario pedidos. Se pueden abrir las puras sobrantes.

### Última punta de los caminos que empiezan en una raíz

Para $j<2n$ se usa la tabla siguiente. Para $j=2n$ la marca es $B$ y se usa $E$.

| Marca entrante | $j$ par | $j$ impar |
|---|---|---|
| $B$ | $W SL T B$ | $CWBTB$ |
| $C$ | $CWCLTB$ | $CWTL$ |

Las reservas están a la derecha para $B$ y a la izquierda para $C$. La cuenta da las máximas puras fuera de la reserva. Dos casillas ya siguen $f$. Para las otras dos, incluida la prolongación de la primera por $E$, se tiene lo siguiente.

- En la primera casilla el recorrido inicial por $W$ da valor 0 en las longitudes pares. El resto sigue $f$. Desde $f$ se llega con $+$ y a $f$ se vuelve con $-$. En efecto, en $W$ los valores pares coinciden con $f$ o lo superan en dos, y en los impares intermedios $f$ toma valor $-1$.
- En la última casilla se alcanza el final de $CW$ en longitud $3\bmod4$ con valor $-1$. Luego cada $SL$ pasa por $-3$ en longitud $1\bmod4$ y vuelve a $-1$. El último $L$ termina en 1. Desde $f$ se llega con $-$ y a $f$ se vuelve con $+$. Los cortes de valor $-3$ difieren en $-2$ del patrón, y el patrón en la longitud anterior a ellos vale 0 y en la posterior vale $-2$. Para la llegada, un corte de longitud $0\bmod4$ que falte en el destino usa el de valor $-1$ anterior. Uno de longitud $2\bmod4$ que falte en el tramo $T$ usa el anterior de valor $-3$. Para la vuelta, en los cortes de valor $-3$ se usa el mismo índice o el posterior de valor $-2$. Los otros cortes antiguos del tramo abierto coinciden con $f$ o están dos unidades por debajo con valor $-2$ en múltiplos de cuatro, que usan el mismo índice o el posterior de valor $-1$.

Esto permite salir de estas puntas a una raíz ordinaria, porque el paso a una raíz no cierra arista y se puede escoger el signo.

## 4. Vértices saturados y cambio entre patrones

Las primeras filas se fijaron en §2. Cada raíz ordinaria sigue $f$ y cada inicio saturado usa $E$, de patrón $g$. Se avanza por cada camino con estas reglas, donde el primer color de un vértice interior es el de la arista entrante.

1. Los interiores $CC,CB$ usan la tabla de §3 y siguen $f$. La llegada es $-$ desde cualquiera de los dos patrones.
2. Todo interior $BB$ usa **en vez de la tabla de §3** una palabra de patrón $g$ con reserva $B$ a la derecha. Cuando $j<2n$ usamos $W BTSBB$ para índice par y $W C(LS)^h BB$ para impar. En efecto $W$ deja valor cero en longitudes pares. Para $j$ par se pasa por valor 1 con $B$ en longitud $1\bmod4$. Desde allí cada $SL$ va a $-1$ y vuelve a 1, y el último $S$ llega a $-1$ en longitud $3\bmod4$. Para $j$ impar se llega a ese mismo residuo y valor directamente tras $WC$, y $LS$ lo conserva. El final $BB$ lleva a 1. Cuando $j=2n$ se usa $E$. En ambos casos la llegada a $g$ usa $+$.
3. En un interior $BC$ con llegada desde $f$ usamos la tabla de §3 con $+$ y seguimos en $f$. Si se llega desde $g$, movemos la última $B$ de la palabra de la tabla al comienzo. Obtenemos una reserva izquierda y usamos $-$. La palabra sigue $g$ porque $g(m+1)=1+f(m)$ para $0\le m\le4n$.

En las nuevas palabras de índice menor que $2n$ la cuenta de letras, de mixtas y de sueltas es la misma que en §3. Para un índice $2n$ interior la arista que se paga usa la $B$ libre de $E$. Cuando hay otra $B$ necesaria por la arista saliente, existe al menos una pareja $L$ en la cola, porque en el tamaño original se necesitan al menos dos $B$ libres y su número es impar. Esa pareja se puede abrir. Más precisamente, antes de abrir las puras de la cola se dispone de $(b-2n-1)/2$ parejas $L$ y no se requiere más que esa cantidad.

**Última punta.** Si se llega desde $f$ usamos la tabla de §3. Cuando se llega desde $g$ distinguimos estos casos.

- Para índice $2n$ se llega a $E$ con $+$ dentro del patrón $g$.
- Para $j<2n$ y marca entrante $B$ desplazamos la reserva al borde izquierdo. Usamos $BTSWL$ si $j$ es par y $BTCWB$ si es impar.
- Para marca entrante $C$ se conserva la reserva inicial. Con índice par se usa la misma palabra de §3 de patrón $f$. Con índice impar se usa $CWLT$.

Las tres últimas fórmulas nuevas mantienen las puras máximas tras la reserva. Todos sus cortes siguen $g$ salvo que en longitudes $1\bmod4$ no finales pueden tomar el valor $-1$ de $f$ en vez de 1. Para $BTSWL$ esto ocurre dentro de $W$ y para $CWLT$ en el comienzo $CW$. Se llega por tanto con $-$ desde $g$ y se sale a una raíz ordinaria con $-$. En efecto en cada corte de destino para la llegada se puede aplicar la regla $g$ a $f$ o $g$ a $g$, según su valor. En la salida cada corte antiguo sigue $f$ o $g$. La lectura de índices adyacentes sigue siendo válida porque el corte elegido en cada comparación tiene una de esas dos alturas.

Entre componentes del primer conjunto basta comparar $E$ consigo misma. Al pasar al segundo se va de $g$ a $f$ con $-$.

### Cierres

Para cerrar la arista se usa [EC, §2](MATCHING_EXTERIORES.md) como en [Orugas impares, §4](ORUGAS_IMPARES.md). En el origen se puede abrir la pareja anterior. Para una llegada de marca $C$ cualquier bloque antiguo pesa al menos $\gamma$. Para una llegada de marca $B$ por la derecha el último bloque antiguo pesa al menos $\beta$, porque todas las raíces, las palabras interiores y $E$ acaban en $B$ o en $L$, aun considerando el peso de la última letra abierta. En particular, en el interior $BC$ modificado se termina en $L$ o $B$. Para una llegada de marca $B$ por la izquierda la fila anterior sigue $g$ y su primer bloque es $X$ o $B$, suficiente. No se requiere que el centro que entra tenga peso al menos el de los centros anteriores.

## 5. Entrada inferior

Usamos las abreviaturas de §3 con $j=k$. Si la primera fila es $E$ ponemos abajo $WSLT$ para $k$ par y $WCBT$ para impar. Los cortes de longitud par tienen valor 0 o $-2$. Los de longitud impar tienen valor $-1$. Así se llega a $E$ con $+$ conservando la longitud par y subiendo una unidad las impares.

Si la primera fila es una raíz de patrón $f$ ponemos abajo $TSWL$ para $k$ par y $TCWB$ para impar. En el segundo caso se sigue $f$. En el primero los cortes en $W$ valen $-2$ en longitud par. Coinciden con $f$ o están dos unidades por debajo, y $f$ en la longitud siguiente es $-1$. Todos los demás siguen $f$. Esto da $+$ en ambos casos.

Las cuatro entradas tienen $2n$ letras de cada clase, $k$ mixtas, las máximas puras y en el caso impar la $C$ suelta junto a una $X$. La cola fija se copia como en Marcas pares. La bajada a las filas anteriores, la proyección, el pago de las ternas, la serie y la pureza son los de las referencias. $\square$

El [control](control_caminos_bc.py) revisa los inventarios, patrones y comparaciones locales para $n=1,2$. La prueba es independiente del control.

[Revisión independiente](REVISION_CAMINOS_BC.md) y [registro del control](control_caminos_bc.log).
