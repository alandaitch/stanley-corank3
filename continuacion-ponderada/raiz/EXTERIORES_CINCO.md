# Un peso arbitrario cuando las rectas exteriores contienen hasta cinco puntos

**Teorema.** Sea $p$ un punto del dual simplificado de rango tres.
Supongamos que toda recta que evita $p$ contiene hasta cinco puntos.
Las rectas que pasan por $p$ tienen longitud libre.
Elijamos una multiplicidad común positiva fuera de $p$.
Toda multiplicidad positiva de $p$ da una O-sucesión pura.

La prueba combina una palabra periódica con 5.292 certificados finitos de aritmética entera.
Una segunda implementación verificó la conclusión mediante programación dinámica, sin leer esos certificados.

## Escalera y criterio

Reducimos inicialmente la multiplicidad común a uno.
Sean $g_1,\ldots,g_s$ los tamaños de los grupos por $p$, excluido el centro.
Escribamos $W=\sum g_i$ y $B=\sum_{i<j}g_i g_j$.
Si el exterior es colineal, su escalera multiplicada por un intervalo resuelve el caso.
Si ninguna recta exterior tiene cinco puntos, aplicamos [el teorema para cuatro](../hall/CUATRO_EXTERIORES.md).

Denotemos por $e_l$ el número de rectas exteriores de longitud $l$.
Cada par entre dos grupos determina una única recta exterior. Luego
$$B=e_2+3e_3+6e_4+10e_5.$$
Una recta de $l$ puntos requiere $(l-1-j)^+$ sitios en distancia $j$.
Por tanto las demandas positivas son
$$F_1=e_3+2e_4+3e_5,\qquad F_2=e_4+2e_5,\qquad F_3=e_5.$$
En particular $F_1\le B/3$, $F_2\le B/5$, $F_3\le B/10$.

En la escalera $E$, la profundidad de $(x,y)$ vale $W-2-x-y$.
La capacidad de profundidad $i$ es
$$f_i=(W-1-i)^+-\sum_h(g_h-1-i)^+.$$
En efecto, el triángulo lleno pierde las ventanas sin corte interiores a cada grupo.
En profundidad $i$, cada ventana tiene $i+1$ enteros consecutivos.
Un hueco de $g_h-1$ enteros omite exactamente $(g_h-1-i)^+$ ventanas.

Una palabra empieza con cero y cada etiqueta reinicia en cero o aumenta en uno.
Para $j>0$ pedimos que las diagonales de etiqueta $j$ contengan al menos $F_j$ sitios.
[El lema de sombras](../local/DIAGONALES.md) obtiene entonces las marcas.
Recordemos su mecanismo para estas cuatro distancias.
Elegimos $F_3$ sitios de etiqueta tres.
Sus sucesores caben entre $F_2$ sitios de etiqueta dos porque $2F_3\le F_2$.
Sus sucesores conjuntos ocupan como máximo $2F_2-F_3\le F_1$ sitios.
La resta descuenta los sucesores compartidos o las aristas ausentes, uno por sitio inicial.
Completamos hasta $F_1$ sitios de etiqueta uno. Dejamos sin marcar sólo los elegidos.
Todos los sucesores de un elegido pertenecen al nivel inmediatamente anterior.
Al menos uno existe porque todas las esquinas llevan etiqueta cero.
Así cada elegido tiene exactamente la distancia requerida. La cuenta de área determina $F_0$.
[La identidad de eliminación y contracción](MARCAS.md) realiza cualquier peso del centro.

## La parte infinita

Periódicamente repetimos $012010123$. Las frecuencias positivas son $3/9,2/9,1/9$.
Sean $h_j=3,2,1$, respectivamente. Para $n\ge0$ pongamos
$$T_j(n)=\sum_{i\ge0}(n-1-i)^+\,[\text{etiqueta de }i=j].$$
La capacidad de etiqueta $j$ vale $C_j=T_j(W)-\sum_i T_j(g_i)$.
Escribamos $V_j(n)=81T_j(n)-9h_j\binom n2$ y $D_j(n)=V_j(n)-nV_j(9)/9$.
La segunda diferencia de $V_j$ tiene período nueve y suma cero por período.
Por tanto $V_j(n+9)-V_j(n)=V_j(9)$ para todo $n$.
Luego $D_j$ es periódica y
$$81(C_j-h_jB/9)=D_j(W)-\sum_i D_j(g_i).$$

| Etiqueta | $D_j(0),\ldots,D_j(8)$ |
|---|---|
| 1 | $0,-9,-45,-27,-36,-72,-54,-63,-18$ |
| 2 | $0,9,0,-27,9,27,27,9,-27$ |
| 3 | $0,36,63,81,90,90,81,63,36$ |

Resulta $C_1\ge B/3-72/81$, suficiente porque $C_1$ es entero.
También $C_2\ge2B/9-(s+1)/3$ y $C_3\ge B/9-10s/9$.
Para $B\ge100s$ estas dos cotas alcanzan $B/5$ y $B/10$ respectivamente.

Para $s$ grupos positivos con suma $W$, el menor $B$ ocurre concentrando todos los excedentes.
En efecto, transferir una unidad del menor grupo no unitario al mayor disminuye $B$.
Entonces $B\ge(s-1)(W-s/2)\ge s(W-1)/2$.
La última diferencia es $(s-2)(W-s)/2$.
Así queda probado todo $W\ge201$ con una sola fase.

## Los tamaños restantes

Usamos las tres fases $012010123$, $012301201$ y $010123012$.
Son rotaciones que comienzan con cero. Todas son palabras admisibles.
Sea $n_g$ la cantidad de grupos de tamaño $g$.
La existencia de una quíntuple exige $s\ge5$ y $g\le W-4$.
Los conteos no negativos satisfacen
$$
\sum_g gn_g=W,\quad \sum_g\binom g2 n_g+\sum_{l=2}^5\binom l2 e_l=\binom W2.
$$
Además satisfacen las siguientes cuatro desigualdades:
$$
\sum_g n_g\ge5,\quad e_5\ge1,\quad
-e_3-3e_4-6e_5\ge-\binom{W-5}2-6,\quad
\sum_l e_l-\sum_g n_g\ge0.
$$
Para la tercera, fijemos una recta quíntuple.
Cada otra recta de longitud $l$ ocupa al menos $\binom{l-1}2$ pares exteriores a ella.
Esos pares no se repiten. Esto justifica también el término constante seis.
La cuarta se demuestra por rango de la matriz punto-recta, como en [el lema anterior](TRIANGULOS_CENTRO.md).

Si las tres fases fallaran, elijamos una etiqueta deficitaria por fase.
Cada elección añade tres desigualdades
$$\sum_g T_j(g)n_g+\sum_l(l-1-j)^+e_l\ \ge T_j(W)+1.$$
Aquí $T_j$ se calcula con la fase correspondiente.
El incremento en uno usa la integridad de las capacidades.

Para cada $W=5,\ldots,200$ verificamos las 27 elecciones de etiquetas deficitarias.
Cada registro contiene siete multiplicadores no negativos y dos enteros de signo libre.
Se aplican, en ese orden, a las siete desigualdades y las dos igualdades.
La combinación tiene todos los coeficientes del lado izquierdo no positivos.
Su lado derecho es estrictamente positivo. Así contradice la no negatividad de los conteos.
Los coeficientes publicados demuestran cada imposibilidad mediante sumas y productos enteros.
El buscador usó Z3. El verificador de la demostración sólo usa Python estándar.
[Certificado completo](fase_nueve_0.cert) · [Verificador](verificar_periodo_nueve.py) · [Generador](cert_periodo_nueve.py)

Alguna fase cumple todas las demandas. El criterio construye las marcas en cualquier orden de grupos.
El peso común exterior $b$ dilata la escalera en cuadrados de lado $b$.
Conservamos la esquina superior derecha de cada cuadrado anteriormente marcado.
Las distancias se transforman según $F(t)\mapsto[b]_t^2F(t^b)$, también recta por recta.
El mismo pegado sirve para todo peso entero positivo del centro. $\square$

**Controles.** Un segundo programa verificó todos los tamaños mediante mochilas y particiones.
Otro reconstruyó las marcas en 54 diseños transversales y restricciones sobre campos primos.
[Demostración independiente](../geometry/REVISION_CINCO.md) · [Verificador independiente](../geometry/rev_cinco_columnas.py) · [Enumeración independiente](../geometry/cinco_corto.cpp)
· [Control sobre incidencias](cinco_espacios.py)

## Varios centros colineales

Supongamos que los centros con pesos libres están sobre una recta $L$.
Los restantes puntos forman un núcleo de rango tres, de peso común.
Tomemos primero un centro $p$ y el núcleo, sin los demás centros libres.
Exigimos que cada recta que evita $p$ en esta restricción tenga hasta cinco puntos.
Fuera de $L$, cada centro particiona el núcleo mediante sus rectas incidentes.
Supongamos que sus particiones de tamaños admiten refinamientos sucesivos, empezando por $p$.
Entonces se permiten todos los pesos positivos independientes sobre los centros.

**Prueba.** En el primer pegado ponemos primero el grupo sobre $L$, si existe.
El teorema permite ese orden porque las capacidades diagonales dependen sólo de los tamaños.
Al incorporar el centro siguiente aumenta el primer grupo en el peso del centro anterior.
Ordenemos los demás grupos refinando sus tamaños anteriores.
Así se conservan sus cortes relativos, incluyendo el inicio cuando corresponde.
Cada corte antiguo reaparece trasladado exactamente por el peso del centro anterior.
Los cortes interiores trasladados quedan dentro de las ventanas de apilamiento.
Cuando el antiguo primer grupo era vacío, sólo se necesita trasladar sus cortes interiores.
La nueva escalera contiene la proyección previa, pues ésta cabía en la escalera anterior.
Iteramos el pegado. La prueba completa de esa transición figura en [las clases colineales](../geometry/COLINEALES.md). $\square$

El control sobre tres particiones afines comprobó doce ponderaciones y 249.030 monomios.
[Verificación del refinamiento](../geometry/rev_refinan_cinco.py)
