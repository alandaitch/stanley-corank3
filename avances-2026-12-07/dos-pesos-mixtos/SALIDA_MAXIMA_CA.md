# Salida por un bloque máximo en la rama con auxiliares de Cociente acotado

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Precisión del resultado

Usamos [Cociente acotado](COCIENTE_ACOTADO.md), en adelante CA, con su geometría, constantes y notación. Normalizamos por la masa máxima $K$ de un grupo de base en las listas de centros. Consideramos la rama en que se eligieron dos auxiliares $J,H$ en CA, §2.

**Lema.** Se pueden conservar los dos primeros centros del orden inicial y terminar con un bloque de **masa máxima de la última palabra** en uno de sus extremos. La masa incluye todos los aportes de la base al bloque. No se prescribe qué extremo.

Se fija el último libre y se admite cualquier orden no decreciente de los demás, con libertad para resolver los empates antes de comenzar. Para la entrada se admite la versión débil de [Umbral absoluto, §2](UMBRAL_ABSOLUTO.md). La escalera de la palabra inicial debe recibir la proyección pedida y en un extremo debe haber un bloque de masa al menos la del grupo de la recta por los dos primeros centros, si existe tal grupo. Se conserva la palabra inicial salvo inversión de los dos ejes correspondientes.

## 2. Comienzo

Si hay anteriores, se insertan en su orden por [Número de franjas](NUMERO_DE_FRANJAS.md), con $J$ de último libre provisional. Si hay uno solo, el segundo centro inicial es precisamente $J$. Si hay dos o más, los dos primeros son anteriores. En ambas situaciones se preserva la pareja inicial. Se deja en un extremo de la palabra de $J$ el grupo ordinario de $JH$ si existe usando la reserva final ordinaria de Número de franjas. Cuando el prefijo con $J$ aún no alcanza rango tres, se toma el vacío y la única clase de su palabra basta. El resto de la entrada es la de CA, §3.

Si no hay anteriores, $J$ es el primer centro. Si $H$ es el segundo, el bloque de $J$ en la palabra de $H$ se pone en el extremo preparado y la reserva para el paso siguiente en el opuesto. Si el segundo es $y\ne H$, se inserta en el orden $J,y,H$ antes de continuar con los demás. En la palabra de $y$ el bloque de $J$ ocupa el extremo preparado, y el grupo de $yH$ si existe, el opuesto. Se colocan los bloques de $J,y$ en esos extremos en la palabra de $H$. Sus zonas se evitan por el bloque antiguo de $J$ y por la reserva, respectivamente. La diferencia $H-w(y)\ge1$ de CA permite la primera palabra con ambos auxiliares y con $y$ interior. Estos pasos cubren también los empates en la elección inicial de $J,y$.

En todos los comienzos la primera ventana solo usa que el extremo preparado contenga un bloque de masa al menos la del grupo solicitado. Esto vale también en el primer paso de [Múltiplos aproximados](MULTIPLOS_APROXIMADOS.md) utilizado por Número de franjas, con el centro nuevo en el borde bajo o en el extremo final según la cantidad de base. Ninguna condición sobre la identidad de ese primer bloque se usa después.

## 3. El último paso con dos auxiliares presentes

La palabra inicial de la parte con ambos auxiliares como letras empieza y termina con sus respectivos bloques en algún orden físico. Si es ya la última, el de $H$ tiene masa máxima. En efecto $H-J\ge \xi b\ge2$, los anteriores pesan menos que $J$, y si quedó $y$ en el interior se tiene $H-w(y)\ge1$. El aporte de base a cualquier bloque de centro es a lo sumo uno.

Supongamos que queda al menos un paso. Si $H$ con su aporte alcanza el máximo de la última palabra, se mantiene CA íntegramente. El bloque de $J$ y los ordinarios no pueden superar al de $H$. En el caso restante elegimos una mixta o individual de centro distinto de los auxiliares que alcance el máximo. Denotamos el centro elegido por $T$, su peso por $t$ y la masa de su bloque por $t+v_T$. Sea $W$ el peso de la letra $g$ que se incorpora en este último paso. Es máxima entre las letras interiores disponibles. Luego
$$
 0\le W-t\le1,\qquad H\le t+v_T\le W+1,\qquad J+1\le W.
$$
La primera desigualdad usa que el bloque de $g$ mide al menos $W$. La tercera usa $H-J\ge2$.

Hasta la palabra anterior inclusive seguimos CA. En el sentido de lectura propio de la última palabra, escribimos
$$
 \begin{array}{ll}
 \text{antigua} & J\quad (\text{interiores y relleno})\quad H,\\
 \text{nueva}   & H\quad (\text{interiores y relleno})\quad J\quad T.
 \end{array}
$$
Las letras indican sus bloques completos en la fila correspondiente. Si $T=g$, todos los centros interiores antiguos siguen en el interior. Si $T\ne g$, reemplazamos a $T$ por $g$ en la lista interior. Solo en este último paso asignamos a $g$ el color que tenía $T$, aun si su peso está fuera del intervalo original del color. En las dos filas hay así el mismo número $n$ de interiores y el mismo número por color. El hueco distinguido se elige con idéntico rango en la lectura de comparación.

Los tres bloques exteriores están atendidos. El de $H$ tiene zona de longitud a lo sumo dos frente al antiguo $J$ de masa al menos $b$. El de $J$ no tiene zona por $J+1\le W$. Desde el otro extremo, la zona del máximo elegido mide a lo sumo uno y está frente al antiguo bloque de $H$.

## 4. Verificación de las zonas interiores

En la lista nueva, dentro de cada color las masas de los bloques están en un intervalo de ancho a lo sumo $h+2$. En efecto $g$ excede en a lo sumo uno el peso retirado y una adhesión añade a lo sumo uno. Se aplica [Balance por color](BALANCE_COLORES.md) como en CA, §4, con error a lo sumo
$$
 E'=(h+2)(7\sqrt l+2).
$$
Esta cota también sirve en la antigua. Las posiciones de los colores tienen exactamente los mismos parámetros en la comparación, incluidos los empates. Los primeros $k$ interiores de ambas filas tienen los mismos recuentos $k_i$. Así el cambio de $\sum_i k_i\bar w_i$ es a lo sumo uno. Si hubo reemplazo en el color $p$, su contribución cambia en $(k_p/n_p)(W-t)$.

Conservamos $L_n=\max(0,D-2(n+2))$ y $Z_n=D-L_n$. En la última fila la masa ordinaria libre es por lo menos $D-(n+3)$ por las tres letras exteriores. Como $n+3\le2(n+2)$, todavía alcanza para $L_n$. Se usa el mismo relleno de CA, §5. El error por redondeo y cambio de lectura es a lo sumo siete, pues $(U-L_n)/n\le2(n+2)/n\le6$ si $n\ge1$, siendo $U$ la masa ordinaria libre de la fila.

Antes del siguiente bloque con centro al final de un hueco de rango $k$, excluido el primer auxiliar, la masa difiere de
$$
 \sum_i k_i\bar w_i+\frac{k}{n} Z_n+ L_n[k\ge j]
$$
en a lo sumo $E'+2l+10$, con $j$ el rango distinguido. A los errores de asignación y de cuotas se añaden siete por el relleno y hasta tres por aportes exteriores. Si $n=0$ no hay zona interior y no se necesita esta fórmula.

Para cada mixta interior nueva que comience en $z$ tras $k$ interiores, sea $y$ el corte antiguo al terminar el relleno del hueco $k$. La fracción y el salto son idénticos. Al restaurar los auxiliares iniciales tenemos
$$
 |z-y-(H-J)|\le 2E'+4l+22\le \xi b/2 .
$$
Los dos términos adicionales de uno corresponden al cambio de media y al de los aportes de los auxiliares de entrada. Para la última desigualdad, $h=Rb/l$, $R/\sqrt l\le\xi/10^4$ y $l\le\xi b/10^4$ dan $2E'\le54\xi b/10^4$. Basta por tanto $80\xi b/10^4$ como cota total.

Por $\xi b\le H-J\le b/4$ se cumple $0\le z-y\le b-1$. El corte $y$ precede a un bloque antiguo con centro de masa al menos $b$. La zona nueva de longitud a lo sumo uno cabe dentro de ese bloque. El movimiento del máximo no ha dividido ninguna pareja o grupo de base ni ha alterado las contracciones. Se conservan las ventanas y el máximo queda en un extremo, como se quería. $\square$

[Revisión independiente](REVISION_SALIDA_MAXIMA_CA.md).
