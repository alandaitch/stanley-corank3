# Un criterio unidimensional y una recta exterior excepcional

Sea $E$ la escalera de la contracción por $p$, con tamaños de grupos $g_1,\dots,g_s$.
Escribamos $W=\sum g_i$ y $D=W-2$. Las esquinas tienen grado $D$.
La profundidad de un sitio es $\delta=D-x-y$.
La diagonal $\delta$ contiene $f_\delta$ sitios.
Para $S\subseteq E$, escribimos $\partial S$ para sus sucesores inmediatos dentro de $E$.

## Sombras en dos variables

**Lema.** Supongamos que $R$ evita las esquinas y $S\supseteq\partial R$.
Entonces
$$|\partial S|\le 2|S|-|R|.$$

**Prueba.** De cada sitio de $S$ parten dos aristas potenciales, contando las que salen de $E$.
Al contar sus extremos distintos dentro de $E$, cada arista ausente origina una pérdida.
Además, cada extremo con dos predecesores en $S$ origina otra pérdida.
Para $u\in R$, consideremos $v=u+(1,1)$. Estos $v$ son distintos.
Si $v\in E$, sus dos predecesores pertenecen a $\partial R$ y por tanto a $S$.
Si $v\notin E$, $u$ tiene algún sucesor dentro de $E$, pues evita las esquinas.
Ese sucesor está en $S$ y pierde su arista hacia $v$.
Así cada $u$ explica una pérdida distinta. ∎

Sean unitarios los pesos exteriores al centro. Cada recta exterior de tamaño $l$ aporta
$l-1,l-2,\ldots,1$ al histograma prescrito de distancias.
Por tanto $F_j=\sum_{L\not\ni p} (|L|-1-j)^+$.
En particular, $F_{j-1}\ge2F_j-F_{j+1}$ para $j\ge1$.

**Criterio.** Etiquetemos las profundidades $0,\ldots,D$ mediante una palabra $c_0,\ldots,c_D$.
Exigimos $c_0=0$ y $c_i\in\{0,1+c_{i-1}\}$.
Para $j>0$, llamemos $C_j$ a los sitios de etiqueta $j$.
Si $|C_j|\ge F_j$ para todo $j>0$, existe el pegado de MARCAS.
El peso de $p$ puede ser cualquier entero positivo.

**Prueba.** Llamemos $J$ al mayor índice con $F_J>0$.
Partimos de $S_{J+1}=S_{J+2}=\varnothing$.
Para $j=J,\ldots,1$, elegimos $F_j$ sitios $S_j\subseteq C_j$ que contengan $\partial S_{j+1}$.
Las etiquetas aseguran $\partial S_{j+1}\subseteq C_j$.
Por el lema, $|\partial S_{j+1}|\le2F_{j+1}-F_{j+2}\le F_j$.
Aquí aplicamos el lema con $R=S_{j+2}$ y $S=S_{j+1}$.
Los índices inexistentes tienen demanda cero.
Dejamos sin marcar exactamente los sitios seleccionados.
Las esquinas tienen etiqueta cero y quedan marcadas.

Un sitio seleccionado con etiqueta uno tiene sucesores y cada sucesor queda marcado.
Un sitio seleccionado con etiqueta $j>1$ tiene sucesores, todos seleccionados con etiqueta $j-1$.
Por inducción su distancia a la marca dominante más próxima vale $j$.
Los demás sitios tienen distancia cero.
La masa total verifica $\sum_j F_j=|E|$, contando pares entre grupos distintos.
Por tanto también obtenemos $F_0$.
El criterio de MARCAS completa el pegado. ∎

La palabra depende solamente de la distribución de tamaños.
Es un criterio suficiente; su existencia universal queda abierta.

## Una recta exterior arbitrariamente larga

**Teorema.** Supongamos que, fuera del centro, a lo sumo una recta tiene más de tres puntos.
Las rectas que pasan por el centro pueden tener cualquier tamaño.
Admitamos una multiplicidad exterior común y cualquier multiplicidad positiva del centro.
Entonces existe un certificado puro.

**Prueba.** Primero tomemos multiplicidades exteriores unitarias.
Si el exterior tiene rango dos, usamos el producto de su escalera por una columna.
Por el teorema CUATRO_EXTERIORES, basta tratar una recta exterior $L$ con $K\ge5$ puntos.
Escribamos $k=W-K\ge1$.
La recta $L$ toca $K$ grupos distintos. Cada grupo tiene tamaño a lo sumo $k+1$.

Las franjas de $E$ dan
$$
 (1-t)^2\sum_{j\ge0}f_jt^j=(s-1)-\sum_i t^{g_i}+t^W.
$$
Consecuentemente, para $0\le j\le D$,
$$
 f_j=W-1-j-\sum_i(g_i-j-1)^+.
$$
La sucesión $f_j$ es cóncava, pues sus incrementos disminuyen.
En $j=k,\ldots,W-2$ la suma de correcciones vale cero.
Asignamos al sufijo esas $K-1$ etiquetas consecutivas $0,1,\ldots,K-2$.
La capacidad del término etiquetado $h$ vale exactamente $K-1-h$.
Así alcanza toda la demanda de $L$.

Queda suministrar una unidad de etiqueta uno por cada triple exterior diferente de $L$.
Llamemos $T$ a la cantidad de esos triples.
Sea $B'=\sum_{j=0}^{k-1}f_j$ el área del prefijo.
El sufijo suma $\binom K2$.
Las demás rectas exteriores tienen dos o tres puntos, por tanto $3T\le B'$.
Además $T\le\binom k2$.
Cada triple secundario usa al menos dos puntos fuera de $L$, sin repetir pares.

Si $k=1$, entonces $T=0$.
Si $k=2$ o $3$, podemos etiquetar solamente la diagonal uno del prefijo con un uno.
Tiene $f_1\ge f_0-1=s-2\ge K-2\ge3\ge T$.
Las otras diagonales del prefijo llevan cero.

Supongamos $k\ge4$. En la última diagonal del prefijo se tiene $f_{k-1}\ge K-1$.
En efecto, a lo sumo un grupo tiene $k+1$ puntos.
Cualquier grupo así contiene los $k$ puntos fuera de $L$.
Por concavidad,
$$2B'\ge k(f_0+K-1).$$
Además $f_0=s-1\le W-1=K+k-1$.
Para $k=4$ se tiene $2(K-1)\ge K+3\ge f_0$, usando $K\ge5$.
Para $k=5$ se tiene $5(K-1)\ge K+4\ge f_0$.
Para $k\ge6$ se obtiene directamente $k f_0\ge6f_0$.
En los tres casos concluimos $B'\ge3f_0$.

Elegimos todos los índices impares, o todos los pares positivos, entre $1$ y $k-1$.
Tomamos la opción de mayor capacidad. Su capacidad alcanza $(B'-f_0)/2\ge B'/3\ge T$.
Esos índices llevan uno y los otros llevan cero.
Como los índices elegidos nunca son consecutivos, la palabra cumple la regla.
El sufijo empieza con cero, sin imponer restricciones al fin del prefijo.
Esto prueba el caso unitario mediante el criterio precedente.

Para una multiplicidad exterior común $q$, sustituimos cada sitio por un cuadrado de lado $q$.
Para cada marca gruesa marcamos solamente el rincón superior derecho de su cuadrado.
El histograma pasa de $F(t)$ a $[q]_t^2F(t^q)$, también recta por recta.
Por MARCAS obtenemos el pegado para cualquier peso de $p$. ∎

## Controles

diagonales.py verifica cada solución encontrada sobre todos los sitios reales de la escalera.
Usa z3-solver para buscar palabras. Las verificaciones posteriores son directas.
Probó 382 sistemas. Incluye diseños transversales y cinco tipos distintos de rectas exteriores.

familia_afuera.py verifica una familia que excede ambos criterios de PARED_EN_NUCLEO_SIMPLE.
El nuevo teorema cubre esta familia para todo primo $q\ge5$.
Hay $q$ grupos verticales de cuatro puntos, una transversal de $q$ puntos y $q(q-1)$ triples.
El script completa los pares ordinarios y verifica las incidencias.

## Una recta exterior dominante

**Corolario.** Sea $L$ una recta exterior de $K$ puntos. Escribamos $k=W-K$.
Sea $J=\max_{M\ne L,\ p\notin M}(|M|-2)$.
Si $K\ge k+2J$, existe el pegado para cualquier peso del centro.
Las multiplicidades exteriores pueden compartir cualquier valor común.
En particular, alcanza $K\ge3k$ sin restringir las demás rectas.

**Prueba.** Como antes, reservamos el sufijo triangular para $L$.
En todo el prefijo cada diagonal tiene $f_j\ge K-1$.
Si $J=0$, el prefijo puede llevar solamente ceros.
En los demás casos ponemos
$$D_j=\sum_{M\ne L,\ p\notin M}(|M|-1-j)^+,\quad
a_j=\left\lceil\frac{D_j}{K-1}\right\rceil\qquad(1\le j\le J).$$
Estos enteros son positivos y no crecientes.
Para $u=1,\ldots,a_1$ formamos el tramo $0,1,\ldots,h(u)$,
donde $h(u)=\#\{j:a_j\ge u\}$.
Concatenándolos aparecen $a_j$ diagonales con etiqueta $j$ y $a_1$ ceros.
Su longitud será $a_1+\sum_j a_j$. Demostraremos que no supera $k$.

Elijamos una secundaria máxima $M_*$ de $J+2$ puntos.
Aporta $b_j=J+1-j$ a $D_j$.
Pongamos $D'_j=D_j-b_j$.
Si $h=a_j-1>0$, se tiene
$$D'_j\ge h(K-1)-b_j+1\ge h(K-J).$$
La segunda desigualdad usa $b_j\le J$ y $h\ge1$.
También vale con $h=0$.

Cada secundaria $M\ne M_*$, con $l=|M|\ge3$, contribuye a $D'_1+\sum_jD'_j$
el valor $(l-2)+\binom{l-1}{2}=\binom l2-1$.
Esto no supera $2\binom{l-1}{2}$.
Las rectas ordinarias no contribuyen.
Cada secundaria de tamaño $l$ contiene por lo menos $l-1$ puntos fuera de $L$.
Esos pares no se repiten entre rectas.
Además $M_*$ ya utiliza al menos $\binom{J+1}{2}$ pares.
Así
$$
 a_1+\sum_j a_j-(J+1)
 \le \frac{2\bigl(\binom{k}{2}-\binom{J+1}{2}\bigr)}{K-J}
 =\frac{(k-J-1)(k+J)}{K-J}\le k-J-1.
$$
En el último paso usamos $J+1\le k$ y $K\ge k+2J$.
La longitud requerida no supera $k$. Completamos el prefijo con ceros.
Las capacidades alcanzan toda la demanda, y el criterio de diagonales completa el pegado.
La dilatación exterior procede como antes.
Finalmente $J\le k-1$, porque $M_*$ tiene al menos $J+1$ puntos fuera de $L$.
Esto justifica la condición suficiente $K\ge3k$. ∎

El programa recta_dominante.py verificó el corolario en 118 incidencias.
Las rectas secundarias alcanzan 16 puntos.
