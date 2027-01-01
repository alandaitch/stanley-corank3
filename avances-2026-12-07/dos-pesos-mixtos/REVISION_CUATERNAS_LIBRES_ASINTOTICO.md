# Revisión independiente de las cuaternas libres

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [CUATERNAS_LIBRES_ASINTOTICO](CUATERNAS_LIBRES_ASINTOTICO.md). Revisé a mano las franjas, los presupuestos y los cambios a [RECTA_TRES_ASINTOTICO](RECTA_TRES_ASINTOTICO.md), abreviada RT, y [MEZCLA_HUECOS_BANDAS](MEZCLA_HUECOS_BANDAS.md), abreviada MH. Tomo los lemas de esas notas con sus hipótesis. No volví a probar todos los lemas de arranque y bandas.

## 1. Las franjas y los gastos

Cuando la anchura aumenta, el estado de entrada no cambia en ese paso y antes no hay cortes interiores en la franja. Cuando la anchura no cambia, cada refinamiento conserva los cortes anteriores. El desplazamiento del inicio es cero o una unidad. Por tanto la ventana se cumple en ambas orientaciones. Los extremos de las franjas conservan la propiedad de prefijo requerida para los demás tramos. Las fusiones vecinas entre unidades nunca quitan los extremos de un tramo.

Con $p$ ternas de longitudes consecutivas, la suma de sus menores es $Z+\delta$. Se pueden repartir los $Z$ treses con al menos uno por franja pues $p\le Z$. Quedan $\delta$ posiciones de ancho tres para refinar. Las entradas de tamaño dos que se pueden gastar abarcan todos los enteros de $p$ a $p+\delta$. El gasto en unos es $3(p+\delta)-2M$ si se usan $M$ doses. Con $M=p+\delta$ se gasta lo mismo de ambos tamaños. Con $M=V-q$ quedan $q$ doses y $F'-2q\ge q$ unos. El coste $C$ incluye además $3Z$ por los treses.

En §2.2 la franja de longitudes $Z,Z+V,Z+V+U$ cumple los tres recuentos y termina en una parte de tres. Para coste mayor que $n/10$ y $Z<n/200$ queda más de $n/10-3n/200-3$ tras la primera franja. Si $Z\ge n/200$, el redondeo de $1000Z/n$ deja la media en $[n/1200,n/1000]$. La separación tres se conserva al aumentar los últimos términos de la progresión. Dado que $p=o(n)$, la longitud mayor es menor que $n/500$ y el coste restante es al menos $3Z-3p\ge0.014n$ desde cierto índice. En ambos casos las longitudes del tramo restante de RT, §4.1, superan a las de las franjas. Se pueden colocar las piezas en el orden requerido para conservar una parte extrema de al menos dos cuando se pide.

## 2. Dos costes positivos

La reserva inicial sin los treses es $F_0+3Z$, al menos la mitad del coste libre total. Crear columnas de base cero consume a lo sumo un cuarto de esa reserva. Si se usan doses, se usa a lo sumo un cuarto de ellos y su cantidad inicial era de orden $n^2$. Por tanto quedan al menos tres octavos del coste libre original en unos y doses, y al sumar los treses se retienen al menos tres cuartos del coste libre original. Los activos de $s\le u_n$ permanecen pequeños. Resultan las dos cotas con $c$ y el margen para elegir $\eta$. Si falta fondo para $(D+10^8)n$, estos últimos activos cuestan una fracción positiva de $n^2$. La selección entre $o(n)$ valores de $t$ permite retirarlos como en MH. Los costes de las columnas grandes no cambian. La cadena y las cuaternas cubren $t_*+p$ doses, o hay ya una cantidad de orden $n^2$.

Para $K$ máximo se cumple $Dn\le R<Dn+K+1\le(D+1)n$ desde cierto índice. Si no hubiese longitudes suficientes para las franjas, la suma hasta $K$ sería menor que $3Z+3n+4$, contradiciendo $E_P+U+2V\ge cn^2/4$. Con $k=K-3p$ se restan del triángulo exactamente $3Z+3(p+\delta)$. Queda $k\ge\sqrt c\, n/2$ desde cierto índice. Se tiene $p\le n/3$ y $\delta<n$. Así el gasto de unos y doses es menor que $4n$ en unidades de coste. Al descontar además $R$ siguen disponibles más de $10^6(k+1)$ unidades. La elección $C_0\eta<\sqrt c/10$ asegura el requisito de tamaño del triángulo.

Los $\min(V_{\rm restante},\lceil R/3\rceil)$ doses exteriores incluyen $t_*$ y dejan dentro al menos tantos unos como doses por la cuenta de MH, §5. El estado de longitudes $[1,k]$ se extiende a $[1,K]$ por las franjas. El salto de longitud $n-1$ es distinto porque $K/n\to\beta<1$. Los cambios de borde, la capacidad derecha y las dos paredes de MH, §§6 y 7, solo usan ese estado, $R$ y las reservas. Se conservan sus condiciones.

## 3. Coste concentrado en tamaños sublineales

En §4, $p=o(n)$ y la reducción del extremo a $k=n-o(n)$ no toca las longitudes $8S,8S+1$ del arranque. La cadena elegida financia las reservas de [ESCALAS_HUECOS, §3](ESCALAS_HUECOS.md). En particular paga la primera columna además de los doses que dan las cuaternas. Tras las franjas queda coste $F\ge(10^6-6)n$, con al menos tantos unos como doses. Hay al menos $F/3$ unos y las reservas de doses se protegieron al elegir $M$. El gasto de $11000n$ del recorrido sigue siendo admisible. En el cierre la capacidad $ (F-11000n-n)/2$ supera $F/3$. Un cruce que no cupiese dejaría a lo sumo $2n+7$ de coste, menos que el fondo pendiente.

La separación para columnas con $s\ge2S$ sigue de comparar el coste ya usado, mayor que $n^2/3-O(n)$, con la suma hasta $2n/3+10$. Se usa $t+s\le2n/3$. La paridad se fija respecto de $k$. Las filas nulas iniciales no modifican la primera columna en las filas finales necesarias para la pared. Las franjas completan las longitudes de $k+1$ a $n-1$ sin cambiar esa pared.

## 4. Fondo subcuadrático y columnas grandes

Con margen, §2.2 entrega exactamente el tipo de estado derecho requerido por RT, §4.2. Solo hay una cantidad acotada de longitudes sublineales y la parte extrema necesaria se puede obtener incluso cuando se gastó el último dos en una franja.

Sin margen, las longitudes nuevas están en $[n/8,n/7]$ desde cierto índice. El tope inicial de $\lceil8Z/n\rceil$ ternas alcanza y la parada anticipada da $p\le Z$ y $\delta<n$. Las nuevas longitudes evitan las de $J_*$, las de la tabla binaria y las del tramo adicional de unidades. Al escoger los bordes se agregan solo $o(n)$ prohibiciones. Si se usa el triángulo de RT, §6.1, las nuevas franjas ya no cambian su ancho cuando empieza ese triángulo.

Se cumple $U=U_b+6Z-C\ge U_b-6n$ porque $p<n$ y $\delta<n$. Antes del pago de las franjas hay $U_b-2V_b+Z\ge (U_b-4)/3+Z$ unos. Con $K$ grande superan $p+\delta$. Hay también $V_b+Z\ge q+p$ doses. Si $M=p+\delta$, se descuenta lo mismo de cada recuento, conservando el defecto máximo dos. En caso contrario quedan $q$ doses y al menos $q$ unos porque $U\ge3q$. Así $3V\le U+2$ y se mantienen las dos reservas de pared. La elección reforzada de $K$ deja intactas las cotas de capacidad de RT, §§7 y 8.

Al restar el nuevo déficit al número de instantes extremos se obtiene como cota inferior
$$
 U/n+|J_*|-2D_0/n+2R/n+3p-2C/n .
$$
Los tres últimos términos suman una cantidad no negativa pues $C$ es la suma de $3p$ longitudes menores que $n/2$. El margen para el transporte se conserva tanto con $D_0/n$ acotado como cuando tiende a infinito.

El resultado conserva el peso exterior común y no abarca rayos de cuatro exteriores con centro. La restricción de §6 sobre una columna separada por cuaterna se refiere a (P), que las franjas solo requieren en sus extremos.
