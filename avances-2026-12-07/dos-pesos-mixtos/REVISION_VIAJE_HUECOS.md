# Revisión independiente de los dos huecos

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [VIAJE_HUECOS](VIAJE_HUECOS.md). La prueba cubre $n\ge8L(L+2)+1$ cuando cada recta distinta de $T$ contiene a lo sumo tres exteriores. Incluye las rectas enteramente en el exterior. Los pesos sobre $T$ son arbitrarios y los exteriores necesitan el peso común $w$. No usé controles finitos para la demostración.

## 1. Centros que salen del núcleo

Sin una terna de perfiles incomparables se aplica [RECTA_PERFILES](RECTA_PERFILES.md). En una terna incomparable las primeras coordenadas aumentan estrictamente mientras las segundas disminuyen estrictamente. Como $s\ge t$, se tiene $L\ge4$.

Una clase ganadora con $t\ge1$ es comparable con todos los perfiles de $s\le1$. En el caso de dos cadenas retiradas, todos los perfiles positivos en $t$ son comparables con $(1,1)$. Una terna incomparable tiene al menos dos perfiles positivos en $t$, ninguno igual a $(1,1)$. Por eso quedan al menos dos centros, incluso en ese caso. Todos tienen $s\ge2$.

Las rectas de $Q$ y los rayos de los centros retirados se cuentan sin duplicar pares. Cada recta distinta de $T$ encuentra a lo sumo un centro. El coste $2t+s$ es $3t+(s-t)$. Al quedar libres los pares y ternas dan $U\ge V$ y $U+2V=F$. Las clases de coste son a lo sumo $L+2$, incluidas las posibles vacías. La hipótesis sobre $n$ da $F\ge n(n-1)/(2(L+2))\ge4nL$.

## 2. Estados y prefijos

La correspondencia con [COLUMNAS_RAYOS, §2](COLUMNAS_RAYOS.md#2-por-qué-sirve-una-tabla) usa $r=n-i$. Para cada prefijo de columnas, la suma en fila $i$ es $h_i(S)$ por telescopaje desde el estado vacío. La diferencia con la fila $i+1$ es $\mathbf 1_{i\in S}$. Esto da (P) con el signo correcto. Las bases positivas no cambian esa diferencia. Al llegar a todas las longitudes, la suma en la fila $i$ es $n-i$. La fila $n$ nunca recibe entradas positivas. Con al menos dos bases positivas cada escalera tiene al menos dos partes.

En el paso de $a,b$ a $c,d$ el cambio de estado produce la columna
$$
 \mathbf 1_{i\le a}+\mathbf 1_{i\le b}
 -\mathbf 1_{i\le c}-\mathbf 1_{i\le d}.
$$
Como $c<d\le a<b$, aparecen $a-d=t$ doses y $(d-c)+(b-a)=s$ unos. Si $t=0$, se cancela el término repetido y se conserva la misma cuenta. La distancia nueva es $s-(b-a)$, positiva y menor que $s$. El orden creciente de $s$ permite repetir la operación. El coste residual mínimo $L+9$ impone $c\ge5$. Al inicio de una franja también se tiene $a\ge5$. Ninguno de los huecos móviles puede coincidir con $E$.

Para el relleno, $q=0$ significa añadir $a$ sin quitar otra longitud. Si $q=a$ se deja todo el primer paso vacío. Si $0<q<a$ y $q\notin E$, la longitud $q$ está disponible y se intercambia por $a$. El último paso repone $q$ cuando es positivo y añade $b$. Así los dos prefijos son estados válidos, las entradas son no negativas y el coste es exactamente $a+b$. Las columnas libres pueden reagruparse porque en el cálculo de serie solo importa el multiconjunto de partes positivas. Las columnas de centros conservan las entradas propias.

## 3. Extremos de la pila

Los treses de la primera composición prescrita empiezan en filas $1,4,\dots,3t-2$. Si hay doses, el último empieza en $3t+2(s-t)-1$. Si $s=t>0$, la fila adicional con un uno permite pasar de dos a cero sin salto doble. La columna inicial es el estado $\{g,l\}$ o $\{l\}$. Sus índices no superan $3L-1$ aun con la ampliación a cinco. En presencia de segunda cadena la primera columna solo tiene unos y $l\ge5$, fuera de $E$. La columna final repone las longitudes $h,h+1$. Da dos en el primer piso y sirve para el perfil $(1,1)$.

La primera y la última parte efectiva satisfacen las cotas de [PARED_LATERAL](PARED_LATERAL.md) en los comienzos de bloque necesarios. Los bloques unitarios no exigen altura positiva adicional. Se reinsertan primero los perfiles mayores de cada cadena. Los siguientes refinan los anteriores. Para la segunda dirección, la masa añadida $D_1$ eleva en $D_1$ la altura admisible de la pared en todo $0\le z<nw$. El núcleo se trasladó exactamente en $D_1$ y los trozos nuevos tienen $x<D_1$ y $z<nw$. La inclusión sigue valiendo en la junta de las dos direcciones.

## 4. Costes

La paridad de $K$ permite terminar exactamente en $n-1$. El coste combinado de inicio y columna final es $D_0\le(3L)(3L+1)/2\le5L^2$. Hay al menos $F/3$ unos. Cuando se necesitan $3t-2$ doses en la primera columna, la clase ganadora de valor $t>0$ contiene al menos tres centros por el cociente $4nL/(3L)$. Si la terna es solo la del perfil $(1,1)$ de la cadena pequeña, ella misma paga un dos. Nunca coinciden dos pedidos de doses en ambos extremos.

Si quedase un centro al terminar, en toda franja el relleno costaría menos de $4L+9$. En efecto, el centro rechazado cuesta a lo sumo $3L$ y su aceptación dejaría menos de $L+9$. Como $5L^2<5n/8$ y $L\ge4$, se cumple $5L^2+(4L+9)n/2<4nL$. Esto contradice que el espacio de rellenos deba pagar todos los libres y además los centros pendientes.

Una vez colocados los centros, la pérdida de capacidad relativa al presupuesto de las franjas es a lo sumo
$$
 D_0+\sum(b-a)\le 5nL/8+nL/2=9nL/8<4nL/3\le F/3.
$$
Por tanto $\sum a\ge F/3\ge V$. Sin columna final reservada se puede escoger todo entero entre cero y esa suma, descontando los doses iniciales. Con reserva y $V\le3$ se consumen allí todos los doses. Con $V\ge4$ queda el pedido $V-1\ge3$. Cada capacidad es al menos cinco, por lo que los intervalos desde tres hasta la capacidad máxima y desde seis hasta la suma se tocan o se solapan. La inducción admite todo el intervalo requerido. Los unos quedan determinados por el coste.

El procedimiento no da una cota para geometrías con cuatro exteriores en una recta distinta de $T$. Los huecos producen entradas a lo sumo dos. Tampoco afirma que la desigualdad sobre $n$ sea necesaria.
