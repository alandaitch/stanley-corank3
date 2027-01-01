# Revisión independiente de BANDAS_MITAD

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [BANDAS_MITAD](BANDAS_MITAD.md) a mano, incluida la vida de los índices pequeños y la construcción en el caso de margen extremo. El enunciado es asintótico y las dos bandas tienen anchos prescritos.

## 1. Bandas, primera ronda y coste

Al recorrer las filas por masa decreciente, la posición $i$ dura $m+1-2i$ pisos en la derecha y $m-2i$ en la izquierda. La duplicación de la primera etiqueta de una cadena da exactamente el ancho activo. En cada transición regular de una banda, las disminuciones anteriores a la última conservan su extremo y el corte que se agrega está una unidad a su izquierda. Si el ancho de la banda disminuye, la última parte afectada se acorta sin dejar esa unidad. Si no hay partes afectadas, la capacidad siguiente garantiza una unidad que se pueda suprimir. Los extremos admitidos en las bandas aseguran también la ventana junto a la lista central, como en CENTROS_DOS_BANDAS.

La banda derecha tiene $f_J=m-1-2J\ge1$. Para $v=\beta_i$ la diferencia entre (4) y $f_i$ da exactamente
$$
 \binom v2-(i+1)v+1+2i=(v-2)(v-1-2i)/2.
$$
Cuando $v=1$, la cota directa $D_i\le K-1-i$ basta por $m\ge2K-2$. Así todo exceso estricto exige $v\ge2i+2$. Los excesos forman un prefijo porque los niveles anteriores tienen esas diferencias o mayores. El conteo de pares en los $\beta_b$ bloques activos da $b=O(m^{2/3})$.

La cola de la primera cadena puede asignarse a las filas de sus propios índices. El primer nivel, cuando sale, tiene también el índice cero disponible. La regla creciente de menor fila suficiente conserva la factibilidad. El primer desplazamiento es a lo sumo uno. En cada pedido estrictamente mayor se aumenta la cota del desplazamiento en uno como máximo, pues la separación entre filas es dos. Para la única duplicación, al final de esa asignación, se agrega a lo sumo dos. La cuenta da $C\le K^2/2+O(K)$. Se retiraron $J+1=K-1$ filas en esta ronda. Restan $m-K$ contando ambas bandas.

## 2. Vida y crédito

En una ronda con $N$ filas disponibles en la banda elegida, $f_j\ge2(N-j)-1$. La recurrencia hacia atrás (8) conserva la misma cota para $u_j$. Si desde esa ronda hasta el examen se cuentan $t$ pagos de índice $i$, hacen falta $(i+1)t$ filas sumadas entre ambas bandas. Se elige la de más filas. Esto da $u_i\ge(i+1)t-2i-1$, y la suma sobre $t=1,\ldots,a$ es $(i+1)\binom a2-ia$. El resto positivo hace estricta la primera comparación de (10).

Al pasar de la diferencia original de demandas a la diferencia de restos, la primera ronda cuesta dos, los $a$ pagos posteriores cuestan dos cada uno más el crédito consumido de esa frontera. Se llega a (11) usando $\beta_{i-1}\ge\beta_i$. Al resolver la cuadrática de (10) se obtiene $a\le v/\sqrt{i+1}+O(1)$, pues el coeficiente lineal al dividir por $i+1$ está acotado. Para $i\to\infty$, $v\ge2i+2$ basta y deja al menos la diferencia $i/2$.

Para $i$ fijo revisé por separado las dos escalas de $v$.

- Si $v=\Omega(m)$, se tiene $D_i\le\sqrt{2m^2v}$ por los pares y Cauchy. Así $a=O(1+m^{1/2}v^{1/4})=o(v)$.
- Si $v=o(m)$, las activas pequeñas dan en total $O(vm)$ de demanda desde el nivel $i$. Las de tamaño mayor que $2\sqrt m$ suman a lo sumo $2m$ incidencias y solo hay $b=o(m)$ niveles por continuar. Así la demanda total pendiente desde $i$ es $o(m^2)$. Hasta un primer descenso por debajo de $m/4$ filas, la banda elegida tiene $N\ge m/8$ y cada pago regular tiene tamaño al menos $m/8$ desde cierto índice. No se puede llegar a ese descenso durante los $a=O(v)=o(m)$ pagos. En efecto, los pagos de índice desde $i$ retirarían $o(m)$ filas, los de índice menor y la fila duplicada de cada ronda retirarían $O(ia)=o(m)$, y las salidas posteriores a la primera ronda retirarían $O(b+1)=o(m)$. Se partió de al menos $m/2-1$ filas. Entonces $am/8$ queda acotado por la última expresión de (10), que es $O(v^2)$. También aquí $a=o(v)$.

Si $v$ está acotado resulta $a=0$ finalmente, y $v-2-(i-1)\ge i+1$. Esto prueba la diferencia necesaria aun en ese borde. Se puede aplicar a la primera ronda de supuesto fallo de la condición de vida porque solo usa pagos anteriores.

## 3. Flujo, dispersión y falta de filas

Cada salto en exceso de dos entre filas del mismo prefijo regular se debe a reservas de esa banda. Ninguna reserva intermedia vuelve a separar otro par retirado junto. Por tanto $G=O(K)$. En la frontera $i$, si se pierde algo en $i-1$ se gasta todo el crédito disponible. Si $q=i-1$ no hay pérdida en ese nivel. Resulta la recurrencia de los $V_i$. La función que se obtiene al iterar las partes positivas es convexa y se maximiza sobre el reparto de $G$ en algún vértice. La estimación por los $j$ créditos menores da $O(G^{3/2}+G)$. La pérdida básica de dos por ronda queda bajo $O(\sqrt{D_1}+1)$ por la misma suma usada para la vida, sin necesidad de que el último resto sea positivo.

El cambio de banda no rompe la estimación de dispersión. La diferencia de números de filas libres empieza en cero o uno y permanece acotada por $K$, porque se elige la banda con más filas y se retiran a lo sumo $K-1$. Al contar la máxima longitud de esa banda se comete un error $O(K)$ por reservas y paridad frente a dos veces su número de filas. Se obtiene (14) respecto del total de ambas. En (13), para un índice fijo las reservas intermedias de cada pago se cuentan una sola vez por el retiro simultáneo de las filas superiores de la banda correspondiente.

Una concentración de salidas en longitud $O(x)$ permite tomar índices altos, uno por ronda, por la separación de restos. Los pares consecutivos con diferencias fijas de índice y caída fija de rondas se obtienen por las dos sumas telescópicas de orden $O(x)$. El término $2im_i$ cambia en $O(x)$ en cada par. Del primer al último par, el número de rondas cambia en $\Omega(x)$ y se retiraron al menos $\epsilon x$ filas por ronda en todo ese tramo. Por (14) cada término de la suma de $l_0$ ofertas aumenta en $\Omega(x^2)$, imposible por convexidad de $D_i$. Esto controla el cobro de cada reserva por $o(x)$ pedidos posteriores. Junto al coste regular se obtiene $o(e)$.

En un primer fallo por filas, ambas bandas tienen a lo sumo $p$ filas cada una y longitudes $O(x)$. Si $p$ fuera de orden $x$ habría demanda de orden al menos $x^3$ por las diferencias de la mitad superior de niveles. El balance lo excluye. Así $p=o(x)$ y tampoco cabe un margen positivo de orden $e$.

## 4. Margen extremo

Las dos cotas $e-1\ge K^2(m-K)/(m-1)$ y $C\le K^2/2+O(K)$ solo pueden dejar de dar margen proporcional en la escala (16). Verifiqué (17) sumando por cada secundaria su contribución a $e-1$, a los $Kk$ pares de cruce y a los pares de exteriores. Una secundaria que cruza el eje da $1-y+\binom y2=\binom{y-1}2$. En $y=3$ se alcanza el factor cinco que acota su área no unitaria y en $y>3$ sigue bastando. Así $U=o(m^2)$ y $g_*=o(m)$.

En la derecha $K-s\le\lceil(m-s)/2\rceil$ por (1) desde el primer piso. El acortamiento de esa parte y las parejas posteriores son compatibles porque el nuevo corte tras la parte se apoya en su final anterior y en el resto hay saltos de a lo sumo dos. En la izquierda $c=o(m)$, de modo que el rectángulo de altura $\lfloor m/2\rfloor$ existe. Una columna cerrada antes del fin usa al menos $T-g_*$ pisos y su tamaño promedio pagado es al menos la mitad del último tamaño inicial de operación. Así se controla por $6U/m$ la suma de esos últimos tamaños. Las diferencias con los primeros tamaños cuestan a lo sumo $g_*$ y la columna nueva cabe con el otro $g_*$. Al salir de las operaciones solo quedan parejas o unidades.

Para ternas se pierde a lo sumo una unidad por tramo y piso al emparejar. La cota de capacidad $(3/16+o(1))m^2$ supera $(1/8+o(1))m^2$, suficiente por los pares de exteriores. No se invoca el algoritmo sin margen en esta rama. La conclusión queda limitada al régimen asintótico y las condiciones de pesos y de geometría de la nota.
