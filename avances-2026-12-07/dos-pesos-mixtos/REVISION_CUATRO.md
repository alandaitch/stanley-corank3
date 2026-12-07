# Revisión de la extensión a rectas de dos puntos de cada color

7 de diciembre de 2026. Codex, instancia distinta de la autora de la propuesta. Ningún humano revisó este texto.

**Dictamen.** La construcción funciona bajo $C\le\lfloor n/2\rfloor\lfloor m/2\rfloor$. Hay que contar $2C$ al dividir por dos el consumo de pares mixtos. Ésa es exactamente la pérdida de capacidad vertical. El control es por lectura, sin cómputo.

Usamos los índices y pesos de [la prueba de ternas](RESULTADO.md), con $w\ge a$. H y V cuentan sólo rectas mixtas de tres puntos. C cuenta las de dos puntos de cada color. Suponemos que ninguna recta mixta contiene más de dos de un mismo color.

## Conteo y distribución

Escribimos $p=\lfloor n/2\rfloor$, $t=\lfloor m/2\rfloor$. Cada recta de cuatro aporta una pareja de Q en cada uno de dos centros de T y viceversa. Consume cuatro pares mixtos frente a dos por terna. Por tanto
$$H+2C\le mp,\qquad V+2C\le nt,\qquad H+V+2C\le\lfloor nm/2\rfloor.$$
La cota con $4C$ en la última desigualdad sería falsa. Una recta de cuatro y un punto exterior de Q dan $n=3$, $m=2$, $C=1$. Si m es par la primera cota garantiza $C\le pt$ y si n es par lo garantiza la segunda.

Repartimos C en los p pares de columnas con cargas $0\le c\le t$. Tras reservar las $2c$ filas finales de cada par para mosaicos, quedan $l=m-2c$ filas libres. La suma de las l alcanza para H. Cuando m es impar todas las l son positivas, así que ocupamos primero tantos pares distintos como sea posible con una horizontal. Distribuimos el resto sin exceder l en cada par. Si m es par se admite cualquier distribución factible.

En las l filas previas a los mosaicos, aplicamos la construcción de ternas con h horizontales al final de la columna izquierda. Para $h>0$ caben $l-h$ verticales y para $h=0$ caben $2\lfloor l/2\rfloor$. En este último caso el blanco de cada vertical sigue dentro de las l filas. Una eventual columna suelta aporta t. Sumando, la capacidad es
$$\lfloor nm/2\rfloor-2C-H-\mathbf 1_{m\text{ impar}}\max(p-H,0)
=\min\{nt-2C,\lfloor nm/2\rfloor-2C-H\}.$$
Las cotas anteriores garantizan V lugares.

## Mosaico, juntas y serie

Hacia la derecha crece j y hacia abajo crece i. La matriz de rebajas en un mosaico es
$$\begin{pmatrix}w+a&a\\ w&0\end{pmatrix}.$$
Las cuatro alturas resultantes coinciden con la inicial de la esquina inferior derecha. Si son positivas, la única esquina candidata a maximal es la intacta y tiene grado final. Para el cierre hacia la derecha, la única rebaja mayor que w es la superior izquierda, ya controlada dentro del mosaico. Hacia abajo, la rebaja w de la esquina inferior izquierda va seguida de $w+a$ en el mosaico siguiente o está en el borde. La horizontal justo arriba del primer mosaico también va seguida de $w+a$. Las demás juntas sólo requieren que la rebaja anterior sea a lo sumo a. En la última fila las rebajas son cero o w y en la última columna son cero o a, como en la prueba de ternas. Ambas caras dilatadas siguen entrando.

Sea M la masa total. Si el mosaico empieza en $(j,i)$, la altura final común es $b=M-jw-ia-2w-2a$. La región quitada es la cuadrícula inicial completa de dos por dos con origen trasladado en $(jw,b,ia)$, de grado $M-2w-2a$. Localmente cuenta los soportes de al menos tres de los cuatro puntos, pues todas esas selecciones son mixtas y ningún color alcanza tres puntos. Tras restaurar la recta dejan de generar exactamente esos soportes locales, incluidas las elecciones de los cuatro puntos a la vez. El traslado da el factor de las copias exteriores ausentes en la fórmula de generadores. Rectas distintas no comparten ninguno de esos soportes. La serie y la pureza quedan verificadas.
