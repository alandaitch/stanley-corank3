# Clasificación universal para dos tamaños de secantes

Consideremos dos puntos devueltos sobre un rayo del centro.
En las secantes que los contienen, todos los tamaños exteriores pertenecen a $\{m,n\}$, con $m\le n$.
Estos tamaños cuentan los puntos ajenos al rayo.
Cada punto devuelto suministra una partición de los mismos $k$ puntos.
Se pregunta por el marcado rectangular de dos columnas del [cilindro](CILINDRO_DE_UN_RAYO.md).

**Teorema.** Todas las incidencias auténticas con esos tamaños admiten la placa si y sólo si
$$ n\le m+1,\qquad\text{o}\qquad m\mid n,\qquad\text{o}\qquad m\mid (n+1). $$
En los demás casos hay una caracterización para cada perfil.
Sean $U,V$ las cantidades totales de partes $m,n$.
La placa existe exactamente cuando $U,V$ son pares.

**Suficiencia universal.** Si las dos particiones tienen una parte común, retirémosla en ambas.
Dos copias de una parte $s$ se realizan en dos segmentos alineados de longitud $s$.
Podemos concatenar esas piezas con cualquier solución, por el [lema de tramos](../hall/RECTANGULO_DE_DOS_COLUMNAS.md).
Cuando se agotan las partes comunes, una partición sólo contiene $m$ y la otra sólo $n$.
Con $d=\gcd(m,n)$, la igualdad de sus sumas exige réplicas de una única identidad.
Una réplica tiene $n/d$ partes $m$ y $m/d$ partes $n$.

Si $m\mid n$, la réplica lleva una parte derecha $n$.
La columna izquierda la divide en $n/m$ tramos de longitud $m$.
Si $m\mid n+1$, es suficiente considerar $m>1$, luego $d=1$.
Colocamos $m$ tramos derechos de longitud $n$.
Cada uno admite hasta $(n+1)/m$ partes izquierdas de longitud $m$.
La capacidad total es $n+1$, suficiente para las $n$ pedidas.
Las unidades quedan fijadas por el área de la placa.
Si $n=m+1$, tomamos $n$ tramos derechos de longitud $m$.
En $m$ de ellos dejamos toda la izquierda sin marcas.
En cada uno las distancias izquierdas aportan $[m+1]-[1]$.
En el último marcamos toda la izquierda, aportando $m[1]$.
Así recuperamos exactamente los $m$ términos $[n]$.
El caso $m=n$ ya quedó cubierto por cancelación de partes comunes.

**Necesidad individual.** En los casos pendientes, $n=qm+e$ con $1\le e\le m-2$ y $n\ge m+2$.
Así $m\ge3$. La expresión del histograma en la base $[j]$ es única.
Todos los tramos derechos tienen longitud uno, $m$ o $n$.
Sean $x,y$ las cantidades respectivas de tamaños $m,n$ a derecha.
Por el lema de tramos, una parte $n$ izquierda necesita un tramo derecho $n$ completo.
Ningún otro tamaño disponible admite tal parte, dado que $n>m+1$.
Luego $y\ge V/2$. Los $2y-V$ tramos derechos $n$ restantes admiten hasta $q$ partes $m$.
Cada tramo derecho $m$ aloja una parte izquierda $m$ como máximo.
En consecuencia
$$2x+q(2y-V)\ge U.$$
Además se necesitan $mx+ny\le k=(mU+nV)/2$ filas.
Al combinar ambas desigualdades obtenemos $e(2y-V)\le0$.
Se sigue $2y=V$, y luego $2x=U$.
Si estos dos números son pares, distribuimos cada tamaño por mitades entre las columnas.
Alineando los segmentos en ambas, se obtiene el histograma. Esto prueba la equivalencia individual.

**Contraejemplos racionales uniformes.** Sea $t\ge d$ impar.
Construyamos una grilla parcial con $V=tm/d$ filas y $U=tn/d$ columnas.
Para la fila $i$, tomemos las columnas $in,\ldots,in+n-1$ módulo $U$.
Son distintas, pues $U\ge n$. Cada fila conserva $n$ puntos.
La lista recorre $nV=mU$ posiciones consecutivas. Cada columna conserva $m$ puntos.
Agreguemos al infinito las dos direcciones de la grilla y una tercera como centro.
Es una realización racional genuina con el perfil indicado.
Como $m/d,n/d$ son coprimos y $t$ impar, $U,V$ no son ambos pares.
El criterio individual impide su placa. Esto completa la demostración. □

El ejemplo $m=4,n=6,t=3$ tiene 36 puntos en la grilla parcial.
La grilla completa sí admite placa; la parcial termina de distinguir ambos criterios.
La [clasificación de grillas completas](../hall/RECTANGULO_DE_DOS_COLUMNAS.md) demuestra el primer hecho.
