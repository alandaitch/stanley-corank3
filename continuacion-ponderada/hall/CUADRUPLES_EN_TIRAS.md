# Cuádruples de orientaciones opuestas

Las clases tienen pesos $A\ge b$, con $h$ pesadas y $l$ livianas.
Las rectas monocromáticas tienen hasta cuatro puntos.
Las únicas rectas mixtas no ordinarias tienen tipos $3H1L$ y $1H3L$.
Sean $X,Y$ sus cantidades respectivas.
Pongamos $h=3u+r$, $l=3v+s$, con residuos $0,1,2$.

**Criterio.** Es suficiente cualquiera de las siguientes desigualdades:

$$Y+3\lceil (X-su)^+/3\rceil\le hv,\qquad X+3\lceil(Y-rv)^+/3\rceil\le lu.$$

Bajo esa condición, el vector del dual ponderado es una O-sucesión pura.
La cuenta de incidencia siempre da $X\le ul$ y $Y\le vh$.
La primera sigue contando triples pesados disjuntos en cada liviano. La segunda es simétrica.

**Construcción de franjas.** Para la primera desigualdad dividimos las primeras $3u$ filas en ternas.
Asignamos a cada terna $i$ un prefijo de $d_i$ columnas, con $\sum_i d_i=X$.
Primero repartimos hasta $s$ columnas por franja, llenándolas desde arriba.
Si sobran unidades, continuamos llenando franjas desde arriba hasta su ancho completo $l$.
Así $d_i$ no aumenta al bajar.
Los últimos $3v$ índices de columnas forman $v$ bandas consecutivas de anchura tres.
El total de intersecciones entre prefijos y bandas vale $\lceil(X-su)^+/3\rceil$.
En efecto, al completar franjas, cada aumento completo de $l-s$ es múltiplo de tres.
Sólo el último aumento puede ocupar parcialmente una banda.

En cada banda bloqueamos las ternas de filas alcanzadas por algún prefijo vertical.
Forman un segmento superior, por el orden no creciente de $d_i$.
En las filas restantes, la banda admite un cuádruple horizontal por fila.
Quedan exactamente $hv-3\lceil(X-su)^+/3\rceil$ plazas.
Asignamos $Y$ de ellas, llenando cada banda desde abajo, de derecha a izquierda.
Las bandas utilizadas forman un segmento derecho, porque las capacidades decrecen hacia la izquierda.

En cada columna de un prefijo vertical borramos las dos primeras celdas de su terna.
Conservamos la tercera cuando existe. La diagonal vacía cuenta aquí como una guardia.
Las alturas de las dos celdas borradas serán $2A,A$.
Para cada terna activa con fila superior $i$, exigimos el hueco interno pesado $(i,h-2)$.
Sus abscisas simples son $0,3,6,\ldots$, en la cara $z=0$.
Cada terna pide un solo hueco; las $X$ rectas aportan $X$ triples al núcleo pesado.
El lema de paredes de CUBO_HASTA_CUATRO.md realiza todos esos huecos simultáneamente.
Si la restricción tiene rango inferior a tres, borramos sus ápices internos completos.

Al entrar a la primera columna, desplazarse hacia la izquierda desde arriba cuesta al menos $2A$.
En efecto, cuesta $A$ llegar al hueco patrocinador, cuya altura es al menos $A$.
Desde el medio, la guardia inferior realiza $A$, incluso cuando representa un intervalo vacío.
El paso vertical desde arriba realiza $2A$.
Columnas siguientes conservan las mismas alturas, por la recurrencia de IMPARES_22.md.
Los pasos horizontales añaden $b$ a las alturas anteriores.

En cada plaza horizontal, la fila correspondiente conserva su primera columna y borra las dos siguientes.
Se obtienen alturas $b,2b$, por la misma recurrencia a partir de la última fila.
La guardia izquierda realiza $b$ y luego $2b$ se alcanza por dos pasos horizontales.
El paso vertical para la celda derecha no mejora $2b$.
En la última fila llega a un hueco del núcleo liviano, pagando $b$ más su altura.
En filas anteriores llega a otra celda de altura $2b$, pagando también $A$.
Los huecos patrocinadores del núcleo liviano caen en la cara $x=0$.
Sus cotas $z$ son $0,3,6,\ldots$, leídas desde el extremo derecho.
Su cantidad no supera $Y$, y cada recta de esa orientación aporta un triple liviano.
Por lo tanto también existe la correspondiente pared liviana.

Las franjas ocupadas son disjuntas y conservan sus propias guardias.
Así la pérdida mixta es $[A][b]([A]+[2A])$ por cuádruple vertical.
Por cuádruple horizontal es $[A][b]([b]+[2b])$.
Las partes monocromáticas están descontadas en sus respectivos núcleos.
La relajación por rectas completa el certificado puro.
Para la segunda desigualdad intercambiamos filas y columnas y reflejamos el tablero.
El argumento sólo necesita positividad donde compara una altura con ella misma más un peso.
Por eso no depende de cuál de los dos pesos es mayor.

Las franjas pueden dejar hasta tres eventos pendientes por redondeo frente al área total.
`tiras_cruzadas.py` verificó 180 espacios genuinos con ambas orientaciones y 39.427.256 monomios.
