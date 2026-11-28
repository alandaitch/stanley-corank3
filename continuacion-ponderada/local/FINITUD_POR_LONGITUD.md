# Reducción finita con una cota para la segunda recta exterior

Sea $p$ un centro de peso arbitrario. Los otros pesos comparten cualquier valor común.
Sea $L$ una recta exterior de $K$ puntos de la simplificación.
Todas las demás rectas que evitan $p$ tienen hasta $m$ puntos, con $m\ge3$.
No se limitan las rectas que pasan por $p$.
Definamos $n=4m\binom m2$, $W=|Q|$ y $k=W-K$.
Aquí $Q$ denota la simplificación tras quitar $p$.

**Teorema.** Si $k\ge4n^2+1$, existe un certificado puro para todo peso de $p$.
Si $K\ge k+2(m-2)$, también existe.
En consecuencia, para cada $m$ quedan sólo finitas simplificaciones por examinar.
Por ejemplo, todos los casos con $W\ge8n^2+2(m-2)$ quedan demostrados.

Para $m\le4$ no hace falta la condición de tamaño, según EXCEPCION_CUATRO.
El teorema no requiere realizar una búsqueda sobre los tamaños declarados suficientes.

**Prueba.** El caso de rango exterior dos se resuelve por producto.
La segunda condición es el corolario de la recta dominante en DIAGONALES.
Tomemos ahora un núcleo exterior simple, con $k\ge4n^2+1$.
Reservamos las diagonales $k,\ldots,W-2$ para $L$ como en DIAGONALES.
En el prefijo restante escribimos
$$B'=\sum_{i=0}^{k-1} f_i,\qquad
 F_j=\sum_{M\ne L,\ p\notin M}(|M|-1-j)^+\quad(j\ge0).$$
Las rectas secundarias consumen todos los pares del prefijo, así que $B'=\sum_{j\ge0}F_j$.
Cada recta secundaria aporta exactamente uno a $F_0-F_1$.
Hay por lo menos $B'/\binom m2$ rectas secundarias.
En particular,
$$2F_1+\sum_{j=2}^{m-2}F_j\le B'-B'/\binom m2.$$

Construimos una palabra periódica de longitud $n$.
Para cada $1\le j\le m-2$ exigimos
$$a_j=\lceil n F_j/B'\rceil+1$$
apariciones de la etiqueta $j$ por período.
La sucesión $a_j$ es no creciente.
El coste total, incluyendo un cero por cada etiqueta uno, satisface
$$a_1+\sum_{j=1}^{m-2}a_j
 \le n-n/\binom m2 +2(m-1)\le n.$$
En efecto, cada redondeo seguido del incremento cuesta como máximo dos.
El nivel uno se cuenta dos veces.

Para $h=1,\ldots,a_1$ añadimos la cadena $0,1,\ldots,\#\{j:a_j\ge h\}$.
Completamos el período con ceros.
La primera etiqueta es cero. Al repetirlo y truncarlo tras $k$ posiciones, obtenemos una palabra admisible.
Sea $A_j$ la suma de los $f_i$ en posiciones con etiqueta $j$.
Probaremos $A_j\ge F_j$ para cada $1\le j\le m-2$.

Sea $M_0=\max_{0\le i<k}f_i$.
La sucesión $(f_i)$ es no negativa y cóncava.
Interpolamos linealmente entre cada extremo y un índice donde se alcanza el máximo.
Por concavidad, la línea quebrada queda bajo los valores reales.
Su integral entre los índices $0$ y $k-1$ vale al menos $(k-1)M_0/2$.
La suma discreta excede esa integral, mediante trapecios y medios extremos.
El mismo cálculo vale con un máximo en un extremo. Por tanto
$$2B'\ge (k-1)M_0.$$

Fijemos una etiqueta $j$ y pongamos $b_i=\mathbf1_{c_i=j}-a_j/n$.
Las sumas parciales $S_h=\sum_{i=0}^h b_i$ tienen valor absoluto a lo sumo $n$.
Cada período completo suma cero; queda un fragmento de hasta $n$ términos.
Por suma por partes,
$$A_j-B'a_j/n=f_{k-1}S_{k-1}+\sum_{i=0}^{k-2}(f_i-f_{i+1})S_i.$$
Por concavidad, los $f_i$ suben hasta un máximo y luego descienden.
Su variación total vale $2M_0-f_0-f_{k-1}$. Por tanto
$$
 |A_j-B'a_j/n|\le2nM_0\le4n B'/(k-1)\le B'/n .
$$
El incremento entero en $a_j$ garantiza $B'a_j/n\ge F_j+B'/n$.
Concluimos $A_j\ge F_j$.
El criterio de sombras y el sufijo reservado completan el pegado.

La dilatación exterior preserva las marcas por sustitución de cuadrados como en DIAGONALES.
Si ambas condiciones fallan, $k\le4n^2$ y $K<k+2(m-2)$.
Luego $W<8n^2+2(m-2)$.
Fijado este límite, hay finitamente muchos sistemas de rectas. ∎

El programa diagonales_periodicas.py verifica diez familias por cálculos exactos de incidencia.
Construye sus rangos diagonales y controla la palabra completa en cada caso.
La revisión independiente figura en los registros adjuntos.

Para decidir la afirmación universal con $m$ fijo, podemos enumerar las incidencias restantes.
Cada familia de rectas debe cubrir cada par exactamente una vez.
Conservamos los centros y rectas distinguidas que satisfagan las hipótesis.
La decisión por simplificación fija de SEMILINEAL admite imponer los pesos exteriores iguales.
Sus dos cuantificadores universales cubren el peso del centro y la multiplicidad exterior común.
Esto da un procedimiento de decisión. No se ejecutó esa enumeración global.
