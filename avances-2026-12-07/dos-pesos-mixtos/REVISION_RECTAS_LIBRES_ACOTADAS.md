# Revisión independiente de las rectas libres acotadas

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [RECTAS_LIBRES_ACOTADAS](RECTAS_LIBRES_ACOTADAS.md). Revisé a mano las modificaciones a [CUATERNAS_LIBRES_ASINTOTICO](CUATERNAS_LIBRES_ASINTOTICO.md), abreviada CL. Las cotas de este dictamen usan $H$ fijo.

## 1. Franjas y recuentos

Los $h$ saltos producen anchos de uno a $h-1$ una vez cada uno y $a$ filas de ancho $h$. Los cortes de los refinamientos a unidades se conservan mientras no cambie el ancho. En un paso de aumento el estado anterior a la franja se mantiene y se ven únicamente las fronteras de la parte. Esto verifica la ventana tal como en CL, §2.

Al comenzar una altura $h$, las franjas ya colocadas consumieron $\sum_{j>h}p_j$ partes de tamaño $h$. Se tiene $p_h\le z_h-\sum_{j>h}p_j$ porque cada menor $a$ es positivo y se detiene al cubrir el objetivo. La monotonía asegura que se puede pasar a la altura siguiente. En particular $P\le z_3$. Los refinamientos consumen $L=\sum h\delta_h$ unos adicionales. La cuenta exacta es
$$
 3V'-F'=V'-U'=V-U+L.
$$
Así vale (1). El coste de la subida en unos y doses es $3P$, ya que las demás alturas de esas subidas se descontaron en el balance de los $z_j$.

## 2. Extremo sin coste sobrante

Con $z_1=o(n)$ hay a lo sumo $Hz_1=o(n)$ entradas positivas. Las alturas presentes forman un intervalo inicial, de modo que la columna ordenada tiene saltos de uno en instantes distintos. Si $z_3=o(n)$ pero $z_1/n$ está acotado inferiormente, la columna corta usa a lo sumo $Hz_3$ entradas. Quedan $z_1-z_3$ unos y $z_2-z_3$ doses. Su coste tiene cota inferior proporcional a $n$ y la lista de RT, §4.1, evita las longitudes sublineales de la columna corta.

En la rama de $d\ge3$, sacar la columna de alturas mayores reduce cada cantidad inferior en el mismo $z_{d+1}=o(n)$. Los $p_h$ son $o(n)$ por el coste total y $\xi_h$ fijo. Como hay solo $H$ alturas, cada objetivo $Z_h$ de esa rama sigue siendo al menos $c'n/3$. Así $Z_h/(\xi_h n)>1$ y el redondeo hacia arriba mantiene la media entre $\xi_h n/2$ y $\xi_h n$. Redondear la progresión con separación $h$ por sus últimos términos conserva la separación. El error $O_H(p_h)$ permite incluir también los $h-1$ pasos por encima de cada menor dentro del intervalo reservado. Todas las longitudes normalizadas de las franjas se mantienen lejos de cero y de las otras familias.

Después de las franjas quedan al menos $c'n/3$ unos y otros tantos doses. El coste de ambos es al menos $c'n$. Si ese coste es a lo sumo $2n/3$, la menor longitud de RT es al menos $c'n/2-1$. En otro caso la menor es al menos $n/6-o(n)$. Ambas cotas superan a las longitudes de las franjas. El orden de los tramos se puede elegir por disjunción de saltos, con una parte extrema de al menos dos si se necesita. Solo la columna corta puede usar longitudes sublineales en esta rama.

## 3. Coste positivo y presupuesto de los recorridos

Antes de crear columnas grandes, cada recta libre de longitud al menos tres aporta tres unidades de coste en unos y doses. Las menores y los centros retirados aportan allí todo su coste. Por eso basta la fracción $3/\binom{H+1}2$ en §3.1. Tras crear las columnas se conserva al menos tres cuartos de ese fondo en unos y doses. Si se usaron doses quedan de orden $n^2$. Si no se usaron, las rectas con al menos cuatro exteriores aportan $z_3\ge P$ doses, aparte de las reservas de pared.

Para la selección descendente desde $K$, un fallo dejaría menos de $H$ longitudes, de coste acotado por $H^2$. Aun contando la altura inacabada, las partes de tamaño al menos tres cuestan a lo sumo $\sum_{h\ge3}h z_h$. Las subidas y refinamientos restantes cuestan a lo sumo $Jn$. Con $E_P+U+2V\ge(c/4)n^2$ y $R<(D+1)n$ se excluye ese fallo y sigue habiendo $k\ge\sqrt c\,n/2$ desde cierto índice. El consumo de unos no supera $Jn$ y $U\ge(U+2V)/3$ antes del pago.

Si $V_{\rm ext}=V'$ alcanza para el gasto de unos porque $F'\ge R$. En el otro caso
$$
 3(V'-V_{\rm ext})\le F'+Jn-3\lceil(R+Jn)/3\rceil\le F'-R.
$$
Esto asegura tanto la disponibilidad como la proporción interna de unos. La cantidad $R-2V_{\rm ext}\ge(R-2Jn)/3-2$ alcanza para la unidad inicial y los cambios de borde. La diferencia entre la capacidad final y $V_{\rm ext}$ es al menos
$$
 R/6-(1+bm)n-Jn/3-1,
$$
positiva por las dos cotas de $D$. La cadena todavía tiene reservadas sus fusiones.

En §4 multiplicar los cortes de selección y retiro por $J$ no cambia el descarte $o(n^2)$ ni la comparación de costes de escalas. El coste total de las franjas es $o(n^2)$ y deja $k=n-o(n)$. Tras ellas $U'\ge(F'-2Jn)/3$ basta para los preparativos y se conservaron los doses iniciales. Para el cierre basta $F'\ge(33003+2J)n$, que se sigue de $F'\ge(10^6-1)Jn$.

## 4. Fondo subcuadrático

Con margen sirve §2.2. Sin margen, el mismo argumento de coste aplicado a las longitudes desde $\lfloor n/8\rfloor+1$ usa $o(n)$ de ellas. Incluso antes de terminar, haber salido de $[n/8,n/7]$ exigiría coste de orden $n^2$. Las franjas no interfieren con las demás reservas de CL. Sus saltos aportan al menos $2C/n$ al cardinal. Se recupera la comparación con el déficit de CL, §5.2, usando el coste de todas las rectas de tamaño al menos cuatro en vez de $6Z$.

La reserva ampliada da $F'\ge U_b-Jn>100(2bm+10+J)n$. De $3V'\le F'+Jn+2$ se obtiene la capacidad requerida en $(T_0-n)/2$ con $T_0\ge9F'/10$. Se conservaron las fusiones de ambas paredes porque los $P$ doses salieron de las rectas mayores. No hace falta que los refinamientos preserven la desigualdad inicial entre las cantidades de unos y doses.

La prueba mantiene el peso común exterior y la cota de tres exteriores en rayos con centro. No produce un umbral uniforme cuando crece $H$.
