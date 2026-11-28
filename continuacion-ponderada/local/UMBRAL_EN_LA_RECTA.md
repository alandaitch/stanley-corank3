# Umbral exacto de fondo para un tablero con varias partes distinguidas

Sea $A$ una recta de una matroide simple de rango tres.
Elijamos sobre $A$ cualquier cantidad de centros con pesos positivos independientes.
Todos los otros puntos comparten una misma multiplicidad.
Sean $k$ los puntos fuera de $A$ y $c$ los puntos comunes sobre $A$.

**Teorema.** Si $k\ge3$ y $c\ge 1+\binom{k-1}2$, el dual cumple Stanley.
El umbral es óptimo para el tablero con una parte distinguida por centro.
La optimalidad refiere al tablero bajo esa elección de recta y centros.

**Construcción.** Podemos comenzar con peso común uno.
Aplicamos el [tablero de partes distinguidas](../raiz/PARTES_DISTINGUIDAS_EN_RECTA.md) sobre $A$.
En un piso $s\in\{1,\ldots,k\}$, el centro $p$ requiere $h_s^p$ unidades adicionales.
Sus grupos $g$ son las partes de su partición de los $k$ puntos exteriores.
Definimos $z_j^p=\sum_g(|g|-j)^+$ y $h_s^p=\#\{j\ge1:z_j^p\ge s\}$.
Una cadena ocupa una unidad por etiqueta que alcance $s$.
Su primera etiqueta ocupa una unidad adicional, mientras alcance $s$.
Así, distinguibles y cadenas deben repartirse $c+k-s$ unidades.

Llamaremos auxiliares a las rectas distintas de $A$ que evitan todos los centros.
Para cada auxiliar de longitud $l\ge4$, tomemos la cadena $(l-2,l-3,\ldots,1)$.
Llevan las demandas de esa recta en cada nivel.
Sean $n$ las auxiliares de longitud tres. Escribamos $n=mk+r$, con $0\le r<k$.
Sus únicas demandas ocurren en el primer nivel.
Las cubrimos con $m$ cadenas unitarias etiquetadas $k$.
Si $r>0$, agregamos otra cadena unitaria etiquetada $r$.
Todas las etiquetas alcanzan hasta $k$, porque $l\le k+1$.

Escribamos $P=\binom k2$.
Estos pares exteriores se distribuyen entre los lápices y las rectas auxiliares.
Cada lápiz $p$ recibe
$$P_p=\sum_g\binom{|g|}2=\sum_{s=1}^k h_s^p.$$
La identidad vale sumando primero sobre los valores de $j$ en $z_j^p$.
Cada auxiliar de longitud $l$ recibe al menos $\binom{l-1}2$ pares.
Sólo puede contener un punto sobre $A$.

En el piso inicial, $h_1^p\le P_p$.
Una larga necesita $l-1\le\binom{l-1}2$ unidades.
Las triples necesitan $2\lceil n/k\rceil\le n+1$, pues $k\ge2$.
En total alcanzan $P+1$ unidades.

Sea ahora $2\le s\le k$.
Ninguna fuente activa excede sus pares. Además, cada fuente activa ahorra $s-2$ o más.

- Un lápiz activo ahorra $P_p-h_s^p\ge(s-1)h_s^p$ por monotonía.
- Una auxiliar larga activa necesita $l-s$ unidades. Ahorra al menos $s-2$ porque $\binom{l-1}2\ge l-2$.
- El conjunto de triples necesita $2m+2\mathbf1_{r\ge s}$ unidades.
  Cuando $m=0$ y hay actividad, $n-2\ge s-2$.
  Cuando $m\ge1$, el ahorro alcanza $m(k-2)+r-2\mathbf1_{r\ge s}\ge s-2$.

Por ello, si hay actividad, alcanza $P+2-s$.
Sin actividad, también alcanza porque $P+2\ge k$.
Nuestra hipótesis equivale a $c\ge P-k+2$.
Entonces $c+k-s\ge P+2-s$ en todos los pisos, incluido el inicial.
El tablero produce las composiciones anidadas y el ideal puro.
El [control independiente de las composiciones](rev_partes_distinguidas.py) reconstruye los cortes y las cajas.
Para peso común $b$, cada fila se dilata $b$ veces.
Se multiplican por $b$ los tamaños ordinarios. Los tamaños centrales se eligen libremente.
La propiedad se preserva porque cada corte cambia cero o $b$ entre franjas.
La identidad de numeradores se obtiene por la dilatación paramétrica del tablero.

**Optimalidad.** Sean $k\ge3$ puntos racionales $(2^i,4^i)$, con $0\le i<k$.
Toda pendiente entre dos de ellos tiene forma $2^i+2^j$, única por expansión binaria.
Tomemos $A$ como recta del infinito.
Hagamos distinguidos los puntos de dirección para todas esas pendientes, excepto una.
En la dirección restante pongamos un punto común.
Completemos $A$ con $c-1$ puntos comunes genéricos, con cualquier $c\ge1$.
Estos datos tienen una realización proyectiva racional.

Para cada uno de los $P-1$ centros, un grupo tiene tamaño dos.
Todos sus otros grupos tienen tamaño uno. Así $h_1^p=1$.
La dirección común determina una auxiliar de tres puntos.
Las auxiliares restantes son ordinarias. Queda $E_1=1$ y $E_i=0$ para $i>1$.
En cualquier solución, el pago uno del primer nivel ocupa dos unidades.
Por tanto el piso inicial exige $P-1+2=P+1$ unidades.
Si $c=P-k+1$, ese piso sólo ofrece $P$. Esto demuestra la optimalidad.
La [prueba numérica](rev_partes_distinguidas.log) incluye ambos lados de esta frontera para $3\le k\le10$. □

**Dos tamaños exteriores pequeños.** Con $k=1$ no hay demanda ni alturas.
Con $k=2$ sólo un lápiz puede tener un grupo de dos.
Si lo tiene, ninguna auxiliar puede contener ambos exteriores.
Si carece de ese grupo, una auxiliar triple requiere un punto común sobre $A$.
Su cadena unitaria cabe en $c+k-1\ge2$. Por eso ambos tamaños aceptan todo $c$.

**Compresión para pocos centros.** Sea $E_i$ la demanda total exterior en el nivel $i$.
Para cada $v=0,1,\ldots$, se forma una cadena con las etiquetas positivas
$$u_i=\min(k,(E_i-vk)^+).$$
Las etiquetas positivas decrecen estrictamente después de abandonar $k$.
Sus sumas recuperan todas las demandas.
Estas cadenas requieren
$$M=\left\lceil E_1/k\right\rceil+\sum_i\left\lceil E_i/k\right\rceil$$
unidades en el primer piso. Los demás pisos requieren como máximo otras tantas.
Supondremos que existe alguna demanda, con nivel máximo $J\le k-1$.
Entonces $2E_1+\sum_{i\ge2}E_i=\sum_{l\ge3}(\binom l2-1)$, sumando por recta.
Para una recta de longitud $l$,
$$2\binom{l-1}2-\left(\binom l2-1\right)=\binom{l-2}2.$$
En particular, la auxiliar principal permite ahorrar $\binom J2$.
Redondear $J+1$ cantidades cuesta hasta $(J+1)(k-1)/k$. De aquí
$$M\le\left\lfloor\frac{k(k-1)-\binom J2+(J+1)(k-1)}k\right\rfloor
\le\left\lfloor\frac{3k}{2}\right\rfloor-1.$$
El numerador crece con $J$ hasta $k-1$.
Con dos centros los lápices satisfacen $h_s^x+h_s^y\le k-s$.
Si ambas alturas $u,v$ son positivas, un grupo de $y$ contiene al menos $v+1$ puntos.
Por ello hay al menos $v+1$ grupos de $x$.
Uno alcanza $u$ y los demás aportan al menos $v$ unidades en conjunto.
Así $u+v\le\sum_g\min(|g|,u)=k-z_u^x\le k-s$.
Con una sola altura positiva vale el mismo argumento omitiendo $v$.
En consecuencia $c\ge\lfloor3k/2\rfloor-1$ siempre alcanza para dos centros.
En el tablero general esta cota se combina con la corrección por concurrencia entre lápices.

La [construcción subyacente](../raiz/PARTES_DISTINGUIDAS_EN_RECTA.md) contiene la prueba de la dilatación.
La [segunda verificación](../raiz/costo_por_lapiz.py) incluyó 18 ejemplos racionales de frontera.
[Registro](../raiz/costo_por_lapiz.log)
